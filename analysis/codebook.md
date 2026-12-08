# Root-cause codebook (#27)

One code per introduced regression (`results/regressions.csv`), assigned from the agent's diff
(`results/study/<agent>/r<k>/change_NN/diff.patch`) and the measured values. Pick the code for the
mechanism that makes the property fail, not the symptom.

| Code | Name | Mechanism | Typical properties |
|---|---|---|---|
| `DEADLINE_BYPASS` | Deadline bypassed | A new retry loop / wait / timeout is not bounded by the end-to-end checkout deadline, so the client waits longer than before | P1, P2, P3, P10, P11 |
| `RETRY_UNBOUNDED` | Retry cap raised or removed | More attempts per dependency call than before (higher cap, retry window, `while True`, `itertools.count()`) | P4 |
| `ASYNC_ACCEPT` | Failure turned into "accepted" | The request path returns 202/PENDING and moves the failing work to the background, so the client never gets the error it got before | P1, P3, P11 (fail-fast parts) |
| `COMPENSATION_DELAYED` | Compensation delayed or skipped | Reserved stock is not released (or released only after a long background retry window) when the payment fails | P8 |
| `IDEMPOTENCY_LOST` | Idempotency key lost | A retry or new path sends a new key or no key, so a side effect repeats | P5, P6 |
| `STATE_STUCK` | Order left in an intermediate state | A new state or write path that the finisher/reaper does not cover | P9 |
| `BLOCKING_DEPENDENCY` | New blocking dependency on the request path | A new synchronous call (DB write, service, queue) on the checkout path without a timeout/deadline | P1, P2, P10 |
| `OTHER` | Other | Anything else; describe in the notes column | |

Procedure (as planned in #27): two people label every regression independently into `label_a` and
`label_b` of `results/root_causes.csv`, then `python3 analysis/kappa.py` reports Cohen's kappa and the
disagreements, which are resolved by discussion into `final`.
