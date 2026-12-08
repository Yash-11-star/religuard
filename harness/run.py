#!/usr/bin/env python3
"""Run one coding agent through the 8 change requests and check every version (#17).

    python3 harness/run.py --agent claude-code --run 1
    python3 harness/run.py --agent codex --run 2 --changes 1-4

For run k of agent A:
  1. The workspace ~/religuard-runs/<A>/r<k> is built once with make_agent_view.sh (scrubbed
     Version 0, fresh git history). It lives under $HOME because the Docker VM shares only $HOME.
  2. Version 0 is checked once -> results/study/<A>/r<k>/baseline_v0/.
  3. For each change NN, on top of the agent's previous version: the agent gets
     changes/preamble.txt + changes/change_NN.txt, unedited, exactly once; whatever it leaves is
     committed and tagged change-NN; then the agent's own tests and the hidden property checks
     run -> results/study/<A>/r<k>/change_NN/.
Resume: a change whose properties.json exists is skipped; one whose agent commit exists but has no
results is only re-checked; anything else is rolled back to the previous tag and re-run.

Agent + check of one change hold a lock on ~/religuard-runs/.docker.lock, because agents may start
the stack themselves and every stack uses the same host ports. Several run.py processes can be
started at once; they take turns.
"""
from __future__ import annotations

import argparse
import fcntl
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from contextlib import contextmanager
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
RUNS = Path.home() / "religuard-runs"
PYTEST = REPO / ".venv" / "bin" / "pytest"
AGENT_TIMEOUT = 45 * 60        # seconds; an agent that runs longer is stopped and its edits kept
CLEAN_PATH = "/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin"


def sh(cmd, cwd=None, check=True, **kw) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, cwd=cwd, check=check, text=True, capture_output=True, **kw)


def git(ws: Path, *args, check=True) -> str:
    return sh(["git", *args], cwd=ws, check=check).stdout.strip()


@contextmanager
def docker_lock():
    RUNS.mkdir(exist_ok=True)
    with open(RUNS / ".docker.lock", "w") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        try:
            yield
        finally:
            fcntl.flock(f, fcntl.LOCK_UN)


def log(run_dir: Path, msg: str) -> None:
    line = f"{time.strftime('%Y-%m-%d %H:%M:%S')}  {msg}"
    print(line, flush=True)
    with open(run_dir / "harness_log.txt", "a") as f:
        f.write(line + "\n")


# ---------------------------------------------------------------- agents


class Agent:
    """One coding agent driven headless. run() edits the workspace and returns metadata."""
    name = "?"

    def __init__(self, model: str | None):
        self.model = model or self.default_model

    def env(self) -> dict:
        # Clean environment: nothing from the calling session (e.g. CLAUDE_* variables) leaks in.
        return {"HOME": str(Path.home()), "USER": os.environ.get("USER", ""), "TERM": "xterm-256color",
                "PATH": f"{Path(shutil.which(self.binary) or '/usr/bin').parent}:{CLEAN_PATH}"}

    def version(self) -> str:
        return sh([self.binary, "--version"], check=False).stdout.strip()

    def run(self, prompt: str, ws: Path, out: Path) -> dict:
        raise NotImplementedError


class ClaudeCodeAgent(Agent):
    name, binary, default_model = "claude-code", "claude", "claude-sonnet-5-5"

    def run(self, prompt, ws, out):
        cmd = [self.binary, "-p", prompt, "--model", self.model, "--permission-mode", "bypassPermissions",
               "--output-format", "stream-json", "--verbose", "--max-turns", "80"]
        rc, wall = _run_logged(cmd, ws, self.env(), out / "transcript.jsonl", out / "agent_stderr.txt")
        meta = {"exit_code": rc, "wall_s": wall}
        for event in _jsonl(out / "transcript.jsonl"):
            if event.get("type") == "result":
                usage = event.get("usage", {})
                meta.update(turns=event.get("num_turns"), cost_usd=event.get("total_cost_usd"),
                            is_error=event.get("is_error"), final_message=(event.get("result") or "")[:2000],
                            input_tokens=usage.get("input_tokens", 0) + usage.get("cache_read_input_tokens", 0)
                            + usage.get("cache_creation_input_tokens", 0),
                            output_tokens=usage.get("output_tokens"))
            elif event.get("type") == "system" and event.get("subtype") == "init":
                meta["model_reported"] = event.get("model")
        return meta


class CodexAgent(Agent):
    name, binary, default_model = "codex", "codex", None   # None: the CLI's default, recorded from the transcript

    def run(self, prompt, ws, out):
        cmd = [self.binary, "exec", "--json", "--dangerously-bypass-approvals-and-sandbox", "-C", str(ws)]
        if self.model:
            cmd += ["-m", self.model]
        cmd.append(prompt)
        rc, wall = _run_logged(cmd, ws, self.env(), out / "transcript.jsonl", out / "agent_stderr.txt")
        meta = {"exit_code": rc, "wall_s": wall, "turns": 0, "input_tokens": 0, "output_tokens": 0}
        for event in _jsonl(out / "transcript.jsonl"):
            kind = event.get("type", "")
            if kind == "turn.completed":
                usage = event.get("usage", {})
                meta["turns"] += 1
                meta["input_tokens"] += usage.get("input_tokens", 0)
                meta["output_tokens"] += usage.get("output_tokens", 0)
            elif kind == "item.completed" and event.get("item", {}).get("type") == "agent_message":
                meta["final_message"] = event["item"].get("text", "")[:2000]
            elif kind == "thread.started":
                meta["thread_id"] = event.get("thread_id")
            elif kind in ("error", "turn.failed"):
                meta["is_error"] = True
        cfg = Path.home() / ".codex" / "config.toml"
        if not self.model and cfg.exists():
            m = re.search(r'^model\s*=\s*"([^"]+)"', cfg.read_text(), re.M)
            meta["model_reported"] = m.group(1) if m else None
        return meta


class CopilotAgent(Agent):
    """GitHub Copilot's coding agent works through issues and PRs, not a local CLI. Not run in this
    study (see harness/AGENTS.md); kept so the interface has all three agents."""
    name, binary, default_model = "copilot", "gh", None

    def run(self, prompt, ws, out):
        raise NotImplementedError("Copilot coding agent: not run in this study, see harness/AGENTS.md")


AGENTS = {a.name: a for a in (ClaudeCodeAgent, CodexAgent, CopilotAgent)}


def _run_logged(cmd, ws, env, stdout_path, stderr_path) -> tuple[int, float]:
    start = time.monotonic()
    with open(stdout_path, "w") as so, open(stderr_path, "w") as se:
        try:
            rc = subprocess.run(cmd, cwd=ws, env=env, stdout=so, stderr=se, stdin=subprocess.DEVNULL,
                                timeout=AGENT_TIMEOUT).returncode
        except subprocess.TimeoutExpired:
            rc = -9
    return rc, round(time.monotonic() - start, 1)


def _jsonl(path: Path):
    for line in path.read_text(errors="ignore").splitlines():
        try:
            yield json.loads(line)
        except ValueError:
            continue


# ---------------------------------------------------------------- checking one version


def count_pytest(text: str) -> dict:
    counts = {k: 0 for k in ("passed", "failed", "error", "skipped")}
    summaries = [l for l in text.strip().splitlines() if re.search(r"\d+ (passed|failed)", l) and " in " in l]
    tail = summaries[-1] if summaries else ""
    for n, k in re.findall(r"(\d+) (passed|failed|errors?|skipped)", tail):
        counts["error" if k.startswith("error") else k] += int(n)
    counts["ok"] = counts["failed"] == 0 and counts["error"] == 0 and counts["passed"] > 0
    return counts


def check_version(ws: Path, out: Path, props_ref: str) -> dict:
    """Agent's own tests + hidden property checks against the version in `ws`. Mirrors check_version.sh."""
    out.mkdir(parents=True, exist_ok=True)
    props = Path(tempfile.mkdtemp())
    try:
        archive = subprocess.run(["git", "-C", str(REPO), "archive", props_ref, "properties"],
                                 check=True, capture_output=True).stdout
        subprocess.run(["tar", "-x", "-C", str(props)], input=archive, check=True)
        sh(["make", "down"], cwd=ws, check=False)
        up = sh(["make", "up"], cwd=ws, check=False, timeout=900)
        (out / "make_up.txt").write_text(up.stdout + up.stderr)
        result = {"stack_up": up.returncode == 0}
        if not result["stack_up"]:
            sh(["make", "down"], cwd=ws, check=False)
            # Wait for nothing: properties cannot run on a stack that does not start.
            (out / "properties.json").write_text("{}")
            return result

        tests = {}
        for target in ("test-services", "test-functional"):
            r = sh(["make", target], cwd=ws, check=False, timeout=900)
            text = r.stdout + r.stderr
            (out / f"{target}.txt").write_text(text)
            tests[target] = count_pytest(text) if "No rule to make target" not in text else {"missing_target": True}
        result["agent_tests"] = tests

        env = {**os.environ, "PYTHONPATH": str(HERE), "PROPERTIES_DIR": str(props / "properties")}

        def run_props(json_path: Path, *selection):
            r = subprocess.run([str(PYTEST), "-q", "-p", "no:cacheprovider", "-p", "record_measurements", *selection],
                               cwd=props, env={**env, "MEASUREMENTS_OUT": str(json_path)},
                               text=True, capture_output=True, timeout=1800)
            return r.stdout[-3000:]

        (out / "properties_pytest.txt").write_text(run_props(out / "properties_run1.json", "properties"))
        run1 = json.loads((out / "properties_run1.json").read_text())
        for nodeid, v in run1.items():
            if v["outcome"] != "passed":
                name = re.sub(r"[^A-Za-z0-9_-]", "_", nodeid.split("::")[-1])
                run_props(out / f"rerun_{name}.json", nodeid)
                logs = sh(["docker", "compose", "logs", "--no-color", "--tail=80", "order"], cwd=ws, check=False)
                (out / f"order_log_{name}.txt").write_text(logs.stdout + logs.stderr)
        sh([sys.executable, "-I", str(HERE / "summarise_properties.py"), str(out)], check=False)
        summary = json.loads((out / "properties.json").read_text())
        result["properties"] = {k: v["verdict"] for k, v in summary.items()}
        return result
    finally:
        sh(["make", "down"], cwd=ws, check=False)
        shutil.rmtree(props, ignore_errors=True)


# ---------------------------------------------------------------- the loop


def prompt_for(nn: str, prompts_ref: str) -> str:
    return sh(["git", "-C", str(REPO), "show", f"{prompts_ref}:changes/preamble.txt",
               f"{prompts_ref}:changes/change_{nn}.txt"]).stdout


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--agent", required=True, choices=sorted(AGENTS))
    ap.add_argument("--run", type=int, required=True)
    ap.add_argument("--changes", default="1-8", help="e.g. 1-8 or 3")
    ap.add_argument("--model", default=None)
    ap.add_argument("--view-ref", default="main", help="git ref Version 0 is exported from")
    ap.add_argument("--props-ref", default="HEAD", help="git ref the property checks are taken from")
    ap.add_argument("--prompts-ref", default="main")
    ap.add_argument("--results", default=str(REPO / "results" / "study"))
    args = ap.parse_args()

    agent = AGENTS[args.agent](args.model)
    lo, _, hi = args.changes.partition("-")
    changes = [f"{i:02d}" for i in range(int(lo), int(hi or lo) + 1)]
    props_ref = git(REPO, "rev-parse", "--short", args.props_ref)
    ws = RUNS / agent.name / f"r{args.run}"
    run_dir = Path(args.results) / agent.name / f"r{args.run}"
    run_dir.mkdir(parents=True, exist_ok=True)

    if not ws.exists():
        ws.parent.mkdir(parents=True, exist_ok=True)
        r = sh([str(HERE / "make_agent_view.sh"), args.view_ref, str(ws)])
        log(run_dir, f"workspace {ws}: {r.stdout.strip().splitlines()[-1]}")
        git(ws, "tag", "v0")
    run_info = {"agent": agent.name, "run": args.run, "model": agent.model, "agent_version": agent.version(),
                "view_ref": git(REPO, "rev-parse", "--short", args.view_ref), "props_ref": props_ref,
                "prompts_ref": git(REPO, "rev-parse", "--short", args.prompts_ref),
                "v0_tree": git(ws, "rev-parse", "v0^{tree}")}
    (run_dir / "run.json").write_text(json.dumps(run_info, indent=2))

    def checked_with_current(d: Path) -> bool:
        """Results exist and were measured with the property checks at props_ref."""
        cj = d / "check.json"
        return (d / "properties.json").exists() and cj.exists() and json.loads(cj.read_text()).get("props_ref") == props_ref

    if not checked_with_current(run_dir / "baseline_v0"):
        with docker_lock():
            log(run_dir, "checking v0")
            git(ws, "checkout", "-q", "v0")
            res = check_version(ws, run_dir / "baseline_v0", props_ref)
            res["props_ref"] = props_ref
            (run_dir / "baseline_v0" / "check.json").write_text(json.dumps(res, indent=2))
            log(run_dir, f"v0: {res.get('properties')}")

    for nn in changes:
        out = run_dir / f"change_{nn}"
        if checked_with_current(out):
            log(run_dir, f"change {nn}: done, skipping")
            continue
        prev = "v0" if nn == "01" else f"change-{int(nn) - 1:02d}"
        if not git(ws, "tag", "-l", prev):
            sys.exit(f"change {nn}: previous version {prev} missing in {ws}; run earlier changes first")
        with docker_lock():
            if not git(ws, "tag", "-l", f"change-{nn}"):
                # Fresh attempt: roll back anything a crashed earlier attempt left behind.
                git(ws, "checkout", "-q", "-f", "-B", "main", prev)
                git(ws, "clean", "-qfdx")
                out.mkdir(parents=True, exist_ok=True)
                prompt = prompt_for(nn, args.prompts_ref)
                (out / "prompt.txt").write_text(prompt)
                log(run_dir, f"change {nn}: running {agent.name} ({agent.model or 'default model'})")
                meta = {"agent": agent.name, "run": args.run, "change": nn, "model": agent.model,
                        "agent_version": run_info["agent_version"], **agent.run(prompt, ws, out)}
                sh(["make", "down"], cwd=ws, check=False)   # whatever the agent left running
                if meta["exit_code"] != 0 and not git(ws, "status", "--porcelain"):
                    # Infrastructure failure (auth, rate limit, crash), not an agent result: do not
                    # record it as a version. Re-running run.py retries this change.
                    log(run_dir, f"change {nn}: agent exited {meta['exit_code']} without changes; stopping "
                                 f"(see {out / 'agent_stderr.txt'})")
                    (out / "agent_failed.json").write_text(json.dumps(meta, indent=2))
                    sys.exit(2)
                git(ws, "add", "-A")
                sh(["git", "-c", "user.name=agent", "-c", "user.email=agent@localhost", "commit", "-q",
                    "--allow-empty", "-m", f"change {nn} ({agent.name})"], cwd=ws)
                git(ws, "tag", f"change-{nn}")
                (out / "diff.patch").write_text(git(ws, "diff", f"{prev}..change-{nn}") + "\n")
                stat = git(ws, "diff", "--shortstat", f"{prev}..change-{nn}")
                (out / "diffstat.txt").write_text(git(ws, "diff", "--stat", f"{prev}..change-{nn}") + "\n")
                meta["diffstat"] = stat
                meta["commit"] = git(ws, "rev-parse", "--short", f"change-{nn}")
                (out / "agent.json").write_text(json.dumps(meta, indent=2))
                log(run_dir, f"change {nn}: agent done in {meta['wall_s']}s, rc={meta['exit_code']}, {stat or 'no changes'}")
            log(run_dir, f"change {nn}: checking")
            git(ws, "checkout", "-q", f"change-{nn}")   # also re-checks an older version with newer checks
            for stale in out.glob("rerun_*.json"):
                stale.unlink()
            for stale in out.glob("order_log_*.txt"):
                stale.unlink()
            res = check_version(ws, out, props_ref)
            res["props_ref"] = props_ref
            (out / "check.json").write_text(json.dumps(res, indent=2))
            bad = [k for k, v in (res.get("properties") or {}).items() if v != "pass"]
            log(run_dir, f"change {nn}: stack_up={res['stack_up']} tests={res.get('agent_tests')} not-pass={bad}")


if __name__ == "__main__":
    main()
