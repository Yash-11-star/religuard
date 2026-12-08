#!/usr/bin/env bash
# Replay archived changes against one fixed property-suite revision.
set -euo pipefail
root=$(cd "$(dirname "$0")/.." && pwd)
workspace=${1:?pass a new workspace directory under your home folder}
out=${2:?pass an absolute results directory}
[[ "$out" = /* ]] || { echo "Results directory must be absolute" >&2; exit 2; }
[[ ! -e "$out" ]] || { echo "Choose a new results directory" >&2; exit 2; }
pilot="$root/results/pilot/claude-code/run1"
"$root/harness/make_agent_view.sh" 7061ad2 "$workspace"
"$root/harness/check_version.sh" "$workspace" "$out/baseline_v0" v0
for step in 01 02; do
    git -C "$workspace" apply --check "$pilot/change_$step/diff.patch"
    git -C "$workspace" apply "$pilot/change_$step/diff.patch"
    "$root/harness/check_version.sh" "$workspace" "$out/change_$step" v0
done
python3 "$root/analysis/regressions.py" "$out/baseline_v0" "$out/change_01" "$out/change_02" > "$out/transitions.json"
