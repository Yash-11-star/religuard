#!/usr/bin/env python3
"""RQ3 analysis (#28): ReliGuard evidence vs. baseline feedback on the same regressed versions.

    .venv/bin/python analysis/rq3.py

Metrics per condition (unit = regressed version, both conditions start from the same commit):
  - repair success: every targeted property passes again after some attempt (<= K)
  - clean repair (accepted, D4): the whole suite passes (all properties + the agent's own tests)
  - first-attempt clean repair
  - collateral: properties that passed on the regressed version and fail after the final attempt
  - attempts used, agent cost
Paired comparison: exact McNemar test on success and on clean repair (only units with both conditions).

Outputs: analysis/rq3_summary.json, report/final/figures/{rq3_table.tex, rq3_bars.pdf}.
"""
from __future__ import annotations

import json
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPAIR = ROOT / "results" / "repair"
FIG = ROOT / "report" / "final" / "figures"
CONDS = ["religuard", "baseline"]
LABEL = {"religuard": "ReliGuard evidence", "baseline": "Baseline (test name + log)"}
COLORS = {"religuard": "#257de0", "baseline": "#9c9c9c"}
AGENT_LABEL = {"claude-code": "Claude Code", "codex": "Codex CLI"}


def mcnemar_exact(b: int, c: int) -> float:
    """Two-sided exact McNemar p-value for discordant counts b, c."""
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    return min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n)


def load() -> dict:
    units = {}
    for f in sorted(REPAIR.glob("*/r*/change_*/*/repair.json")):
        rec = json.loads(f.read_text())
        key = (rec["agent"], rec["run"], rec["change"])
        units.setdefault(key, {})[rec["condition"]] = rec
    return units


def rate(xs) -> float:
    xs = list(xs)
    return 100.0 * sum(xs) / len(xs) if xs else float("nan")


def main() -> None:
    units = load()
    paired = {k: v for k, v in units.items() if all(c in v for c in CONDS)}
    summary = {"units_total": len(units), "units_paired": len(paired), "by_condition": {}, "by_agent": {}}

    def stats(recs):
        return {
            "n": len(recs),
            "repair_success_pct": rate(r["repair_success"] for r in recs),
            "clean_repair_pct": rate(r["accepted"] for r in recs),
            "first_attempt_clean_pct": rate(r["attempts"][0]["suite_ok"] for r in recs),
            "mean_attempts": sum(r["attempts_used"] for r in recs) / len(recs) if recs else float("nan"),
            "units_with_collateral": sum(bool(r["collateral_final"]) for r in recs),
            "collateral_any_attempt": sum(any(a["collateral"] for a in r["attempts"]) for r in recs),
            "targets_fixed_pct": rate(t in a["targets_fixed"] for r in recs for a in [r["attempts"][-1]] for t in r["targets"]),
            "cost_usd": round(sum(r.get("cost_usd") or 0 for r in recs), 2),
        }

    for c in CONDS:
        summary["by_condition"][c] = stats([v[c] for v in paired.values()])
        for a in sorted({k[0] for k in paired}):
            summary["by_agent"].setdefault(a, {})[c] = stats([v[c] for k, v in paired.items() if k[0] == a])

    for metric, field in (("success", "repair_success"), ("clean", "accepted")):
        b = sum(v["religuard"][field] and not v["baseline"][field] for v in paired.values())
        cc = sum(v["baseline"][field] and not v["religuard"][field] for v in paired.values())
        summary[f"mcnemar_{metric}"] = {"religuard_only": b, "baseline_only": cc, "p": mcnemar_exact(b, cc)}

    summary["units"] = [{"agent": k[0], "run": k[1], "change": k[2], "targets": v[CONDS[0]]["targets"] if CONDS[0] in v else None,
                         **{c: {"success": v[c]["repair_success"], "accepted": v[c]["accepted"],
                                "attempts": v[c]["attempts_used"], "collateral": v[c]["collateral_final"]}
                            for c in CONDS if c in v}} for k, v in sorted(units.items())]
    (ROOT / "analysis" / "rq3_summary.json").write_text(json.dumps(summary, indent=2))

    FIG.mkdir(parents=True, exist_ok=True)
    lines = [r"\begin{tabular}{llrrrrr}", r"\toprule",
             r"Agent & Condition & $n$ & Success \% & Clean \% & 1st-try clean \% & Collateral \\", r"\midrule"]
    for a, by in sorted(summary["by_agent"].items()):
        for c in CONDS:
            s = by[c]
            lines.append(f"{AGENT_LABEL.get(a, a)} & {LABEL[c]} & {s['n']} & {s['repair_success_pct']:.0f} & "
                         f"{s['clean_repair_pct']:.0f} & {s['first_attempt_clean_pct']:.0f} & {s['units_with_collateral']} \\\\")
    lines.append(r"\midrule")
    for c in CONDS:
        s = summary["by_condition"][c]
        lines.append(f"All & {LABEL[c]} & {s['n']} & {s['repair_success_pct']:.0f} & {s['clean_repair_pct']:.0f} & "
                     f"{s['first_attempt_clean_pct']:.0f} & {s['units_with_collateral']} \\\\")
    lines += [r"\bottomrule", r"\end{tabular}"]
    (FIG / "rq3_table.tex").write_text("\n".join(lines) + "\n")

    if paired:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        plt.rcParams.update({"font.size": 8, "axes.spines.top": False, "axes.spines.right": False,
                             "axes.edgecolor": "#9c9c9c", "xtick.color": "#666666", "ytick.color": "#666666",
                             "font.family": "serif"})
        metrics = [("repair_success_pct", "Repair success"), ("clean_repair_pct", "Clean repair"),
                   ("first_attempt_clean_pct", "Clean on 1st try")]
        fig, ax = plt.subplots(figsize=(3.4, 2.0))
        w = 0.36
        for i, c in enumerate(CONDS):
            vals = [summary["by_condition"][c][m] for m, _ in metrics]
            xs = [j + (i - 0.5) * w for j in range(len(metrics))]
            ax.bar(xs, vals, width=w - 0.03, color=COLORS[c], label=LABEL[c])
            for x, v in zip(xs, vals):
                ax.text(x, v + 2, f"{v:.0f}", ha="center", fontsize=7, color="#191919")
        ax.set_xticks(range(len(metrics)), [l for _, l in metrics])
        ax.set_ylim(0, 115)
        ax.set_ylabel(f"% of {len(paired)} regressed versions")
        ax.grid(axis="y", color="#e5e5e5", linewidth=0.6)
        ax.set_axisbelow(True)
        ax.legend(frameon=False, loc="upper center", ncol=2, fontsize=7, bbox_to_anchor=(0.5, 1.12))
        fig.tight_layout()
        fig.savefig(FIG / "rq3_bars.pdf")
        fig.savefig(FIG / "rq3_bars.png", dpi=200)
        plt.close(fig)
    print(json.dumps({k: v for k, v in summary.items() if k != "units"}, indent=2))


if __name__ == "__main__":
    main()
