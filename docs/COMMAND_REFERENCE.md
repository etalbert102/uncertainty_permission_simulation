# Command Reference

Run commands from the repository root after installing the package. The CLI is study-specific; commands expect the matching configuration type shown below.

| Command | Purpose | Example input |
| --- | --- | --- |
| `trace` | Run the small deterministic fixtures and write their validation bundle | `experiments/configs/smoke_v1.yaml` |
| `cohort` | Run the five-case stochastic smoke cohort | `experiments/configs/stochastic_smoke_v1.yaml` |
| `validate` | Validate a confirmatory-style experiment without running it | `experiments/configs/confirmatory_v1.yaml` |
| `pilot` | Execute the development-only pilot and reporting rehearsal | `experiments/configs/pilot_v1.yaml` |
| `worked-trace` | Render the prespecified Robodebt worked trace | `data/scenarios/worked_trace_spec_v1.yaml` |
| `run` | Generate append-only attempts for a frozen experiment | `experiments/configs/confirmatory_v1.yaml` |
| `resume` | Generate missing attempts, with `--extension` only when the frozen precision rule authorizes it | `experiments/configs/confirmatory_v1.yaml` |
| `reconcile` | Check the expected attempt inventory and write the run index and reconciliation | `experiments/configs/confirmatory_v1.yaml` |
| `analyze` | Recompute the analysis from reconciled attempt files | `experiments/configs/confirmatory_v1.yaml` |
| `verify-freeze` | Require exact frozen files, commit history, and execution environment | `docs/FREEZE_MANIFEST.json` |

For example:

```bash
PYTHONPATH=src ./.venv/bin/python -m uncertainty_permission_simulation.cli trace experiments/configs/smoke_v1.yaml
PYTHONPATH=src ./.venv/bin/python -m uncertainty_permission_simulation.cli cohort experiments/configs/stochastic_smoke_v1.yaml
PYTHONPATH=src ./.venv/bin/python -m uncertainty_permission_simulation.cli validate experiments/configs/confirmatory_v1.yaml
```

`trace`, `cohort`, `pilot`, and `worked-trace` write artifacts at paths declared by their inputs. `run` writes ignored per-attempt files; `reconcile` and `analyze` may rewrite committed compact artifacts and should reproduce their existing bytes. `create-freeze` and `negative-controls` are maintainer operations tied to the scientific-freeze procedure rather than ordinary reader commands.

The two experiment filenames retain their original stable paths (`confirmatory_v1.yaml` and `sensitivity_information_latency_v1.yaml`). Their internal `config_id` values identify the later frozen revisions used for the reported results.
