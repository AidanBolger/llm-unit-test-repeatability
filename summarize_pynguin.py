import argparse
import json
from pathlib import Path
from statistics import mean


def read_json(path):
    # Windows PowerShell 5.1 may write generation.json as UTF-16.
    data = path.read_bytes()
    encoding = "utf-16" if data.startswith((b"\xff\xfe", b"\xfe\xff")) else "utf-8-sig"
    return json.loads(data.decode(encoding))


def percent(summary, covered, total):
    if not summary or not summary[total]:
        return None
    return 100 * summary[covered] / summary[total]


def describe(values):
    values = [value for value in values if value is not None]
    if not values:
        return "N/A"
    return f"mean {mean(values):.1f}%, range {min(values):.1f}–{max(values):.1f}%"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("run_folder", type=Path)
    args = parser.parse_args()
    root = args.run_folder

    if not root.is_dir():
        parser.error(f"Run folder does not exist: {root}")

    lines = ["Pynguin results for subject_colorsys", f"Run folder: {root}"]

    for condition in ("fixed", "varying"):
        records = []
        lines.extend(["", f"{condition.upper()} SEEDS"])

        folders = sorted(
            root.glob(f"{condition}_*"),
            key=lambda path: int(path.name.rsplit("_", 1)[1]),
        )
        for folder in folders:
            generation_path = folder / "generation.json"
            evaluation_path = folder / "evaluation.json"

            if not generation_path.is_file() or not evaluation_path.is_file():
                lines.append(f"{folder.name}: incomplete; see the run logs")
                continue

            generation = read_json(generation_path)
            evaluation = read_json(evaluation_path)
            records.append((generation, evaluation))

            coverage = evaluation["coverage"] or {}
            test_ids = {
                test_id
                for run in evaluation["original_runs"]
                for test_id in run["tests"]
            }
            faults = ", ".join(
                f"{fault}={result['status']}"
                for fault, result in sorted(evaluation["faults"].items())
            ) or "not evaluated"

            lines.append(
                f"{folder.name} | seed {generation['seed']} | "
                f"stable passes {len(evaluation['stable_pass_ids'])}/{len(test_ids)} | "
                f"varying outcomes {len(evaluation['varying_outcome_ids'])} | "
                f"statements {coverage.get('covered_lines', '-')}/"
                f"{coverage.get('num_statements', '-')} | "
                f"branches {coverage.get('covered_branches', '-')}/"
                f"{coverage.get('num_branches', '-')} | {faults}"
            )

        lines.append(f"Completed suites: {len(records)}")
        if not records:
            continue

        hashes = {generation["suite_sha256"] for generation, _ in records}
        statements = [
            percent(evaluation["coverage"], "covered_lines", "num_statements")
            for _, evaluation in records
        ]
        branches = [
            percent(evaluation["coverage"], "covered_branches", "num_branches")
            for _, evaluation in records
        ]
        lines.extend([
            f"Unique suite hashes: {len(hashes)}",
            f"Statement coverage: {describe(statements)}",
            f"Branch coverage: {describe(branches)}",
            f"Mean generation time: "
            f"{mean(g['generation_seconds'] for g, _ in records):.2f} seconds",
        ])

        for fault in ("fault_01", "fault_02", "fault_03"):
            statuses = [
                evaluation["faults"].get(fault, {}).get("status", "not evaluated")
                for _, evaluation in records
            ]
            decided = statuses.count("detected") + statuses.count("undetected")
            lines.append(
                f"{fault}: detected by {statuses.count('detected')}/{decided} suites"
                f" with a detection result; {len(statuses) - decided} unresolved"
            )

    output = root / "results.txt"
    output.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Saved {output}")


if __name__ == "__main__":
    main()