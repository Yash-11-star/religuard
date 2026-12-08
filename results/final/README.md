# Final evaluation records

- `pilot-replay/` re-evaluates the recorded Claude Code patches with the same corrected suite across baseline, Notification, and Payment retries.
- `codex-trajectory/` contains inputs, patches, and usage for the new Codex CLI run. `codex-replay/` contains its external measurements.
- `codex-repairs/` contains two Codex CLI repairs from the same change 02 tree, one given raw failure output and one given structured evidence.
- `reference-repairs/` compares two controlled interventions. These are hand-authored candidates, separate from the agent comparison.
- `protocol.json` records starting trees, the suite revision, and patch digests.

Each evaluated version has a service-test log and a property summary. When a separate checkout functional suite exists, its log is `checkout-functional.txt`. The raw measurement file records first attempts. Failed property cases are rerun once and have separate measurement files and service logs. See the [reproduction instructions](../../report/final/README.md).
