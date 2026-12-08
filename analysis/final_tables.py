"""Render the measured trajectory and repair tables for the final report."""

from pathlib import Path

from regressions import read_version
from repair_outcomes import summarize, test_counts


def services(path: Path) -> str:
    counts = test_counts(path)
    return f"{counts.get('passed', 0)}/{sum(counts.values())}"


def trajectory_table(results: Path) -> str:
    rows = []
    for stage, label in (("baseline_v0", "Baseline"), ("change_01", "Notification"), ("change_02", "Payment retries")):
        path = results / stage
        outcomes, cases = read_version(path)
        if len(cases) != 12:
            raise ValueError(f"{path}: expected all twelve property cases")
        service = services(path / "functional.txt")
        functional_log = path / "checkout-functional.txt"
        functional = services(functional_log) if functional_log.exists() else "--"
        failed = ", ".join(p for p, result in outcomes.items() if result == "fail") or "None"
        flaky = ", ".join(p for p, result in outcomes.items() if result == "flaky") or "None"
        rows.append(f"{label} & {service} & {functional} & {failed} & {flaky} " + r"\\")
    return "\n".join([
        r"\begin{table}[h]",
        r"\caption{Codex trajectory under the fixed v0 property suite.}",
        r"\label{tab:codex-trajectory}",
        r"\centering\small",
        r"\begin{tabular}{@{}lrrp{0.25\columnwidth}l@{}}",
        r"\toprule",
        r"Version & Service & Checkout & Repeat fail & Flaky \\",
        r"\midrule",
        *rows,
        r"\bottomrule",
        r"\end{tabular}",
        r"\end{table}",
    ])


def repair_table(results: Path) -> str:
    original = results / "pilot-replay/change_02"
    labels = ("Raw output", "Structured evidence", "Shared deadline", "Shared deadline + cap")
    paths = (
        results / "codex-repairs/raw",
        results / "codex-repairs/structured",
        results / "reference-repairs/shared_deadline",
        results / "reference-repairs/shared_deadline_and_cap",
    )
    summary = summarize(original, list(paths), "P1")
    rows = []
    for label, path, trial in zip(labels, paths, summary["trials"], strict=True):
        restored = "Yes" if trial["target_restored"] else "No"
        clean = "Yes" if trial["full_property_suite_passed"] else "No"
        failures = ", ".join(trial["failing_properties"]) or "None"
        visible = services(path / "functional.txt")
        rows.append(f"{label} & {restored} & {clean} & {failures} & {visible} " + r"\\")
    return "\n".join([
        r"\begin{table}[h]",
        r"\caption{Repair outcomes from the same Claude change 02 snapshot.}",
        r"\label{tab:repairs}",
        r"\centering\small",
        r"\begin{tabular}{@{}p{0.33\columnwidth}lll r@{}}",
        r"\toprule",
        r"Candidate & P1 & Full & Failures & Service \\",
        r"\midrule",
        *rows,
        r"\bottomrule",
        r"\end{tabular}",
        r"\end{table}",
    ])


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    results = root / "results/final"
    print(trajectory_table(results / "codex-replay"))
    print(repair_table(results))
