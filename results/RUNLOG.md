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
- **2026-12-07 23:36 – 2026-12-08 00:34** The host went to sleep during Claude r1 change 04 (agent
  wall time 585 s by the monotonic clock, 46 min by the log). Processes were paused, not killed;
  no data lost. From 00:35, `caffeinate -ims` keeps the host awake for the rest of the study.
  Agent wall times in `agent.json` exclude sleep.
- **2026-12-08 01:35 Study cut to 2 runs per agent** (32 versions instead of 48). Checking a version
  takes ~10 min (agents' own test suites grow to ~3 min, plus the property suite and re-runs) and
  an agent change 2–9 min, so 3 runs + repairs would have needed ~16 more hours of serial machine time
  (all stacks share host ports, so nothing runs in parallel). Runs 1–2 per agent keep run-to-run
  variance; the report states the reduction.
- **2026-12-08 02:40 Repair-loop bug (fixed after Claude r1 change 02).** When a repair attempt fixed
  every property but one of the agent's *own* tests failed, the next attempt's prompt listed no
  failures (the feedback only covered properties). In Claude r1 change 02 [baseline], attempt 1 fixed
  all five properties and only `test_payment_503s_are_not_retried_without_opt_in` failed; attempt 2 got
  an empty prompt, changed nothing, and the re-check passed (the test is flaky). We report that unit as
  "all targets fixed on attempt 1, accepted on attempt 2 without changes". `repair.py` now sends the
  failing own-test output in this case, identically in both conditions.
- **2026-12-08 02:35 Deadline.** The submission deadline left no time for run 2: the study is one run per
  agent (16 versions); repairs cover the versions that introduced regressions by 03:30.

## 2026-12-08 03:17 — data cutoff
Study complete (1 run per agent, 8/8 changes each). Repair queue stopped after Codex change 02 (both conditions).
A Claude Code change-08 baseline repair had started and was killed mid-attempt; its partial output was deleted and
is not counted. Change 08 (Claude Code, P2) and Codex change 06 were not repaired for lack of time.
