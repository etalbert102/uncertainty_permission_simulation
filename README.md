# From Incomplete Evidence to Automated Action

This repository accompanies Eli Talbert's paper *From Incomplete Evidence to Automated Action: Robust Permission, Review Capacity, and Robodebt*. It contains the manuscript, formal specification, documented Robodebt mapping, simulation code, compact results, and verification records.

The central proposal is **robust permission**: weaker evidence should not newly enable an exact progression action unless independent support for that action survives every admissible refinement. A review gate is protective only when the workflow withholds automatic action, an authorized reviewer can decide in time, and the executing system rechecks support before acting.

## Main findings

- The documented Robodebt averaging rule fails the study's robust-permission test at the rule level because the same annual income total can correspond to fortnightly patterns that do not support the same debt action.
- Across 108 designed simulation families, a review queue missed its 14-day window in 4–88% of initiated cases, with a mean of 0.476.
- A fail-open timeout converted every queue miss into progression. Of all initiated cases, 0.105 had sufficient evidence but lacked timely authorization, while 0.372 lacked both evidence and authorization.
- Agency-assisted information-first handling reduced unresolved non-progression by 0.594 relative to conservative holding, while adding interaction and agency-work events.

These quantities describe the declared simulation grid. They are not estimates of historical Robodebt rates, legal validity, monetary correctness, population effects, or overall policy value.

## Start here

- [Submission manuscript](docs/Talbert_From_Incomplete_Evidence_to_Automated_Action.docx)
- [Submission PDF](docs/Talbert_From_Incomplete_Evidence_to_Automated_Action.pdf)
- [Markdown manuscript](docs/ARTICLE_MANUSCRIPT.md)
- [Evidence packet](docs/EVIDENCE_PACKET.md)
- [Email-submission packet](submission/README.md)
- [Five-minute quickstart](docs/QUICKSTART.md)
- [Command reference](docs/COMMAND_REFERENCE.md)
- [Optional technical appendix](docs/ARTICLE_SUPPLEMENTARY_MATERIAL.md)

## Install

Clone the complete history because the freeze is bound to earlier commits:

```bash
git clone https://github.com/etalbert102/uncertainty_permission_simulation.git
cd uncertainty_permission_simulation
python3 -m venv .venv
./.venv/bin/python -m pip install -e '.[dev]'
```

If you already made a shallow clone, run `git fetch --unshallow` before verification.

The installation above supports exploration, tests, and portable integrity verification on Python 3.11 or later. It does not recreate the exact execution environment recorded in the freeze.

## Verify the repository

There are three distinct verification levels.

### 1. Portable integrity check

```bash
./.venv/bin/python tools/verify_repository.py --run-gates
```

This checks the frozen file inventory and commit binding, historical attestations, negative controls, compact confirmatory and sensitivity result chains, plan and source validators, and all tests. It reports whether the current environment matches the recorded environment but does not require a match.

The compact check validates committed run indices, reconciliations, and analyses. It does not recreate or inspect the omitted per-attempt event files.

### 2. Exact environment check

The recorded execution environment is CPython 3.14.4 on macOS 26.5.2 ARM64 with the versions in `requirements-lock.txt`. On that platform, create the environment with the lock rather than the open dependency ranges:

```bash
python3.14 -m venv .venv
./.venv/bin/python -m pip install -r requirements-lock.txt
./.venv/bin/python -m pip install --no-deps -e .
./.venv/bin/python tools/verify_repository.py --strict-environment --run-gates
```

The original strict release command remains available:

```bash
./.venv/bin/python scripts/verify_repo.py --release
```

An exact-environment failure on Linux, Windows, Intel macOS, or another macOS release does not imply that the files or compact results changed. Use the portable check on those systems.

### 3. Regenerate the simulation results

The public repository omits 32,400 append-only attempt files. Regenerate the two suites and rebuild their analyses with:

```bash
PYTHONPATH=src ./.venv/bin/python -m uncertainty_permission_simulation.cli run experiments/configs/confirmatory_v1.yaml
PYTHONPATH=src ./.venv/bin/python -m uncertainty_permission_simulation.cli reconcile experiments/configs/confirmatory_v1.yaml
PYTHONPATH=src ./.venv/bin/python -m uncertainty_permission_simulation.cli analyze experiments/configs/confirmatory_v1.yaml

PYTHONPATH=src ./.venv/bin/python -m uncertainty_permission_simulation.cli run experiments/configs/sensitivity_information_latency_v1.yaml
PYTHONPATH=src ./.venv/bin/python -m uncertainty_permission_simulation.cli reconcile experiments/configs/sensitivity_information_latency_v1.yaml
PYTHONPATH=src ./.venv/bin/python -m uncertainty_permission_simulation.cli analyze experiments/configs/sensitivity_information_latency_v1.yaml
```

On the recorded machine, each suite took about 11 minutes and produced about 127 MB of attempt JSON. Hardware and filesystem performance will change those figures. The attempt files are ignored by Git; regenerated compact artifacts should remain byte-identical.

## Evidence and method

- [Formal model](docs/FORMAL_MODEL.md): evidence refinement, robust permission, review, contestability, and restoration.
- [Process red-team protocol](docs/PROCESS_RED_TEAM_PROTOCOL.md): the five-step diagnostic and its application levels.
- [Robodebt application](docs/ROBODEBT_CASE_STUDY.md): dated process mapping, source crosswalk, and inference limits.
- [Design freeze](docs/PREREGISTRATION.md): policies, scenarios, estimands, controls, and analysis rules fixed before the relevant runs.
- [Source manifest](data/sources/robodebt/source_manifest.yaml): citation-level ownership of historical and legal claims.
- [Document-status guide](docs/DOCUMENT_STATUS.md): current records versus status language preserved inside historical freeze inputs.

The simulation kernel is case-neutral, but the repository is a study-specific research artifact rather than a plugin framework. Robodebt supplies the included application adapter, and repository-level builders, freeze controls, and worked traces are tailored to this study. See [Adapting the model](docs/ADAPTING_THE_MODEL.md) before attempting another application.

## Repository structure

```text
data/                 Source profiles, model contracts, and validation traces
docs/                 Manuscript, specifications, evidence, and freeze records
examples/             Small explanatory runs outside the scientific freeze
experiments/          Confirmatory and sensitivity configurations
outputs/              Compact run indices, reconciliations, and analyses
reporting/            Deterministic exhibit builders and Word export
scripts/              Frozen study validators and strict release verification
src/                  Simulation and formal-evaluation implementation
submission/           Email text, author confirmations, and send checklist
tests/                Unit and integration tests
tools/                Public verification utilities outside the scientific freeze
```

## Reuse and citation

The repository is released under the [MIT License](LICENSE). Citation metadata are provided in [CITATION.cff](CITATION.cff). [Release v1.0.0](https://github.com/etalbert102/uncertainty_permission_simulation/releases/tag/v1.0.0) preserves the first public package; [release v1.0.1](https://github.com/etalbert102/uncertainty_permission_simulation/releases/tag/v1.0.1) preserves the initial submission package; [release v1.0.2](https://github.com/etalbert102/uncertainty_permission_simulation/releases/tag/v1.0.2) incorporates the final availability correction; [release v1.0.3](https://github.com/etalbert102/uncertainty_permission_simulation/releases/tag/v1.0.3) clarifies the method's practical use and consolidates repeated scope qualifications; [release v1.0.4](https://github.com/etalbert102/uncertainty_permission_simulation/releases/tag/v1.0.4) corrects the spacing below Table 2 without changing the manuscript text or analysis.

## Historical status language

The planning gates preserve three pre-execution statements as historical freeze assertions: “the plan is execution-ready” does not mean the study is complete; “no confirmatory run has been generated or inspected”; and “development-only pilot.” The latter two describe the state before confirmatory execution. Smoke and pilot artifacts were implementation QA, not a substantive, empirical, or historical result. The active study and submission package are complete; [the evidence packet](docs/EVIDENCE_PACKET.md) records the current state.
