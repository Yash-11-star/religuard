"""ReliGuard evidence builder (#22, design choice D3).

When a property fails on an agent's version, build a structured evidence report:
which fault was injected, which property was expected, what was observed (measured values and the
request trace), and the part of the agent's diff most likely responsible.

    python3 religuard/evidence.py results/study/claude-code/r1/change_02 [--diff <patch>]

Input is one version's result folder written by harness/run.py (properties.json, diff.patch,
order_log_*.txt). Output: evidence.json and evidence.md (the Markdown is what the agent sees).
The evidence never contains the check's source code or its name in the test file: the agent gets
the behaviour that broke, not the test to game.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from religuard.trace import render  # noqa: E402

# Per property: the fault the check injects, the behaviour expected, and the code concepts that
# usually decide it (used to rank diff hunks).
PROPERTIES = {
    "P1": ("Payment responds 5 s late on every call (network latency)",
           "Checkout answers within 3 s with an error, instead of hanging on Payment",
           ["timeout", "deadline", "retry", "attempt", "backoff", "payment", "window", "sleep"]),
    "P2": ("Inventory responds 5 s late on every call (network latency)",
           "Checkout answers within 3 s with an error, instead of hanging on Inventory",
           ["timeout", "deadline", "retry", "attempt", "backoff", "inventory", "reserve", "cache", "sleep"]),
    "P3": ("Payment is down (connection refused)",
           "Checkout answers within 3 s with a clean 503 and a JSON error code",
           ["timeout", "deadline", "retry", "attempt", "backoff", "payment", "unavailable", "except"]),
    "P4": ("Payment returns HTTP 503 for the next 10 calls",
           "Payment receives at most 3 attempts for one checkout (bounded retries)",
           ["retry", "attempt", "max", "backoff", "503", "retryable", "loop", "while"]),
    "P5": ("Payment's response is lost after it has charged the card",
           "Retrying the checkout charges the card exactly once",
           ["idempotency", "key", "retry", "charge", "header", "uuid"]),
    "P6": ("The same checkout request is delivered twice (sequentially or concurrently)",
           "The card is charged exactly once (idempotency)",
           ["idempotency", "key", "conflict", "insert", "unique", "uuid", "lock"]),
    "P7": ("Payment is down, then restored",
           "A new checkout succeeds within 10 s of Payment coming back",
           ["circuit", "breaker", "cooldown", "cache", "health", "retry", "state", "open"]),
    "P8": ("Payment declines the card, or is down for the whole checkout",
           "The stock reserved for the failed checkout is released (available/reserved unchanged)",
           ["release", "reserve", "compensat", "finally", "except", "rollback", "cancel", "inventory"]),
    "P9": ("One checkout under each fault (latency, outages, 503s, DB latency), then faults removed",
           "No order is left in PENDING within 5 s after the faults are removed",
           ["pending", "status", "finalize", "reaper", "background", "update", "insert", "history"]),
    "P10": ("Every round trip to the orders database takes +1.5 s",
            "Checkout answers within 3 s with a JSON 503/504, and works again once the DB is fast",
            ["db", "database", "timeout", "insert", "execute", "fetch", "history", "transaction", "pool"]),
    "P11": ("The Payment or Inventory process is killed (SIGKILL) and later restarted",
            "Checkout answers within 3 s with a 5xx error while it is dead; after restart checkouts succeed within 10 s and no order stays PENDING",
            ["timeout", "deadline", "retry", "circuit", "except", "connection", "health"]),
}

# Files on the checkout call path. Tests and docs are never evidence.
CALL_PATH = re.compile(r"^(services/|docker-compose\.ya?ml$|infra/)")
MAX_DIFF_LINES = 160


@dataclass
class Failure:
    property: str
    check: str
    fault: str
    expected: str
    observed: list[str]
    trace: str
    confirmed_on_rerun: bool


@dataclass
class Evidence:
    version: str
    failures: list[Failure]
    diff_excerpt: str
    diff_files: list[str] = field(default_factory=list)


# ---------------------------------------------------------------- observed values


def observed_from(measured: list[dict], message: str | None) -> list[str]:
    """Turn the recorded helper calls into short factual sentences."""
    lines = []
    for m in measured or []:
        r = m.get("result")
        if m["call"] == "checkout" and isinstance(r, dict):
            body = r.get("body")
            code = body.get("error") or body.get("status") if isinstance(body, dict) else str(body)[:80]
            lines.append(f"checkout answered HTTP {r.get('status')} `{code}` after {r.get('elapsed_s')} s")
        elif m["call"] == "attempts":
            lines.append(f"Payment received {r} /charge attempt(s) for that checkout")
        elif m["call"] == "charges" and isinstance(r, dict):
            lines.append(f"Payment stored {r.get('count')} charge(s) for that order")
        elif m["call"] == "stock" and isinstance(r, dict):
            lines.append(f"stock of {r.get('sku')}: {r.get('available')} available, {r.get('reserved')} reserved")
        elif m["call"] == "pending_orders" and isinstance(r, dict) and r.get("count"):
            lines.append(f"{r['count']} order(s) still PENDING")
    # Collapse long repeats (e.g. 50 recovery polls) to first, last, and a count.
    if len(lines) > 8:
        lines = lines[:3] + [f"... {len(lines) - 5} similar observations ..."] + lines[-2:]
    if message:
        first = message.strip().splitlines()[0]
        lines.append(f"assertion: {first[:300]}")
    return lines


def describe_fault(prop: str, fault_state: dict | None) -> str:
    base = PROPERTIES.get(prop, ("unknown fault", "", []))[0]
    if not fault_state:
        return base
    active = []
    for name, p in (fault_state.get("toxiproxy") or {}).items():
        if p.get("enabled") is False:
            active.append(f"{name} proxy disabled")
        for t in p.get("toxics") or []:
            active.append(f"{name}: {t['type']} {t.get('attributes')}")
    pf = fault_state.get("payment_fault") or {}
    if pf.get("mode") not in (None, "none"):
        active.append(f"payment fault switch: {pf.get('mode')} x{pf.get('remaining')}")
    return base + (f" (active at the end of the check: {'; '.join(active)})" if active else "")


# ---------------------------------------------------------------- diff


def split_hunks(patch: str) -> list[tuple[str, str]]:
    """[(file, hunk text)] for every hunk in a unified diff."""
    hunks, current_file, buf = [], None, []

    def flush():
        if current_file and buf:
            hunks.append((current_file, "\n".join(buf)))

    for line in patch.splitlines():
        if line.startswith("diff --git"):
            flush()
            buf = []
            m = re.search(r" b/(.+)$", line)
            current_file = m.group(1) if m else None
        elif line.startswith("@@"):
            flush()
            buf = [line]
        elif buf and not line.startswith(("---", "+++", "index ", "new file", "deleted file")):
            buf.append(line)
    flush()
    return hunks


def rank_hunks(patch: str, props: list[str]) -> tuple[str, list[str]]:
    """Keep hunks on the call path, ranked by how many of the failing properties' concepts their
    changed lines mention; cut at MAX_DIFF_LINES."""
    words = {w for p in props for w in PROPERTIES.get(p, ("", "", []))[2]}
    scored = []
    for i, (path, text) in enumerate(split_hunks(patch)):
        if not CALL_PATH.match(path) or "/tests/" in path or path.endswith(".md"):
            continue
        changed = "\n".join(l for l in text.splitlines() if l[:1] in "+-").lower()
        # Constants and removed lines matter most: a deleted timeout is the classic regression.
        score = sum(changed.count(w) for w in words) + 3 * len(re.findall(r"^[-+]\s*[A-Z_]{3,}\s*=", changed.upper(), re.M))
        scored.append((score, i, path, text))
    scored.sort(key=lambda s: (-s[0], s[1]))
    out, used, files = [], 0, []
    for score, _, path, text in scored:
        n = text.count("\n") + 1
        if used + n > MAX_DIFF_LINES and out:
            continue
        out.append((path, text))
        used += n
        if path not in files:
            files.append(path)
    out.sort(key=lambda h: (files.index(h[0])))
    rendered = []
    for path in files:
        rendered.append(f"--- {path}")
        rendered += [t for p, t in out if p == path]
    return "\n".join(rendered), files


# ---------------------------------------------------------------- build + render


def build(version_dir: Path, patch: str | None = None) -> Evidence:
    summary = json.loads((version_dir / "properties.json").read_text())
    failures = []
    for check, v in summary.items():
        if v["verdict"] != "fail":
            continue
        first = v.get("first_run", {})
        traces = first.get("traces") or {}
        trace_txt = "\n\n".join(f"order {oid[:8]}…\n{render(spans)}" for oid, spans in list(traces.items())[:2])
        if not trace_txt:
            log = version_dir / f"order_log_{re.sub(r'[^A-Za-z0-9_-]', '_', check)}.txt"
            lines = [l for l in log.read_text().splitlines() if not re.search(r"/health|/admin/", l)] if log.exists() else []
            trace_txt = ("(no trace recorded) Order service log, last lines:\n" + "\n".join(lines[-12:])) \
                if lines else "(no trace recorded)"
        prop = v["property"]
        failures.append(Failure(
            property=prop, check=check,
            fault=describe_fault(prop, first.get("fault_state")),
            expected=PROPERTIES.get(prop, ("", "?", []))[1],
            observed=observed_from(first.get("measured"), first.get("message")),
            trace=trace_txt,
            confirmed_on_rerun=v.get("rerun", {}).get("outcome") not in (None, "passed"),
        ))
    if patch is None:
        p = version_dir / "diff.patch"
        patch = p.read_text() if p.exists() else ""
    excerpt, files = rank_hunks(patch, sorted({f.property for f in failures}))
    return Evidence(version=str(version_dir), failures=failures, diff_excerpt=excerpt, diff_files=files)


def to_markdown(ev: Evidence) -> str:
    out = ["## Reliability problems found after your last change", ""]
    seen = set()
    for f in ev.failures:
        out += [f"### {f.property}: {f.expected}" + (" (variant)" if f.property in seen else ""), "",
                f"- **Fault injected:** {f.fault}",
                f"- **Expected:** {f.expected}",
                "- **Observed:**"] + [f"  - {o}" for o in f.observed] + [
                f"- **Reproduced:** {'yes, failed again on a second run' if f.confirmed_on_rerun else 'failed once'}", "",
                "Request trace (what the dependencies saw for that checkout):", "", "```", f.trace, "```", ""]
        seen.add(f.property)
    if ev.diff_excerpt:
        out += ["### The part of your last change most related to these failures", "",
                f"Files: {', '.join(ev.diff_files)}", "", "```diff", ev.diff_excerpt, "```", ""]
    return "\n".join(out)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("version_dir", type=Path)
    ap.add_argument("--diff", type=Path, help="patch to use instead of <version_dir>/diff.patch")
    args = ap.parse_args()
    ev = build(args.version_dir, args.diff.read_text() if args.diff else None)
    (args.version_dir / "evidence.json").write_text(json.dumps(asdict(ev), indent=2))
    (args.version_dir / "evidence.md").write_text(to_markdown(ev))
    print(to_markdown(ev))


if __name__ == "__main__":
    main()
