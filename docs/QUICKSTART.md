# Quickstart: See a Timeout Rule Change an Action

This example holds the synthetic case, evidence state, review requirement, and deadline fixed. It changes only the policy applied when review misses the deadline.

## 1. Install the package

From a complete clone of the repository:

```bash
python3 -m venv .venv
./.venv/bin/python -m pip install -e '.[dev]'
```

## 2. Run the controlled pair

```bash
./.venv/bin/python examples/timeout_pair.py
```

The first pair gives review 30 days, so it misses the case's 21-day deadline. U2C closes the gate and holds the case. U2O opens the gate and progresses the same case.

The second pair changes `review_delay` from 30 to 10 days. Review now finishes before the deadline, so both policies request evidence instead of progressing the unresolved case.

The example prints whether a `PROGRESSION_EXECUTED` event occurred. Its held-input hash assertion fails if the paired cases drift apart.

## 3. Inspect the implementation

- `examples/timeout_pair.py` defines the two controlled comparisons.
- `src/uncertainty_permission_simulation/process_model.py` executes the small deterministic trace.
- `src/uncertainty_permission_simulation/policies.py` defines the fail-closed and fail-open timeout behavior.
- `tests/unit/test_simulator.py` and `tests/integration/test_queue_validation.py` test the full stochastic queue implementation.

This is an explanatory demonstration, not a confirmatory result. The reported estimates come from the frozen 108-family experiments and their committed analyses.
