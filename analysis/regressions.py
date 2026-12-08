"""Compare consecutive versions evaluated with the same property suite."""

import argparse
import json
import re
from pathlib import Path


def read_version(path: Path) -> tuple[dict[str, str], dict[str, str]]:
    results = json.loads((path / "properties.json").read_text())
    if not results:
        raise ValueError(f"{path}: empty property results")
    grouped = {}
    case_properties = {}
    for name, case in results.items():
        # Historical pilot summaries used the first property in the module name.
        match = re.match(r"test_(p\d+)_", name)
        if not match:
            raise ValueError(f"{path}: invalid property case {name!r}")
        prop = match.group(1).upper()
        case_properties[name] = prop
        verdict = case["verdict"]
        if verdict not in {"pass", "fail", "flaky"}:
            raise ValueError(f"{path}: invalid verdict {verdict!r}")
        grouped.setdefault(prop, set()).add(verdict)
    return {
        prop: "fail" if "fail" in verdicts else "flaky" if "flaky" in verdicts else "pass"
        for prop, verdicts in grouped.items()
    }, case_properties


def compare(paths: list[Path]) -> dict:
    previous, cases = read_version(paths[0])
    transitions = []
    for path in paths[1:]:
        current, current_cases = read_version(path)
        if current_cases != cases:
            raise ValueError(f"{path}: the property cases differ from the baseline")
        transitions.append({
            "version": path.name,
            "new_regressions": sorted(p for p, v in current.items() if v == "fail" and previous[p] == "pass"),
            "failing_properties": sorted(p for p, v in current.items() if v == "fail"),
            "flaky_properties": sorted(p for p, v in current.items() if v == "flaky"),
            "uncertain_transitions": sorted(p for p, v in current.items() if v == "fail" and previous[p] == "flaky"),
        })
        previous = current
    return {
        "baseline": paths[0].name,
        "versions": len(transitions),
        "versions_with_new_regressions": sum(bool(row["new_regressions"]) for row in transitions),
        "transitions": transitions,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("versions", nargs="+", type=Path, help="Baseline followed by evaluated versions in order")
    args = parser.parse_args()
    if len(args.versions) < 2:
        parser.error("provide a baseline and at least one evaluated version")
    try:
        print(json.dumps(compare(args.versions), indent=2))
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(1, f"{exc}\n")


if __name__ == "__main__":
    main()
