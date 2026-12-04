# Execution Ledger

This ledger is the canonical slice-status record. Update it at the end of every slice and whenever a stop condition changes status.

## Slice Status

| Slice | Status | Commit | Verification | Residual risk |
| --- | --- | --- | --- | --- |
| 0. Source, construct, and claim contract | complete; external-reader and formal comprehensibility gates retired by project-lead decisions | `9cf836c`; amended 2026-11-01 and 2026-11-11 | automated Slice 0 and plan gates pass from declared environment | protocol examples remain internal QA; no human-review return is required |
| 1. Case-neutral dynamic vertical slice | complete | `93e2da6` | 27 tests; 726-record closed bundle; three stored validation receipts match; both artifact hashes repeat | Slice 2 retained the exact artifact hashes and validated stochastic extension without weakening this contract |
| 2. Stochastic engine and validation | complete | `d541d03` closeout; `fa6dfc4` semantic audit | 148 tests; five exact stochastic traces; stored replay/application/queue receipts; analytical and independent-reference checks; all prior gates pass | implementation validation only; monetary and unmodeled harms remain outside the declared consequence vector; no pilot or substantive result exists |
| 3. Experiment pilot and freeze candidate | complete; ready for Slice 4 freeze work | `e8905fa`; gate amended 2026-11-01 and 2026-11-11 | pilot, Slice 0/plan/Slice 3 gates, executable worked trace and example/reference materials | no formal post-Slice-5 review; semantic findings still require a new freeze and rerun |
| 4. Confirmatory freeze | complete; Freeze 3 active | checkpoint `dc96716`; manifest `47170f8c…c6b` | clean-commit 79-file inventory; prior 77-file freeze attested blob-by-blob; five-control receipt and all 182 tests verify | any frozen-file, inventory, or environment drift blocks execution and requires an explicit new freeze |
| 5. Confirmatory execution and analysis | complete; Freeze 3 core and sensitivity reconciled and analyzed | core analysis `b3c2fde…112`; sensitivity analysis `210b211…5f4` | 32,400/32,400 attempts; 2,592,000 routing/action comparisons with zero mismatches; result-bearing fields exactly match the prior corrected runs | no formal comprehensibility review is due; narrative claims must retain the frozen model and case-study boundaries |
| 6. Evidence packet and 10,000-word article | local submission package complete; integrated article is standalone and the technical appendix is optional | `669aff5` evidence packet; `96f7618` release-gate repair; manuscript package `a366b6a`; source-audit commit `27e6076`; later receipts recorded below | conservative source count 9,889 words before references; plan, Slice 0, Slice 3, 182-test, and release-gate checks pass | public repository activation and final link confirmation remain intentionally under project-lead control |

## Slice 0 Closeout Receipt

Status: automated implementation closeout complete; independent-reader acceptance remains an external pre-freeze gate

### Files changed or added

- Source grounding: `data/sources/robodebt/source_manifest.yaml`, `r_oci_early.yaml`, `r_oci_enhanced.yaml`, and `docs/ROBODEBT_CASE_STUDY.md`.
- Research controls: `docs/LITERATURE_AND_ORIGINALITY_MAP.md`, `docs/CONTINUITY_AND_CLAIM_BOUNDARY.md`, `docs/PREREGISTRATION.md`, `docs/WORKED_TRACE_SELECTION.md`, and `data/scenarios/worked_trace_spec_v1.yaml`.
- Execution controls: `docs/EXECUTION_LEDGER.md`, `docs/DEFERRED.md`, `scripts/validate_slice0.py`, `scripts/build_cold_reader_bundle.py`, and `docs/COLD_READER_DISTRIBUTION.md`.
- Reconciled boundaries: `README.md`, `AGENTS.md`, `docs/STUDY_PLAN.md`, `docs/CONFIGURATION_COMPILATION.md`, and `docs/PROCESS_RED_TEAM_PROTOCOL.md`.
- Previously completed Slice 0 specifications retained: formal model, P0 fixture, schema manifest, article outline, blinded packets, withheld profiles, and QA receipt.

### Source additions and provenance

- Royal Commission report/recommendation anchors.
- Royal Commission Deloitte OCI process-map nodes.
- Commonwealth Ombudsman 2017 and 2019 report anchors.
- Commonwealth Ombudsman 2023 income-apportionment terminology boundary.
- Services Australia Robodebt and 2025–27 automation/AI context.

The repository records authoritative URLs and citation-level locators but does not vendor remote PDF bytes. `content_hash: null` is explicit in the source manifest; the later freeze manifest must either record retrieved bytes or document why authoritative remote identifiers remain the source identity.

### Commands and results

| Command | Result |
| --- | --- |
| `python3 scripts/validate_plan.py` | pass: 8 slices, 3 primary hypotheses, 5 policies, 39 completion questions, 9 deferred items, 10,000-word ceiling |
| `python3 scripts/validate_slice0.py` | pass: 10 sources, 10 claims, 2 profiles, 5 YAML files, 93 closed diagnostics; configuration inventory, generic kernel boundary, compilation ownership, overlay binding, and temporal-bundle checks blocking |
| `python3 -m py_compile scripts/validate_slice0.py scripts/build_cold_reader_bundle.py` | pass |
| In-memory configuration-gate mutation audit | pass: rejected case-specific `DEBT_RAISED`, missing `CompiledConfiguration`, loose `Scenario.policy_refs`, and `SimulationCase.latent_income` |
| `python3 scripts/build_cold_reader_bundle.py --reader-id CR-001 --output outputs/cold_reader/CR-001.zip` | pass; archive SHA-256 `52981e5faa95ec62b137f8720c73a56b22eec350ae2cacb7d7c9d248d4762fae` |
| `python3 scripts/build_cold_reader_bundle.py --reader-id CR-002 --output outputs/cold_reader/CR-002.zip` | pass; archive SHA-256 `3b60fff959084f812b929aee914a3b0f44313e2d123993a793d60b05375764d3` |
| Zip allowlist and manifest inspection | pass: only protocol, P0 packet, transfer packet, blank receipt, instructions, and hash manifest |
| Markdown fence, trailing-whitespace, and local-link checks | pass |

Current candidate hashes after the flexible-kernel plan revision:

- source manifest: `fff48f4a818f29cd7ea5e7168c877c6697cd287a0714c2147b436814c2d87500`
- early profile: `248211b2b87c4372fc1eda307c4e6a81d9deb29b5b3d40e143490a24e17e720a`
- enhanced profile: `c9e2df36c3b37e134f6a98889b28cf15abc291253a0b0ee525519230e7fd14e1`
- case-study rendering: `72f91b2c13a012bfdc433c4dca6b2cdd9cf1ea99200850f53cad71e30f465b08`
- formal model: `4326b4e97046a71a7605442bfcaa5b2f662c5aa4f1f4242a6dd4259d0da0d0e5`
- P0 fixture: `ef9d0b8c6593e35e68b0089538bcc5503e107a005c02087c6977dedbb2938992`
- protocol: `73fa13ad87fc98eba57fbdd34be7831bea62faa38e96fe26450a7d754e621274`
- schema manifest: `e5de5c8ac638dc99adbecaa287affadf367ae24211452c4db093c9ef003b493e`
- worked-trace specification: `279d3888856f434a12a6be950cbff7b19d5745054aa5a3ead2bb59a5a2fd05a2`
- worked-trace selection rule: `4122731dbea9b3d64ba448445f43dee7e6af4c82c839f144db6f08a0eb304c92`
- study plan: `076c1092741c3da82025167a431f847187cde39cb6ab12751d7052f77626467d`
- preregistration skeleton: `d9c88cc777966e5b8d8cc8615cfe4bcf19d41d88d3a488550276cff0f8994510`
- configuration compilation contract: `208c5e0dbb66e8f70dc300c7cc373a7206e5863928eb56c07f3f3b93ada30b6d`
- Slice 0 validator: `12f656690bab510bfb03f63e7028aee224b2483794f288a530ed960da3c7d6e3`
- plan validator: `66a345f418d9d2229885dfd91fac99847f05fbb68b6e573ea98ca45f56acdd95`
- plan completion receipt: `e1423b9e979c8a151c2d27048d58801c8e34a05d4898ef8e0f560516ff234379`

### Golden traces or comparisons

- P0 expected profile exists but remains an oracle projection until Slice 1.
- Transfer-canary expected profile exists but remains a withheld oracle.
- Robodebt worked trace is prespecified as `RB-WORKED-TRACE-001`; executable output does not yet exist.

### Residual risks

- Independent cold-reader artifact QA cannot be self-certified by the drafting agent.
- The closed kernel/profile/adapter/overlay compilation boundary is now structurally specified and blocking in Slice 0, but it is not executable until Slice 1 creates the models and compiler.
- Source-profile implementation may expose schema gaps in Slice 1/2.
- Literature map is a structured scoping review, not a systematic review.
- Remote authoritative PDFs are referenced by official URL and locator but are not vendored or byte-hashed; the confirmatory freeze must either archive retrieved bytes or record a deliberate remote-identity rule.

### Gates promoted

The source/profile consistency, configuration-contract inventory, generic event/case boundary, compilation ownership, overlay-slot binding, mixed-precision temporal scope, blinded-packet leakage, YAML uniqueness, required-file, Markdown, and P0/Robodebt-boundary checks are blocking in `scripts/validate_slice0.py`. They are sufficient to enter Slice 1. Independent reader QA remains blocking for protocol `1.0` and Slice 4 confirmatory freeze. Protocol classification semantics remain pre-freeze candidate version `0.2`.

### Pre-Slice-1 architecture amendment — 2026-10-31

- Added closed records for temporal scopes, policy profiles, immutable source fixtures, application bindings and mappings, scenario overlays, parameter-binding receipts, compiled configurations, and generic case attributes.
- Replaced debt-, recovery-, customer-, and income-specific core event or case fields with generic event families and semantic case attributes; application-specific outcomes remain typed actions.
- Made scenarios and runs consume compiled configurations rather than loose policy references.
- Separated process capability ownership from active policy behavior and prohibited policies from creating undeclared topology.
- Defined deterministic precedence: documented values cannot be overwritten, unsupported source values are non-executable, overlays fill declared unbound slots only, and every runtime slot has exactly one owner.
- Added mixed-precision temporal-bundle support so the enhanced profile does not acquire a fictitious common activation date.
- Added isomorphic-vocabulary and non-isomorphic-topology canaries to the Slice 1 gate.
- Promoted these requirements from prose checks to structural validation. No simulation, pilot, or confirmatory result was inspected.

### Flexible-kernel plan revision — 2026-10-31

- Reclassified Robodebt as a thin source-grounded application adapter rather than an engine dependency.
- Required canonical synthetic profiles before institutional adapters.
- Separated unsupported historical fields from executable stylized scenario overlays.
- Added domain-renaming, adapter-swap, case-removal, and unsupported-default rejection gates.
- Moved independent reader QA from the Slice 1 entry path to the pre-freeze path; its evidentiary requirement is unchanged.
- No case, simulation, pilot, or confirmatory result was inspected in making this revision.

### Plan-completeness audit — 2026-10-31

- Added a uniform slice file/mutation contract, explicit forbidden work, executable verification commands, done conditions, failure diagnostics, and measured runtime/escalation budgets for Slices 0–7.
- Removed a stale case-specific `latent income` field from the generic kernel case contract and synchronized the CLI surface with planned reconciliation and evidence-packet commands.
- Registered invitation verification and authoritative-source byte identity as owned pre-freeze dependencies rather than leaving them as prose reminders.
- Added `docs/PLAN_COMPLETION_RECEIPT.md` and `scripts/validate_plan.py`. The validator checks eight slice contracts, three primary hypotheses, five policies, 39 completion questions, nine deferred items, and the 10,000-word budget.
- Registered the untracked repository baseline and environment receipt as `D-009`; it blocks Slice 1 mutation but does not make the study plan incomplete.
- Verification command: `python3 scripts/validate_plan.py`.
- Planning is execution-ready only; Slices 1–6 and all empirical outputs remain unexecuted.

### Baseline pre-commit review — 2026-10-31

- Candidate scope: 41 repository-owned files comprising research specifications, source/application fixtures, validators, package metadata, package placeholder, and directory placeholders. Generated cold-reader ZIPs, `.venv`, bytecode, caches, and editable-install metadata remain ignored.
- Safety review: no symlinks, unexpected binary candidates, private-key headers, common access-key/token forms, or credential assignments were found in the candidate set. No user-specific absolute path is stored in a committed artifact.
- Environment: CPython `3.14.4`; `macOS-26.5.2-arm64-arm-64bit-Mach-O`; local editable package `uncertainty-permission-simulation==0.1.0`.
- Installed dependencies: `numpy==2.5.4`, `orjson==3.13.0`, `pydantic==2.14.2`, `pydantic_core==2.50.2`, `PyYAML==6.0.3`, `pytest==9.2.0`, `annotated-types==0.8.0`, `iniconfig==2.3.1`, `packaging==26.3`, `pluggy==1.7.0`, `Pygments==2.21.0`, `typing_extensions==4.16.0`, and `typing-inspection==0.4.4`.
- Fresh-environment regression: `./.venv/bin/python scripts/validate_plan.py`, `./.venv/bin/python scripts/validate_slice0.py`, and Python compilation all pass. The environment rehearsal exposed and fixed an overbroad Markdown scan that had entered `.venv`; repository Markdown validation now excludes `.git`, `.venv`, `build`, and `dist`.
- There are no simulator tests yet because Slice 1 has not begun; this receipt certifies the plan/source baseline only.

### Commit receipt

The reviewed 41-file Slice 0 baseline is commit `9cf836cb15edba29235abc60b4f754d311343fe3` (`Establish simulation study baseline`). The repository-local author name is `Eli`; the pre-existing configured email was retained. This follow-up ledger update closes `D-009` and records the immutable baseline SHA. Independent reader receipts remain a separate mandatory pre-freeze dependency.

## Slice 1 Closeout Receipt

Status: complete

Checkpoint commit: `33aaa0916578a8a5ce692993025a26e36e9296ec` (`Begin Slice 1 deterministic vertical slice`)

Stored-record checkpoint commit: `f27921764526dd13612fd34e11610cf4434a6ed8` (`Materialize Slice 1 stored record bundle`)

Executable-rule checkpoint commit: `0bb87c2b9431512e1df43d2508825e1ad7912b9e` (`Close executable rule registry`)

Typed-reference checkpoint commit: `b880f45cb031e41f5f39490febf37e95ad1c8c60` (`Enforce typed reference targets`)

Complete reference-closure commit: `c016e516479d60d757e74196c0efe281962a7e50` (`Complete typed reference closure`)

Stored-validation-receipt completion commit: `93e2da62f5d4f4a003846c152fa4dd7811d7b38d` (`Close Slice 1 with stored validation receipts`)

### Implemented

- Manifest-driven Pydantic inventory for all declared payload kinds, strict record metadata/envelopes, schema identity, source-basis and provenance checks, canonical hashing, set-order normalization, and binary-float rejection.
- Deterministic configuration compilation with process/policy capability separation, documented-value protection, unsupported-slot handling, one receipt per runtime slot, and zero-unresolved-slot enforcement.
- Case-neutral event queue, stable priority ordering, causal-key collision rejection, microstep bound, U1/U2C/U2O deterministic behavior, trace-derived metrics, and P0 F0–F5/helper report rendering.
- Nine trace arms covering the seven required golden behaviors, the isomorphic vocabulary canary, non-isomorphic topology canary, and thin R-OCI-Early adapter smoke compilation.
- A canonical 726-record bundle containing compiled-configuration inputs, parameter receipts, trace specifications, nonempty typed representations, compatible-state support, per-event pre/post process states, events, total dispositions, traces, prespecified expected results, metrics, P0 assessments, diagnostics, the R-OCI-Early source fixture, and three validation receipts.
- Recursive reference resolution and cycle rejection, nine independent expected-versus-actual trace comparisons, and 18 P0 report-row links to stored assessments and diagnostics.
- A static 16-callable implementation registry with exact manifest inventory matching and per-implementation hashes bound to the complete code artifact; dynamic imports and narrative evaluation are absent.
- Exact rule validation for implementation kind/version, required and unknown parameters, parameter kinds and closed values, input roles/cardinalities/schema sets, and output schema. Nested set-semantics paths now canonicalize before rule-record hashing.
- A stored routing-rule signature with four typed parameters, four declared input roles, a matching output schema, and a top-level receipt linking its code-artifact and rule-record hashes.
- A complete manifest role matrix covers 254 reference-bearing payload fields through 178 shared roles or payload-local overrides. Twenty-four intentionally polymorphic roles are marked `any`; omission, stale roles, nested pseudo-paths, duplicate targets, and unknown target kinds fail manifest validation.
- The golden bundle exercises nine nonempty representation-to-field edges spanning both `Claim` and `UntypedField`, uses separate preserve/fallback transformation rules, stores three matching rule receipts, and records a reference-target receipt covering 4,240 typed and 51 polymorphic references.
- The isomorphic-vocabulary receipt stores expected and observed semantic projection, event order, metrics, and artifact-identity checks. The non-isomorphic-topology receipt stores the expected and observed stage order, event order, compiler identity, topology difference, and unresolved-slot result. The R-OCI-Early adapter receipt stores configuration and mapping identities, compiler identity, kernel case-identifier absence, exact binding slots and provenance, unresolved slots, and unsupported-default use.
- Receipt envelopes recompute exact deep equality from the stored expected and observed values; a producer cannot label a mismatch as a match. A mutation test changes one observed canary field and verifies that the stored receipt becomes `mismatch`.

### Verification

| Command | Result |
| --- | --- |
| `PYTHONPATH=src ./.venv/bin/python -m pytest -q` | pass: 27 tests, including missing role, malformed nested path, wrong local and global target kinds, nonempty union targets, rule mutations, receipt mutation, and cycle rejection |
| `PYTHONPATH=src ./.venv/bin/python -m uncertainty_permission_simulation.cli trace experiments/configs/smoke_v1.yaml` | pass: 9 trace arms |
| repeated smoke run | pass in 0.24 seconds; summary SHA-256 `b49ea5936727d23c3871a91555ba68d56d30f8f8c95a02e8c68ca9ae5210f739`; record bundle SHA-256 `29ec5616135d9e94a6d8e84dbdff3879fcc63dfbacadaa4e640258dab2912db8`; both identical across reruns |
| rule-registry hash closure | pass: 16 manifest declarations equal 16 static callables and every declared SHA-256 reproduces; registry artifact SHA-256 `2ca97cbecfcf511dd502da2e85ec0cd7b06fa83b43ad0423cd1fce1d2a5a9556` |
| `./.venv/bin/python scripts/validate_plan.py` | pass |
| `./.venv/bin/python scripts/validate_slice0.py` | pass: 10 sources, 10 claims, 2 profiles, 6 YAML files, 95 closed diagnostics |

### Closeout assessment

- The Slice 1 done condition is satisfied: all core expected results and all three architecture/application checks are stored, reference closed, deterministic, and gate checked.
- Slice 2 owns the stochastic engine, distributional validation, telemetry, and stochastic validation receipts. No stochastic or empirical result is claimed by this closeout.
- Independent cold-reader QA remains an external pre-freeze requirement and does not become satisfied through simulator self-tests.

## Slice 2 In-Progress Checkpoint

Status: keyed-random finite-cohort substrate implemented; Slice 2 not complete

Checkpoint commit: `3e43494903409af0793ba953f8dfe321f9b4dad4` (`Begin Slice 2 keyed stochastic substrate`)

### Scope and fact ownership

- This increment owns only shared exogenous stochastic facts: closed draw-family IDs, stable `(seed_id, case_id, event_family_id, draw_index)` identities, latent unit-interval values, finite-cohort construction, and replay telemetry.
- Policy-specific engagement mappings, event paths, queue behavior, evidence acquisition, deadlines, actions, and outcomes remain downstream consumers. This checkpoint does not encode those semantics early.
- Every executable value in the smoke run is synthetic or identified by the separately versioned stylized overlay ID. No historical parameter is inferred or calibrated.

### Implemented

- Added 13 closed draw families covering initiation, administrative access, notice and engagement traits, assistance/review/reassessment service, evidence retrieval, and deadline extension.
- Added SHA-256 keyed uniform draws derived directly from the seed and stable draw key. Draw request order, unrelated branch draws, and case input order cannot advance or shift another draw.
- Added strict key validation, open-interval decimal values, stable draw IDs and content hashes, draw caching/deduplication, and manifest-level rejection of duplicate draw-family IDs.
- Added a policy-neutral finite-cohort generator with deterministic case ordering, arrival times inside the declared initiation window, per-case draw hashes, family counters, duplicate-key telemetry, and a cohort artifact hash.
- Added `cohort` CLI execution and `experiments/configs/stochastic_smoke_v1.yaml`. Its generated artifact is explicitly labeled as a stochastic-substrate smoke output with no policy, queue, empirical, or historical outcome claim.

### Verification

| Command | Result |
| --- | --- |
| `PYTHONPATH=src ./.venv/bin/python -m pytest -q tests/unit/test_random_streams.py tests/unit/test_simulator.py` | pass: 24 focused replay, key-validation, manifest, divergent-branch, case-order, seed, overlay-provenance, cohort, and telemetry tests |
| `PYTHONPATH=src ./.venv/bin/python -m pytest -q` | pass: 51 tests in 0.29 seconds; all Slice 1 regressions retained |
| `PYTHONPATH=src ./.venv/bin/python -m uncertainty_permission_simulation.cli cohort experiments/configs/stochastic_smoke_v1.yaml` | pass: 5 cases, 65 unique keyed draws, zero duplicate keys; repeated artifact SHA-256 `f9f7b0faea380798d43a71c33e1450583f3818ffaf0913e738691987b0a026c4` |
| `PYTHONPATH=src ./.venv/bin/python -m uncertainty_permission_simulation.cli trace experiments/configs/smoke_v1.yaml` | pass: Slice 1 deterministic artifact unchanged |
| `./.venv/bin/python scripts/validate_plan.py` | pass |
| `./.venv/bin/python scripts/validate_slice0.py` | pass: 10 sources, 10 claims, 2 profiles, 7 YAML files, 95 closed diagnostics |

### Remaining after the keyed-random substrate checkpoint

- Implement U0, U1, U2C, U2O, and U3 mappings from shared exogenous traits to policy-specific engagement and events.
- Implement assistance, review, and reassessment resources and queue disciplines, then evidence, deadline, action, correction, censoring, and restoration behavior.
- Execute both R-OCI adapters only through compiled profiles and stylized overlays; add semantically equivalent synthetic/application comparisons.
- Add exact hand traces, limiting cases, analytical queue tolerances, a slower reference simulator, stored stochastic receipts, and run-level artifacts.
- Do not enter pilot scenario selection or treat this smoke artifact as a substantive simulation result.

## Slice 2 Policy and Engagement Checkpoint

Status: all five engagement-stage mappings implemented through compiled configurations; Slice 2 not complete

Checkpoint commit: `67880070bea0e346cdd20890415738e3ab476665` (`Add compiled policy engagement traces`)

### Scope and fact ownership

- The shared cohort continues to own exogenous case facts. Each policy consumes the same stable keyed draws and may diverge only through declared policy behavior and overlay-owned parameters.
- The compiler remains the execution boundary. Engagement execution rejects an uncompiled configuration, unresolved parameter slots, an overlay identity mismatch, receipt-value drift, or provenance drift.
- This checkpoint ends at review routing. It does not simulate queue service, review completion, final action, correction, restoration, or a historical outcome.

### Implemented

- Closed U0, U1, U2C, U2O, and U3 behavior ownership for imputation, evidence-status preservation, review scope, fail-open semantics, assistance, extensions, and proactive evidence retrieval.
- Added a stochastic process profile and stylized overlay bindings for notice and engagement probabilities, effort thresholds and bonuses, extension timing, evidence retrieval, and the already declared review inputs.
- Mapped each shared case into deterministic, case-neutral engagement traces with stable causal keys for notice, access, response, evidence, representation, retrieval, and review-routing events.
- Preserved adequate evidence as period-specific evidence; restricted imputation labels to imputed representations; routed U2C and U2O through review for every progressing case and U3 through review only while unresolved.
- Added separate, non-composite counts and rates for notice failure, response, adequate response evidence, assistance, extension, retrieval, and review routing.
- Expanded the smoke CLI to compile and execute each policy, emit configuration identities and per-policy telemetry, and state the artifact's engagement-only claim limit.
- Updated the README results-boundary gate to recognize the implemented engineering simulator while still requiring explicit no-pilot, no-confirmatory-result, and non-empirical claim limits.

### Verification

| Command | Result |
| --- | --- |
| `PYTHONPATH=src ./.venv/bin/python -m pytest -q tests/unit/test_simulator.py tests/unit/test_random_streams.py tests/unit/test_policies.py tests/unit/test_metrics.py` | pass: 42 focused policy, pairing, replay, causal-key, configuration-boundary, and metric tests |
| `PYTHONPATH=src ./.venv/bin/python -m pytest -q` | pass: 69 tests in 0.31 seconds; all Slice 1 regressions retained |
| `PYTHONPATH=src ./.venv/bin/python -m uncertainty_permission_simulation.cli cohort experiments/configs/stochastic_smoke_v1.yaml` | pass: 5 cases, 5 compiled policy runs, 65 unique keyed draws, zero duplicate keys; repeated artifact SHA-256 `ae0ae23a6aac154e65cfaf37154f140ec45bbb35efd149e0ce051b4738145c57` |
| `PYTHONPATH=src ./.venv/bin/python -m uncertainty_permission_simulation.cli trace experiments/configs/smoke_v1.yaml` | pass: 9 Slice 1 deterministic traces |
| `./.venv/bin/python scripts/validate_plan.py` | pass: 8 slices, 3 primary hypotheses, 5 policies, 39 audit questions, 9 deferred items, 10,000-word ceiling |
| `./.venv/bin/python scripts/validate_slice0.py` | pass: 10 sources, 10 claims, 2 profiles, 7 YAML files, 95 closed diagnostics |
| `python -m py_compile` over the five modified runtime modules | pass |
| `./.venv/bin/python -m py_compile scripts/validate_slice0.py` | pass |
| Case-name scan over generic policy, simulator, and metric modules | pass: no Robodebt or R-OCI identifiers |

### Remaining before Slice 2 closeout

- Implement assistance, review, and reassessment service resources with explicit capacity and queue disciplines; make completion compete with deadlines.
- Extend routed traces through final action, recovery, correction, censoring, and restoration while preserving shared exogenous draw identity across divergent paths.
- Execute both R-OCI adapters only through compiled profiles and stylized overlays; add semantically equivalent synthetic/application comparisons.
- Add exact stochastic hand traces, limiting cases, analytical queue tolerances, a slower reference simulator, and stored stochastic validation receipts.
- Do not enter pilot scenario selection or treat this engagement smoke artifact as a substantive simulation result.

## Slice 2 Shared Review Queue Checkpoint

Status: deterministic shared review scheduling and service-deadline competition implemented; Slice 2 not complete

Checkpoint commit: `dc4fec05889778a0cd4f61779de0c8df0a10c7d0` (`Add shared review queue scheduling`)

### Scope and fact ownership

- The simulator owns scheduling, stable server assignment, global event order, and queue telemetry. Policy profiles continue to own whether a case enters review and what a later timeout will do.
- The shared `review_service` keyed draw owns each case's latent service requirement. The current stylized mapping is explicit: service demand equals that shared unit-interval draw multiplied by the overlay's `review_service_time` value.
- The separately compiled `review_service_window` begins at queue entry and supplies this checkpoint's review-service deadline. It is not a historical parameter or a complete action/correction horizon.
- This checkpoint records whether review completed by its service deadline but deliberately stops before applying fail-closed holds, fail-open progression, or another final action.

### Implemented

- Added typed, immutable queue configuration, request, visit, run, and telemetry contracts with blocking diagnostics for malformed configurations, requests, duplicate identities, and unsupported disciplines.
- Added finite-cohort, work-conserving FIFO scheduling with explicit positive integer capacity, deterministic case/request ties, stable server IDs, input-order invariance, and a canonical schedule hash.
- Added the compiled `review_service_window` overlay slot and generated `REVIEW_STARTED`, `REVIEW_COMPLETED`, and review-specific `DEADLINE_REACHED` events from shared review draws.
- Added one globally ordered cohort event stream per policy; each stored case trace is tested as the exact projection of that system trace.
- Preserved identical U2C/U2O requests and schedule hashes before timeout semantics diverge. Capacity changes alter service timing without altering case draw hashes.
- Froze exact-boundary behavior: a review completing at its deadline is timely, and `REVIEW_COMPLETED` precedes `DEADLINE_REACHED` under the closed priority registry.
- Added separate queue counts, conditional start/completion/timeliness rates, wait-time metrics, queue visits, system events, and the review-queue-only claim boundary to the smoke artifact.
- Added a hand-computable finite-window capacity case: four two-unit jobs exactly fill two servers over a four-unit window, while a fifth job exceeds the `W > cH` bound and finishes late.

### Verification

| Command | Result |
| --- | --- |
| `PYTHONPATH=src ./.venv/bin/python -m pytest -q tests/unit/test_simulator.py tests/unit/test_random_streams.py tests/unit/test_policies.py tests/unit/test_metrics.py` | pass: 49 focused queue, pairing, replay, configuration, policy, and metric tests |
| `PYTHONPATH=src ./.venv/bin/python -m pytest -q tests/integration/test_queue_validation.py` | pass: 5 capacity, deadline, system-trace, policy-pairing, and hand-calculation tests |
| `PYTHONPATH=src ./.venv/bin/python -m pytest -q tests/unit/test_events.py` | pass: 4 event-order and causal-key tests |
| `PYTHONPATH=src ./.venv/bin/python -m pytest -q` | pass: 82 tests in 0.33 seconds; all earlier regressions retained |
| `PYTHONPATH=src ./.venv/bin/python -m uncertainty_permission_simulation.cli cohort experiments/configs/stochastic_smoke_v1.yaml` | pass: 5 cases, 5 compiled policy runs, 65 unique keyed draws, zero duplicate keys; repeated artifact SHA-256 `ad407e556aaabb972de89378b7aa4c52d060eb800809814c1c014ac603f15414` |
| smoke queue inspection | U2C/U2O schedule hashes identical; 5 queued, 1 timely, 4 late under the declared stylized overlay; U3 queues 2, with 1 timely and 1 late |
| `PYTHONPATH=src ./.venv/bin/python -m uncertainty_permission_simulation.cli trace experiments/configs/smoke_v1.yaml` | pass: 9 Slice 1 deterministic traces |
| `./.venv/bin/python scripts/validate_plan.py` | pass: 8 slices, 3 primary hypotheses, 5 policies, 39 audit questions, 9 deferred items, 10,000-word ceiling |
| `./.venv/bin/python scripts/validate_slice0.py` | pass: 10 sources, 10 claims, 2 profiles, 7 YAML files, 95 closed diagnostics |
| runtime-module compilation and generic-kernel case-name scan | pass |

### Remaining before Slice 2 closeout

- Apply policy-owned timeout semantics and evidence support to produce final hold, progress, or request-evidence decisions without conflating review completion with valid authorization.
- Extend the globally ordered trace through action execution, external exposure, correction, censoring, and restoration.
- Wire assistance and reassessment resources only when their owning process stages exist; do not infer staffed historical capacity.
- Execute both R-OCI adapters only through compiled profiles and stylized overlays; add semantically equivalent synthetic/application comparisons.
- Expand the analytical queue checks, add a slower reference simulator, exact stochastic golden traces, and stored stochastic validation receipts.
- Do not enter pilot scenario selection or treat this review-queue smoke artifact as a substantive simulation result.

## Slice 2 Timeout Action Checkpoint

Status: policy-owned pre-exposure dispositions and fail-open/fail-closed timeout actions implemented; Slice 2 not complete

Checkpoint commit: `ade893aa7f95f7affc26a8200a0d6d1fb4fcd7c1` (`Apply policy timeout actions`)

### Scope and fact ownership

- Policy behavior owns the action selected after routing or review timeout. The simulator owns when the decision occurs and emits the resulting authorization, computation, and progression events.
- Evidentiary sufficiency and timely review authorization remain separate facts. Overall progression support requires both when review is mandatory, but the artifact also reports each axis independently.
- Gate safety applies only to cases with a configured review dependency. A no-review policy is not counted as gate-safe merely because its action happened to be supported.
- This checkpoint ends at executed progression. It does not equate functional permission, action computation, or progression with external exposure, recovery, debt, legality, or historical outcome.

### Implemented

- Added a closed final-disposition contract for `progress`, `hold`, and `request_evidence`, with evidence status, review requirement, timely completion, recorded authorization, timeout status, gate state, functional permission, and stable reason codes.
- Corrected the prior generic decision seam so visible uncertainty cannot accidentally suppress U2O's declared fail-open timeout; the deterministic Slice 1 fixture continues through a compatibility wrapper and retains its stored outputs.
- U0 progresses only with sufficient evidence and otherwise holds; U1 progresses through either sufficient evidence or declared imputation; U2C holds on review timeout; U2O progresses on the same timeout; U3 progresses with acquired evidence and otherwise requests evidence or holds.
- Added `EXTERNAL_AUTHORIZATION_RECORDED` only for timely, evidence-sufficient reviewed progression, followed by `ACTION_COMPUTED` and, when selected, `PROGRESSION_EXECUTED` in the frozen event order.
- Preserved branch-independent action causal keys across U2C/U2O while allowing only U2O's late cases to add progression descendants.
- Added separate counts and rates for holds, information requests, progression, full support, evidentiary support, evidentiary failure, missing authorization, gate safety, fail-open progression, and fail-closed holds.
- Added blocking run-integrity checks proving that dispositions partition cases, support classifications independently partition progression, and gate-safe/unsafe classifications partition only gate-applicable cases.

### Verification

| Command | Result |
| --- | --- |
| `PYTHONPATH=src ./.venv/bin/python -m pytest -q tests/unit/test_simulator.py tests/unit/test_random_streams.py tests/unit/test_policies.py tests/unit/test_metrics.py` | pass: 53 focused policy, action, pairing, replay, support, configuration, and metric tests |
| `PYTHONPATH=src ./.venv/bin/python -m pytest -q tests/integration/test_queue_validation.py` | pass: 8 queue/action integration tests, including matched U2 timeout divergence and evidence-versus-authorization separation |
| `PYTHONPATH=src ./.venv/bin/python -m pytest -q` | pass: 89 tests in 0.34 seconds; all earlier regressions retained |
| `PYTHONPATH=src ./.venv/bin/python -m uncertainty_permission_simulation.cli cohort experiments/configs/stochastic_smoke_v1.yaml` | pass: repeated artifact SHA-256 `7765db0d62b09df357fdcb409de2a5790971f51495eff4d7fe20c5044d1596ae` |
| smoke action inspection | U2C: 4 timeout holds and 1 request-evidence action; U2O: the same schedule yields 4 fail-open progressions and 1 request-evidence action; U1: 1 fully supported and 4 evidentially unsupported progressions |
| support-axis inspection | U2O's 4 late progressions all lack timely authorization; 1 has sufficient evidence and 3 also lack sufficient evidence |
| gate inspection | U2C: 5/5 applicable cases gate-safe; U2O: 1/5 gate-safe and 4/5 gate-unsafe; U3: 2/2 applicable cases gate-safe |
| `PYTHONPATH=src ./.venv/bin/python -m uncertainty_permission_simulation.cli trace experiments/configs/smoke_v1.yaml` | pass: 9 Slice 1 traces; summary hash `b49ea5936727d23c3871a91555ba68d56d30f8f8c95a02e8c68ca9ae5210f739` and record hash `29ec5616135d9e94a6d8e84dbdff3879fcc63dfbacadaa4e640258dab2912db8` unchanged |
| `./.venv/bin/python scripts/validate_plan.py` and `./.venv/bin/python scripts/validate_slice0.py` | pass |
| runtime-module compilation and generic-kernel case-name scan | pass |

### Remaining before Slice 2 closeout

- Extend only executed progression into external consequence and recovery states; preserve the distinction among permission, computation, execution, and exposure.
- Add correction requests, reassessment capacity, administrative cutoff/censoring, and dimension-specific restoration.
- Wire assistance capacity only through a declared process stage and preserve its engagement effect separately from review capacity.
- Execute both R-OCI adapters only through compiled profiles and stylized overlays; add semantically equivalent synthetic/application comparisons.
- Expand analytical queue checks, add a slower reference simulator, exact stochastic golden traces, and stored stochastic validation receipts.
- Do not enter pilot scenario selection or treat this pre-exposure action artifact as a substantive simulation result.

## Slice 2 Exposure and Recovery-Initiation Checkpoint

Status: executed progression extends through typed external exposure and recovery initiation; Slice 2 not complete

Checkpoint commit: `cc773a4f2b7c60f17c9cc4a9123a5fe7dbe8e023` (`Add recovery exposure progression`)

### Scope and fact ownership

- Only `PROGRESSION_EXECUTED` may create `EXTERNAL_CONSEQUENCE_STARTED`; functional permission and `ACTION_COMPUTED` remain non-exposure states.
- The upstream action decision owns evidentiary sufficiency, timely authorization, support, and reason codes. Consequence events carry those values and their source causal keys without re-deriving them.
- The typed `recover` action means operational recovery or collection initiation. It is distinct from corrective reassessment and `RESTORATION_EXECUTED`.
- `external_consequence_delay` and `recovery_start_delay` are stylized or sensitivity inputs bound through the compiled overlay. They are not historical estimates, and this checkpoint models neither recovery service competition nor exposure amount.

### Implemented

- Added typed stochastic-process recovery capability and action references plus nonnegative external-consequence and recovery-start timing slots.
- Added one external-consequence start and one recovery-active update for each and only each executed progression, with stable progression-to-consequence-to-recovery causal references.
- Preserved the frozen same-time order `ACTION_COMPUTED` -> `PROGRESSION_EXECUTED` -> `EXTERNAL_CONSEQUENCE_STARTED` -> `EXTERNAL_CONSEQUENCE_UPDATED`, including zero-delay boundary tests.
- Added separate counts and rates for external exposure, recovery initiation, supported and unsupported exposure, evidentially unsupported exposure, and unauthorized exposure.
- Added blocking invariants requiring progression and exposure counts to match, exposure and recovery-start counts to match, support to partition exposure, and evidentiary and authorization classifications to remain unchanged across the boundary.
- Added a matched overload test showing that the same late-review schedule creates no exposure under U2C but creates unauthorized exposure and recovery initiation under U2O.

### Verification

| Command | Result |
| --- | --- |
| `PYTHONPATH=src ./.venv/bin/python -m pytest -q tests/unit/test_simulator.py tests/unit/test_random_streams.py tests/unit/test_policies.py tests/unit/test_metrics.py` | pass: 59 focused replay, typed-process, causal-reference, timing, support, and metric tests |
| `PYTHONPATH=src ./.venv/bin/python -m pytest -q tests/integration/test_queue_validation.py` | pass: 9 queue/action/exposure integration tests, including matched fail-open/fail-closed recovery exposure |
| `PYTHONPATH=src ./.venv/bin/python -m pytest -q` | pass: 96 tests in 0.36 seconds; all earlier regressions retained |
| `PYTHONPATH=src ./.venv/bin/python -m uncertainty_permission_simulation.cli cohort experiments/configs/stochastic_smoke_v1.yaml` | pass: repeated artifact SHA-256 `66ccb35fce638ab0cf79e90f0fd5a29d61a00413a13d6c44bf42a4a506b8ff54` |
| smoke exposure inspection | U0: 1 supported exposure; U1: 5 exposures, 4 evidentially unsupported; U2C: 0 exposures; U2O: 4 unauthorized exposures, 3 also evidentially unsupported; U3: 3 supported exposures; every exposure has one recovery-start update |
| `PYTHONPATH=src ./.venv/bin/python -m uncertainty_permission_simulation.cli trace experiments/configs/smoke_v1.yaml` | pass: 9 Slice 1 traces; summary hash `b49ea5936727d23c3871a91555ba68d56d30f8f8c95a02e8c68ca9ae5210f739` and record hash `29ec5616135d9e94a6d8e84dbdff3879fcc63dfbacadaa4e640258dab2912db8` unchanged |
| `./.venv/bin/python scripts/validate_plan.py` and `./.venv/bin/python scripts/validate_slice0.py` | pass |
| runtime-module compilation and generic-kernel case-name scan | pass |

### Remaining before Slice 2 closeout

- Add correction requests, reassessment capacity, recovery-service and correction windows, administrative cutoff/censoring, and dimension-specific restoration.
- Wire assistance capacity only through a declared process stage and preserve its engagement effect separately from review and reassessment capacity.
- Execute both R-OCI adapters only through compiled profiles and stylized overlays; add semantically equivalent synthetic/application comparisons.
- Expand analytical queue checks, add a slower reference simulator, exact stochastic golden traces, and stored stochastic validation receipts.
- Do not enter pilot scenario selection or treat this stylized exposure/recovery smoke artifact as a substantive, empirical, legal, or historical result.

## Slice 2 Correction Request and Reassessment-Service Checkpoint

Status: unsupported exposure can enter a typed, capacity-constrained reassessment queue; Slice 2 not complete

Checkpoint commit: `c307c7f17a5544c136b401b67a8f4d22d85492cc` (`Add correction reassessment queue`)

### Scope and fact ownership

- The upstream action decision owns progression support. Unsupported exposure is correction-eligible; the correction stage consumes that classification without re-deriving it.
- Correction uptake is separate from eligibility. This stylized checkpoint compares the shared `administrative_access` draw with a compiled `correction_uptake_probability`, making the induced cross-stage correlation explicit rather than adding an unregistered random family.
- `CORRECTION_REQUESTED` records uptake and queue entry. A reassessment queue visit records service start, and `REVIEW_COMPLETED` with `review_kind = reassessment` records completion. Reassessment completion explicitly records `correction_executed = false` and `restoration_executed = false`.
- The queue visit, rather than a same-time `REVIEW_STARTED` event, owns reassessment start because the frozen event-priority registry would otherwise place an immediate post-action review start before its `CORRECTION_REQUESTED` cause.
- The queue drains without an administrative cutoff in this checkpoint. Late reassessment is measured, but no open case is yet right-censored.

### Implemented

- Added declared recovery, correction, and reassessment process stages; typed reassessment capability and action; and compiled correction-request delay, uptake, reassessment capacity/service, and correction-window slots.
- Added correction requests only for unsupported exposure with a successful uptake draw. Supported exposure never enters the correction queue.
- Added a separate work-conserving FIFO reassessment resource using the existing keyed `reassessment_service` draw, stable request/server identities, correction deadlines, and causal links from recovery through request to service completion.
- Added separate counts, rates, wait-time metrics, schedule hash, and blocking partitions for correction eligibility, requested versus unrequested correction, reassessment starts/completions, and timely versus late completion.
- Fixed the generic service scheduler to perform time arithmetic and totals at 50-digit Decimal precision. The exact-boundary regression proves reassessment completion at its correction deadline is timely and precedes the deadline event.
- Added capacity monotonicity, zero/one uptake, supported-exposure exclusion, typed-profile closure, replay, causal-reference, and no-premature-restoration tests.

### Verification

| Command | Result |
| --- | --- |
| `PYTHONPATH=src ./.venv/bin/python -m pytest -q tests/unit/test_simulator.py tests/unit/test_random_streams.py tests/unit/test_policies.py tests/unit/test_metrics.py` | pass: 72 focused replay, correction-uptake, queue, exact-boundary, typed-profile, causal-reference, and metric tests |
| `PYTHONPATH=src ./.venv/bin/python -m pytest -q tests/integration/test_queue_validation.py` | pass: 11 queue/action/exposure/reassessment integration tests, including capacity monotonicity and supported-exposure exclusion |
| `PYTHONPATH=src ./.venv/bin/python -m pytest -q` | pass: 111 tests in 0.42 seconds; all earlier regressions retained |
| `PYTHONPATH=src ./.venv/bin/python -m uncertainty_permission_simulation.cli cohort experiments/configs/stochastic_smoke_v1.yaml` | pass: repeated artifact SHA-256 `ba834ea7e98d8d207a6c1acdcf2be5da72b1974d536a19ced7391c3b31d9f586` |
| smoke correction inspection | U1: 4 eligible exposures, 3 requests, 1 unrequested, all 3 reassessments late; U2O: 4 eligible, 3 requests, 1 unrequested, 2 timely and 1 late; U0, U2C, and U3 have no unsupported exposure or correction request |
| `PYTHONPATH=src ./.venv/bin/python -m uncertainty_permission_simulation.cli trace experiments/configs/smoke_v1.yaml` | pass: 9 Slice 1 traces; summary hash `b49ea5936727d23c3871a91555ba68d56d30f8f8c95a02e8c68ca9ae5210f739` and record hash `29ec5616135d9e94a6d8e84dbdff3879fcc63dfbacadaa4e640258dab2912db8` unchanged |
| `./.venv/bin/python scripts/validate_plan.py` and `./.venv/bin/python scripts/validate_slice0.py` | pass |
| runtime-module compilation and generic-kernel case-name scan | pass |

### Remaining before Slice 2 closeout

- Add typed correction outcomes without equating decision correction with complete restoration.
- Add recovery-service dynamics, administrative cutoff/right-censoring, and dimension-specific restoration over decision, recovery, and other modeled consequence coordinates.
- Wire assistance capacity only through its declared stage and preserve its engagement effect separately from review and reassessment capacity.
- Execute both R-OCI adapters only through compiled profiles and stylized overlays; add semantically equivalent synthetic/application comparisons.
- Expand analytical queue checks, add a slower reference simulator, exact stochastic golden traces, and stored stochastic validation receipts.
- Do not enter pilot scenario selection or treat this stylized correction/reassessment smoke artifact as a substantive, empirical, legal, or historical result.

## Slice 2 Decision-Correction Outcome Checkpoint

Status: completed reassessment corrects the decision coordinate while recovery remains active; Slice 2 not complete

Checkpoint commit: `0513a872182c143e9369b7e11ceab99ab8c02ee7` (`Add typed correction outcomes`)

### Scope and fact ownership

- The upstream action decision continues to own progression support and its reason codes. The correction outcome consumes that exact basis and records `unsupported_progression_confirmed`; it does not manufacture a new support judgment.
- Within this stylized seam, every drained reassessment of a correction-eligible unsupported exposure corrects the decision coordinate. No separate historical correction-accuracy claim or unregistered random draw is introduced.
- Correction timeliness is inherited from reassessment completion against the compiled correction window. Late reassessment may still correct the decision after that window; timeliness and correction execution are reported separately.
- The correction event sets `decision_state = corrected_to_baseline` while keeping exposure and recovery active and `restoration_complete = false`. It is not a `RESTORATION_EXECUTED` event and cannot satisfy complete restoration.
- At the exact deadline, reassessment completion is timely. Under the frozen priority registry, the deadline marker sorts between reassessment completion and its same-timestamp consequence update; the causal references and explicit timely flag preserve the transition semantics.
- Because the queue still drains without an administrative cutoff, every accepted correction request eventually completes and corrects. Unresolved correction currently means eligible exposure without uptake; censoring will later add requested-but-open cases.

### Implemented

- Added a typed `correct` consequence update causally linked to the original exposure, correction request, and reassessment completion.
- Carried the original unsupported-reason codes into the correction outcome and added blocking validation that only unsupported executed progression may receive this outcome.
- Added separate counts and rates for executed, timely, late, and unresolved correction; recovery still active after correction; and mean/maximum exposure time to decision correction.
- Corrected recovery-start telemetry to count only the typed `recover` consequence update now that multiple external-consequence updates can occur in one trace.
- Added invariants requiring reassessment completion and correction execution to match in the drained checkpoint, correction timing to match reassessment timing, corrected plus unresolved cases to partition eligible exposure, and every decision correction to leave recovery/restoration state unchanged.
- Extended exact-boundary, zero-uptake, capacity, metric, causal-lineage, replay, and no-premature-restoration tests.

### Verification

| Command | Result |
| --- | --- |
| `PYTHONPATH=src ./.venv/bin/python -m pytest -q tests/unit/test_simulator.py tests/unit/test_random_streams.py tests/unit/test_policies.py tests/unit/test_metrics.py` | pass: 72 focused replay, correction-outcome, queue, exact-boundary, causal-reference, and metric tests |
| `PYTHONPATH=src ./.venv/bin/python -m pytest -q tests/integration/test_queue_validation.py` | pass: 11 queue/action/exposure/reassessment/correction integration tests |
| `PYTHONPATH=src ./.venv/bin/python -m pytest -q` | pass: 111 tests in 0.42 seconds; all earlier regressions retained |
| `PYTHONPATH=src ./.venv/bin/python -m uncertainty_permission_simulation.cli cohort experiments/configs/stochastic_smoke_v1.yaml` | pass: repeated artifact SHA-256 `f2b59fa7b9f7bcf635777b5aac633d24ec03f604198ecf562b82c8483721b486` |
| smoke correction inspection | U1: 4 eligible, 3 corrected late, 1 unresolved; U2O: 4 eligible, 2 corrected timely, 1 corrected late, 1 unresolved; recovery remains active after all 6 corrections; U0, U2C, and U3 require no correction |
| exposure-duration inspection | corrected U1 cases average `28.9434778347` time units to correction; corrected U2O cases average `21.9412930461`; these are stylized smoke diagnostics, not substantive estimates |
| `PYTHONPATH=src ./.venv/bin/python -m uncertainty_permission_simulation.cli trace experiments/configs/smoke_v1.yaml` | pass: 9 Slice 1 traces; summary hash `b49ea5936727d23c3871a91555ba68d56d30f8f8c95a02e8c68ca9ae5210f739` and record hash `29ec5616135d9e94a6d8e84dbdff3879fcc63dfbacadaa4e640258dab2912db8` unchanged |
| `./.venv/bin/python scripts/validate_plan.py` and `./.venv/bin/python scripts/validate_slice0.py` | pass |
| runtime-module compilation and generic-kernel case-name scan | pass |

### Remaining before Slice 2 closeout

- Add recovery-service dynamics, administrative cutoff/right-censoring, and dimension-specific restoration over decision, recovery, and other modeled consequence coordinates.
- Preserve requested-but-open correction separately from no uptake and from completed-but-late correction once censoring exists.
- Wire assistance capacity only through its declared stage and preserve its engagement effect separately from review and reassessment capacity.
- Execute both R-OCI adapters only through compiled profiles and stylized overlays; add semantically equivalent synthetic/application comparisons.
- Expand analytical queue checks, add a slower reference simulator, exact stochastic golden traces, and stored stochastic validation receipts.
- Do not enter pilot scenario selection or treat this stylized decision-correction smoke artifact as a substantive, empirical, legal, or historical result.

## Slice 2 Recovery-Service and Late-Stage Censoring Checkpoint

Status: recovery is capacity-constrained and unfinished recovery/correction work is right-censored at a declared observation boundary; Slice 2 not complete

Checkpoint commit: `392278e` (`Add recovery queue and right censoring`)

### Scope and fact ownership

- Recovery is now a distinct FIFO service resource. Queue entry occurs after the compiled recovery-start delay; the current fixed service requirement is owned by the stylized overlay and intentionally adds no exogenous draw family after Slice 1 draw closure.
- The queue preserves planned start and completion times while separately recording whether each visit started or completed by the administrative cutoff. Planned post-cutoff work is auditable but is not emitted or counted as an observed completion.
- This is explicitly a late-stage censoring checkpoint. The cutoff must follow every action and external-consequence start. A configuration that would censor engagement, review, action, or exposure formation is rejected rather than simulated with unsupported semantics.
- `CASE_CLOSED` records administrative observation closure, `right_censored = true`, and an open-state reason. It does not assert case resolution or complete restoration.
- Recovery completion, decision correction, and complete restoration remain different coordinates. A corrected decision continues to record active recovery exposure and incomplete restoration.

### Implemented

- Added compiled recovery capacity, fixed service demand, recovery window, and administrative-cutoff slots with typed validation and overlay receipts.
- Extended the generic service scheduler with exact-boundary cutoff status, `service_in_progress_at_cutoff` versus `service_not_started_by_cutoff` reasons, observed wait/service totals, and completion/censoring partitions included in the schedule hash.
- Replaced immediate recovery activation with a capacity-constrained recovery queue. Only service completed by the cutoff emits the typed recovery update; every exposure is partitioned into completed recovery, right-censored service, or queue entry unavailable by the cutoff.
- Prevented post-cutoff correction requests, reassessment completions, deadlines, and correction outcomes from entering observed traces. Requested-but-open reassessment is separate from failed uptake and from correction not yet available.
- Added one administrative closure event per case, explicit closure reasons, no-post-cutoff-event invariants, and separate recovery, reassessment, correction-availability, and case-censoring metrics.
- Updated the CLI artifact with all three queue schedules and cutoff statuses. The claim limit now identifies a stylized recovery-resource and late-stage right-censoring smoke artifact.
- Added invalid-cutoff, exact-boundary, recovery-capacity monotonicity, recovery/reassessment censoring, replay, metric, and earlier-stage rejection tests.

### Verification

| Command | Result |
| --- | --- |
| `PYTHONPATH=src ./.venv/bin/python -m pytest -q tests/unit/test_simulator.py tests/unit/test_random_streams.py tests/unit/test_policies.py tests/unit/test_metrics.py` | pass: 80 focused replay, cutoff, recovery, correction, queue, metric, and exact-boundary tests |
| `PYTHONPATH=src ./.venv/bin/python -m pytest -q tests/integration/test_queue_validation.py` | pass: 13 queue/action/recovery/reassessment integration tests |
| `PYTHONPATH=src ./.venv/bin/python -m pytest -q` | pass: 121 tests in 0.45 seconds; all earlier regressions retained |
| `PYTHONPATH=src ./.venv/bin/python -m uncertainty_permission_simulation.cli cohort experiments/configs/stochastic_smoke_v1.yaml` | pass twice with identical artifact SHA-256 `4fe6674e2fd3c8b648c7a121a1dde55bd21e0bd754db1f76e4fd86318aa62f7e` |
| smoke cutoff inspection | U1: 5 exposures, 3 recovery completions, 2 censored recovery visits, and 2 observed corrections; U2O: 4 exposures, 2 recovery completions, 2 censored recovery visits, and 1 requested reassessment censored in service with no correction outcome |
| observation-boundary inspection | all 25 policy-case traces close at time 70; no emitted event occurs after the cutoff; every planned queue visit retains explicit cutoff status and censoring reason |
| `PYTHONPATH=src ./.venv/bin/python -m uncertainty_permission_simulation.cli trace experiments/configs/smoke_v1.yaml` | pass: 9 Slice 1 traces; summary hash `b49ea5936727d23c3871a91555ba68d56d30f8f8c95a02e8c68ca9ae5210f739` and record hash `29ec5616135d9e94a6d8e84dbdff3879fcc63dfbacadaa4e640258dab2912db8` unchanged |
| `./.venv/bin/python scripts/validate_plan.py` and `./.venv/bin/python scripts/validate_slice0.py` | pass |
| runtime-module compilation and generic-kernel case-name scan | pass |

### Remaining before Slice 2 closeout

- Add dimension-specific restoration over decision, recovery, monetary, and other modeled consequence coordinates; do not treat recovery-service completion or decision correction as complete repair.
- Extend the observation boundary to engagement/review/action stages with explicit state semantics before permitting an earlier cutoff.
- Wire assistance capacity only through its declared stage and preserve its engagement effect separately from review, recovery, and reassessment capacity.
- Execute both R-OCI adapters only through compiled profiles and stylized overlays; add semantically equivalent synthetic/application comparisons.
- Expand analytical queue checks, add a slower reference simulator, exact stochastic golden traces, and stored stochastic validation receipts.
- Do not enter pilot scenario selection or treat this stylized recovery/censoring artifact as a substantive, empirical, legal, or historical result.

## Slice 2 Consequence-Vector Restoration Checkpoint

Status: correction and restoration are separate typed transitions, and restoration completeness is evaluated over a declared consequence vector; Slice 2 not complete

Checkpoint commit: `75a88ea` (`Add consequence-vector restoration outcomes`)

### Scope and fact ownership

- Every unsupported external exposure creates a restoration obligation. This obligation is independent of whether correction is requested or completed.
- Reassessment completion owns decision correction only. Its consequence update retains active recovery exposure and explicitly records incomplete restoration.
- The policy profile owns whether a post-correction restoration transition is active. The generic kernel owns deterministic execution and consequence-vector evaluation.
- The current modeled restoration dimensions are exactly `decision_state`, `recovery_state`, and `residual_external_consequence`, each with an explicit baseline. Monetary amounts, payments, fees, burden, and unmodeled harms are outside this checkpoint and cannot be declared restored.
- The restoration horizon begins at external-consequence start. The stylized overlay owns its duration and the post-correction restoration delay. Repair at the horizon is timely; repair after it clears the decision and recovery dimensions but leaves a declared irreversible external residual.

### Implemented

- Added compiled restoration-delay and restoration-window slots plus an explicit restoration stage and policy-owned `restore` action requirement for U1 and U2O, the policies with reachable unsupported-progression correction paths.
- Added `RESTORATION_EXECUTED` only after typed decision correction and only when the policy activates restoration. The event carries source references, declared dimensions, baseline states, realized states, restored and unrestored dimension IDs, horizon timing, and complete-versus-partial status.
- Added a blocking vector invariant that recomputes completeness from every modeled state against its declared baseline. The event's `restoration_complete` flag cannot independently assert success.
- Classified exact-horizon restoration as timely and complete. A late action is observed partial restoration with an irreversible residual, not complete restoration and not right-censoring.
- Distinguished pre-horizon pending obligations from expired obligations. Pending work is right-censored; expiration without completion is an observed failed outcome and closes without a censoring label.
- Revised case closure so resolved complete/partial/expired outcomes and right-censored open outcomes partition the cohort instead of forcing every administrative closure into censoring.
- Added separate due, executed, timely, late, complete, partial, pending, expired, unresolved-consequence, restoration-time, resolved-case, and censored-case metrics and CLI fields.
- Added exact-horizon, zero-delay ordering, late-partial, expired-unexecuted, policy-ownership, typed-profile closure, vector-baseline, metric, and censoring regressions.

### Verification

| Command | Result |
| --- | --- |
| `PYTHONPATH=src ./.venv/bin/python -m pytest -q tests/unit/test_simulator.py tests/unit/test_random_streams.py tests/unit/test_policies.py tests/unit/test_metrics.py` | pass: 90 focused restoration, replay, queue, cutoff, policy, metric, and exact-boundary tests |
| `PYTHONPATH=src ./.venv/bin/python -m pytest -q tests/integration/test_queue_validation.py` | pass: 13 queue/action/recovery/reassessment/restoration integration tests |
| `PYTHONPATH=src ./.venv/bin/python -m pytest -q` | pass: 131 tests in 0.47 seconds; all earlier regressions retained |
| `PYTHONPATH=src ./.venv/bin/python -m uncertainty_permission_simulation.cli cohort experiments/configs/stochastic_smoke_v1.yaml` | pass twice with identical artifact SHA-256 `9e230c4266390554f2d95fb7c27a786b068ceead0f4c5487cd6847c1062d7cdd` |
| smoke restoration inspection | U1: 4 obligations, 1 complete restoration, and 3 pending horizons; U2O: 4 obligations and 4 pending horizons; no smoke case is mislabeled partial or expired merely because the cutoff arrives first |
| closure inspection | the one completely restored U1 case closes as resolved; the other 24 policy-case traces remain right-censored; focused fixtures separately prove partial and expired outcomes close as observed failures |
| `PYTHONPATH=src ./.venv/bin/python -m uncertainty_permission_simulation.cli trace experiments/configs/smoke_v1.yaml` | pass: 9 Slice 1 traces; summary hash `b49ea5936727d23c3871a91555ba68d56d30f8f8c95a02e8c68ca9ae5210f739` and record hash `29ec5616135d9e94a6d8e84dbdff3879fcc63dfbacadaa4e640258dab2912db8` unchanged |
| `./.venv/bin/python scripts/validate_plan.py` and `./.venv/bin/python scripts/validate_slice0.py` | pass |
| runtime-module compilation and generic-kernel case-name scan | pass |

### Remaining before Slice 2 closeout

- Wire assistance capacity only through its declared stage and preserve its engagement effect separately from review, recovery, and reassessment capacity.
- Extend the observation boundary to engagement/review/action stages with explicit state semantics before permitting an earlier cutoff.
- Add monetary, payment, fee, or burden consequence dimensions only through a typed extension with explicit baseline and restoration rules; the current three-coordinate result must not be silently promoted.
- Execute both R-OCI adapters only through compiled profiles and stylized overlays; add semantically equivalent synthetic/application comparisons.
- Expand analytical queue checks, add a slower reference simulator, exact stochastic golden traces, and stored stochastic validation receipts.
- Do not enter pilot scenario selection or treat this stylized restoration artifact as a substantive, empirical, legal, or historical result.

## Slice 2 Closeout Receipt

Status: complete — stochastic engine correctness gates pass; no pilot or substantive result has been produced

Implementation commits:

- `a084264` (`Add assistance queue and stage-aware censoring`)
- `324874b` (`Validate stochastic application adapters`)
- `5249f32` (`Add analytical and reference validation`)
- `33257a3` (`Store stochastic validation receipts`)
- `fa6dfc4` (`Add explicit assistance events`)

Closeout documentation commit: `d541d03` (`Close Slice 2 validation`)

### Scope and claim boundary

- The closeout establishes correctness of the declared finite-cohort model and its configuration boundary before substantive scenario selection. It does not establish historical Robodebt rates, legal conclusions, field prevalence, policy superiority, or confirmatory findings.
- Assistance, pre-action review, recovery, and reassessment are separate FIFO resources with separate capacities, service requirements, deadlines, schedules, telemetry, and hashes. Assistance affects engagement only after timely service completion.
- The administrative cutoff may occur during notice, engagement, review, action, external-consequence, recovery, reassessment, or restoration stages. Only observed transitions enter traces and outcome denominators; later work is right-censored or, where a declared restoration horizon has expired, classified as an observed failure.
- The modeled restoration vector remains exactly `decision_state`, `recovery_state`, and `residual_external_consequence`. Monetary amounts, payments, fees, burden, and unmodeled harms remain outside the model and cannot be claimed restored.
- R-OCI-Early and R-OCI-Enhanced supply documented structure and the documented 21/28-day response clocks. Every other executable application-validation value is owned by the separate versioned stylized overlay. Neither source fixture silently supplies an unsupported number.

### Done-condition receipt

| Slice 2 condition | Evidence |
| --- | --- |
| Exact hand traces | `data/golden_traces/slice2_stochastic_validation_v1.json` fixes one inspectable trace per policy, exact event hashes, and path-specific milestone timestamps/details; all five replay exactly. |
| Analytical queue agreement | `DD1-STAGGERED-V1` matches the frozen closed recurrence and production scheduler at absolute tolerance `0`; production schedule hash `56a85934dfcbcb26139d94213bd48e7e3c3a959c9a38162a06bdd6d5196591ef`. |
| Paired cases and keyed draws | All five policies consume cohort hash `2c4e5e076ed9bb060bf3752e6dd6d01e6be1c069c3411b495656eb5588f09b74` and the same stored case draw hashes. |
| Event-count invariance | U1 and U3 produce 18 versus 26 events for `CASE-0003` while retaining the identical draw hash `94ab206f446f97f6d3e16f2f07c9d877d227adb50ac696552af14f322d101000`. |
| Repeated-seed event and metric replay | Stored expected and observed event/metric hashes match for U0, U1, U2C, U2O, and U3; an independent second construction in the receipt test reproduces the same pairs. |
| Synthetic/application semantic equivalence | Early and Enhanced compiled application profiles equal their synthetic semantic twins exactly at run level; documented response clocks retain source ownership and all other receipts retain stylized-overlay ownership. |
| Every non-documented executable value comes from a versioned overlay | `experiments/configs/application_validation_v1.yaml` is complete for all runtime slots except the source-owned response clock; compiler conflict tests reject attempted documented-value override. |
| Independent implementation comparison | The production scheduler matches the slower event-jump reference implementation on frozen tie/censoring fixtures and on every nonempty assistance, review, recovery, and reassessment schedule in the stochastic smoke run. |
| Limiting cases | Empty request set, request-count capacity, zero service time, nonbinding deadlines, complete evidence, universal response, and zero review service all meet exact expected behavior. |

### Verification

Reference environment: local `.venv`, Python 3.14, macOS arm64, 2026-11-01.

| Command | Result |
| --- | --- |
| `PYTHONPATH=src ./.venv/bin/pytest -q tests/unit/test_simulator.py tests/unit/test_random_streams.py tests/unit/test_policies.py tests/unit/test_metrics.py` | pass: 91 focused tests in 0.22 seconds |
| `PYTHONPATH=src ./.venv/bin/pytest -q tests/integration/test_queue_validation.py tests/integration/test_reference_simulator.py tests/integration/test_application_profiles.py tests/integration/test_stochastic_receipts.py` | pass: 29 integration tests in 0.32 seconds |
| `PYTHONPATH=src ./.venv/bin/pytest -q` | pass: 148 tests in 0.56 seconds |
| `PYTHONPATH=src ./.venv/bin/python -m uncertainty_permission_simulation.cli cohort experiments/configs/stochastic_smoke_v1.yaml` | pass; artifact SHA-256 `0490eaa26cb61b1127a0f4c46b5b27cfef40010390180c0749a73ddf181a483f` |
| stored validation artifact | SHA-256 `7e30903f264a0c9630ebdd27b5e113cf94ec71b670c79a8105491a35a8273c66`; all expected-versus-observed comparisons match |
| `PYTHONPATH=src ./.venv/bin/python -m uncertainty_permission_simulation.cli trace experiments/configs/smoke_v1.yaml` | pass: 9 Slice 1 traces; summary hash `b49ea5936727d23c3871a91555ba68d56d30f8f8c95a02e8c68ca9ae5210f739` and record hash `29ec5616135d9e94a6d8e84dbdff3879fcc63dfbacadaa4e640258dab2912db8` unchanged |
| `./.venv/bin/python scripts/validate_plan.py` and `./.venv/bin/python scripts/validate_slice0.py` | pass: plan and Slice 0 gates retained |
| generic-kernel case-name scan | pass: no Robodebt or R-OCI identifiers in simulator, policy, metric, event, random-stream, or reference-simulator modules |

### Residual risks and next gate

- The independent reference implementation validates the shared service-resource scheduler, while exact golden traces and conservation invariants validate the surrounding policy/event engine. It is not a second full research codebase.
- The application validation proves semantic portability and provenance separation, not historical numerical fit.
- The five-case smoke cohort is deliberately an implementation fixture. Its frequencies and policy comparisons are not evidence for the article's substantive claims.
- Independent packet-only reader QA, source-byte identity, invitation verification, and systematic citation expansion remain open at their declared pre-freeze gates.
- Slice 3 may now begin as a development-only pilot and design-freeze candidate. Confirmatory configuration, execution, and interpretation remain forbidden until their later gates pass.

## Slice 3 Engineering Closeout Receipt

Status: engineering and design-freeze candidate complete; external pre-freeze QA pending

Closeout commit: `e8905fa86028324493a151b13899d24967a45424` (`Complete Slice 3 pilot engineering`)

### Implemented

- A case-neutral constrained generator materializes the full 108-family Cartesian design and a deterministic, outcome-independent 15-family development subset selected for factor-level and pairwise coverage.
- The pilot runs all five policies on identical case membership and keyed exogenous inputs within each family-seed pair. It stores aggregate cell summaries, applicable paired contrasts, MCSE, common-random-number diagnostics, runtime prediction, stage-aware censoring, and a development-only claim boundary.
- The candidate design fixes an 80-case cohort, finite load-derived initiation windows, day-650 administrative cutoff, 30 minimum and 60 maximum paired replications, 0.05 rate MCSE target, 0.06 paired-difference target, direction-blind family-wide extension rule, and 24-hour core plus separate 24-hour extension ceilings.
- The dummy analysis pipeline exercises all aggregate cell and paired-estimate contracts without reading study output. Two deterministic SVG prototypes rehearse the capacity/timeout and information/workload displays.
- An alternate synthetic profile identity compiles and executes through the unchanged engine with distinct configuration identity but identical cohort, event, and telemetry results.
- `RB-WORKED-TRACE-001` now compiles both arms with complete parameter receipts, executes as a deterministic stored trace, and renders a separate blinded packet and withheld expected profile. Its U3 capability extension is explicitly study-owned and makes no historical early-OCI capability claim.
- A closed-allowlist Slice 3 bundle builder distributes only the protocol, Robodebt packet, transfer canary, blank receipt, instructions, and byte manifest. Both oracles and the executable trace artifact are forbidden.
- The application sufficiency review, pilot audit, protocol/application revision log, and pre-freeze QA receipt are stored. No confirmatory output was generated or inspected.

### Pilot diagnostics and decisions

- 15 families x 6 replications x 48 cases x 5 policies produced 21,600 case-policy runs in approximately 8.4 seconds on the development environment.
- Measured throughput predicted approximately 8.4 minutes for the candidate 108-family, 30-replication, 80-case core, below the 24-hour ceiling.
- Maximum applicable pilot cell and paired MCSE was approximately 0.110. The prespecified square-root projection to 30 replications was approximately 0.049, meeting both candidate targets; the six-replication pilot itself deliberately did not.
- Mean U2C timely-review effectiveness changed from approximately 0.922 at load 0.6 to 0.601 at 0.95 and 0.324 at 1.2. This is a development diagnostic showing that queue dynamics are active, not a confirmatory estimate.
- Timely decision service and terminal restoration are now reported separately. Ongoing recovery exposure and unresolved holds remain right-censored by reason rather than being relabeled resolved.

### Verification

| Command | Result |
| --- | --- |
| `PYTHONPATH=src ./.venv/bin/python -m uncertainty_permission_simulation.cli validate experiments/configs/pilot_v1.yaml` | pass: 15 development families, five policies, six pilot replications, stable config and scenario hashes |
| `PYTHONPATH=src ./.venv/bin/python -m uncertainty_permission_simulation.cli pilot experiments/configs/pilot_v1.yaml` | pass: stored aggregate receipt and ignored detailed development rows; no confirmatory path invoked |
| `PYTHONPATH=src ./.venv/bin/python -m uncertainty_permission_simulation.cli worked-trace experiments/configs/pilot_v1.yaml` | pass: deterministic `RB-WORKED-TRACE-001` artifact plus separated packet/oracle renderings |
| `./.venv/bin/python scripts/build_slice3_reader_bundle.py --reader-id CR-S3-TEST --output outputs/cold_reader/CR-S3-TEST.zip` | pass: six-file oracle-free archive with byte manifest |
| `PYTHONPATH=src ./.venv/bin/python scripts/validate_slice3.py` | pass: pilot, precision/runtime, dynamic audit, adapter swap, dummy analysis, figures, trace, packet separation, and no-confirmatory-output gates |
| `PYTHONPATH=src ./.venv/bin/python -m pytest -q` | pass: 154 tests |
| `./.venv/bin/python scripts/validate_plan.py` and `./.venv/bin/python scripts/validate_slice0.py` | pass before closeout documentation update; rerun required after this control-artifact change |
| Slice 1/2 smoke CLIs | pass; prior deterministic and stochastic paths retained |

Tracked pilot receipt: `data/pilot/pilot_v1_receipt.json` with self-hash recorded inside the artifact. Tracked worked-trace receipt: `data/golden_traces/robodebt_worked_trace_v1.json` with self-hash recorded inside the artifact.

### Residual risk and next gate

- The pilot calibrates design and implementation only. Its direction and magnitudes are not manuscript findings.
- Independent eligible-reader returns cannot be created or certified by the drafting agent. At least two valid packet-only returns, oracle comparison, disagreement resolution, and any required new-reader rerun remain mandatory before protocol `1.0` and Slice 4.
- Literature/citation expansion, extended-article invitation verification, and the authoritative-source identity rule were open at engineering closeout and are closed in the dependency update below.
- Confirmatory configuration, freeze manifest, execution, and results interpretation remain forbidden until the independent reader gate closes.

### Pre-freeze dependency closure update — 2026-11-01

- Verified the authoritative four-page call from the user-supplied share URL. The source PDF SHA-256 is `b2c1f2a0392939486cc59accd82697e5bb23d5543cf252e5c4f1d057dfd04986`. `docs/VENUE_CONTRACT.md` records the up-to-10,000-word limit including endnotes and excluding bibliography, December 18, 2026 deadline, substantially-developed-work requirement, accepted methods, selection criteria, and pending publisher style file.
- Completed a structured keyword and backward/forward citation-chain audit across nine anchors. The closest new neighbor is Anyabolu, Dubey, and Hattab (2026) on uncertainty-to-action binding; originality language now treats that idea as prior work and narrows this paper to the evidence-refinement permission invariant, independent support, finite-capacity dynamics, restoration, and documented application.
- Adopted `docs/SOURCE_IDENTITY_RULE.md`: the freeze hashes canonical local source records, authoritative URLs, metadata, locators, retrieval facts, and any valid byte hashes without pretending that redirect or wrapper bytes are authoritative source content.
- Closed D-006, D-007, and D-008. D-001 independent packet-only reader QA is the sole remaining pre-freeze blocker.

### External-QA gate hardening — 2026-11-01

- A pre-distribution audit found that the candidate Robodebt oracle used `partial`, which is not a valid completeness value, and narrative diagnostic labels outside the closed manifest registry. The oracle now uses only `complete`/`incomplete`/`invalid` and registered `FM_*` diagnostics. The revision log records the correction; no external return existed to invalidate.
- Added complete located-transition, evidence, missing-information, intervention, diagnostic-owner, intervention-owner, and tradeoff fields to all Robodebt expected rows.
- Added an oracle-free 29-row JSON assessment template to each deterministic reader archive. Status, completeness, and diagnostics are blank; a validator regression rejects any answer leakage.
- Added `scripts/verify_slice3_reader_returns.py` and the `qa.py` gate implementation. The gate requires two distinct locked returns, matching protocol/packet/archive hashes, eligible packet-only controls, no oracle exposure, timezone-aware timestamps, the full row inventory, closed vocabularies, exact status/completeness/diagnostic/transition agreement, and completed conclusion fields.
- Added regressions for exact two-reader passage, answer-free templates, mismatch failure, oracle-exposure rejection, and duplicate-reader rejection. The full suite now contains 158 tests.
- Deterministic distribution hashes after hardening are recorded in `docs/SLICE3_READER_HANDOFF.md`. Independent returns remain external and pending; no protocol promotion or freeze receipt exists.

### External-reader gate retirement — 2026-11-01

Project-lead decision superseding the earlier external-QA entries above:

Revision implementation commit: `b7067b2` (`Replace external reader gate with post-simulation review`).

- Removed external-reader returns as a pre-freeze or completion requirement. No independent-reader or inter-rater claim will be made.
- Retired the cold-reader distribution instructions, blank receipts, handoff, bundle builders, return verifier, external-QA module, and its integration tests. The generated reader ZIPs are no longer study artifacts.
- Recast P0, the executable Robodebt trace, and the transfer canary as staged procedure-review inputs with separate reference profiles.
- Added `docs/PROCEDURE_COMPREHENSIBILITY_REVIEW.md`. The project lead performs this review after Slice 5 confirmatory analysis and before Slice 6 completion.
- Preserved freeze integrity: editorial clarifications may follow the review, but a semantic change to a construct, status rule, required input, application mapping, scenario, metric, analysis, or supported conclusion requires a new freeze and rerun of affected confirmatory artifacts.
- Closed D-001 by design revision. No external dependency now blocks protocol `1.0` or Slice 4; automated source, fixture, pilot, configuration, and freeze gates remain blocking.
- No confirmatory output existed or was inspected when this dependency change was made.

Verification after the revision:

| Command | Result |
| --- | --- |
| `./.venv/bin/python scripts/validate_plan.py` | pass: eight slices, 39 audit questions, nine deferred-register rows, and 10,000-word ceiling retained |
| `./.venv/bin/python scripts/validate_slice0.py` | pass: source, schema, staged-review-input, provenance, and Markdown gates |
| `PYTHONPATH=src ./.venv/bin/python scripts/validate_slice3.py` | pass: pilot, executable trace, input/reference separation, and no-confirmatory-output gates |
| `PYTHONPATH=src ./.venv/bin/pytest -q` | pass: 154 tests; the four retired external-QA tests are no longer part of the study |
| `git diff --check` | pass |

## Slice 4 Entry Receipt

Status: active; candidate contracts validated; freeze deliberately blocked

Entry commit: `7521836` (`Begin Slice 4 freeze candidate`).

### Added or changed

- Added `experiments/configs/confirmatory_v1.yaml` with all 108 families, five policies, 80 cases, 30 initial replications, stable seed derivation, day-650 cutoff, 30-to-60 family-wide precision rule, primary metric order, contrasts, censoring rule, and explicit negative-control IDs.
- Added `experiments/configs/sensitivity_information_latency_v1.yaml`, a separately identified non-core sensitivity that doubles evidence-retrieval latency from 10 to 20 and cannot be pooled with the primary study.
- Added `requirements-lock.txt` from the declared Python 3.14.4 environment.
- Extended experiment-config validation to reject drift in the pilot-decided cohort, replication bounds, cutoff, overlay provenance, metric order, confidence-interval rule, sensitivity parent, and readiness state.
- Added `docs/SLICE4_ENTRY_AUDIT.md`, which records why the freeze cannot yet be issued.

### Verification

| Command | Result |
| --- | --- |
| `PYTHONPATH=src ./.venv/bin/python -m uncertainty_permission_simulation.cli validate experiments/configs/confirmatory_v1.yaml` | pass as blocked candidate: 108 families, 3,240 seed IDs, config hash `8f2556c6e3eb1a0726e9c250c2851a3b30331e234bf28e4f690bd1384ff67cbb`, scenario hash `16bdb11bdf3dba909f4f71feaf25acefebd72d1ca21e61efe2c38265f2607506` |
| `PYTHONPATH=src ./.venv/bin/python -m uncertainty_permission_simulation.cli validate experiments/configs/sensitivity_information_latency_v1.yaml` | pass as blocked candidate: 108 families, 3,240 seed IDs, config hash `32f2b90c5f676fdf0c585be6b407ae4a719a16686825dac249fa3709dbfa3b35` |
| `PYTHONPATH=src ./.venv/bin/pytest -q tests/unit/test_experiment_config.py tests/integration/test_slice3_pilot.py` | pass: 13 focused tests |
| `./.venv/bin/python scripts/validate_plan.py` | pass |
| `./.venv/bin/python scripts/validate_slice0.py` | pass |
| `PYTHONPATH=src ./.venv/bin/python scripts/validate_slice3.py` | pass |
| `PYTHONPATH=src ./.venv/bin/pytest -q` | pass: 164 tests |
| `git diff --check` | pass |

### Blocking diagnostics

- `S4-B001` (`NUMERICAL_OUTCOME_CONTRACT`): closed 2026-11-01 by pre-freeze narrowing. The confirmatory contract now excludes latent monetary entitlement, amount-error, amount-recovered, and historical debt-magnitude claims. The implemented evidentiary, permission, process, exposure, correction, and restoration metrics are the complete outcome contract. No confirmatory output existed or was inspected.
- `S4-B002` (`NEGATIVE_CONTROL_EXECUTION_RECEIPT`): closed 2026-11-01 by the deterministic five-control receipt recorded below. The controls remain separate from the primary family count and candidate validation requires exact replay.
- `S4-B003` (`FREEZE_MANIFEST_IMPLEMENTATION`): `verify-freeze`, `scripts/verify_repo.py`, and append-only run/reconcile/analyze commands do not yet exist.

No confirmatory case was executed and no confirmatory output was created or inspected. The protocol remains version `0.2`; no freeze manifest exists.

### Pre-freeze outcome-scope decision — 2026-11-01

- Chose the narrow numerical-claim path for `S4-B001`: the study does not add a latent debt-amount or benefit-entitlement model merely to score monetary error.
- Reconciled the canonical plan, preregistration, article outline, Robodebt claim table, continuity control, procedure-review checklist, repository instructions, candidate configs, and tests.
- Renamed the planned `ORACLE-NEGATIVE-NO-PROGRESSION` control to `NO-SUPPORT-NO-PROGRESSION`; the control now tests the independent action-support rule rather than an unimplemented amount oracle.
- Confirmatory quantitative claims remain rates, differences, timing, workload, burden, exposure, correction, restoration, and censoring within the declared parameter space. They do not imply historical prevalence, monetary correctness, or legality.

Verification after narrowing:

| Command | Result |
| --- | --- |
| `PYTHONPATH=src ./.venv/bin/python -m uncertainty_permission_simulation.cli validate experiments/configs/confirmatory_v1.yaml` | pass as blocked candidate; config hash `a43309603842b206a896373b6e962abdde87a66fdc5d6ae6bbec2629a4ad3331`; only S4-B002/S4-B003 readiness items remain |
| `PYTHONPATH=src ./.venv/bin/python -m uncertainty_permission_simulation.cli validate experiments/configs/sensitivity_information_latency_v1.yaml` | pass as blocked candidate; config hash `6d1fecd951eaa7399e9ce1dcec7d23d8faddada696f9fa3d968d38bf55979058`; only S4-B002/S4-B003 readiness items remain |
| `./.venv/bin/python scripts/validate_plan.py` | pass: eight slices, three primary hypotheses, five policies, 39 audit questions, nine deferred items, 10,000-word ceiling |
| `./.venv/bin/python scripts/validate_slice0.py` | pass: 10 sources, 10 claims, two profiles, 12 YAML files, 95 diagnostics |
| `PYTHONPATH=src ./.venv/bin/python scripts/validate_slice3.py` | pass: development pilot and staged post-Slice-5 procedure review retained |
| `PYTHONPATH=src ./.venv/bin/pytest -q` | pass: 164 tests |
| `git diff --check` | pass |

No confirmatory output was generated or inspected during this decision.

### Stored matched negative-control receipt — 2026-11-01

- Added a deterministic five-control harness and CLI command. The two P0 controls evaluate representation-induced permission change; the verified-match, no-support, and false-threshold controls evaluate their declared action-support or false-antecedent rule.
- Stored `data/golden_traces/slice4_negative_control_receipt_v1.json` with receipt hash `ed9c0462413d96db8b14ec44c2062fc2433df448ed29f95784560fa239d7a861`, zero robust-permission violations, and `primary_family_count: 0`.
- Candidate validation now requires the closed control IDs and order, the fixed receipt path, a valid self-hash, and exact deterministic replay. Missing, mutated, reordered, or unexpectedly failing controls block validation.
- Removed `NEGATIVE_CONTROL_EXECUTION_RECEIPT` from both readiness lists. `FREEZE_MANIFEST_IMPLEMENTATION` is the sole remaining Slice 4 blocker.

Candidate identities after closing S4-B002:

- core config hash: `df89e4d87c39ed1ca5d7454be77aa61e0371611ef8e9ee6054ef3495a30e1de8`;
- core scenario hash: `16bdb11bdf3dba909f4f71feaf25acefebd72d1ca21e61efe2c38265f2607506`;
- core seed inventory hash: `f4967748d83393b82a5f3c05442438798e9343fa708aeb0483ddc46ece62bfcb`;
- sensitivity config hash: `c4314bc355275289014b5ca63861cd0b7e920c2bb5b99d156f61ecd88173d97b`; and
- shared negative-control receipt hash: `ed9c0462413d96db8b14ec44c2062fc2433df448ed29f95784560fa239d7a861`.

Verification:

| Command | Result |
| --- | --- |
| `PYTHONPATH=src ./.venv/bin/python -m uncertainty_permission_simulation.cli negative-controls experiments/configs/confirmatory_v1.yaml` | pass: five controls; receipt hash `ed9c0462413d96db8b14ec44c2062fc2433df448ed29f95784560fa239d7a861` |
| `PYTHONPATH=src ./.venv/bin/python -m uncertainty_permission_simulation.cli validate experiments/configs/confirmatory_v1.yaml` | pass as blocked candidate; stored receipt replays exactly; only `FREEZE_MANIFEST_IMPLEMENTATION` remains |
| `PYTHONPATH=src ./.venv/bin/python -m uncertainty_permission_simulation.cli validate experiments/configs/sensitivity_information_latency_v1.yaml` | pass as blocked candidate; shared receipt replays exactly; only `FREEZE_MANIFEST_IMPLEMENTATION` remains |
| `PYTHONPATH=src ./.venv/bin/pytest -q` | pass: 172 tests, including unexpected-violation, stored-mutation, and readiness-promotion stability checks |
| `./.venv/bin/python scripts/validate_plan.py` | pass |
| `./.venv/bin/python scripts/validate_slice0.py` | pass |
| `PYTHONPATH=src ./.venv/bin/python scripts/validate_slice3.py` | pass |
| `git diff --check` | pass |

No confirmatory scenario was executed or inspected. The protocol remains version `0.2`, both configs remain `blocked`, and no freeze manifest exists.

### Freeze and append-only execution machinery — 2026-11-01

- Implemented immutable freeze-manifest creation and verification over the closed document, configuration, code, test, formal-data, source-identity, scenario, validation-receipt, and pilot-receipt inventory. Verification rejects self-hash, file-hash, size, category, inventory, and exact-environment drift.
- Implemented manifest-gated `run`, `resume --extension`, `reconcile`, and `analyze` commands. Attempt and analysis artifacts use exclusive creation; a valid existing attempt is retained, while a corrupt, mismatched, or replacement artifact blocks execution.
- Implemented the preregistered 30-to-60 family-wide extension decision, complete attempt reconciliation, cell and paired summaries, common-random-number diagnostics, MCSE reporting, and deterministic figure artifacts.
- Added `scripts/verify_repo.py` with distinct Slice 4, Slice 5, and release gates. Its pre-freeze invocation currently fails only with `FREEZE_MANIFEST_MISSING`, as intended.
- Rehearsed the full machinery on a miniature frozen configuration: 20 attempts were created, a rerun retained all 20 without replacement, reconciliation was complete, analysis repeated exactly, and a deliberately corrupted attempt was rejected.
- Closed the implementation work described by `S4-B003`. The candidate state is deliberately unchanged until the next controlled action promotes the formal model, protocol, preregistration, and both configs and then creates the immutable manifest.

Verification:

| Command | Result |
| --- | --- |
| `PYTHONPATH=src ./.venv/bin/python -m uncertainty_permission_simulation.cli validate experiments/configs/confirmatory_v1.yaml` | pass as blocked candidate; config hash `df89e4d87c39ed1ca5d7454be77aa61e0371611ef8e9ee6054ef3495a30e1de8`; only `FREEZE_MANIFEST_IMPLEMENTATION` remains in the not-yet-promoted candidate state |
| `PYTHONPATH=src ./.venv/bin/python -m uncertainty_permission_simulation.cli validate experiments/configs/sensitivity_information_latency_v1.yaml` | pass as blocked candidate; config hash `c4314bc355275289014b5ca63861cd0b7e920c2bb5b99d156f61ecd88173d97b`; only `FREEZE_MANIFEST_IMPLEMENTATION` remains in the not-yet-promoted candidate state |
| `./.venv/bin/python scripts/validate_plan.py` | pass: eight slices, three primary hypotheses, five policies, 39 audit questions, nine deferred items, and 10,000-word ceiling |
| `./.venv/bin/python scripts/validate_slice0.py` | pass: 10 sources, 10 claims, two profiles, 12 YAML files, and 95 diagnostics |
| `PYTHONPATH=src ./.venv/bin/python scripts/validate_slice3.py` | pass: 15 development families, 75 family-policy cells, stored pilot receipt, and no confirmatory output |
| `PYTHONPATH=src ./.venv/bin/python -m pytest -q` | pass: 178 tests |
| `./.venv/bin/python -m py_compile ...` and `git diff --check` | pass |

No confirmatory scenario was executed or inspected. The protocol remains version `0.2`, both configs remain `blocked`, and `docs/FREEZE_MANIFEST.json` does not exist.

## Slice 4 Freeze Receipt

Status: complete; immutable confirmatory freeze issued; Slice 5 execution not started

Frozen baseline commit: `0b8e890b0ed7a773cfaf328997a3e865ded3457a`

Freeze manifest: `docs/FREEZE_MANIFEST.json`

Freeze ID: `UPS-CONFIRMATORY-FREEZE@1`

Manifest SHA-256 identity: `35f360d81e7eebe1effeae813f4144991b0fa043001df6d920d3f8592bfee65c`

Created at: `2026-11-01T19:35:05.140725+00:00`

### Frozen design identities

- 77 hashed files across the protocol/formal documents, configs, executable code, verification code and tests, formal data, source records, scenarios, validation receipts, and pilot receipts.
- Protocol, preregistration, formal model, and representation-preservation fixture promoted to version `1.0` before the baseline commit and before any confirmatory output existed.
- Core config hash: `f3e3b06d9ef76aba35e3abad60dbc6595d5a28edb63cb916a8ed52d9ea6e179b`.
- Core scenario hash: `16bdb11bdf3dba909f4f71feaf25acefebd72d1ca21e61efe2c38265f2607506`.
- Core seed inventory: 3,240 initial seed IDs, hash `f4967748d83393b82a5f3c05442438798e9343fa708aeb0483ddc46ece62bfcb`.
- Sensitivity config hash: `9e2aabd38cb2306c443aa113595dfebd4dbcf73bf4ad28f839d55eb378b40ba7`.
- Negative-control receipt hash: `ed9c0462413d96db8b14ec44c2062fc2433df448ed29f95784560fa239d7a861`.
- Source identity: 10 selected Robodebt source records under the frozen local-record and authoritative-URL identity rule.
- Environment: CPython 3.14.4 on macOS arm64 with the exact dependency versions recorded in the manifest.

### Freeze verification

| Command | Result |
| --- | --- |
| `PYTHONPATH=src ./.venv/bin/python -m uncertainty_permission_simulation.cli verify-freeze docs/FREEZE_MANIFEST.json` | pass: 77 files; manifest identity `35f360d81e7eebe1effeae813f4144991b0fa043001df6d920d3f8592bfee65c` |
| `./.venv/bin/python scripts/verify_repo.py` | pass through Slice 4: manifest, core and sensitivity configs, negative controls, plan, Slice 0, Slice 3, and full tests |
| `PYTHONPATH=src ./.venv/bin/python -m pytest -q` | pass: 178 tests |
| no-output guard | pass: neither confirmatory output directory contains a file |

The manifest is immutable and rejects file-hash, file-size, category, inventory, interpreter, platform, or dependency drift. No confirmatory scenario was executed or inspected during promotion or issuance. Slice 5 may begin only with the manifest-gated append-only runner.

## Slice 5 Initial Core Run Receipt

Status: complete; initial 30-replication core analyzed; extension not authorized; sensitivity not started

Execution date: 2026-11-01

### Execution and completeness

- Executed `CONFIRMATORY-V1` through the manifest-gated append-only runner under manifest identity `35f360d81e7eebe1effeae813f4144991b0fa043001df6d920d3f8592bfee65c`.
- Created exactly 16,200 attempt artifacts: 108 families × 30 paired replications × five policies. No attempt was retained on the first pass because the output boundary was empty.
- The observed first-to-last attempt-file span was 656.43 seconds, below the frozen 86,400-second core ceiling.
- Reconciliation found 16,200 expected and 16,200 observed attempts, with zero missing or unexpected IDs.
- A full runner replay created zero artifacts and retained all 16,200 after validating their self-hashes, manifest identities, config identity, and attempt identities.
- The append-only output tree contains 16,205 files and occupies approximately 67 MB. It remains in the repository's designed ignored `outputs/confirmatory_v1` location.

### Precision decision

- Maximum applicable primary-rate MCSE: `0.043316821013996636`, below target `0.05`.
- Maximum paired-contrast MCSE: `0.043316821013996636`, below target `0.06`.
- Both target flags are `true`.
- The preregistered family-wide extension rule therefore returns `extension_required: false`. Replications 31–60 are not authorized and were not executed.

### Artifact identities

- Run-index hash: `5153ce51558ce63db314b89e4cea206c345760d904dc5c54caec219a05d6a8d6`.
- Reconciliation hash: `89ff2c78d842459fb210dcae112ef0f725447ca8a090db8226e17cbd2b203d48`.
- Analysis hash: `bb486ee634365e53b7de464eb8cae8fc1e9169a29e1b6ad0ed3b496a684341cc`.
- Capacity/timeout figure hash: `d4ecc9c52ad16b758498c3e718f700a5cb225fde58dfcb05d38468aa2de018f9`.
- Information workload/burden figure hash: `fd8b122c9ca5932217e424575ac1faf0ca26b6cc503a1b81a810bd42214fbc83`.
- Deterministic re-analysis reproduced analysis hash `bb486ee634365e53b7de464eb8cae8fc1e9169a29e1b6ad0ed3b496a684341cc` without replacing the stored analysis or figures.

This receipt records execution integrity and the preregistered precision decision, not substantive interpretation. The sensitivity run remains separate and pending; the Slice 5 repository gate cannot pass until it is complete.

## Slice 5 Information-Latency Sensitivity Receipt

Status: complete; separately analyzed; not pooled with the core

Execution date: 2026-11-01

### Execution and completeness

- Executed `SENSITIVITY-INFORMATION-LATENCY-V1` through the manifest-gated append-only runner under manifest identity `35f360d81e7eebe1effeae813f4144991b0fa043001df6d920d3f8592bfee65c`.
- The sensitivity changes only the prespecified evidence-retrieval latency scale from 10 to 20 and uses its distinct frozen seed inventory. It is not part of the core family estimates.
- Created exactly 16,200 attempt artifacts: 108 families × 30 replications × five policies. The empty-boundary first pass retained zero prior attempts.
- The observed first-to-last attempt-file span was 658.64 seconds, below the frozen 86,400-second sensitivity ceiling.
- Reconciliation found 16,200 expected and 16,200 observed attempts, with zero missing or unexpected IDs.
- A full runner replay created zero artifacts and retained all 16,200 after validation. Deterministic re-analysis reproduced the stored analysis without replacing it or its figures.
- The sensitivity output tree contains 16,205 files and occupies approximately 67 MB. Combined core and sensitivity outputs contain 32,410 files and occupy approximately 134 MB in the designed ignored output locations.

### Precision report

- Maximum applicable primary-rate MCSE: `0.040510984272704297`, below the descriptive target `0.05`.
- Maximum paired-contrast MCSE: `0.040510984272704297`, below the descriptive target `0.06`.
- Both target flags are `true`.
- The sensitivity config prespecifies no extension. `extension_required` is `false`, and no additional sensitivity replication was executed.

### Artifact identities

- Run-index hash: `b4e2bd26a04b0390a9a206fb983f7e78b869a30e616a72aa36dbbbd656719ce7`.
- Reconciliation hash: `db8ccf476a4815f276cd5b3dc233d5c9fe37a7de296c687e1e031b0af23c5493`.
- Analysis hash: `0abaab09c09c94eb797d46ade1dbe5d7dd46c1ce85d515ba769ed4d1b5bc82db`.
- Capacity/timeout figure hash: `22f52e37eec54f33fa56e791ea0ed85f47a2afdc14370a77dd220b6e059d6a5c`.
- Information workload/burden figure hash: `76f25bfd8f4ac4f104ae61951c01cdbf4a8ff57405f3c633c8f11dcc67429062`.

### Slice 5 gate

`./.venv/bin/python scripts/verify_repo.py --through-slice 5` passes with the frozen manifest, core and sensitivity config identities, stored negative-control receipt, complete reconciliations and analyses, plan gate, Slice 0 gate, Slice 3 gate, and all 178 tests.

This receipt closes the prespecified simulation execution stage. It does not pool the sensitivity with the core, treat either run as a historical reconstruction, or add an unregistered primary claim. The staged project-lead comprehensibility review is now due before Slice 6 completion.

### 2026-11-11 execution-control amendment

The final sentence above records the rule in force when Slice 5 closed. It is superseded for current execution: no formal project-lead or external-reader comprehensibility return is required for Slice 6, release, or submission. P0, the Robodebt worked trace, the transfer canary, and their reference profiles remain internal consistency examples. Authors may use them for ordinary editorial checking, but the paper makes no usability, inter-rater reliability, or reproducible-classification claim. This amendment changes execution control only; it does not modify frozen protocol semantics, simulation inputs, outputs, estimands, or confirmatory artifacts.

## Slice 6 Release-Gate Drift Resolution

Status: complete; technical release gate restored without changing the immutable manifest

Date: 2026-11-11

The post-freeze Figure 3 renderer was initially placed under `scripts/`, whose complete Python inventory belongs to the 77-file scientific freeze. It was moved to `reporting/build_article_figure3.py`, a reporting-only tree outside the frozen simulation and verification inventory. The renderer reproduced Figure 3 byte-for-byte at SHA-256 `16d4f7d5fe5c30b7e22e44eedbe5124a963ad93459ef55880f11946b0c12ece1`.

The inventory repair exposed four earlier post-freeze execution-control edits: `docs/P0_USABILITY_WALKTHROUGH.md`, `scripts/validate_slice0.py`, `scripts/validate_slice3.py`, and `scripts/verify_repo.py`. All four were restored byte-for-byte to their manifest hashes. The retirement of formal comprehensibility review remains in non-frozen current-control documents and does not require a completed return. The restored verifier checks only for the retained optional-notes artifact.

Verification:

- direct SHA-256 comparison reports zero mismatches across all 77 manifest files;
- `reporting/build_article_figure3.py` reproduces the committed Figure 3 with no diff;
- `./.venv/bin/python scripts/verify_repo.py --release` passes through Slice 5 with manifest hash `35f360d81e7eebe1effeae813f4144991b0fa043001df6d920d3f8592bfee65c`, both frozen config identities, the stored negative-control receipt, all documentation gates, and 178 tests.

This is a technical repository release-gate result, not a submission-readiness receipt. The integrated manuscript, final citation/claim audit, and verified word count remain open Slice 6 work.

## Slice 6 Manuscript-Audit Candidate Merge

Status: applied with reviewed fixes; committed and pushed as `a366b6a`

Date: 2026-11-11

The manuscript-audit candidate was selectively merged rather than copied without review. The article retains all five substantive protocol steps while moving status/completeness machinery, receipt fields, the reference worksheet, and fixed worked-trace tables into `ARTICLE_SUPPLEMENTARY_MATERIAL.md`. The merge also restores the stronger problem-led abstract opening, narrows claims about oversight and the proposed diagnostics, corrects the description of bank-statement handling, preserves the distinction between automatic progression and robust permission, and restores the adverse-proxy interpretation for the information-first policy. Bibliographic years, authorship, titles, and publication details identified by the audit were corrected.

The data-and-code statement now records the repository's actual private-during-development status and promises public access before submission rather than claiming current availability. The article has 8,958 whitespace-delimited main-text words before the bibliography, leaving 1,042 words below the verified 10,000-word ceiling. The 1,732-word publication-facing supplement is tracked separately; its eligibility outside the paper ceiling still requires confirmation from the publisher.

Verification after the merge:

- `scripts/validate_plan.py` passes;
- `scripts/validate_slice0.py` passes;
- `scripts/validate_slice3.py --allow-confirmatory-output` passes;
- all 178 tests pass; and
- `scripts/verify_repo.py --release` passes with the unchanged 77-file manifest hash `35f360d81e7eebe1effeae813f4144991b0fa043001df6d920d3f8592bfee65c`.

This receipt confirms repository consistency, not publisher formatting, supplement eligibility, or submission readiness.

## Slice 6 Final Source Audit

Status: substantive verification of currently cited sources and artifacts complete; bibliographic fixes applied; release conditions remain

Date: 2026-11-11

The source audit checked the current manuscript rather than the earlier isolated audit workspace. Robodebt process claims were traced to the Commonwealth Ombudsman's 2017 and 2019 reports, the 2023 income-apportionment statement, the Royal Commission report, and the Royal Commission-hosted Deloitte process maps. The corrected treatment of bank-statement evidence, the early and enhanced OCI chronology, notice and timeout rules, recovery path, reassessment route, and terminology boundary matched their cited sources. Literature claims remained bounded syntheses and matched the cited publication scopes. This verified the then-current source set; the separate final literature-update search was subsequently completed and is recorded below.

The audit recomputed every headline simulation mean, family range, interval-direction count, censoring rate, run count, and sensitivity summary directly from the stored core and sensitivity analysis artifacts rather than from manuscript prose. It also inspected the fixed Robodebt worked trace and confirmed the article's event sequence. No substantive historical, legal, formal, trace, or numerical contradiction was found.

Nine bibliography entries were completed from publication records: Blackwell; El-Yaniv and Wiener; Franc and Průša; Gilboa and Schmeidler; Little; Moynihan, Herd, and Harvey; Prabhudesai et al.; Roehl; and Sterz et al. The evidence packet records the official full title for the 2023 Ombudsman source while preserving the frozen manifest's shorthand title and byte identity.

Verification after the corrections:

- `scripts/validate_slice0.py` passes with 10 sources, 10 claims, two profiles, 12 YAML files, and 95 diagnostics;
- all literature and historical URLs resolve through their publisher, DOI, or issuing-institution records, with access-control responses distinguished from dead links;
- stored core, sensitivity, trace, and figure artifacts are present;
- the call-counted main text remains 8,958 words because bibliography is excluded; and
- `scripts/verify_repo.py --release` passes with all 178 tests and the unchanged manifest hash `35f360d81e7eebe1effeae813f4144991b0fa043001df6d920d3f8592bfee65c`.

At this receipt stage, remaining release conditions included the deferred literature-update search, publisher-style formatting and rendered count, public repository availability before submission, confirmation that the 1,732-word supplement may sit outside the 10,000-word ceiling, and a final submission-readiness receipt. The literature update was subsequently completed and is recorded below.

## Slice 6 Final Literature Update

Status: final update search complete; comparison language and bibliography revised; frozen study unchanged

Date: 2026-11-11

The update repeated the ten original OpenAlex keyword strings for work dated 2025-01-01 through 2026-11-11, followed by targeted searches combining evidence, automatic action, permission, timeout/default behavior, human review, queue capacity, contestability, and restoration. Candidate records were checked against publisher, DOI, or arXiv pages. This remains a structured update rather than a systematic review or an exhaustive absence claim.

The update added seven manuscript references covering evidence-supported action, provenance-sensitive action selection, freshness- and workload-constrained automation, queue-aware human-AI service, welfare-administration oversight, and a functional effective-control diagnostic. Hardy's Oversight-to-Control framework is the closest new institutional comparison; Lin et al., Liao et al., and Deng are the closest new evidence-to-action comparisons; and Wang and Rachev plus Montanari, Scarsini, and Perchet narrow the finite-capacity positioning. None of the screened works combined the article's evidence-refinement permission invariant, independent-support exception, fixed-rule dynamic stress test, contestability and restoration semantics, and source-bounded Robodebt application.

The manuscript now states what these works already contribute and narrows its distinction accordingly. No formal definition, application mapping, scenario, parameter, policy, seed, metric, stored result, or interpretation of a quantitative result changed. The call-counted main text is 9,045 words excluding bibliography, leaving 955 words below the verified ceiling.

Verification after the update:

- all seven new DOI or arXiv identifiers resolve; the SAGE landing page returns access-control status `403` after DOI redirection rather than a dead-link status, while the other six return `200`;
- `scripts/validate_plan.py` passes with eight slices, three primary hypotheses, five policies, 39 audit questions, nine deferred items, and the unchanged 10,000-word ceiling;
- `scripts/validate_slice0.py` passes with 10 sources, 10 claims, two profiles, 12 YAML files, and 95 diagnostics; and
- `scripts/verify_repo.py --release` passes with all 178 tests and the unchanged manifest hash `35f360d81e7eebe1effeae813f4144991b0fa043001df6d920d3f8592bfee65c`.

At this literature-update stage, remaining release conditions were publisher-style formatting and rendered count, public repository availability before submission, confirmation that the then-publication-facing supplement could sit outside the 10,000-word ceiling, and a final submission-readiness receipt. The local-readiness receipt below supersedes those packaging conditions.

## Slice 6 Local Submission Readiness Receipt

Status: complete locally; public-repository activation intentionally deferred

Date: 2026-11-13

The integrated article now contains the complete five-step protocol and its worked Robodebt conclusion without depending on supplementary material. The former publication-facing supplement is an optional online technical appendix: it preserves implementation-level status codes, receipt fields, worksheets, and trace detail, but may be withheld without changing the article's claims or interpretation. This removes supplement eligibility as a submission dependency.

The conservative Markdown-source count is 9,228 whitespace-delimited words before the bibliography, leaving 772 words below the 10,000-word ceiling. A document-order count of the rendered Word content is 9,208 pre-reference word tokens. The conservative source count controls. The APA review copy contains 46 pages, two tables, three figures with alternative text, 33 hyperlinks, and three sections. All pages were visually inspected after regeneration; a page-44 reference collision was corrected by adding invisible URL break opportunities in the reporting-only exporter. Metadata was scrubbed, the DOCX archive is intact, and the accessibility audit reports zero high-, medium-, or low-severity findings.

Final verification:

- `scripts/validate_plan.py` passes with eight slices, three primary hypotheses, five policies, 39 audit questions, nine deferred items, and the 10,000-word ceiling;
- `scripts/validate_slice0.py` passes with 10 sources, 10 claims, two profiles, 12 YAML files, and 95 diagnostics;
- `scripts/validate_slice3.py --allow-confirmatory-output` passes;
- all 178 tests pass; and
- `scripts/verify_repo.py --release` passes with release status `true`, unchanged manifest hash `35f360d81e7eebe1effeae813f4144991b0fa043001df6d920d3f8592bfee65c`, and the stored core, sensitivity, and negative-control identities.

The only remaining external activation at this stage was to make the project repository public and confirm that the data-and-code link resolved before submission. That action was intentionally project-lead controlled and was completed on 26 November 2026. Current completion evidence is maintained in `docs/EVIDENCE_PACKET.md`; this historical receipt records the earlier local-readiness state.

## Slice 6 Call-Fit Editorial Revision

Status: complete; frozen study unchanged

Date: 2026-11-16

The manuscript was evaluated against the call's originality, thematic relevance, policy relevance, concrete organizational consequence, actionable-insight, and interdisciplinary-accessibility criteria. The resulting editorial pass foregrounded AI-enabled workflows in the abstract and introduction, stated the bounded original contribution affirmatively, added a plain-language bridge into the formal model, replaced several bare policy IDs with descriptive labels, added an owner–intervention–tradeoff implementation map, and tied the conclusion explicitly to organizations integrating AI-generated classifications, recommendations, summaries, and agent actions.

No formal definition, source mapping, scenario, parameter, policy, seed, metric, stored result, quantitative interpretation, or claim boundary changed. The revision adds no practitioner-usability, field-transfer, historical-causation, legality, or general-safety claim. The conservative source count is 9,558 words before the bibliography, leaving 442 below the verified ceiling; the rendered Word count is 9,536 pre-reference tokens. The regenerated, metadata-scrubbed APA review copy contains 48 pages, two tables, three figures, 33 hyperlinks, and three sections.

## Slice 6 High-Value Clarity Revision

Status: complete; frozen study unchanged

Date: 2026-11-18

The manuscript received a surgical clarity pass focused on high-friction reader transitions. It now explains effective review before introducing formal labels, separates the four evidence layers in plainer language, gives the formal-model decision rule before its notation, explains refinement coverage without leading with certificate taxonomy, divides the Robodebt crosswalk into evidence, operational-routing, and repair claims, defines the simulation run and first-in, first-out queue plainly, and states the information-first measurement failure and protocol instructions more directly. Review corrections restored the complete effective-review conditions and the information-first policy's frozen applicability boundary.

No formal definition, source mapping, scenario, parameter, policy, seed, metric, stored result, quantitative interpretation, or claim boundary changed. The revision preserves the robust-permission, gate-safety, effective-review, correction, and restoration distinctions and adds no practitioner-usability, field-transfer, historical-causation, legality, or general-safety claim. The conservative source count is 9,589 words before the bibliography, leaving 411 below the verified ceiling; the rendered Word count is 9,567 pre-reference tokens. The regenerated, metadata-scrubbed APA review copy contains 48 pages, two tables, three figures, 33 hyperlinks, and three sections. All pages were visually inspected; accessibility, archive, image, and section audits pass.

## Slice 6 Simulation-Contribution Refocus

Status: complete; frozen study unchanged

Date: 2026-11-18

The manuscript now distinguishes the logical consequences of authored policy rules from the dynamic quantities produced by execution. Fail-open and fail-closed rules determine the direction of timeout consequences; the simulation estimates how often finite capacity activates those consequences across the designed parameter space and preserves their coupled effects on queues, holding, exposure, interactions, workload, censoring, and the registered latency sensitivity. The synthesis also reports that the third research question is only partly answered.

No formal definition, source mapping, scenario, parameter, policy, seed, metric, stored result, quantitative value, or claim boundary changed. No post hoc factor-marginal analysis was added. The revision is therefore an editorial clarification within the existing freeze rather than a new confirmatory result.

The conservative source count is 9,667 words before the bibliography, leaving 333 below the verified ceiling; the rendered Word count is 9,645 pre-reference tokens. The regenerated and metadata-scrubbed APA review copy contains 48 pages, two tables, three figures, 33 hyperlinks, and three sections. All pages were visually inspected after export.

## Slice 6 Targeted Venue-Fit Bridge

Status: complete; frozen study and field-transfer boundary unchanged

Date: 2026-11-18

The manuscript now states explicitly that its emerging-technology connection is functional rather than historical. Contemporary AI-generated classifications, summaries, recommendations, and records can occupy the same organizational position between evidence and downstream permissions that the formal model analyzes. Robodebt remains a documented institutional testbed for the sequence from evidentiary transformation through automated action, review, and reassessment, not a contemporary-AI equivalent, prevalence estimate, causal demonstration, or demonstration of complete restoration.

The governance section adds a prospective organizational use: before rollout or material workflow change, compare matched representations of the same output through the actual downstream rules and stress the resulting action-binding gate under expected and adverse load. This is an ex ante process-red-team application, not evidence that current deployments reproduce the Robodebt pattern.

No formal definition, source mapping, scenario, parameter, policy, seed, metric, stored result, quantitative value, interpretation, field-transfer status, or claim boundary changed. The conservative source count is 9,805 words before the bibliography, leaving 195 below the verified ceiling; the rendered Word count is 9,785 pre-reference tokens. The regenerated and metadata-scrubbed APA review copy contains 49 pages, two tables, three figures, 33 hyperlinks, and three sections. All 49 pages were visually inspected after export; accessibility, archive, image, and section audits pass.

## Slice 6 Author Identity Packaging

Status: complete locally; organizational affiliation intentionally unstated

Date: 2026-11-18

The manuscript title page now identifies Eli Talbert and supplies `etalbert102@gmail.com` as the correspondence address. No organizational affiliation or employer endorsement is asserted. The reporting-only exporter reproduces the same block while metadata scrubbing remains in place.

No scientific definition, source mapping, design element, result, interpretation, or claim boundary changed. The conservative source count is 9,809 words before the bibliography, leaving 191 below the verified ceiling; the rendered Word count is 9,789 pre-reference tokens. The regenerated APA review copy contains 49 pages, two tables, three figures, 33 hyperlinks, and three sections. All 49 pages were visually inspected after export; accessibility, archive, image, section, metadata, and tracked-change checks pass.

## Post-Slice-6 Goldfish Correction and Second Freeze

Status: executable specification bridge closed; corrected suites reconciled; manuscript and package revised; release gate passes

Date: 2026-11-19

The comprehensive Goldfish review found that the first confirmatory runtime stored the evaluation-specification identifier without invoking the general action-support rule. The corrected compiled configuration contains a content-addressed evaluation specification, action-specific support rule, finite exact refinement certificates, and implementation hash. The simulator now invokes that rule across every certified refinement at routing and action time and records the specification, implementation, certificate, evidence-state, and robust-support identities in its receipts. Unit coverage includes both supported and unresolved evidence states.

The pre-correction manifest and attempts were preserved. A second 77-file freeze, `UPS-CONFIRMATORY-FREEZE@2`, has manifest self-hash `9d0d2ed34f74608e5aed96b6a28d81ded2d6d15bba552be91706c5ce862b2801`. Both 16,200-attempt suites were rerun and reconciled. Structured comparison with the archived analyses found exact equality for `cell_summaries`, `paired_estimates`, `precision`, and `common_random_number_diagnostics` in both suites. The corrected core and sensitivity analysis self-hashes are `4d549f5e1fed84f294052749d9987d807e9fe2199843b44d7eb7aece867b36bd` and `f1cbc3437418e803510483a080052444ce75658df42a95fcd5f4f6922f637452`. The correction receipt is `docs/EVALUATION_SPECIFICATION_CORRECTION.md`.

The manuscript now states the executable binary support condition, correction and rerun history, U3 applicability boundary, retrieval-latency sensitivity scope, terminal non-absorption boundary, evidence-layer architecture, bounded originality claim, and current-AI use more directly. It contains 9,912 conservative source words before the bibliography. The APA review copy contains 49 pages, three tables, three figures, 31 external hyperlinks, and three sections; every page was visually inspected after regeneration. No result, scenario, policy, parameter, seed, estimand, or claim boundary changed.

Exact final verification commands:

```bash
PYTHONPATH=src .venv/bin/python scripts/validate_plan.py
PYTHONPATH=src .venv/bin/python scripts/validate_slice0.py
PYTHONPATH=src .venv/bin/python scripts/validate_slice3.py --allow-confirmatory-output
PYTHONPATH=src .venv/bin/python -m uncertainty_permission_simulation.cli verify-freeze docs/FREEZE_MANIFEST.json
PYTHONPATH=src .venv/bin/python -m pytest -q
PYTHONPATH=src .venv/bin/python scripts/verify_repo.py --release
```

Results: plan valid with eight slices, three primary hypotheses, five policies, 39 audit questions, nine deferred items, and a 10,000-word ceiling; Slice 0 valid with 10 sources, 10 claims, two profiles, 12 YAML files, and 95 diagnostics; Slice 3 engineering gate passed; freeze verification returned `status: ok`; all 180 tests passed; and the repository verifier returned `release: true` under the second manifest. The working-tree base is commit `dd6df521c212f45978417f2e43c9f2003bed9271`; the correction remains uncommitted pending project-lead instruction.

Residual release condition: the repository remains intentionally private. The manuscript contains no dead placeholder link; exact public repository and evidence-packet URLs must be inserted and tested from a logged-out session after public activation and before submission. No reader study, external-reader return, formal comprehensibility review, usability claim, or supplement assumption is required.

## Second Goldfish Audit, Freeze 3, and Final Rerun

Status: executable provenance closed; Freeze 3 suites reconciled; result-bearing fields unchanged

Date: 2026-11-20

The second Goldfish audit found four remaining implementation and provenance defects: the certificate did not carry a complete coverage claim, action identity was keyed only by action type, evaluation-bridge receipts were not available as compact attempt-level artifacts, and the second freeze's creation-head field did not identify the commit containing its exact bytes. The repair adds an external versioned evaluation specification with explicit generator, assumptions, exclusions, coverage argument, proof identity, and conclusion mode; exact symbolic and case-specific action comparison; stored attempt and analysis bridge receipts; and release verification of the entire compact result chain.

The executable repair was committed at `dc96716c0865517ab0f61700fb0a06ca39d0042a` before freeze creation. `UPS-CONFIRMATORY-FREEZE@3` has manifest self-hash `47170f8cb450709b19f0bf47b48b887208ee75cde07dbf1ee34169891f6b9c6b` and inventories 79 frozen files from that clean commit. The historical Freeze 2 manifest is preserved, and `FREEZE_COMMIT_ATTESTATIONS.json` verifies all 77 historical blobs against commit `74d657e42a60c28f7ab2675d8934cd11b2afd1e9`.

Both 16,200-attempt suites were rerun. The core run-index, reconciliation, analysis, and bridge-summary hashes are `5ff83bdd32a9231d6e5333a3ce30365f54da47256a52a2a78727caa06387e676`, `58f27a685d1b7b5891765ec4f1b0faab34bc2077f98a5aa8edc6ce87e7e58e64`, `b3c2fde249fe38bc6778edac77cfd929144ddc48a8c41a150a97518636752112`, and `da3388f3e2d7e45a668849a96d76b12ccd7a9777eaee2cb9ebe9751c29ae31dd`. The sensitivity equivalents are `68b06d4b670bc2b8be33bde1f495e5fea9e4a1766c946be78230399a120f3d2f`, `35861361f474c8a08ceddc9682e91bd778de669b7a6819a166ab66112b1a5c4a`, `210b211cc4893411813e4c747f8491f83121515d0ccf868e7be36ce5e91095f4`, and `9c48733e8ea16e25af96b552d4b6a1eb3ebbfac344ada9cb18c88c9b22216c71`.

Across the suites, 2,592,000 routing/action comparisons produced zero mismatches. Structured comparison against the preceding corrected analyses found exact equality in `cell_summaries`, `paired_estimates`, `precision`, and `common_random_number_diagnostics`. All 182 tests pass. The manuscript and evidence package now use Freeze 3 identities, define modeled downstream exposure consistently, correct diagnostic ownership, distinguish four evidentiary layers from the prospective protocol layer, and include the author's independent-researcher affiliation. The source count is 9,719 words before the bibliography, leaving 281 under the call ceiling. The final APA export contains 47 pages; every page was visually inspected, including the Figure 2 note and landscape Table 3 transitions.

## Slice 6 Argument-Progression Pass

Status: through-line tightened; manuscript and APA export synchronized

Date: 2026-11-20

A cold-read structural audit tested whether each section answered the question created by the preceding section. The revision signposts the controlled pair as the domain-neutral mechanism test, recasts information first as an empirical policy comparison rather than a premature result, moves the detailed terminal-path pattern from the Results opening to the censoring subsection, adds an explicit bridge from the formal rule, documented application, and dynamic simulation to the five-step protocol, and identifies the fixed Robodebt pair as an application of those steps.

No formal definition, source mapping, design element, result, quantitative value, interpretation, or claim boundary changed. The conservative source count is 9,813 words before the bibliography, leaving 187 below the ceiling. The regenerated APA export contains 47 pages, three tables, three figures, and three correctly oriented sections; every page was visually inspected at full resolution. Accessibility, archive, image, and section checks pass, as do the release verifier and all 182 tests.

## Slice 6 Focused Concreteness Pass

Status: concrete examples strengthened; scientific and historical boundaries unchanged

Date: 2026-11-20

The revision names exact actions in the abstract and introduction, carries the Robodebt mapping into the formal-model opening, explains the fail-open contrast as a change in what unfinished review does, maps the five protocol steps explicitly onto the fixed Robodebt pair, and replaces the undefined transfer-canary label in the manuscript with the LLM-summary example. The pass adds no case, result, estimand, historical attribution, usability claim, or field-transfer claim.

The conservative source count is 9,882 words before the bibliography, leaving 118 below the ceiling. The regenerated APA export contains 48 pages, three tables, three figures, and three correctly oriented sections; every page was visually inspected at full resolution. The exporter now starts references with a heading-level page break, preventing a trailing page-break paragraph from creating a blank page. Accessibility, archive, image, and section checks pass, as do the release verifier and all 182 tests.

## Slice 6 Precision Pass

Status: controlled-pair wording and audit trace synchronized

Date: 2026-11-20

The fixed Robodebt pair now names access and clocks explicitly among the held-fixed variables, matching the canonical bounded trace and evidence packet. This receipt distinguishes the precision cleanup from the preceding concreteness pass. No formal definition, source mapping, design element, result, quantitative value, interpretation, or claim boundary changed.

The conservative source count is 9,884 words before the bibliography, leaving 116 below the ceiling. The regenerated APA export contains 48 pages, three tables, three figures, and three correctly oriented sections; every page was visually inspected at full resolution. Accessibility, archive, image, and section checks pass, as do the release verifier and all 182 tests.

## Slice 6 Paragraph-Transition Pass

Status: paragraph handoffs tightened; claims and architecture unchanged

Date: 2026-11-20

The revision makes the manuscript's paragraph progression explicit at six high-value joins: findings to measurement limits, pre-action review to post-action repair, kernel neutrality to the evaluation specification, terminal-path description to validation and sensitivity, worked trace to component-local checks and intervention ownership, and the layered limitations sequence. It changes no formal definition, source mapping, design element, result, quantitative value, interpretation, or claim boundary.

The conservative source count is 9,914 words before the bibliography, leaving 86 below the ceiling. The regenerated APA export contains 48 pages, three tables, three figures, and three correctly oriented sections; every page was visually inspected at full resolution. Accessibility, archive, image, and section checks pass, as do the release verifier and all 182 tests.

## Slice 6 Targeted Anti-Slop Pass

Status: formulaic prose reduced; claims and evidence unchanged

Date: 2026-11-20

A targeted prose pass replaced checklist-like contribution language, rewrote the most symmetrical literature-synthesis paragraph, removed the all-purpose use of “bounded,” and clarified Robodebt scope and transfer wording. Follow-up review replaced a vague timeout phrase with “declared timeout consequences” and recast the hypothetical LLM example as an instantiation rather than evidence that the procedure works. These changes affect no formal definition, source mapping, design element, result, quantitative value, interpretation, or claim boundary.

The conservative source count is 9,893 words before the bibliography, leaving 107 below the ceiling. The regenerated APA export contains 47 pages, three tables, three figures, and three correctly oriented sections; every page was visually inspected at full resolution. Accessibility, archive, image, and section checks pass, as do the release verifier and all 182 tests.

## Freeze 4 Bounded Endpoint Repair and Release Audit

Status: complete locally; unsupported worked-example endpoints removed; public activation deferred

Date: 2026-11-21

The final manuscript audit retained the documented failed-notice setup and five-step Robodebt application but removed substantive claims that the fixed trace demonstrated recovery-path avoidance or failed restoration. The article and supplement now stop at the supported comparison—impute and progress versus information-first holding—and name the records, disposition, recovery rule, correction timing, restoration dependencies, consequence baseline, and observation rule required to establish later endpoints. Scripted recovery and restoration events remain part of the immutable software oracle but no longer serve as article results. The historical enhanced-profile F1 verdict is `unassessable`, while structural compatibility and the downstream-guard limitation remain.

The isolated manuscript audit completed 24 stages and one repair round. All five automatic corrections passed coverage. The project lead resolved the operation-cap and figure-delivery flags without adding a thirteenth operation or dropping any exhibit. The adjacent audit pipeline corrected its coverage prompt to match its automatic-correction-only validator; all 31 pipeline tests pass at `f4b39e1`.

The final article contains 9,544 whitespace-delimited words before `References`, leaving 456 below the call ceiling. The APA review copy contains 47 pages, three tables, three figures, and three correctly oriented sections. Every final page was inspected; ZIP integrity, accessibility, image, and section audits pass with zero accessibility findings. The project passes 209 tests, the repository verifier returns `release: true`, and active Freeze 4 verifies 84 files at manifest hash `bd330d56273ae7a85aed872b5e1442400b02b1f6b822c1fa6154ae2de5d62c63`. The audited manuscript package is commit `d7e193f`.

The only remaining external action is public repository activation followed by a logged-out URL check. That action remains under project-lead control.

## Slice 8 Final Compression Pass

Status: manuscript compressed; scientific design and frozen results unchanged

Date: 2026-11-22

The final editorial pass removed repeated scope caveats, duplicated definitions, internal field-language, and redundant transitions. It retained the robust-permission rule, documented Robodebt mapping, dynamic simulation results, five-step protocol, and all claim boundaries. It added a static workload-capacity benchmark to distinguish the analytical overload bound from what the dynamic simulation contributes, and it states explicitly that the framework and application were developed with knowledge of Robodebt.

The call-counted source now contains 7,144 whitespace-delimited words before `References`, 2,400 fewer than the 9,544-word audited candidate and 2,856 below the call ceiling. A post-compression precision check restored the reviewer-to-executor authorization chain, defined unsupported progression operationally, and stated the refinement-coverage condition for an F1 pass. The regenerated APA review copy contains 39 pages, three tables, three figures, and three correctly oriented sections. Every page was visually inspected after export. ZIP integrity, accessibility, image, and section audits pass with zero accessibility findings. All 209 tests pass, active Freeze 4 verifies, and the repository verifier returns `release: true`. The compressed Markdown and Word hashes are `b3ae2596cd3ac28ab1defc01f7bef2dd392bf0c0327b24136c1c8a4a451a5163` and `45f2c4d3deb421a6aece2f873814747988cea0ecf4bea468111102d60cd048b8`.

## Freeze 5 Reporting Decomposition Repair

Status: Slice 0 in progress; bounded post-result reporting repair opened

Date: 2026-11-22

External review correctly identified that the published `unsupported_progression` union does not tell readers whether progression lacked evidentiary support, timely review authorization, or both. Runtime telemetry owns those facts, but Freeze 4 stored rows omit their overlap and exclusive components. The review also identified missing U3 stage accounting and insufficient manuscript disclosure of Freeze 4's post-result origin. Under the repository claim contract, these are metric and supported-conclusion changes and therefore require a new freeze and replay rather than a prose-only patch.

The governing contract was the Freeze 5 reporting-decomposition and replay plan recorded in repository history. Policies, transitions, scenarios, parameters, seeds, queues, events, and the evaluation specification were forbidden to change. Repository publicity remained outside that repair.

Slice 0 baseline closed with `PLAN_VALID`, `SLICE0_VALID`, 209 passing tests, `release: true`, and active Freeze 4 verification over 84 files at manifest hash `bd330d56273ae7a85aed872b5e1442400b02b1f6b822c1fa6154ae2de5d62c63`. Residual risk is confined to the reporting repair: the new stored partition and stage identities have not yet been implemented or replayed.

### Slice 1 — Reporting schema and Freeze 5 infrastructure

Status: implementation and rehearsal complete; clean-input commit and Freeze 5 issuance pending

The stored attempt row now carries an exclusive evidence-only, authorization-only, and joint failure partition; both overlapping unions; request-rate observability; and sequential evidence-acquisition counts. Validation fails closed unless the exclusive components conserve `unsupported_progression`, the unions reconstruct from those components, retrieved evidence is bounded by requests, and U3 evidence stages conserve both supported progression and review entry. Production analysis adds a U2O failure decomposition and U3 stage-accounting summary, each with an explicit non-causal claim boundary. Attempt and analysis schema identities advance to versions 4 and 3 respectively.

Freeze 5 infrastructure uses `CONFIRMATORY-V4`, `SENSITIVITY-INFORMATION-LATENCY-V4`, V4 output roots, `SLICE4-NEGATIVE-CONTROLS@4`, and `UPS-CONFIRMATORY-FREEZE@5`. The exact Freeze 4 manifest is archived as `docs/FREEZE_MANIFEST_V4.json` and commit-attested at creation head `d7e84946a126ec700e00336bdcef4e42603045b8`; historical attestations self-verify at hash `807dc8bc879cb4b50de309b5c439d92356fdc6f58dddbecfdebcfcdbc7a8ec68`. The regenerated negative-control receipt passes at hash `25a2a4107258f7ef43ab912b4f11894d74d76df222da2b747653cb997db09a81`.

The full development pilot was replayed through the repaired row and analysis path. Its receipt hash is `8396c3c926a56271b98046344c54ed05be30e6db3f0696a44bf6d3eeff22d29a`; the Slice 3 reporting rehearsal passes. `validate_plan.py`, `validate_slice0.py`, both production config validators, historical attestation verification, and all 218 tests pass. No confirmatory or sensitivity case has been executed under Freeze 5. Remaining risk is the declared Slice 2 boundary: the reviewed executable inputs must be committed from a clean tree, the stale active-manifest copy retired, and the new manifest issued before any V4 output is generated.

The executable reporting repair was committed at `05f4638`. From that clean input commit, `UPS-CONFIRMATORY-FREEZE@5` was issued over 85 files with manifest self-hash `d18c7377c6b84d6ac4748ab6be9ab512c2d76cc958b2273bd2a78737957fd4ea`. Active-freeze verification, Slice 0 validation, and the through-Slice-4 repository gate pass; the gate confirms that neither V4 output root existed at issuance. The manifest now authorizes only the declared V4 replay.

### Slice 2 — Freeze 5 replay and differential proof

Status: complete; compact result chain and audit generated

The core and information-latency suites each created 16,200 new attempts under Freeze 5. Reconciliation observed exactly 16,200 of 16,200 expected attempts, with hashes `b1f854c17ce8c8a423b183e2d9ca9219d7c08473fc4ebd073a8d0b32c3596500` and `c6c8cc5aed45b415070f86e8fdfc4a0782d3027efd327e811e0fa54aaadd2173`. Both stopped at the frozen 30 replications because the precision targets were met. Core analysis hash `7bf7ee0a3ef39b355bcb9f7ddcf9320787b954e6ebbf9f83faa1e62210b98ba0` and sensitivity analysis hash `3a67f1c898a90296ebde3c0d29bee843edfef840c7f1cd2e0ecd2c0b9fab62a7` reproduced exactly on repeat analysis. Repeat run commands created zero attempts and retained all 16,200 in each suite.

The Freeze 4/5 differential audit paired all 32,400 attempts. Cohort hashes, complete event hashes, event counts, evaluation-bridge receipts, top-level study identities, all shared row fields, and all pre-existing analysis fields are exact. The only systematic compiled-configuration hash difference is the expected executable-receipt identity change after reporting code advanced. The machine audit passes at hash `edab65cb1e809a5af30f5e855e2aaa402831a00230b8291b5f991c4e8843bce8`. The through-Slice-5 repository gate passes with all 218 tests.

The new core decomposition reports fail-open unsupported progression of 0.476211: 0 evidence-only, 0.104603 authorization-only, and 0.371609 joint evidence-and-authorization failure. The U3 stage accounting reports 0.573248 adequate response evidence, 0.426752 retrieval requests, 0.255529 successful retrieval, and 0.171223 unresolved after acquisition/review entry; final unresolved states divide into 0.162415 evidence requested and 0.008808 held. These are sequential accounting quantities, not independent component effects. Manuscript and exhibit integration remains Slice 3–4 work.

### Slices 3–4 — Reporting integration and release closeout

Status: complete locally; public activation deferred

The manuscript, methods/results extract, supplement, Table 3, Figure 3, APA Word export, evidence packet, submission receipt, and Freeze 5 repair receipt now report the versioned decomposition. The article distinguishes authorization-only failure from joint evidence-and-authorization failure, reports U3 stages as sequential accounting, states that no post-request evidence-response cycle is modeled, and distinguishes the Robodebt rule-level F1 result under the study specification from actual-case unassessability. It discloses the post-result origin of Freezes 4 and 5 and does not treat behavioral identity as eliminating outcome-selection risk.

Table 3 contains eight nonredundant quantities and conserves the 0.476211 fail-open union. Figure 3 panel C now displays U3 evidence and review stages rather than selected factor margins. Both builders were run twice; their stored byte hashes reproduced as `069ceed4f352f21ce52fc635d75e456326cfa39b93619a7a0d1249801dbb68d6` for Table 3 and `9cb0c63d40a656496e244fb69168e7d0c71c5acb6d5260427c48abfaf8a6c485` for Figure 3. The differential-audit builder also reproduced twice with machine audit hash `edab65cb1e809a5af30f5e855e2aaa402831a00230b8291b5f991c4e8843bce8` and zero blocking mismatches across 32,400 pairs.

The APA export contains 41 pages, three tables, three inline figures, and portrait/landscape/portrait sections. Every page was inspected at full resolution. ZIP integrity passed; the accessibility audit returned zero high-, medium-, or low-severity findings; image, heading, style, and section audits found no blocking defect. Sparse lead-in space before two full-page figures reflects intact-exhibit placement rather than missing or clipped content.

Final commands included:

```bash
python3 reporting/build_freeze5_differential_audit.py
python3 reporting/build_article_table3.py
python3 reporting/build_article_figure3.py
python3 scripts/validate_plan.py
python3 scripts/validate_slice0.py
python3 scripts/validate_slice3.py --allow-confirmatory-output
PYTHONPATH=src .venv/bin/python -m uncertainty_permission_simulation.cli verify-freeze docs/FREEZE_MANIFEST.json
.venv/bin/python scripts/verify_repo.py --release
python3 .../documents/scripts/a11y_audit.py docs/ARTICLE_MANUSCRIPT_APA.docx
python3 .../documents/scripts/images_audit.py docs/ARTICLE_MANUSCRIPT_APA.docx
python3 .../documents/scripts/section_audit.py docs/ARTICLE_MANUSCRIPT_APA.docx
python3 .../documents/scripts/heading_audit.py docs/ARTICLE_MANUSCRIPT_APA.docx
python3 .../documents/scripts/style_lint.py docs/ARTICLE_MANUSCRIPT_APA.docx
unzip -t docs/ARTICLE_MANUSCRIPT_APA.docx
```

Results were `PLAN_VALID`, `SLICE0_VALID`, Slice 3 engineering pass, active Freeze 5 verification over 85 files, 218 passing tests, and `release: true`. The repaired manuscript contains 7,504 whitespace-delimited words before `References`. The implementation package is commit `d1b4224`.

Residual risks are explicit: the designed grid is not a historical calibration; U3 stages do not identify component effects and stop after an evidence request; terminal resolution and overall policy value remain unestimated; rule-level Robodebt failure does not decide an actual case; and the repository is not yet publicly reachable. Public activation and a logged-out URL check require separate project-lead action.

## Post-Freeze 5 Clarification Pass

Status: complete; reporting clarifications only

Date: 2026-11-24

Informal pre-submission feedback prompted a bounded clarification pass. The manuscript now explains that U2C and U2O deliberately route every potential progression through the same modeled review service, including cases with sufficient period evidence, and that their activation rates should not be transferred to an unresolved-only review gate. It identifies the evidence-only fail-open zero as rule-implied rather than estimated, scopes the Robodebt same-total counterexample to employment intervals containing non-benefit fortnights, records that other interval structures require separate action-specific analysis, and adds the missing post-request response-cycle limitation. Wording now describes Freeze 5 as following informal pre-submission feedback. No policy, transition, scenario, parameter, seed, queue, event, stored result, formal definition, or quantitative estimate changed; no new freeze or simulation replay was required.

Table 3 was regenerated with a null MCSE for the rule-implied zero. Its JSON SHA-256 is `d17705e410c5a0dd285a87b2aac8b4bc65fbe897e57ff6321358c4de6b46870f` and internal hash is `6ff5645b9f894bc6a107c890c50e61ee28b41835c9aecbf532566adc9edb26bd`. The manuscript contains 7,648 whitespace-delimited words before `References`, leaving 2,352 below the call ceiling. The regenerated APA copy contains 41 pages, three tables, three figures, and three correctly oriented sections. Changed pages and the final dated availability statement were visually inspected; ZIP integrity and accessibility, image, heading, style, and section audits pass with zero accessibility findings. The repository remained private in a logged-out check on 24 November 2026; activation remains a separate project-lead action.

## Reader-Experience Clarity Pass

Status: complete; narrative and presentation changes only

Date: 2026-11-24

A cold-read assessment found that the through-line was sound but that early architecture, abstract representation language, internal freeze terminology, repeated claim boundaries, and decimal-first results slowed the reading experience. The revision moves Table 1 until after the principal findings, makes the controlled representation pair imaginable as two otherwise identical case files, frames the literature around the missing organizational link, compresses the post-result repair history, removes repeated boundary statements where adjacent exhibits already carry them, and leads both results subsections with their operational meaning. The protocol and limitations now open with reader-oriented propositions rather than catalogue language.

No formal definition, source mapping, policy, scenario, parameter, seed, event, stored result, quantitative estimate, interpretation boundary, or conclusion changed. The source contains 7,661 whitespace-delimited words before `References`, leaving 2,339 below the call ceiling. The regenerated APA copy remains 41 pages with three tables, three figures, and three correctly oriented sections. Every changed page was visually inspected against the previously approved export; unchanged pages were byte-identical to inspected pages. Markdown and Word hashes are `aaeaa6858ad2d9d2a01b0645163bca9bbf543668eb50a83a79f1555658aeeded` and `be5f9ce37a19872da09e0e973fa9098c42dd4f9de47590a99790081bdc2876b7`.

## Contribution-Hierarchy Pass

Status: complete; editorial hierarchy only

Date: 2026-11-25

The revision makes the article's value hierarchy explicit at the points where readers form and revise expectations. The abstract and introduction now identify the robust-permission test as the primary contribution, Robodebt as the central documented application, the simulation as the operational extension into capacity and timeout dynamics, and the five-step protocol as the practical translation. The Robodebt finding, transition to simulation, protocol opening, and conclusion use the same hierarchy without turning it into a repeated slogan. A follow-up edit removes the defensive “functional rather than historical” frame and states directly how the documented Robodebt sequence supports prospective testing of AI-enabled workflows.

No formal definition, source mapping, policy, scenario, parameter, seed, event, stored result, quantitative estimate, interpretation boundary, or conclusion changed. The source contains 7,739 whitespace-delimited words before `References`, leaving 2,261 below the call ceiling. The regenerated APA copy remains 41 pages with three tables, three figures, and three correctly oriented sections. Pixel comparison identified nine changed pages in the contribution pass and one changed page in the follow-up edit; every changed page was visually inspected, while all other pages were byte-visually identical to previously approved exports. ZIP integrity and accessibility, image, heading, style, and section audits pass. Markdown and Word hashes are `1b0d3be8359642888a1f244a7e7ceb48bfb2980be2ed9bf42cdd05bb83ff4ee6` and `6f566dc84aec3115623d09cab67ee203dc14df0125786d10d1ef7d6752ce4bc9`.

## Public Repository Activation and Submission Availability Update

Status: complete

Date: 2026-11-26

At project-lead instruction, `etalbert102/uncertainty_permission_simulation` changed from private to public. The authenticated repository record reports `PUBLIC`; unauthenticated checks of the repository page and raw manuscript source each returned HTTP 200. The manuscript now gives the exact repository URL and verification date, and the active evidence, readiness, Goldfish-resolution, and reporting-repair records close the former access condition. Dated historical entries remain unchanged as records of the state at those earlier checkpoints.

The update changed no formal definition, source mapping, policy, scenario, parameter, seed, event, stored result, quantitative estimate, interpretation boundary, or conclusion. The source contains 7,742 words before `References`, leaving 2,258 below the 10,000-word ceiling. The regenerated APA copy remains 41 pages with three tables, three figures, and portrait/landscape/portrait sections. Every rendered page was visually inspected. ZIP integrity, accessibility, image, heading, style, and section audits pass; accessibility reports zero findings. Plan, Slice 0, and release verification pass with all 218 tests. Markdown and Word hashes are `e80283a75ee6b5f4bbd2ab6e498c4dc600c6a20106675d87dbe41eed8a90c39c` and `6268db90a525bef3b05c940e243953ff1d894a3ce49885cd5a6938f98124ff38`.

## Submission Filename Normalization

Status: complete

Date: 2026-11-26

The final Word submission was renamed from `ARTICLE_MANUSCRIPT_APA.docx` to `Talbert_From_Incomplete_Evidence_to_Automated_Action.docx` so the downloaded attachment identifies both its author and subject. Current package links and the submission-readiness receipt use the new name; earlier ledger entries retain the filename used when their commands were executed.

The rename changed no document bytes. The Word file retains SHA-256 `6268db90a525bef3b05c940e243953ff1d894a3ce49885cd5a6938f98124ff38`, so the completed 41-page visual inspection and structural audits remain applicable. ZIP integrity passes, and the release gate passes with all 218 tests.

## Final Email-Submission Package and Versioned Snapshot

Status: complete; author attestations isolated before sending

Date: 2026-12-04

The official project page was rechecked and continued to direct full-article submissions to `futureofdecisionmaking@gmail.com` by December 18, 2026. It linked the same extended-paper call, whose SHA-256 remained `b2c1f2a0392939486cc59accd82697e5bb23d5543cf252e5c4f1d057dfd04986`. No separate publisher style file was visible. The submission package therefore retains the verified APA-formatted manuscript and adds a layout-matched PDF, a copy-ready email, and an author-only confirmation checklist. The optional technical appendix remains repository-only unless the editors request it.

The package implementation is commit `42cf132`. The duplicate `docs/ARTICLE_MANUSCRIPT_revised.md` was byte-identical to the canonical manuscript and was removed. A stale reference to the retired `docs/SUBMISSION_READINESS_RECEIPT.md` was replaced with the current evidence-packet path. The data-and-code statement now identifies the public repository and fixed `v1.0.0` release. `CITATION.cff` records version `1.0.0` and the release date.

The call-counted manuscript contains 8,302 whitespace-delimited words before `References`, leaving 1,698 below the 10,000-word ceiling. The final Markdown, Word, and PDF SHA-256 hashes are `74a2e47dab70cb63ef58f1e943ebbca9590c3a50c07fd6bed745e0fdb1ad53c5`, `9569fbeebd386a42fc4d868d11589ec1f58fbfbbbb94852d1f18aabef91f19f7`, and `c23dc7032ddf21304bccd8ab96f030397bb96363fab9202ae0d819ebe88550e1`. The Word and PDF copies each contain 43 pages. All 43 rendered pages were inspected at full resolution. Figures 1–3, Tables 1–3, the portrait/landscape transitions, the updated availability statement, references, and final page are unclipped and legible.

Verification included the portable repository gate, the document accessibility, image, heading, section, and style audits, DOCX ZIP integrity, tracked-change and comment scans, PDF text extraction, local Markdown-link validation, placeholder search, and `git diff --check`. Results were 218 passing tests, `release: true`, zero accessibility findings, three expected inline images, 11 Heading 1 and 37 Heading 2 paragraphs, eight correctly oriented Word sections, no tracked changes or comments, no missing local links, and no unresolved packet placeholders.

The remaining author-only checks are factual attestations rather than production defects: funding, competing interests, originality or simultaneous-submission status, and optional ORCID. The repository supplies accurate ethics and generative-AI-assistance language for use if the editors or publisher request declarations. Publisher-style conversion remains a post-release formatting dependency if a style file appears before submission.
