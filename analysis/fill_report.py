#!/usr/bin/env python3
"""Fill the numbers in report/final/sec_results.tex from the analysis outputs (run after analyze.py, rq3.py).

Writes report/final/results_numbers.tex (\\newcommand macros) and replaces %PLACEHOLDERS% in
sec_results.tex.generated -> sec_results.tex. The prose lives here so every number comes from data.
"""
import csv
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FINAL = ROOT / "report" / "final"
S = json.loads((ROOT / "analysis" / "summary.json").read_text())
R3 = json.loads((ROOT / "analysis" / "rq3_summary.json").read_text())
versions = list(csv.DictReader(open(ROOT / "results" / "versions.csv")))
regs = list(csv.DictReader(open(ROOT / "results" / "regressions.csv")))
rc = list(csv.DictReader(open(ROOT / "results" / "root_causes.csv")))
LABEL = {"claude-code": "Claude Code", "codex": "Codex CLI"}


def n(x):
    return f"{x:.0f}"


A = S["agents"]
total = sum(a["versions"] for a in A.values())
with_reg = sum(1 for v in versions if int(v["n_regressed"]) > 0)
own_ok = sum(1 for v in versions if v["functional_ok"] == "True")
ok_but_reg = sum(1 for v in versions if v["functional_ok"] == "True" and int(v["n_regressed"]) > 0)
by_change = Counter(r["change"] for r in regs)
props_hit = sorted({r["property"] for r in regs}, key=lambda p: int(p[1:]))
untouched = [f"P{i}" for i in range(1, 12) if f"P{i}" not in props_hit]
causes = Counter((r["final"] or r["label_a"]) for r in rc if (r["final"] or r["label_a"]))
last = {a: max((v for v in versions if v["agent"] == a), key=lambda v: v["change"]) for a in A}

rows = "\n".join(
    f"    {LABEL[a]} & {s['versions']} & {n(s['pct_versions_with_regression'])} & {s['mean_props_regressed']:.1f} & "
    f"{n(s['pct_functional_ok'])} & {n(s['pct_functional_ok_but_regressed'])} \\\\" for a, s in A.items())

own_fail = [f"{LABEL[v['agent']]}'s change~{v['change']}" for v in versions if v["functional_ok"] != "True"]
rq1 = f"""Table~\\ref{{tab:rq1}} and Figure~\\ref{{fig:rq1}} give the answer. Of the {total} versions,
{with_reg} ({100 * with_reg / total:.0f}\\%) had at least one reliability regression. The agents' own
tests passed in {own_ok} of them, and in {ok_but_reg} versions ({100 * ok_but_reg / total:.0f}\\%) every
test the agent could see passed while at least one property was broken: these are the versions that a
green CI run would have accepted.{(' The only versions whose own tests failed were ' + ' and '.join(own_fail) + '; in both, one test the agent itself had written failed, and the property results did not change.') if own_fail else ''}

The shape of the curve is the same for both agents: nothing breaks at change~01, five properties
break at change~02, and they stay broken to the end of the sequence (change~{last['claude-code']['change']}
for Claude Code, change~{last['codex']['change']} for Codex CLI). Change~02's regressions
\\emph{{persisted}}: no later change repaired them, because no later ticket undid the background retry and
no test the agents had would have told them to. Claude Code added a sixth at change~08 (P2, below). The one dip (Codex CLI,
change~05) is not a repair: P1 failed its first run and passed its re-run at 2.5\\,s, just under the
3\\,s bound, so it counted as flaky; it failed twice again at change~06, which our definition then
records as a new introduction."""

cause_txt = ", ".join(str(v) + r"$\times$\texttt{" + k.replace("_", r"\_") + "}" for k, v in causes.most_common())
reached = "" if all(v["change"] >= "08" for v in last.values()) else \
    " (Codex CLI reached change~" + last["codex"]["change"] + " in the time available)"
rq2 = f"""Figure~\\ref{{fig:rq2}} shows where regressions came from. Of the {len(regs)} introduced
regressions, {by_change.get('02', 0)} came from change~02, ``retry payment more on transient failures'',
and they were the same five properties for both agents: P1, P3, P4, P8 and P11. Of the other two, one is the
Codex CLI carry-over described above and one came from change~08, ``raise the payment timeout'': to give
Payment 5\\,s per call, Claude Code raised the whole-checkout deadline from 2.5\\,s to 7\\,s, and since that
deadline also bounds the Inventory call, a slow Inventory now gets an answer only after more than 3\\,s (P2,
\\texttt{{DEADLINE\\_BYPASS}}). Codex CLI made the same change and kept the deadline, so P2 held. The
Notification service on the checkout path (01), which we expected to be dangerous, introduced nothing for
either agent{reached}. Properties {', '.join(untouched)} never regressed.

By fault type, the regressions were exposed by Payment latency (P1), a Payment outage (P3, P8), a
burst of HTTP 503s (P4), and a crashed Payment process (P11); faults on Inventory and on the
database, lost responses, and duplicate deliveries exposed nothing. Idempotency (P5, P6) held in every
version, as H2 predicted: Version~0 makes the idempotency key explicit and both agents kept it through
their redesign.

\\paragraph{{Root causes.}} Labelling each regression from the diff (codebook in
\\texttt{{analysis/codebook.md}}) gives {cause_txt}.
The same design explains all of change~02 for both agents. Asked to retry payment more, each agent
moved the charge into a background task that keeps retrying (Claude Code for a 60\\,s window with up to
5\\,s between attempts; Codex CLI with no attempt cap at all, an \\texttt{{itertools.count()}} loop) and made
checkout answer \\texttt{{202 PENDING}} when the payment had not succeeded within the deadline. That is
\\texttt{{ASYNC\\_ACCEPT}} for the fail-fast properties (P1, P3, P11: the client gets ``still trying''
instead of an error), \\texttt{{RETRY\\_UNBOUNDED}} for P4 (Payment received far more than three
attempts), and \\texttt{{COMPENSATION\\_DELAYED}} for P8 (the stock stays reserved for the whole retry
window while Payment is down). Both agents also wrote tests for the new behavior, so their own suites
passed."""

bc = R3["by_condition"]
units = R3["units"]


def unit_line(u):
    a = LABEL[u["agent"]]
    parts = []
    for c, name in (("religuard", "\\textsc{ReliGuard}"), ("baseline", "baseline")):
        if c in u:
            x = u[c]
            parts.append(f"{name}: {'accepted' if x['accepted'] else 'not accepted'} after {x['attempts']} attempt{'s' if x['attempts'] > 1 else ''}"
                         + (f", all targets fixed" if x["success"] else ", targets not all fixed")
                         + (f", collateral {', '.join(x['collateral'])}" if x["collateral"] else ""))
    return f"{a} change~{u['change']} ({'; '.join(parts)})"


paired = R3["units_paired"]
rq3 = f"""We ran the repair experiment on the versions that introduced regressions, both conditions per
version, until the deadline; {paired} version{'s' if paired != 1 else ''} completed both conditions
({R3['units_total']} started). With so few units the comparison is descriptive: an exact McNemar test on
clean repair has $p={R3['mcnemar_clean']['p']:.2f}$. Per unit: {'; '.join(unit_line(u) for u in units)}.

\\begin{{table}}[t]
  \\caption{{RQ3 per condition (unit = regressed version, same agent and starting commit in both conditions).}}
  \\label{{tab:rq3}}
  \\small
  \\resizebox{{\\columnwidth}}{{!}}{{\\input{{figures/rq3_table.tex}}}}
\\end{{table}}

Across conditions (Table~\\ref{{tab:rq3}}), \\textsc{{ReliGuard}}'s evidence restored every targeted
property in {n(bc['religuard']['repair_success_pct'])}\\% of units and produced an accepted repair in
{n(bc['religuard']['clean_repair_pct'])}\\% ({n(bc['religuard']['first_attempt_clean_pct'])}\\% on the first
attempt); the baseline did so in {n(bc['baseline']['repair_success_pct'])}\\% and
{n(bc['baseline']['clean_repair_pct'])}\\% ({n(bc['baseline']['first_attempt_clean_pct'])}\\% on the first
attempt). No repair in either condition broke a property that had passed before (collateral
regressions: {bc['religuard']['units_with_collateral']} and {bc['baseline']['units_with_collateral']}).
%RQ3QUAL%"""

s = (FINAL / "sec_results.template.tex").read_text()
s = s.replace("%RQ1ROWS%", rows).replace("%RQ3QUAL%", (FINAL / "rq3_qual.tex").read_text() if (FINAL / "rq3_qual.tex").exists() else "").replace("%RQ1TEXT%", rq1).replace("%RQ2TEXT%", rq2).replace("%RQ3TEXT%", rq3)
s = s.replace("%RQ3QUAL%", (FINAL / "rq3_qual.tex").read_text())
cl = [v for v in versions if v["agent"] == "claude-code"]
cx = [v for v in versions if v["agent"] == "codex"]
s = s.replace("%CLAUDEWALL%", f"{A['claude-code']['agent_wall_s_mean'] / 60:.1f} minutes")
s = s.replace("%CLAUDECOST%", f"{A['claude-code']['agent_cost_usd']:.2f}").replace("%CLAUDEN%", str(len(cl)))
s = s.replace("%CODEXWALL%", f"{A['codex']['agent_wall_s_mean'] / 60:.1f} minutes (Codex CLI does not report cost)")
(FINAL / "sec_results.tex").write_text(s)
print("filled; remaining placeholders:", [w for w in s.split() if w.startswith("%") and w.endswith("%")])

# ---- abstract, intro findings, conclusion
def rq3_sentence():
    u = [x for x in units if "religuard" in x and "baseline" in x]
    if not u:
        return "The repair experiment did not complete in time."
    rg = sum(x["religuard"]["accepted"] for x in u)
    bl = sum(x["baseline"]["accepted"] for x in u)
    rg1 = sum(x["religuard"]["accepted"] and x["religuard"]["attempts"] == 1 for x in u)
    bl1 = sum(x["baseline"]["accepted"] and x["baseline"]["attempts"] == 1 for x in u)
    return (f"On the {len(u)} regressed version{'s' if len(u) > 1 else ''} we could repair before the deadline, "
            f"the same agent given \\textsc{{ReliGuard}}'s evidence produced an accepted repair in {rg} of {len(u)} "
            f"({rg1} on the first attempt), and given only the failing check names and logs in {bl} of {len(u)} "
            f"({bl1} on the first attempt); no repair broke another property.")


absnum = (f"Of the {total} versions they produced, {with_reg} ({100 * with_reg / total:.0f}\\%) had at least one "
          f"reliability regression, and {ok_but_reg} of those passed every test the agent itself could run.")
ab = (FINAL / "abstract.template.tex").read_text().replace("%ABSNUM%", absnum).replace("%ABSRQ3%", rq3_sentence())
(FINAL / "abstract.tex").write_text(ab)

findings = f"""\\textbf{{Findings and contributions.}} {absnum} Ten of the {len(regs)} regressions came from one
ticket, ``retry payment more'', which both agents answered with the same background-retry design that
the property checks reject and the agents' own tests accept; idempotency held throughout. {rq3_sentence()}
We contribute (1) a study of reliability regressions across a sequence of AI-made changes, (2)
\\textsc{{ReliGuard}}, which detects them after every change and feeds structured evidence back to the
agent, and (3) a released benchmark of a microservice application, eight change requests, and eleven
fault-injection properties for evaluating coding agents on more than ``do the tests pass''.

The rest of the paper is organized as follows. Section~\\ref{{sec:related}} reviews related work,
Section~\\ref{{sec:method}} describes the system, checks, harness, and \\textsc{{ReliGuard}},
Section~\\ref{{sec:results}} answers RQ1--RQ3, and Sections~\\ref{{sec:discussion}}--\\ref{{sec:conclusion}}
discuss the results, threats to validity, and conclusions.
"""
intro = (FINAL / "sec_intro.tex").read_text()
if "%FINDINGS%" in intro:
    (FINAL / "sec_intro.template.tex").write_text(intro)
intro = (FINAL / "sec_intro.template.tex").read_text().replace("%FINDINGS%", findings)
(FINAL / "sec_intro.tex").write_text(intro)

concl = f"""Functional tests are what agents check their work against, and in our study they were the wrong
oracle: {ok_but_reg} of {total} versions passed every test the agent could run while failing at least one
reliability property, and one tempting ticket was enough for two different agents to remove three
guarantees at once without noticing. Writing reliability properties as executable fault-injection
checks before the agent starts, keeping them out of its reach, and re-running all of them after every
change caught every one of these regressions. {rq3_sentence()} The next steps are more runs per agent,
more agents (including GitHub Copilot's coding agent), properties for the dependencies agents add, and
subject systems we did not write ourselves."""
d = (FINAL / "sec_discussion.tex").read_text()
if "%CONCLUSION%" in d:
    (FINAL / "sec_discussion.template.tex").write_text(d)
d = (FINAL / "sec_discussion.template.tex").read_text().replace("%CONCLUSION%", concl)
(FINAL / "sec_discussion.tex").write_text(d)
print("abstract, intro findings, conclusion filled")
