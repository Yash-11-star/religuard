# Final report and reproduction

The final course submission is built from `main.tex` in this directory using the ACM two-column class.

```sh
cd report/final
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

## Experiments

The repository root README describes the checkout services and Docker setup. From the root, initialize Python with `make venv`. The stack uses fixed local ports, so run one evaluation at a time. With Colima, place the external workspace inside the host directory shared with the VM. Start with unused workspace and output directories.

```sh
harness/replay_pilot.sh ../replay-workspace "$PWD/results/raw/pilot-replay"
python3 harness/replay_repairs.py ../replay-workspace results/raw/reference-repairs
```

The first command loads the recorded pilot baseline and applies both archived agent patches in order. It measures each version using the same corrected property suite from tag `v0`. The second command evaluates two reference repairs against the unchanged agent-visible tests and hidden suite. It restores the replay workspace's source at the end.

Historical data are in `results/v0`, `results/mutants`, and `results/pilot`. New evaluation records are in `results/final`. A replay is a measurement of an archived implementation. It does not count as an independent coding-agent run. The reference repairs test two deliberately chosen interventions. They do not compare the performance of agents given the two feedback formats.

To repeat the measurement of the two stored Codex patches:

```sh
harness/replay_codex.sh ../codex-replay-workspace "$PWD/results/raw/codex-replay"
```

The Codex trial directories retain the exact prompts, agent patches, and
recorded usage. The paired repair used two separate copies of the same archive
tree. To reconstruct either repair, first run the archived pilot replay, then
apply that condition's `agent.patch` to a fresh copy of the resulting change 02
tree. Run `harness/check_version.sh` against each copy with the `v0` suite.
Compare the outputs using `analysis/repair_outcomes.py`.

The experiment used the CLI version recorded in
`results/final/codex-trajectory/cli-version.txt`. The four agent calls used the
account-default model with `--ignore-user-config --ephemeral --sandbox
workspace-write --json`. The original prompts contain the exact text passed
to each call. Running the same prompts again is a new trial, so a new patch
may differ from the archived patch.

To regenerate the report's Codex and repair tables from the recorded results:

```sh
python3 analysis/final_tables.py > report/final/measured_tables.tex
```

To verify the checked-in patch files against the study metadata:

```sh
python3 - <<'PY'
import hashlib
import json
from pathlib import Path
root = Path("results/final")
files = json.loads((root / "protocol.json").read_text())["patch_sha256"]
for name, expected in files.items():
    actual = hashlib.sha256((root / name).read_bytes()).hexdigest()
    if actual != expected:
        raise SystemExit(f"Digest mismatch: {name}")
print("Patch digests match.")
PY
```
