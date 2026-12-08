# Study run log (#24)

Anything unusual during the study runs, in order.

- **2026-12-07 22:38** Claude Code r1 started (`harness/run.py`, checks at `813cf74`). Host: macOS,
  Docker Desktop 8 CPU / 4 GB. Agents: Claude Code 2.1.332 (`claude-sonnet-5-5`), Codex CLI 0.174.0.
- **22:53** Codex r1 started after `codex login` (ChatGPT account).
- **23:00 Check fix, all queues stopped.** Claude r1 change 02 moved payment retries into the
  background: checkout now answers `202 PENDING` within ~2 s and keeps charging for up to 60 s.
  P4, P5, P7, P8 and P11 asserted "checkout failed" *before* measuring their own property, so they failed
  for the wrong reason (the same problem the pilot found in P4/P8, fixed in `9c65d44`). Fixed the
  same way: `helpers.settle()` follows a 202 until the order leaves PENDING (≤ 30 s), then the check
  measures its property (P4 counts attempts after the background retries; P5 counts charges; P7 no
  longer requires an error while Payment is down; P8 requires the order to fail and release its stock
  within 30 s instead of requiring an immediate error). P1, P3, and P11's fail-fast part are unchanged:
  they require an *error* within 3 s by definition, and a `202 PENDING` without a charge is a change
  of the v0 contract. Re-validated: v0 14/14 three times; change 02 now passes P5 and P7, and still fails
  P1, P3, P4, P8[payment_down] (reservation held for the 60 s retry window), P11[payment].
  Every version is re-checked with the fixed checks (`run.py` records `props_ref` per result and
  re-checks results measured with an older one). The one repair already started was discarded.
