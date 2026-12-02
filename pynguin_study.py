"""Prepare, run, and summarize the five-module Pynguin study."""
import argparse
import ast
import csv
import hashlib
import importlib
import json
import os
from pathlib import Path
import shutil
import statistics
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parent
SUBJECTS = {
    "fnmatch": [
        ("fnmatchcase", "return match(name) is not None", 'return match(name) is not None and "[" not in pat',
         "assert subject.fnmatchcase('a.txt', '[ab].txt')"),
        ("fnmatch", "return fnmatchcase(name, pat)", "return fnmatchcase(pat, name)",
         "assert subject.fnmatch('abc', 'a?c')"),
        ("filter", "return result", "return result[:1]",
         "assert subject.filter(['a.txt', 'b.txt', 'c.py'], '*.txt') == ['a.txt', 'b.txt']"),
    ],
    "textwrap": [
        ("_handle_long_word", "end = space_left", "end = space_left + 1",
         "assert subject.wrap('abcdef', width=3) == ['abc', 'def']"),
        ("dedent", "elif margin.startswith(indent):", "elif margin.startswith(indent) and False:",
         r"assert subject.dedent('    a\n  b') == '  a\nb'"),
        ("indent", "predicate = lambda s: not s.isspace()", "predicate = lambda s: True",
         r"assert subject.indent('a\n  \nb\n', '> ') == '> a\n  \n> b\n'"),
    ],
    "graphlib": [
        ("prepare", "if cycle:", "if False and cycle:",
         "with pytest.raises(subject.CycleError):\n    subject.TopologicalSorter({'a': {'a'}}).prepare()"),
        ("done", "if successor_info.npredecessors == 0:", "if successor_info.npredecessors == 1:",
         "graph = subject.TopologicalSorter({'b': ['a']})\ngraph.prepare()\nassert graph.get_ready() == ('a',)\ngraph.done('a')\nassert graph.get_ready() == ('b',)"),
        ("get_ready", "return result", "return result[:1]",
         "graph = subject.TopologicalSorter({'a': [], 'b': []})\ngraph.prepare()\nassert set(graph.get_ready()) == {'a', 'b'}"),
    ],
    "string": [
        ("capwords", "(sep or ' ').join", "' '.join",
         "assert subject.capwords('red-blue', '-') == 'Red-Blue'"),
        ("substitute", "_ChainMap(kws, mapping)", "_ChainMap(mapping, kws)",
         "assert subject.Template('$x').substitute({'x': 'old'}, x='new') == 'new'"),
        ("safe_substitute", "except KeyError:\n                    return mo.group()",
         "except KeyError:\n                    return ''",
         "assert subject.Template('$x $y').safe_substitute(x='hi') == 'hi $y'"),
    ],
}
FAULTS = ("fault_01", "fault_02", "fault_03")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_json(path, data):
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def read_json(path):
    data = path.read_bytes()
    return json.loads(data.decode("utf-16" if data.startswith((b"\xff\xfe", b"\xfe\xff")) else "utf-8-sig"))


def folder_for(name):
    return ROOT if name == "colorsys" else ROOT / "subjects" / name


def mutate(source, function, old, new):
    nodes = [node for node in ast.walk(ast.parse(source))
             if isinstance(node, ast.FunctionDef) and node.name == function]
    if len(nodes) != 1:
        raise ValueError(f"Expected one function named {function}")
    node = nodes[0]
    lines = source.splitlines(keepends=True)
    start, end = node.lineno - 1, node.end_lineno
    chunk = "".join(lines[start:end])
    if chunk.count(old) != 1:
        raise ValueError(f"Expected one occurrence of {old!r} in {function}")
    return "".join(lines[:start]) + chunk.replace(old, new, 1) + "".join(lines[end:])


def setup():
    if sys.version_info[:2] != (3, 13):
        raise RuntimeError("Run setup with the Python 3.13 environment used for colorsys")
    evaluator = (ROOT / "evaluate_suite.py").read_text(encoding="utf-8-sig")
    if "subject_colorsys" not in evaluator:
        raise ValueError("Expected the existing colorsys evaluate_suite.py beside this script")
    for name, definitions in SUBJECTS.items():
        folder = folder_for(name)
        alias = f"subject_{name}"
        module = importlib.import_module(name)
        source_path = Path(module.__file__)
        original_bytes = source_path.read_bytes()
        source = original_bytes.decode("utf-8")
        # Use normalized newlines for matching, and preserve original source bytes.
        normalized = source.replace("\r\n", "\n")
        mutants = [mutate(normalized, function, old, new)
                   for function, old, new, _ in definitions]
        if (folder / "subject.json").exists():
            manifest = read_json(folder / "subject.json")
            if manifest["python"] != sys.version or manifest["original_sha256"] != hashlib.sha256(original_bytes).hexdigest():
                raise RuntimeError(f"{name}: the verified subject uses a different Python build")
            print(f"{name}: already set up", flush=True)
            continue
        folder.mkdir(parents=True, exist_ok=True)
        original = folder / f"{alias}.py"
        original.write_bytes(original_bytes)
        (folder / "evaluate_suite.py").write_text(
            evaluator.replace("subject_colorsys", alias), encoding="utf-8")
        tests = [f"import pytest\nimport {alias} as subject\n"]
        manifest = {"module": name, "source_path": str(source_path),
                    "python": sys.version, "original_sha256": sha(original), "faults": {}}
        for fault, mutant, (function, old, new, check) in zip(FAULTS, mutants, definitions):
            path = folder / "faults" / fault / original.name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(mutant.replace("\n", "\r\n").encode("utf-8")
                             if "\r\n" in source else mutant.encode("utf-8"))
            manifest["faults"][fault] = {
                "function": function, "before": old, "after": new, "sha256": sha(path)}
            tests.append(f"\n\ndef test_{fault}():\n" +
                         "".join(f"    {line}\n" for line in check.splitlines()))
        controls = folder / "test_fault_controls.py"
        controls.write_text("".join(tests), encoding="utf-8")
        output = folder / "fault_controls.json"
        subprocess.run([sys.executable, str(folder / "evaluate_suite.py"), str(controls),
                        "--output", str(output)], cwd=folder, check=True)
        result = read_json(output)
        if len(result["stable_pass_ids"]) != 3 or result["varying_outcome_ids"]:
            raise RuntimeError(f"{name}: expected three stable fault controls")
        for fault in FAULTS:
            record = result["faults"][fault]
            expected = [node for node in result["stable_pass_ids"] if node.endswith(f"::test_{fault}")]
            if record["status"] != "detected" or record["failing_test_ids"] != expected:
                raise RuntimeError(f"{name}: control for {fault} did not isolate its fault")
        write_json(folder / "subject.json", manifest)
        print(f"Verified all three faults for {name}", flush=True)


def results_folder(name, smoke=False):
    stage = "smoke-pynguin" if smoke else "full-pynguin"
    return folder_for(name) / "generated" / stage


def run_and_log(command, cwd, path, env):
    start = time.perf_counter()
    with path.open("wb") as log:
        result = subprocess.run(command, cwd=cwd, env=env, stdout=log, stderr=subprocess.STDOUT)
    return result.returncode, time.perf_counter() - start


def run_module(name, smoke):
    folder = folder_for(name)
    alias = f"subject_{name}"
    destination = results_folder(name, smoke)
    original = folder / f"{alias}.py"
    fault_paths = [folder / "faults" / fault / original.name for fault in FAULTS]
    manifest = read_json(folder / "subject.json")
    if not smoke:
        smoke_output = results_folder(name, smoke=True) / "fixed_1" / "evaluation.json"
        if not smoke_output.exists() or not read_json(smoke_output)["stable_pass_ids"]:
            raise RuntimeError(f"{name}: run a successful smoke check first")
    if sha(original) != manifest["original_sha256"] or any(
        sha(path) != manifest["faults"][fault]["sha256"]
        for path, fault in zip(fault_paths, FAULTS)
    ):
        raise RuntimeError(f"{name}: source or faults changed after verification")
    executable = shutil.which("pynguin", path=str(Path(sys.executable).parent))
    if not executable:
        raise RuntimeError("Pynguin is missing from this Python environment")
    env = dict(os.environ, PYNGUIN_DANGER_AWARE="1", PYTHONHASHSEED="0")
    packages = subprocess.check_output([sys.executable, "-m", "pip", "freeze"], text=True)
    settings = {"subject": manifest, "python": sys.version, "packages": packages.splitlines(),
                "evaluator_sha256": sha(folder / "evaluate_suite.py"),
                "maximum_iterations": 100, "python_hash_seed": 0}
    destination.mkdir(parents=True, exist_ok=True)
    settings_path = destination / "settings.json"
    if settings_path.exists() and read_json(settings_path) != settings:
        raise RuntimeError(f"{destination}: settings changed since the first run")
    write_json(settings_path, settings)
    attempts = [("fixed", 1, 42)] if smoke else [
        (condition, index, 42 if condition == "fixed" else 200 + index)
        for condition in ("fixed", "varying") for index in range(1, 11)]
    for condition, index, seed in attempts:
        output = destination / f"{condition}_{index}"
        output.mkdir(exist_ok=True)
        generation_path = output / "generation.json"
        evaluation_path = output / "evaluation.json"
        if generation_path.exists():
            print(f"{name} {output.name}: already attempted", flush=True)
            continue
        print(f"{name} {output.name}: generating with seed {seed}", flush=True)
        code, seconds = run_and_log(
            [executable, "--project-path", str(folder), "--module-name", alias,
             "--output-path", str(output), "--seed", str(seed),
             "--maximum-iterations", "100", "-v"], folder, output / "generation.log", env)
        suite = output / f"test_{alias}.py"
        generation = {"condition": condition, "run": index, "seed": seed,
                      "maximum_iterations": 100, "generation_exit_code": code,
                      "generation_seconds": seconds}
        if code == 0 and suite.is_file():
            generation["suite_sha256"] = sha(suite)
            code, seconds = run_and_log(
                [sys.executable, str(folder / "evaluate_suite.py"), str(suite),
                 "--output", str(evaluation_path)], folder, output / "evaluation.log", env)
            generation.update(evaluation_exit_code=code, evaluation_seconds=seconds)
        write_json(generation_path, generation)
        print(f"{name} {output.name}: {'evaluated' if evaluation_path.exists() else 'see run logs'}",
              flush=True)
        if smoke:
            if not evaluation_path.exists():
                raise RuntimeError(f"{name}: smoke check failed. See {output}")
            evaluation = read_json(evaluation_path)
            if not evaluation["stable_pass_ids"]:
                raise RuntimeError(f"{name}: smoke check produced no consistently passing tests")
            print(f"{name}: smoke suite has {len(evaluation['stable_pass_ids'])} consistently passing tests",
                  flush=True)


def summarize():
    combined = []
    sections = []
    for name in ("colorsys", *SUBJECTS):
        destination = results_folder(name)
        records = []
        lines = [f"Pynguin results for {name}"]
        for condition in ("fixed", "varying"):
            lines.append(f"\n{condition.upper()} SEEDS")
            rows = []
            for index in range(1, 11):
                attempt = destination / f"{condition}_{index}"
                generation_path = attempt / "generation.json"
                evaluation_path = attempt / "evaluation.json"
                generation = read_json(generation_path) if generation_path.exists() else {}
                evaluation = read_json(evaluation_path) if evaluation_path.exists() else {}
                coverage = evaluation.get("coverage") or {}
                row = {"module": name, "condition": condition, "run": index,
                       "seed": generation.get("seed"),
                       "status": "evaluated" if evaluation else "attempted" if generation else "pending",
                       "suite_sha256": generation.get("suite_sha256"),
                       "generation_seconds": generation.get("generation_seconds"),
                       "evaluation_seconds": generation.get("evaluation_seconds"),
                       "stable_passes": len(evaluation["stable_pass_ids"]) if evaluation else None,
                       "tests_observed": len({node for run in evaluation["original_runs"]
                                              for node in run["tests"]}) if evaluation else None,
                       "varying_outcome_tests": len(evaluation["varying_outcome_ids"]) if evaluation else None}
                for field in ("covered_lines", "num_statements", "covered_branches", "num_branches"):
                    row[field] = coverage.get(field)
                for fault in FAULTS:
                    row[fault] = evaluation.get("faults", {}).get(fault, {}).get("status")
                rows.append(row)
                if row["status"] != "pending":
                    records.append(row)
                if evaluation:
                    outcomes = ", ".join(f"{fault}={row[fault] or 'not evaluated'}" for fault in FAULTS)
                    lines.append(
                        f"{condition}_{index} | seed {row['seed']} | "
                        f"stable passes {row['stable_passes']}/{row['tests_observed']} | "
                        f"varying outcomes {row['varying_outcome_tests']} | "
                        f"statements {row['covered_lines']}/{row['num_statements']} | "
                        f"branches {row['covered_branches']}/{row['num_branches']} | {outcomes}")
                elif generation:
                    lines.append(f"{condition}_{index} | evaluation unavailable")
            evaluated = sum(row["status"] == "evaluated" for row in rows)
            hashes = {row["suite_sha256"] for row in rows if row["suite_sha256"]}
            lines += [f"Evaluated suites: {evaluated}/10", f"Unique suite hashes: {len(hashes)}"]
            for label, numerator, denominator in (
                ("Statement", "covered_lines", "num_statements"),
                ("Branch", "covered_branches", "num_branches"),
            ):
                values = [100 * row[numerator] / row[denominator] for row in rows if row[denominator]]
                if values:
                    sd = f"{statistics.stdev(values):.1f}" if len(values) > 1 else "N/A"
                    lines.append(f"{label} coverage: mean {statistics.mean(values):.1f}%, "
                                 f"SD {sd} percentage points, range {min(values):.1f}-{max(values):.1f}%")
            for fault in FAULTS:
                statuses = [row[fault] for row in rows if row["status"] == "evaluated"]
                decided = statuses.count("detected") + statuses.count("undetected")
                lines.append(f"{fault}: detected by {statuses.count('detected')}/{decided} suites "
                             f"with a detection result, {len(statuses) - decided} unresolved")
        if records:
            # Preserve the existing colorsys results.txt and other run outputs.
            report = destination / "study-results.txt"
            report.write_text("\n".join(lines) + "\n", encoding="utf-8")
        sections.append("\n".join(lines))
        combined.extend(records)

    output = ROOT / "generated"
    output.mkdir(exist_ok=True)
    report = output / "pynguin-all-modules.txt"
    complete = sum(row["status"] == "evaluated" for row in combined)
    overview = [f"Pynguin full study - {complete}/100 suites evaluated"]
    for condition in ("fixed", "varying"):
        rows = [row for row in combined if row["condition"] == condition
                and row["status"] == "evaluated"]
        branches = [100 * row["covered_branches"] / row["num_branches"]
                    for row in rows if row["num_branches"]]
        statements = [100 * row["covered_lines"] / row["num_statements"]
                      for row in rows if row["num_statements"]]
        overview.append(f"{condition.title()}: {len(rows)}/50 suites evaluated")
        if statements:
            overview.append(f"  Mean per-suite statement coverage: {statistics.mean(statements):.1f}%")
        if branches:
            overview.append(f"  Mean per-suite branch coverage: {statistics.mean(branches):.1f}%")
        decided = [row for row in rows if all(row[fault] in ("detected", "undetected") for fault in FAULTS)]
        detected = sum(any(row[fault] == "detected" for fault in FAULTS) for row in decided)
        overview.append(f"  Suites detecting any fault: {detected}/{len(decided)} with all three results")
    report.write_text("\n".join(overview) + "\n\n" + "\n\n".join(sections) + "\n",
                      encoding="utf-8")
    if combined:
        with (output / "pynguin-all-modules.csv").open("w", newline="", encoding="utf-8-sig") as file:
            writer = csv.DictWriter(file, fieldnames=list(combined[0]))
            writer.writeheader()
            writer.writerows(combined)
    print(f"Saved {report}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["setup", "smoke", "run", "report"])
    parser.add_argument("--module", choices=list(SUBJECTS),
                        help="Limit smoke or run to one new subject")
    args = parser.parse_args()
    if args.mode == "setup":
        setup()
    elif args.mode in ("smoke", "run"):
        for name in ([args.module] if args.module else SUBJECTS):
            run_module(name, smoke=args.mode == "smoke")
        if args.mode == "run":
            summarize()
    else:
        summarize()


if __name__ == "__main__":
    main()
