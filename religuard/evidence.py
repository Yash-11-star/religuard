"""Build comparable repair inputs from a checked version and its patch."""

import argparse
import json
import re
from pathlib import Path


CHECKS = {
    "P1": ("Payment response delayed by 5 seconds", "Checkout returns an error within 3 seconds"),
    "P2": ("Inventory response delayed by 5 seconds", "Checkout returns an error within 3 seconds"),
    "P3": ("Payment unreachable", "Checkout returns a JSON HTTP 503 within 3 seconds"),
    "P4": ("Payment returns HTTP 503 on ten calls", "At most three attempts and checkout returns an error"),
    "P5": ("Payment response lost after a charge", "A repeated checkout leaves exactly one charge"),
    "P6": ("Duplicate checkout with the same key", "Both checkouts return the same order and leave one charge"),
    "P7": ("Payment outage followed by recovery", "A new checkout succeeds within ten seconds of recovery"),
    "P8": ("Payment declines or is unreachable", "A failed checkout releases its reservation within five seconds"),
    "P9": ("Checkout under each configured fault", "No pending orders remain five seconds after faults clear"),
    "P10": ("Orders database round trips delayed by 1.5 seconds", "A JSON error within three seconds and checkout recovers"),
}


def build_evidence(results: Path, patch: Path, case: str, condition: str) -> dict:
    summary = json.loads((results / "properties.json").read_text())
    entry = summary.get(case)
    if not entry or entry["verdict"] != "fail":
        raise ValueError(f"{case}: expected a reproducible failure")
    first, rerun = entry["first_run"], entry["rerun"]
    if first["outcome"] != "failed" or rerun["outcome"] != "failed":
        raise ValueError(f"{case}: expected assertion failures in both attempts")
    common = {
        "case": case,
        "failure_output": first["message"],
        "rerun_output": rerun["message"],
    }
    if condition == "raw":
        return common
    match = re.match(r"test_(p\d+)_", case)
    if not match or match.group(1).upper() not in CHECKS:
        raise ValueError(f"unknown property case: {case}")
    prop = match.group(1).upper()
    fault, expected = CHECKS[prop]
    log_name = re.sub(r"[^A-Za-z0-9_-]", "_", case)
    log_path = results / f"order_log_{log_name}.txt"
    return {
        **common,
        "property": prop,
        "injected_fault": fault,
        "expected_behavior": expected,
        "first_measurements": first["measured"],
        "rerun_measurements": rerun["measured"],
        "order_log": log_path.read_text() if log_path.exists() else None,
        "introducing_patch": patch.read_text(),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("results", type=Path)
    parser.add_argument("patch", type=Path)
    parser.add_argument("case")
    parser.add_argument("--condition", choices=["raw", "structured"], required=True)
    args = parser.parse_args()
    try:
        print(json.dumps(build_evidence(args.results, args.patch, args.case, args.condition), indent=2))
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(1, f"{exc}\n")


if __name__ == "__main__":
    main()
