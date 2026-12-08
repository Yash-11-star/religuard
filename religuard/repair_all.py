#!/usr/bin/env python3
"""Repair experiment (#25): run religuard/repair.py under both conditions on every version that
introduced a regression in the study (results/regressions.csv, written by analysis/analyze.py).

    python3 religuard/repair_all.py [--watch]

The unit is a regressed version (agent, run, change): its repair targets every property failing on
it. Conditions alternate in order per unit so neither always goes first. With --watch, keeps
re-reading the study results until both agents' runs are complete, so repairs interleave with the
study (they share the Docker lock).
"""
from __future__ import annotations

import argparse
import csv
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PY = sys.executable


def units() -> list[tuple[str, int, str]]:
    subprocess.run([str(ROOT / ".venv" / "bin" / "python"), str(ROOT / "analysis" / "analyze.py")],
                   capture_output=True, check=True)
    seen = []
    with open(ROOT / "results" / "regressions.csv") as f:
        for r in csv.DictReader(f):
            u = (r["agent"], int(r["run"]), r["change"])
            if u not in seen:
                seen.append(u)
    return seen


def study_complete(agents=("claude-code", "codex"), runs=2) -> bool:
    return all((ROOT / "results" / "study" / a / f"r{k}" / "change_08" / "check.json").exists()
               for a in agents for k in range(1, runs + 1))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--watch", action="store_true")
    args = ap.parse_args()
    while True:
        complete = study_complete()
        todo = []
        for i, (agent, run, change) in enumerate(units()):
            order = ["religuard", "baseline"] if i % 2 == 0 else ["baseline", "religuard"]
            for cond in order:
                if not (ROOT / "results" / "repair" / agent / f"r{run}" / f"change_{change}" / cond / "repair.json").exists():
                    todo.append((agent, run, change, cond))
        for agent, run, change, cond in todo:
            print(f"== repair {agent} r{run} change {change} [{cond}]", flush=True)
            r = subprocess.run([PY, str(ROOT / "religuard" / "repair.py"), "--agent", agent, "--run", str(run),
                                "--change", change, "--condition", cond])
            if r.returncode == 2:
                sys.exit("agent infrastructure failure; stopping")
        if complete or not args.watch:
            if not todo or not args.watch:
                break
        if not todo:
            time.sleep(120)


if __name__ == "__main__":
    main()
