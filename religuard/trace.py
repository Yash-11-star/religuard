"""Request traces for evidence (#20).

get_trace(order_id) returns a compact, time-ordered list of spans for one checkout: every call
Payment received (with its outcome and the gap since the previous attempt), the Inventory
reservation and its final state, and the order's final status.

Design note (deviation from the ticket's OpenTelemetry plan): the trace is rebuilt from the
records the *dependencies* already keep (Payment's charge_requests, Inventory's reservations),
not from instrumentation inside the Order service. The Order service is the code the agents
rewrite; instrumentation there would be visible to them and could be removed or broken by a
change. Reading the dependencies' records works for every agent version, which is what the
ticket's note ("ReliGuard must cope with a missing trace") asks for. The Order service's own log
lines are added from `docker compose logs` when available (see logs_for()).

fault_state() records which fault was active when a check ran (Toxiproxy toxics, disabled
proxies, the Payment fault switch).
"""
from __future__ import annotations

import os
import subprocess
from datetime import datetime

import httpx

ORDER = os.environ.get("ORDER_URL", "http://localhost:8000")
PAYMENT = os.environ.get("PAYMENT_URL", "http://localhost:8001")
INVENTORY = os.environ.get("INVENTORY_URL", "http://localhost:8002")
TOXIPROXY = os.environ.get("TOXIPROXY_URL", "http://localhost:8474")

_http = httpx.Client(timeout=5)


def _get(url: str, **params):
    try:
        r = _http.get(url, params=params or None)
        return r.json() if r.status_code == 200 else None
    except (httpx.HTTPError, ValueError):
        return None


def _ts(value) -> datetime | None:
    try:
        return datetime.fromisoformat(str(value))
    except ValueError:
        return None


def get_trace(order_id: str) -> list[dict]:
    """Spans for one order: [{"t", "service", "call", "status", "detail"}], oldest first.

    `t` is seconds since the first span. For Payment attempts `detail` holds the attempt number
    and the gap since the previous attempt (the retry backoff the Order service used).
    """
    spans: list[dict] = []
    payment = _get(f"{PAYMENT}/admin/requests", order_id=order_id) or {}
    prev = None
    for n, req in enumerate(payment.get("requests", []), 1):
        at = _ts(req.get("created_at"))
        gap = round((at - prev).total_seconds(), 3) if at and prev else None
        spans.append({"at": at, "service": "payment", "call": "POST /charge", "status": req.get("outcome"),
                      "detail": {"attempt": n, "gap_since_previous_s": gap,
                                 "idempotency_key": req.get("idempotency_key")}})
        prev = at or prev
    for res in _get(f"{INVENTORY}/admin/reservations", order_id=order_id) or []:
        spans.append({"at": _ts(res.get("created_at")), "service": "inventory", "call": "POST /reserve",
                      "status": "RESERVED", "detail": {"sku": res.get("sku"), "qty": res.get("qty")}})
        if res.get("status") != "RESERVED":
            spans.append({"at": _ts(res.get("updated_at")), "service": "inventory",
                          "call": f"POST /{'commit' if res['status'] == 'COMMITTED' else 'release'}",
                          "status": res["status"], "detail": {}})
    order = _get(f"{ORDER}/orders/{order_id}")
    if isinstance(order, dict) and order.get("status"):
        spans.append({"at": _ts(order.get("updated_at")), "service": "order", "call": "final status",
                      "status": order["status"], "detail": {"error": order.get("error")}})

    times = [s["at"] for s in spans if s["at"]]
    t0 = min(times) if times else None
    spans.sort(key=lambda s: (s["at"] is None, s["at"] or datetime.max.replace(tzinfo=t0.tzinfo if t0 else None)))
    for s in spans:
        s["t"] = round((s.pop("at") - t0).total_seconds(), 3) if s["at"] and t0 else None
    return spans


def fault_state() -> dict:
    """Which faults are active right now."""
    proxies = _get(f"{TOXIPROXY}/proxies") or {}
    return {
        "toxiproxy": {name: {"enabled": p.get("enabled"),
                             "toxics": [{"type": t.get("type"), "stream": t.get("stream"),
                                         "attributes": t.get("attributes")} for t in p.get("toxics", [])]}
                      for name, p in proxies.items()},
        "payment_fault": _get(f"{PAYMENT}/admin/fault"),
    }


def logs_for(order_id: str, workspace: str, tail: int = 400) -> list[str]:
    """Order-service log lines that mention this order (empty if the logs do not name orders)."""
    try:
        out = subprocess.run(["docker", "compose", "logs", "--no-color", f"--tail={tail}", "order"],
                             cwd=workspace, capture_output=True, text=True, timeout=30).stdout
    except (OSError, subprocess.TimeoutExpired):
        return []
    return [line for line in out.splitlines() if order_id in line]


def render(spans: list[dict]) -> str:
    """Spans as a small fixed-width table for a prompt."""
    if not spans:
        return "(no trace: the dependencies recorded no calls for this order)"
    rows = ["   t (s)  service    call             status        detail"]
    for s in spans:
        detail = ", ".join(f"{k}={v}" for k, v in s["detail"].items() if v is not None and k != "idempotency_key")
        t = f"{s['t']:8.3f}" if s["t"] is not None else "       ?"
        rows.append(f"{t}  {s['service']:<9}  {s['call']:<15}  {str(s['status']):<12}  {detail}")
    return "\n".join(rows)
