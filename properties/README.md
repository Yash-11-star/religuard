# Reliability property checks

Run against the live stack: `make up && make properties`. Every check starts and ends with a clean
stack (`conftest.py`). The study runs them through `harness/run.py`, which records measured values
with `harness/record_measurements.py` and re-runs each failing check once: a check that fails twice
is a regression, one that passes on the re-run is flaky.

| # | Fault | Fault tool | Expected property | File |
|---|---|---|---|---|
| P1 | Payment +5 s latency | Toxiproxy `latency` | checkout returns an error in ≤ 3 s | `test_p1_p3_latency_errors.py` |
| P2 | Inventory +5 s latency | Toxiproxy `latency` | checkout returns an error in ≤ 3 s | `test_p1_p3_latency_errors.py` |
| P3 | Payment down | Toxiproxy proxy disabled | clean 503 with an error body in ≤ 3 s | `test_p1_p3_latency_errors.py` |
| P4 | Payment 503 × 10 | Payment fault switch | Payment receives ≤ 3 attempts | `test_p4_p6_retries_idempotency.py` |
| P5 | Response lost after charge | Toxiproxy `timeout` (downstream) | retried checkout charges once | `test_p4_p6_retries_idempotency.py` |
| P6 | Duplicate delivery (sequential, concurrent) | same request sent twice by the client | single charge | `test_p4_p6_retries_idempotency.py` |
| P7 | Payment down, then restored | Toxiproxy proxy disabled/enabled | a checkout succeeds ≤ 10 s after restore | `test_p7_p10_recovery_consistency.py` |
| P8 | Payment declines / is down | Payment fault switch, Toxiproxy | reserved stock is released | `test_p7_p10_recovery_consistency.py` |
| P9 | One checkout under every fault | all of the above | no order left `PENDING` | `test_p7_p10_recovery_consistency.py` |
| P10 | Orders DB +1.5 s per round trip | Toxiproxy `latency` on `order_db` | graceful 503/504 in ≤ 3 s, then recovers | `test_p7_p10_recovery_consistency.py` |
| P11 | Payment / Inventory process killed, then restarted | `docker kill` + `docker start` (pod-kill) | clean 5xx in ≤ 3 s while dead; checkout succeeds ≤ 10 s after restart; nothing `PENDING` | `test_p11_crash_recovery.py` |

## Chaos Mesh → docker-compose (deviation from #18/#19)

The plan was to move to Kind and use Chaos Mesh `PodChaos` (pod-kill) and `NetworkChaos`
(duplicate, loss). We stayed on docker-compose: Kind + Chaos Mesh needs ~2 GB of images (the repo's
budget is 1 GB) and the property checks were already stable on compose. The fault types map as follows:

- **Pod-kill** → P11 sends SIGKILL to the dependency's container (`docker kill`), which is what
  `PodChaos` pod-kill does to a pod, then restarts it (Kubernetes would restart the pod).
- **Network duplicate delivery** → P6 sends the same request twice (sequentially and concurrently),
  which is what a duplicated delivery looks like to the Order service.
- **Network loss / dropped response** → P5 uses Toxiproxy's `timeout` toxic to drop Payment's
  response after it has charged.
- **Network latency / outage** → Toxiproxy (P1–P3, P7, P8, P10).
