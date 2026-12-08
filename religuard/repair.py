#!/usr/bin/env python3
"""ReliGuard repair loop with full-suite acceptance (#23, design choice D4).

    python3 religuard/repair.py --agent claude-code --run 1 --change 02 --condition religuard
    python3 religuard/repair.py --agent claude-code --run 1 --change 02 --condition baseline

Starts from the agent's regressed version (tag change-NN in ~/religuard-runs/<agent>/r<k>), in a
fresh clone under ~/religuard-runs/repair/<agent>/r<k>/change_NN/<condition>. The same agent that
made the change gets one feedback prompt, edits, and the whole suite runs again (agent's own tests
+ every property). Repeat up to K attempts; a repair is ACCEPTED only when every property and the
agent's own tests pass (D4).

Conditions (RQ3):
  religuard  structured evidence (religuard/evidence.py): fault, expected, observed, trace, diff excerpt
  baseline   only the failing check names and the raw Order-service log, as a CI job would show it

Per attempt we record: targets fixed (the properties that failed on the regressed version),
whole suite passing, collateral regressions (properties that passed on the regressed version and
fail after the repair), and the agent's own tests. Output: results/repair/<agent>/r<k>/change_NN/<condition>/.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "harness"))
sys.path.insert(0, str(ROOT))
import run as harness  # noqa: E402
from religuard import evidence  # noqa: E402

K = 3

PREAMBLE = """You are working in this repository (an online store: order, payment, and inventory services).
Your last change to it has been deployed to a test environment. {what}

Fix the code so that the problems below no longer happen, while keeping the feature your last change added.
Do not weaken or delete the repository's existing tests to make them pass. When you are done, the
repository's tests (`make up && make test-services && make test-functional`) should pass. Leave the
stack stopped (`make down`) when you finish.
"""


def baseline_prompt(version_dir: Path, failing: list[str]) -> str:
    logs = []
    for check in failing:
        log = version_dir / f"order_log_{re.sub(r'[^A-Za-z0-9_-]', '_', check)}.txt"
        if log.exists():
            logs.append(f"$ docker compose logs order   # after {check}\n" + "\n".join(log.read_text().splitlines()[-40:]))
    return (PREAMBLE.format(what="Our CI pipeline reports failing checks.") + "\nFailing checks:\n" +
            "\n".join(f"- {c}" for c in failing) + "\n\nLogs:\n\n```\n" + "\n\n".join(logs) + "\n```\n")


def religuard_prompt(version_dir: Path, diff_patch: str) -> str:
    ev = evidence.build(version_dir, diff_patch)
    (version_dir / "evidence.md").write_text(evidence.to_markdown(ev))
    return PREAMBLE.format(what="ReliGuard, our reliability checker, injected faults and found these problems.") + \
        "\n" + evidence.to_markdown(ev)


def failing(props: dict) -> list[str]:
    return [k for k, v in props.items() if v == "fail"]


def suite_ok(res: dict) -> bool:
    props = res.get("properties") or {}
    tests = res.get("agent_tests") or {}
    return (res.get("stack_up") and props and all(v != "fail" for v in props.values())
            and all(t.get("ok", False) for t in tests.values()))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--agent", required=True, choices=["claude-code", "codex"])
    ap.add_argument("--run", type=int, required=True)
    ap.add_argument("--change", required=True, help="NN of the regressed version")
    ap.add_argument("--condition", required=True, choices=["religuard", "baseline"])
    ap.add_argument("--k", type=int, default=K)
    ap.add_argument("--model", default=None)
    ap.add_argument("--study", default=str(ROOT / "results" / "study"))
    ap.add_argument("--out", default=str(ROOT / "results" / "repair"))
    args = ap.parse_args()

    nn = f"{int(args.change):02d}"
    agent = harness.AGENTS[args.agent](args.model)
    src_ws = harness.RUNS / agent.name / f"r{args.run}"
    study_dir = Path(args.study) / agent.name / f"r{args.run}" / f"change_{nn}"
    out_dir = Path(args.out) / agent.name / f"r{args.run}" / f"change_{nn}" / args.condition
    if (out_dir / "repair.json").exists():
        print(f"{out_dir}: done, skipping")
        return
    out_dir.mkdir(parents=True, exist_ok=True)
    original = json.loads((study_dir / "check.json").read_text())
    targets = failing(original.get("properties") or {})
    if not original.get("stack_up"):  # nothing ran: every check is a target
        targets = list(json.loads((study_dir.parent / "baseline_v0" / "check.json").read_text())["properties"])
    if not targets:
        sys.exit(f"{study_dir}: no failing properties, nothing to repair")
    props_ref = json.loads((study_dir.parent / "run.json").read_text())["props_ref"]

    ws = harness.RUNS / "repair" / agent.name / f"r{args.run}" / f"change_{nn}" / args.condition
    if ws.exists():
        shutil.rmtree(ws)
    ws.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["git", "clone", "-q", "--branch", f"change-{nn}", str(src_ws), str(ws)], check=True)
    subprocess.run(["git", "checkout", "-q", "-b", f"repair-{args.condition}"], cwd=ws, check=True)

    prev_tag = "v0" if nn == "01" else f"change-{int(nn) - 1:02d}"
    subprocess.run(["git", "fetch", "-q", "origin", "--tags"], cwd=ws, check=True)
    diff_patch = subprocess.run(["git", "diff", f"{prev_tag}..change-{nn}"], cwd=ws, capture_output=True,
                                text=True, check=True).stdout

    record = {"agent": agent.name, "run": args.run, "change": nn, "condition": args.condition, "k": args.k,
              "model": agent.model, "targets": targets, "original_properties": original.get("properties"),
              "attempts": []}
    feedback_dir, current = study_dir, original
    for attempt in range(1, args.k + 1):
        a_dir = out_dir / f"attempt_{attempt}"
        a_dir.mkdir(exist_ok=True)
        if current.get("stack_up") is False:  # same message in both conditions
            up = (feedback_dir / "make_up.txt").read_text().splitlines()[-40:] if (feedback_dir / "make_up.txt").exists() else []
            prompt = PREAMBLE.format(what="The stack no longer starts.") + "\n`make up` output:\n\n```\n" + "\n".join(up) + "\n```\n"
        elif not failing(current.get("properties") or {}):  # only the agent's own tests fail: same message in both conditions
            tails = []
            for target in ("test-services", "test-functional"):
                f = feedback_dir / f"{target}.txt"
                if f.exists() and not (current.get("agent_tests") or {}).get(target, {}).get("ok", True):
                    tails.append(f"$ make {target}\n" + "\n".join(f.read_text().splitlines()[-30:]))
            prompt = PREAMBLE.format(what="The repository's own tests fail.") + "\n```\n" + "\n\n".join(tails) + "\n```\n"
        elif args.condition == "religuard":
            prompt = religuard_prompt(feedback_dir, diff_patch)
        else:
            prompt = baseline_prompt(feedback_dir, failing(current.get("properties") or {}))
        (a_dir / "prompt.txt").write_text(prompt)
        with harness.docker_lock():
            print(f"[{agent.name} r{args.run} c{nn} {args.condition}] attempt {attempt}: agent", flush=True)
            meta = agent.run(prompt, ws, a_dir)
            subprocess.run(["make", "down"], cwd=ws, capture_output=True)
            dirty = subprocess.run(["git", "status", "--porcelain"], cwd=ws, capture_output=True, text=True).stdout.strip()
            if meta.get("exit_code") != 0 and not dirty:
                print(f"  agent exited {meta.get('exit_code')} without changes (see {a_dir}/agent_stderr.txt); stopping",
                      flush=True)
                sys.exit(2)
            subprocess.run(["git", "add", "-A"], cwd=ws, check=True)
            subprocess.run(["git", "-c", "user.name=agent", "-c", "user.email=agent@localhost", "commit", "-q",
                            "--allow-empty", "-m", f"repair attempt {attempt} ({args.condition})"], cwd=ws, check=True)
            stat = subprocess.run(["git", "diff", "--shortstat", "HEAD~1"], cwd=ws, capture_output=True, text=True).stdout.strip()
            (a_dir / "diff.patch").write_text(subprocess.run(["git", "diff", "HEAD~1"], cwd=ws, capture_output=True,
                                                             text=True).stdout)
            print(f"  agent done ({meta.get('wall_s')}s, {stat or 'no changes'}); checking", flush=True)
            res = harness.check_version(ws, a_dir, props_ref)
        props = res.get("properties") or {}
        fixed = [t for t in targets if props.get(t) in ("pass", "flaky")]
        collateral = [k for k, v in props.items() if v == "fail" and (original.get("properties") or {}).get(k) == "pass"]
        entry = {"attempt": attempt, "agent": meta, "diffstat": stat, "stack_up": res.get("stack_up"),
                 "agent_tests": res.get("agent_tests"), "properties": props,
                 "targets_fixed": fixed, "all_targets_fixed": len(fixed) == len(targets),
                 "collateral": collateral, "suite_ok": bool(suite_ok(res))}
        record["attempts"].append(entry)
        (a_dir / "check.json").write_text(json.dumps(res, indent=2))
        print(f"  fixed {len(fixed)}/{len(targets)}, collateral={collateral}, suite_ok={entry['suite_ok']}", flush=True)
        if entry["suite_ok"]:
            break
        # Next attempt gets feedback on what is failing now.
        feedback_dir, current = a_dir, res
        diff_patch = subprocess.run(["git", "diff", f"{prev_tag}..HEAD"], cwd=ws, capture_output=True, text=True).stdout

    last = record["attempts"][-1]
    record.update(
        repair_success=any(a["all_targets_fixed"] for a in record["attempts"]),
        accepted=last["suite_ok"],
        attempts_used=len(record["attempts"]),
        collateral_final=last["collateral"],
        cost_usd=sum((a["agent"].get("cost_usd") or 0) for a in record["attempts"]),
    )
    (out_dir / "repair.json").write_text(json.dumps(record, indent=2))
    print(json.dumps({k: record[k] for k in ("repair_success", "accepted", "attempts_used", "collateral_final")}))


if __name__ == "__main__":
    main()
