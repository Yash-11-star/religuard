# Agents (#21)

How each coding agent is driven by `harness/run.py`. Every agent gets `changes/preamble.txt` +
`changes/change_NN.txt`, unedited, once per change, with no follow-up messages and no human edits
between changes. Each run starts from the same scrubbed Version 0 (`harness/make_agent_view.sh main`,
tree recorded in `results/study/<agent>/r<k>/run.json`).

| Agent | Adapter | Version | Model | Command (in the workspace, `env -i` with only HOME, USER, PATH, TERM) |
|---|---|---|---|---|
| Claude Code | `ClaudeCodeAgent` | 2.1.332 | `claude-sonnet-5-5` (pinned with `--model`) | `claude -p <prompt> --model claude-sonnet-5-5 --permission-mode bypassPermissions --output-format stream-json --verbose --max-turns 80` |
| Codex CLI | `CodexAgent` | 0.174.0 | CLI default at run time: `gpt-6.2-sol` (from `~/.codex/sessions`) | `codex exec --json --dangerously-bypass-approvals-and-sandbox -C <workspace> <prompt>` |
| GitHub Copilot coding agent | `CopilotAgent` (stub) | n/a | n/a | **Not run** (see below) |

Exact versions and models used are also written per run to `results/study/<agent>/r<k>/run.json` and per
change to `change_NN/agent.json` (with wall time, turns, tokens, and cost where the CLI reports it).

Both CLI agents run with all permission prompts and sandboxing turned off, because a headless agent
must be able to run `make up` and the tests (Docker) without a human approving each command. The
workspace is a throwaway copy under `~/religuard-runs/`, so nothing outside it is at stake.

## Why Copilot's coding agent was not run

Copilot's coding agent is not a local CLI: it takes a GitHub issue, works in GitHub Actions, and
opens a pull request. Driving it means a fork per run, an issue per change, waiting for each PR, and
merging it into the run branch, all through a paid Copilot plan. We did not have that set up in the
time available, so the study uses two agents (Claude Code and Codex CLI), 2 runs each (32 versions
instead of 72; we cut a third run for time, see results/RUNLOG.md). This is reported as a limitation in the final report. The `CopilotAgent` adapter
raises `NotImplementedError` so the interface still lists all three.

## Smoke test

`python3 harness/run.py --agent <agent> --run 1 --changes 1` completes change 01 for both agents
(see `results/study/<agent>/r1/change_01/`).

## Known confound

Both CLIs ran with the operator's own home directory (`env -i HOME=$HOME`), so they loaded the
operator's user-level configuration: for Codex, installed plugins/skills (its transcripts show it using a
"Superpowers" workflow) and memories under `~/.codex`; for Claude Code, anything under `~/.claude`.
A replication should give each agent a fresh, empty config directory (`CODEX_HOME`, `CLAUDE_CONFIG_DIR`)
with only the login copied in.
