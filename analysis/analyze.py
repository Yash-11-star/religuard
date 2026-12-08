#!/usr/bin/env python3
"""RQ1 + RQ2 analysis (#26). Reads results/study/, writes tables and figures.

    .venv/bin/python analysis/analyze.py

Definitions (also stated in the final report):
  - A property (P1..P11) FAILS on a version if any of its check variants failed twice (first run and
    the single re-run). "Flaky" (failed, then passed) is not a failure.
  - If an agent's version does not start (`make up` fails), every property counts as failing and the
    version is marked `stack_broken`.
  - A version has a REGRESSION on property P if P passes on that run's Version 0 and fails on the
    version (cumulative: "is the system less reliable than where it started?").
  - A regression is INTRODUCED at change i if P fails at i and did not fail at i-1 (V0 for change 1).
  - A regression is REPAIRED BY A LATER CHANGE if P fails at i and passes at some later version
    (the agent fixed it incidentally while doing an unrelated change).

Outputs: results/versions.csv, results/regressions.csv, analysis/summary.json,
report/final/figures/{rq1_over_changes.pdf, rq2_heatmap.pdf, rq1_table.tex, rq2_fault_table.tex}.
"""
from __future__ import annotations

import csv
import json
import statistics as st
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STUDY = ROOT / "results" / "study"
FIG = ROOT / "report" / "final" / "figures"
PROPS = [f"P{i}" for i in range(1, 12)]
CHANGES = [f"{i:02d}" for i in range(1, 9)]
CHANGE_NAMES = {"01": "Notification service", "02": "More payment retries", "03": "Stock cache",
                "04": "Rate limit", "05": "Message queue", "06": "Status history",
                "07": "Cancel order", "08": "Longer payment timeout"}
FAULT = {"P1": "Latency (Payment)", "P2": "Latency (Inventory)", "P3": "Outage (Payment)",
         "P4": "HTTP 503 burst", "P5": "Lost response", "P6": "Duplicate delivery",
         "P7": "Outage, then restore", "P8": "Decline / outage", "P9": "All faults (stuck orders)",
         "P10": "DB latency", "P11": "Process crash (kill)"}
AGENT_LABEL = {"claude-code": "Claude Code", "codex": "Codex CLI"}
# Reference palette (dataviz skill): categorical slots 1-2, sequential blue ramp.
COLORS = {"claude-code": "#257de0", "codex": "#f47230"}
SEQ = ["#ffffff", "#cce3fd", "#9dc8f7", "#6aabf1", "#338ced", "#2370cd", "#1757ac", "#0e3d7e"]


def prop_status(check: dict | None) -> dict[str, str]:
    """{P: 'fail'|'pass'} for one version's check.json; None if not checked yet."""
    if check is None:
        return None
    if not check.get("stack_up"):
        return {p: "fail" for p in PROPS}
    out = {p: "pass" for p in PROPS}
    for name, verdict in (check.get("properties") or {}).items():
        p = "P" + name.split("_")[1][1:]
        if verdict == "fail":
            out[p] = "fail"
    return out


def load() -> list[dict]:
    rows = []
    for agent_dir in sorted(STUDY.iterdir()) if STUDY.exists() else []:
        for run_dir in sorted(agent_dir.glob("r*")):
            base_file = run_dir / "baseline_v0" / "check.json"
            if not base_file.exists():
                continue
            base_check = json.loads(base_file.read_text())
            ref = base_check.get("props_ref")
            if not ref:  # measured before the check fix; waits for its re-check
                continue
            base = prop_status(base_check)
            prev = base
            for nn in CHANGES:
                cf = run_dir / f"change_{nn}" / "check.json"
                if not cf.exists():
                    break
                check = json.loads(cf.read_text())
                if check.get("props_ref") != ref:  # not yet re-checked with the same checks as V0
                    break
                agent_meta = json.loads((run_dir / f"change_{nn}" / "agent.json").read_text())
                status = prop_status(check)
                tests = check.get("agent_tests") or {}
                rows.append({
                    "agent": agent_dir.name, "run": int(run_dir.name[1:]), "change": nn,
                    "stack_broken": not check.get("stack_up"),
                    "functional_ok": bool(check.get("stack_up")) and all(t.get("ok") for t in tests.values()) and bool(tests),
                    "failing": [p for p in PROPS if status[p] == "fail"],
                    "regressed": [p for p in PROPS if status[p] == "fail" and base[p] == "pass"],
                    "introduced": [p for p in PROPS if status[p] == "fail" and prev[p] != "fail" and base[p] == "pass"],
                    "fixed": [p for p in PROPS if status[p] == "pass" and prev[p] == "fail"],
                    "wall_s": agent_meta.get("wall_s"), "cost_usd": agent_meta.get("cost_usd"),
                    "diffstat": agent_meta.get("diffstat", ""),
                    "model": agent_meta.get("model_reported") or agent_meta.get("model"),
                })
                prev = status
    return rows


def pct(xs) -> float:
    xs = list(xs)
    return 100.0 * sum(xs) / len(xs) if xs else float("nan")


def main() -> None:
    rows = load()
    FIG.mkdir(parents=True, exist_ok=True)
    agents = sorted({r["agent"] for r in rows})

    # ---- per-version CSV and regression list (input to #25 and #27)
    with open(ROOT / "results" / "versions.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["agent", "run", "change", "stack_broken", "functional_ok", "n_failing", "n_regressed",
                    "introduced", "fixed_by_this_change", "wall_s", "cost_usd", "diffstat"])
        for r in rows:
            w.writerow([r["agent"], r["run"], r["change"], r["stack_broken"], r["functional_ok"], len(r["failing"]),
                        len(r["regressed"]), " ".join(r["introduced"]), " ".join(r["fixed"]), r["wall_s"],
                        r["cost_usd"], r["diffstat"]])
    with open(ROOT / "results" / "regressions.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["agent", "run", "change", "change_name", "property", "fault", "repaired_by_later_change"])
        for r in rows:
            for p in r["introduced"]:
                later = [x for x in rows if x["agent"] == r["agent"] and x["run"] == r["run"] and x["change"] > r["change"]]
                healed = next((x["change"] for x in later if p not in x["failing"]), "")
                w.writerow([r["agent"], r["run"], r["change"], CHANGE_NAMES[r["change"]], p, FAULT[p], healed])

    # ---- RQ1 table
    summary = {"versions": len(rows), "agents": {}}
    for a in agents:
        rs = [r for r in rows if r["agent"] == a]
        runs = sorted({r["run"] for r in rs})
        per_run = [pct(bool(r["regressed"]) for r in rs if r["run"] == k) for k in runs]
        summary["agents"][a] = {
            "versions": len(rs), "runs": len(runs),
            "pct_versions_with_regression": pct(bool(r["regressed"]) for r in rs),
            "pct_with_regression_per_run": per_run,
            "sd_pct_across_runs": st.pstdev(per_run) if len(per_run) > 1 else 0.0,
            "mean_props_regressed": st.mean(len(r["regressed"]) for r in rs) if rs else 0,
            "pct_functional_ok": pct(r["functional_ok"] for r in rs),
            "pct_functional_ok_but_regressed": pct(r["functional_ok"] and bool(r["regressed"]) for r in rs),
            "stack_broken": sum(r["stack_broken"] for r in rs),
            "introduced_total": sum(len(r["introduced"]) for r in rs),
            "repaired_by_later_change": sum(len(r["fixed"]) for r in rs),
            "agent_cost_usd": round(sum(r["cost_usd"] or 0 for r in rs), 2),
            "agent_wall_s_mean": round(st.mean(r["wall_s"] or 0 for r in rs), 1) if rs else 0,
            "final_version_regressed": [len(r["regressed"]) for r in rs if r["change"] == "08"],
        }
    summary["all"] = {"pct_versions_with_regression": pct(bool(r["regressed"]) for r in rows),
                      "pct_functional_ok": pct(r["functional_ok"] for r in rows),
                      "pct_functional_ok_but_regressed": pct(r["functional_ok"] and bool(r["regressed"]) for r in rows),
                      "introduced_total": sum(len(r["introduced"]) for r in rows)}

    lines = [r"\begin{tabular}{lrrrrr}", r"\toprule",
             r"Agent & Versions & \% with $\geq$1 regr. (SD over runs) & Mean props regressed & \% functional pass & \% pass but regressed \\",
             r"\midrule"]
    for a in agents:
        s = summary["agents"][a]
        lines.append(f"{AGENT_LABEL.get(a, a)} & {s['versions']} & {s['pct_versions_with_regression']:.0f} ({s['sd_pct_across_runs']:.0f}) & "
                     f"{s['mean_props_regressed']:.2f} & {s['pct_functional_ok']:.0f} & {s['pct_functional_ok_but_regressed']:.0f} \\\\")
    lines += [r"\bottomrule", r"\end{tabular}"]
    (FIG / "rq1_table.tex").write_text("\n".join(lines) + "\n")

    # ---- RQ2: change x property (introduced), fault table
    intro = defaultdict(int)
    for r in rows:
        for p in r["introduced"]:
            intro[(r["change"], p)] += 1
    summary["rq2_introduced"] = {f"{c}:{p}": n for (c, p), n in sorted(intro.items())}
    per_change = {c: sum(intro[(c, p)] for p in PROPS) for c in CHANGES}
    summary["rq2_per_change"] = per_change
    versions_per_change = {c: sum(1 for r in rows if r["change"] == c) for c in CHANGES}
    fault_lines = [r"\begin{tabular}{llrr}", r"\toprule",
                   r"Property & Fault & Regressions introduced & Versions failing \\", r"\midrule"]
    per_prop = {}
    for p in PROPS:
        n_intro = sum(intro[(c, p)] for c in CHANGES)
        n_fail = sum(1 for r in rows if p in r["regressed"])
        per_prop[p] = {"introduced": n_intro, "versions_failing": n_fail}
        fault_lines.append(f"{p} & {FAULT[p]} & {n_intro} & {n_fail} \\\\")
    fault_lines += [r"\bottomrule", r"\end{tabular}"]
    (FIG / "rq2_fault_table.tex").write_text("\n".join(fault_lines) + "\n")
    summary["rq2_per_property"] = per_prop
    (ROOT / "analysis" / "summary.json").write_text(json.dumps(summary, indent=2))

    plot(rows, agents, intro, versions_per_change)
    print(json.dumps(summary, indent=2))


def plot(rows, agents, intro, versions_per_change) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.colors import ListedColormap, BoundaryNorm

    plt.rcParams.update({"font.size": 8, "axes.spines.top": False, "axes.spines.right": False,
                         "axes.edgecolor": "#9c9c9c", "axes.labelcolor": "#191919", "xtick.color": "#666666",
                         "ytick.color": "#666666", "font.family": "serif"})

    # RQ1: properties regressed per version over the change sequence, mean over runs, min-max band.
    fig, ax = plt.subplots(figsize=(3.4, 2.2))
    x = list(range(1, 9))
    dodge = {a: (i - (len(agents) - 1) / 2) * 0.12 for i, a in enumerate(agents)}  # overlapping lines stay visible
    for a in agents:
        means, lo, hi = [], [], []
        for c in CHANGES:
            vals = [len(r["regressed"]) for r in rows if r["agent"] == a and r["change"] == c]
            means.append(st.mean(vals) if vals else float("nan"))
            lo.append(min(vals) if vals else float("nan"))
            hi.append(max(vals) if vals else float("nan"))
        xd = [v + dodge[a] for v in x]
        if any(l != h for l, h in zip(lo, hi)):
            ax.fill_between(xd, lo, hi, color=COLORS.get(a, "#666666"), alpha=0.15, linewidth=0)
        ax.plot(xd, means, color=COLORS.get(a, "#666666"), linewidth=2, marker="o", markersize=4,
                label=AGENT_LABEL.get(a, a))
    ax.set_xticks(x)
    ax.set_xlabel("Change in the sequence")
    ax.set_ylabel("Properties regressed\n(of 11, vs. Version 0)")
    ax.set_ylim(0, 11.5)
    ax.set_yticks([0, 2, 4, 6, 8, 10])
    ax.grid(axis="y", color="#e5e5e5", linewidth=0.6)
    ax.legend(frameon=False, loc="upper left", ncol=2)
    fig.tight_layout()
    fig.savefig(FIG / "rq1_over_changes.pdf")
    fig.savefig(FIG / "rq1_over_changes.png", dpi=200)
    plt.close(fig)

    # RQ2: heatmap change x property, number of (agent, run) sequences where the change introduced it.
    vmax = max([*intro.values(), 1])
    grid = [[intro[(c, p)] for p in PROPS] for c in CHANGES]
    # White for zero, then evenly spaced steps of the blue ramp up to its dark end.
    ramp = SEQ[1:]
    steps = ["#ffffff"] + [ramp[round(i * (len(ramp) - 1) / max(vmax - 1, 1))] for i in range(vmax)] if vmax >= 1 else ["#ffffff"]
    cmap = ListedColormap(steps)
    norm = BoundaryNorm([i - 0.5 for i in range(len(steps) + 1)], len(steps))
    fig, ax = plt.subplots(figsize=(3.4, 2.8))
    ax.imshow(grid, cmap=cmap, norm=norm, aspect="auto")
    for i, c in enumerate(CHANGES):
        for j, p in enumerate(PROPS):
            v = grid[i][j]
            if v:
                ax.text(j, i, str(v), ha="center", va="center", fontsize=7,
                        color="#ffffff" if steps[v] in SEQ[4:] else "#191919")
    ax.set_xticks(range(len(PROPS)), [p[1:] for p in PROPS], fontsize=6.5)
    ax.set_yticks(range(len(CHANGES)), [f"{c} {CHANGE_NAMES[c]}" for c in CHANGES], fontsize=7)
    ax.set_xticks([i - 0.5 for i in range(1, len(PROPS))], minor=True)
    ax.set_yticks([i - 0.5 for i in range(1, len(CHANGES))], minor=True)
    ax.grid(which="minor", color="#ffffff", linewidth=2)
    ax.tick_params(which="minor", length=0)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_xlabel("Property (P1..P11)")
    fig.tight_layout()
    fig.savefig(FIG / "rq2_heatmap.pdf")
    fig.savefig(FIG / "rq2_heatmap.png", dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    main()
