# Adapting the Model

## What is reusable

The repository separates several case-neutral mechanisms from the Robodebt application:

- typed event ordering and causal keys;
- deterministic configuration compilation;
- shared service queues and deadline competition;
- keyed random streams for paired policies;
- evidence, review, action, correction, and restoration states; and
- metric and analysis receipts.

The tests include renamed-vocabulary and non-isomorphic-topology checks. These establish that the kernel does not require the name “Robodebt” or one fixed sequence of stages.

## What is study-specific

This is not a configuration-only plugin system. The following components encode this study's choices:

- `profiles.py`, `policies.py`, and `scenarios.py` define the closed process, policy set, and factorial grid;
- `applications/robodebt.py` maps the documented application;
- `artifacts.py`, `worked_trace.py`, and parts of `cli.py` build study-specific records;
- the freeze inventory names the Robodebt source fixtures and the two frozen experiments; and
- the reported metrics implement the paper's declared estimands.

Adding another institutional case therefore requires reviewed code and a separate scientific freeze. Copying a YAML file is insufficient.

## Adaptation sequence

1. **Define the exact action.** Identify the actor, target, material parameters, operational consequence, and direction of authority.
2. **Define independent support.** Specify the evidence states, admissible refinements, and rule that determines whether each refinement supports that action.
3. **Map the process.** Record stages, actors, queues, deadlines, review powers, timeout behavior, correction, and restoration without filling undocumented values.
4. **Separate documented and stylized inputs.** Put source-supported facts in a dated application fixture. Put numerical assumptions absent from the record in a versioned overlay.
5. **Define policies and metrics.** State which behavior changes between policies and which quantities answer the research question. Preserve evidence failure, authorization failure, and their intersection separately.
6. **Add small adversarial fixtures.** Include a supported case, an unresolved case, a timeout pair, a semantic rename, and a topology that differs from the original application.
7. **Pilot before freezing.** Check that the proposed factors change behavior, the estimands are not accounting duplicates, and the run is computationally feasible.
8. **Issue a new freeze and rerun.** Do not treat the existing Robodebt freeze, results, or source claims as evidence for the new application.

## Minimum completion evidence

An adaptation is not complete until it has:

- a source manifest and claim boundary;
- an independent evaluation specification;
- a closed parameter-binding receipt with no undocumented defaults;
- tests for event order, policy behavior, random-stream stability, and metric identities;
- reconciled attempts and an analysis bound to the new freeze; and
- reader-facing language that distinguishes designed-grid behavior from historical or population estimates.
