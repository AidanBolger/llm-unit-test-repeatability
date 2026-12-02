import argparse
import importlib
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
ORIGINAL = ROOT / "subject_colorsys.py"
WORKER_TIMEOUT = 60

# Run this in a fresh process so each run imports its own subject copy.
WORKER = r"""
import importlib
import json
from pathlib import Path
import sys

import pytest

request = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
module_path = Path(request["module_path"])
sys.path.insert(0, str(module_path.parent))


class Outcomes:
    def __init__(self):
        self.tests = {}

    def pytest_runtest_logreport(self, report):
        if hasattr(report, "wasxfail"):
            outcome = "xfailed" if report.skipped else "xpassed"
        else:
            outcome = report.outcome
        self.tests.setdefault(report.nodeid, {})[report.when] = outcome


collector = Outcomes()
options = ["-q", "-p", "no:cacheprovider", "--rootdir", request["root"]]
suite = request["suite"]
test_ids = request["test_ids"]
options.extend([suite] if test_ids is None else test_ids)

coverage = None
if request["measure_coverage"]:
    from coverage import Coverage

    coverage = Coverage(branch=True, include=[module_path.as_posix()],
                        config_file=False, data_file=None)
    coverage.start()

subject = importlib.import_module("subject_colorsys")
if Path(subject.__file__).resolve() != module_path:
    raise RuntimeError(f"Wrong subject loaded: {subject.__file__}")

exit_code = int(pytest.main(options, plugins=[collector]))
result = {
    "exit_code": exit_code,
    "module": str(module_path),
    "tests": collector.tests,
}

if coverage is not None:
    coverage.stop()
    coverage_file = Path(request["result"]).with_suffix(".coverage.json")
    coverage.json_report(morfs=[str(module_path)], outfile=str(coverage_file))
    report = json.loads(coverage_file.read_text(encoding="utf-8"))
    result["coverage"] = next(iter(report["files"].values()))["summary"]

Path(request["result"]).write_text(json.dumps(result), encoding="utf-8")
"""


def run_suite(suite, module, test_ids=None, measure_coverage=False):
    with TemporaryDirectory() as directory:
        folder = Path(directory)
        request_path = folder / "request.json"
        result_path = folder / "result.json"
        request_path.write_text(
            json.dumps({
                "root": str(ROOT),
                "suite": str(suite),
                "module_path": str(module.resolve()),
                "test_ids": test_ids,
                "measure_coverage": measure_coverage,
                "result": str(result_path),
            }),
            encoding="utf-8",
        )
        try:
            process = subprocess.run(
                [sys.executable, "-c", WORKER, str(request_path)],
                cwd=ROOT,
                capture_output=True,
                text=True,
                errors="replace",
                timeout=WORKER_TIMEOUT,
            )
        except subprocess.TimeoutExpired as error:
            raise RuntimeError(f"{module}: timed out after {WORKER_TIMEOUT}s") from error

        if process.returncode or not result_path.exists():
            raise RuntimeError(f"{module}\n{process.stdout}\n{process.stderr}")

        result = json.loads(result_path.read_text(encoding="utf-8"))
        result["pytest_output"] = process.stdout
        return result


def passed(phases):
    return all(phases.get(phase) == "passed" for phase in ("setup", "call", "teardown"))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("suite", type=Path)
    parser.add_argument("--output", type=Path, default=Path("evaluation.json"))
    args = parser.parse_args()
    suite = args.suite.resolve(strict=True)

    original_runs = [run_suite(suite, ORIGINAL) for _ in range(5)]
    for run in original_runs:
        if run["exit_code"] not in (0, 1) or not run["tests"]:
            raise RuntimeError(f"Original suite could not be evaluated:\n{run['pytest_output']}")

    all_ids = sorted({test_id for run in original_runs for test_id in run["tests"]})
    stable_ids = [
        test_id for test_id in all_ids
        if all(passed(run["tests"].get(test_id, {})) for run in original_runs)
    ]
    varying_ids = [
        test_id for test_id in all_ids
        if any(
            run["tests"].get(test_id) != original_runs[0]["tests"].get(test_id)
            for run in original_runs[1:]
        )
    ]
    results = {
        "suite": str(suite),
        "original_runs": original_runs,
        "stable_pass_ids": stable_ids,
        "varying_outcome_ids": varying_ids,
        "coverage": None,
        "faults": {},
    }

    print(f"Consistently passing tests: {len(stable_ids)}/{len(all_ids)}")
    print(f"Tests with varying outcomes: {len(varying_ids)}")

    if stable_ids:
        # Pytest reports IDs relative to --rootdir. Use an absolute file path
        # plus the same ::test_name suffix to select each test reliably.
        selectors = [str(suite) + node_id[node_id.index("::"):] for node_id in stable_ids]
        coverage_run = run_suite(suite, ORIGINAL, selectors, measure_coverage=True)
        if coverage_run["exit_code"] != 0 or any(
            not passed(coverage_run["tests"].get(test_id, {})) for test_id in stable_ids
        ):
            raise RuntimeError(f"A selected test did not pass during coverage:\n"
                               f"{coverage_run['pytest_output']}")

        coverage = coverage_run["coverage"]
        results["coverage"] = coverage
        print(f"Statements: {coverage['covered_lines']}/{coverage['num_statements']}")
        print(f"Branches: {coverage['covered_branches']}/{coverage['num_branches']}")

        for fault in ("fault_01", "fault_02", "fault_03"):
            module = ROOT / "faults" / fault / ORIGINAL.name
            try:
                run = run_suite(suite, module, selectors)
            except RuntimeError as error:
                results["faults"][fault] = {"status": "evaluation error", "error": str(error)}
            else:
                failing_ids = [
                    test_id for test_id in stable_ids
                    if run["tests"].get(test_id, {}).get("call") == "failed"
                ]
                if run["exit_code"] not in (0, 1):
                    status = "evaluation error"
                elif failing_ids:
                    status = "detected"
                elif all(passed(run["tests"].get(test_id, {})) for test_id in stable_ids):
                    status = "undetected"
                else:
                    status = "evaluation error"
                results["faults"][fault] = {
                    "status": status,
                    "failing_test_ids": failing_ids,
                    "run": run,
                }
            print(f"{fault}: {results['faults'][fault]['status']}")
    else:
        print("No consistently passing tests. Coverage and fault checks were skipped.")

    args.output.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(f"Saved {args.output}")


if __name__ == "__main__":
    main()