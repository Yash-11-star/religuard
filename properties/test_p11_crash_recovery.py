"""P11 (#19): a dependency's process crashes (SIGKILL, like a Kubernetes pod-kill) and is restarted.

Toxiproxy can only cut or slow the network; here the Payment or Inventory container itself is
killed, so in-flight requests die mid-connection and the service loses its in-memory state. This
stands in for Chaos Mesh PodChaos on the docker-compose stack (see properties/README.md).
"""
import subprocess
import time

import pytest

from helpers import INVENTORY, PAYMENT, checkout, http, pending_orders, wait_until

MAX_CHECKOUT_SECONDS = 3.0      # checkout answers within this while the dependency is dead
MAX_RECOVERY_SECONDS = 10.0     # a checkout succeeds within this after the dependency is healthy again
MAX_PENDING_SECONDS = 5.0       # no PENDING orders left behind by the crash
PROJECT = "religuard"           # compose project name (docker-compose.yml `name:`)
HEALTH = {"payment": PAYMENT, "inventory": INVENTORY}


def container(service: str) -> str:
    out = subprocess.run(
        ["docker", "ps", "-aq", "--filter", f"label=com.docker.compose.project={PROJECT}",
         "--filter", f"label=com.docker.compose.service={service}"],
        capture_output=True, text=True, check=True,
    ).stdout.split()
    assert out, f"no container for service {service!r} in compose project {PROJECT!r}"
    return out[0]


def healthy(service: str) -> bool:
    try:
        return http.get(f"{HEALTH[service]}/health", timeout=1).status_code == 200
    except Exception:
        return False


@pytest.mark.parametrize("service", ["payment", "inventory"])
def test_p11_crashed_dependency_fails_fast_then_recovers(service):
    """P11: While Payment/Inventory is killed, checkout answers with a clean 5xx within 3 s; after it
    restarts, checkouts succeed within 10 s and no order is left PENDING."""
    cid = container(service)
    subprocess.run(["docker", "kill", cid], capture_output=True, check=True)
    try:
        resp, elapsed = checkout()
        assert elapsed <= MAX_CHECKOUT_SECONDS, f"answered in {elapsed:.2f}s while {service} was dead"
        assert resp.status_code >= 500, f"expected an error while {service} is dead, got {resp.status_code}"
        assert resp.json().get("error"), f"error body has no error code: {resp.text}"
    finally:
        subprocess.run(["docker", "start", cid], capture_output=True, check=True)
        assert wait_until(lambda: healthy(service), 30, 0.25), f"{service} did not come back after restart"

    restored_at = time.monotonic()
    last = None
    while time.monotonic() - restored_at <= MAX_RECOVERY_SECONDS:
        last, _ = checkout()
        if last.status_code == 200:
            break
        time.sleep(0.2)
    recovery = time.monotonic() - restored_at
    assert last.status_code == 200, f"no successful checkout {recovery:.1f}s after {service} restarted: {last.text}"

    left = wait_until(lambda: not pending_orders(), MAX_PENDING_SECONDS)
    assert left, f"orders still PENDING after the {service} crash: {pending_orders()}"
