# From Incomplete Evidence to Automated Action

This repository accompanies Eli Talbert's paper *From Incomplete Evidence to Automated Action: Robust Permission, Review Capacity, and Robodebt*. The paper asks what an automated workflow may do when the evidence supporting a decision becomes less informative.

The central proposal is **robust permission**: weaker evidence should not newly enable an exact progression action unless independent support for that action survives every admissible refinement. A review gate is protective only when the workflow withholds automatic action, an authorized reviewer can decide in time, and the executing system rechecks support before acting.

## Main Findings

- The documented Robodebt averaging rule fails the study's robust-permission test at the rule level because the same annual income total can correspond to fortnightly patterns that do not support the same debt action.
- Across 108 designed simulation families, a review queue missed its 14-day window in 4–88% of initiated cases, with a mean of 0.476.
- A fail-open timeout converted every queue miss into progression. Of all initiated cases, 0.105 had sufficient evidence but lacked timely authorization, while 0.372 lacked both evidence and authorization.
- Agency-assisted information-first handling reduced unresolved non-progression by 0.594 relative to conservative holding, while adding interaction and agency-work events.

These quantities describe the declared simulation grid. They are not estimates of historical Robodebt rates, legal validity, monetary correctness, population effects, or overall policy value.

## Read the Paper

- [Submission manuscript](docs/Talbert_From_Incomplete_Evidence_to_Automated_Action.docx)
- [Markdown manuscript](docs/ARTICLE_MANUSCRIPT.md)
- [Optional technical appendix](docs/ARTICLE_SUPPLEMENTARY_MATERIAL.md)

## Reproduce and Verify

Create the development environment from the repository root:

```bash
python3 -m venv .venv
./.venv/bin/python -m pip install -e '.[dev]'
```

Verify the active freeze, stored runs, analyses, and test suite:

```bash
PYTHONPATH=src ./.venv/bin/python -m uncertainty_permission_simulation.cli verify-freeze docs/FREEZE_MANIFEST.json
./.venv/bin/python scripts/verify_repo.py --release
```

The second command verifies the plan and source contracts, active and historical freezes, confirmatory and sensitivity result chains, negative controls, and all automated tests. Existing append-only run outputs are checked rather than regenerated.

## Evidence and Method

- [Evidence packet](docs/EVIDENCE_PACKET.md): claim boundaries, freeze identities, run hashes, headline results, and reproduction commands.
- [Formal model](docs/FORMAL_MODEL.md): evidence refinement, robust permission, review, contestability, and restoration.
- [Process red-team protocol](docs/PROCESS_RED_TEAM_PROTOCOL.md): the five-step diagnostic and its application levels.
- [Robodebt application](docs/ROBODEBT_CASE_STUDY.md): dated process mapping, source crosswalk, and inference limits.
- [Design freeze](docs/PREREGISTRATION.md): policies, scenarios, estimands, controls, and analysis rules fixed before the relevant runs.
- [Source manifest](data/sources/robodebt/source_manifest.yaml): citation-level ownership of historical and legal claims.

The simulation kernel is case-neutral. Robodebt supplies a documented application adapter; it does not define engine behavior or provide unsupported historical parameter values. Synthetic scenario overlays own the numerical assumptions absent from the historical record.

## Repository Structure

```text
data/                 Source profiles, model contracts, and validation traces
docs/                 Manuscript, specifications, evidence, and freeze records
experiments/          Confirmatory and sensitivity configurations
outputs/              Reconciled run indices and analysis receipts
reporting/            Deterministic exhibit builders and Word export
scripts/              Plan, source, freeze, and release verification
src/                  Simulation and formal-evaluation implementation
tests/                Unit and integration tests
```

## Frozen Design Record

The planning validators preserve several pre-execution statements as historical freeze assertions: “the plan is execution-ready” does not mean the study is complete; “no confirmatory run has been generated or inspected”; and “development-only pilot.” The research and submission package are now complete. Smoke and pilot artifacts remain implementation QA, not a substantive, empirical, or historical result.
