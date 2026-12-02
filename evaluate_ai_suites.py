import argparse
import csv
from datetime import datetime
import hashlib
import json
import os
from pathlib import Path
from statistics import mean, stdev
import subprocess
import sys
from time import perf_counter

ROOT = Path(__file__).resolve().parent
MODULES = ("colorsys", "fnmatch", "textwrap", "graphlib", "string")
FAULTS = ("fault_01", "fault_02", "fault_03")
RESOLVED = {"detected", "undetected"}


def evaluate(module, condition, suite, output):
    folder = ROOT if module == "colorsys" else ROOT / "subjects" / module
    evaluator = folder / "evaluate_suite.py"
    run_folder = output / module / condition / suite.stem
    run_folder.mkdir(parents=True)
    result_file = run_folder / "evaluation.json"
    log_file = run_folder / "evaluation.log"

    row = {
        "module": module,
        "condition": condition,
        "suite": suite.name,
        "suite_sha256": hashlib.sha256(suite.read_bytes()).hexdigest(),
    }

    start = perf_counter()
    with log_file.open("wb") as log:
        process = subprocess.run(
            [sys.executable, str(evaluator), str(suite),
             "--output", str(result_file)],
            cwd=folder,
            env=dict(os.environ, PYTHONUTF8="1", PYTHONHASHSEED="0"),
            stdout=log,
            stderr=subprocess.STDOUT,
        )
    row["evaluation_seconds"] = round(perf_counter() - start, 3)

    evaluated = process.returncode == 0 and result_file.is_file()
    result = json.loads(result_file.read_text(encoding="utf-8")) if evaluated else {}
    coverage = result.get("coverage") or {}
    tests = {
        test_id
        for run in result.get("original_runs", [])
        for test_id in run["tests"]
    }

    row.update(
        status="evaluated" if evaluated else "evaluation error",
        stable_passes=len(result["stable_pass_ids"]) if evaluated else None,
        tests_observed=len(tests) if evaluated else None,
        varying_outcomes=len(result["varying_outcome_ids"]) if evaluated else None,
    )
    for field in ("covered_lines", "num_statements", "covered_branches", "num_branches"):
        row[field] = coverage.get(field)
    for fault in FAULTS:
        row[fault] = result.get("faults", {}).get(fault, {}).get("status", "not evaluated")

    print(f"{module} / {condition} / {suite.name}: {row['status']}", flush=True)
    return row


def summarize(rows):
    lines = []
    for condition in sorted({row["condition"] for row in rows}):
        group = [row for row in rows if row["condition"] == condition]
        evaluated = [row for row in group if row["status"] == "evaluated"]
        lines.append(f"\n{condition.upper()}")
        lines.append(f"Evaluated suites: {len(evaluated)}/{len(group)}")
        lines.append(f"Unique suite hashes: {len({row['suite_sha256'] for row in group})}")
        for label, covered, total in (
            ("Statement", "covered_lines", "num_statements"),
            ("Branch", "covered_branches", "num_branches"),
        ):
            values = [100 * row[covered] / row[total] for row in group if row[total]]
            if values:
                sd = f"{stdev(values):.1f} pp" if len(values) > 1 else "N/A"
                lines.append(
                    f"{label} coverage: mean {mean(values):.1f}%, "
                    f"SD {sd}, range {min(values):.1f}-{max(values):.1f}%"
                )
        complete = [row for row in evaluated if all(row[fault] in RESOLVED for fault in FAULTS)]
        detected = sum(any(row[fault] == "detected" for fault in FAULTS) for row in complete)
        lines.append(f"Suites detecting any fault: {detected}/{len(complete)} with all three results")
        for row in group:
            if row["status"] != "evaluated":
                lines.append(f"{row['suite']} | evaluation error (see log)")
                continue
            outcomes = ", ".join(f"{fault}={row[fault]}" for fault in FAULTS)
            lines.append(
                f"{row['suite']} | stable passes {row['stable_passes']}/{row['tests_observed']} | "
                f"varying outcomes {row['varying_outcomes']} | "
                f"statements {row['covered_lines']}/{row['num_statements']} | "
                f"branches {row['covered_branches']}/{row['num_branches']} | {outcomes}"
            )
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=ROOT / "ai_suites")
    args = parser.parse_args()
    source = args.input.resolve()

    suites = sorted(source.glob("*/*/*.py"))
    if not suites:
        parser.error("Add suites under ai_suites/<module>/<condition>/*.py")

    for suite in suites:
        module = suite.parent.parent.name
        if module not in MODULES:
            parser.error(f"Unknown module folder: {module}")
        folder = ROOT if module == "colorsys" else ROOT / "subjects" / module
        if not (folder / "evaluate_suite.py").is_file():
            parser.error(f"Missing evaluator in {folder}")

    stamp = datetime.now().strftime("%Y%m%d-%H%M%S-%f")
    output = ROOT / "generated" / "ai-evaluations" / stamp
    rows = [evaluate(suite.parent.parent.name, suite.parent.name, suite, output)
            for suite in suites]

    sections = []
    for module in MODULES:
        module_rows = [row for row in rows if row["module"] == module]
        if module_rows:
            section = f"AI-generated test results for {module}\n" + summarize(module_rows)
            (output / module / "results.txt").write_text(section + "\n", encoding="utf-8")
            sections.append(section)

    with (output / "results.csv").open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    count = sum(row["status"] == "evaluated" for row in rows)
    (output / "results.txt").write_text(
        f"AI-generated tests - {count}/{len(rows)} suites evaluated\n\n"
        + "\n\n".join(sections) + "\n",
        encoding="utf-8",
    )
    print(f"Saved {output / 'results.txt'}")


if __name__ == "__main__":
    main()