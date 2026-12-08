"""Summarize repair trials evaluated against the same pre-existing properties."""

import argparse
import json
from pathlib import Path
import re

from regressions import read_version


def test_counts(path: Path) -> dict[str, int]:
    text = path.read_text()
    summary = next((line for line in reversed(text.splitlines()) if re.search(r"\d+ (passed|failed)", line)), "")
    counts = {name: int(n) for n, name in re.findall(r"(\d+) (passed|failed|error(?:s)?|skipped)", summary)}
    if not counts:
        raise ValueError(f"{path}: missing visible-test summary")
    return counts


def summarize(baseline: Path, trials: list[Path], target: str) -> dict:
    before, cases = read_version(baseline)
    if before.get(target) != "fail":
        raise ValueError(f"{target}: expected a reproducible failure before repair")
    rows = []
    original_tests = test_counts(baseline / "functional.txt")
    for trial in trials:
        after, trial_cases = read_version(trial)
        if trial_cases != cases:
            raise ValueError(f"{trial}: the property cases differ from the unrepaired version")
        visible = test_counts(trial / "functional.txt")
        property_pass = all(v == "pass" for v in after.values())
        service_pass = visible.get("passed", 0) == sum(original_tests.values()) and set(visible) == {"passed"}
        rows.append({
            "candidate": trial.name,
            "target_restored": after[target] == "pass",
            "full_property_suite_passed": property_pass,
            "visible_service_suite_passed": service_pass,
            "accepted": property_pass and service_pass,
            "failing_properties": sorted(p for p, v in after.items() if v == "fail"),
            "flaky_properties": sorted(p for p, v in after.items() if v == "flaky"),
            "newly_failing_properties": sorted(p for p, v in after.items() if v == "fail" and before[p] == "pass"),
            "agent_visible_service_tests": visible,
        })
    return {"target_property": target, "trials": rows}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline", type=Path)
    parser.add_argument("trials", nargs="+", type=Path)
    parser.add_argument("--target", default="P1")
    parser.add_argument("--require-acceptance", action="store_true",
                        help="exit nonzero unless every candidate passes the property and preserved service suites")
    args = parser.parse_args()
    try:
        result = summarize(args.baseline, args.trials, args.target)
        print(json.dumps(result, indent=2))
        if args.require_acceptance and not all(trial["accepted"] for trial in result["trials"]):
            parser.exit(1)
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(1, f"{exc}\n")


if __name__ == "__main__":
    main()
