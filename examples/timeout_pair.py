#!/usr/bin/env python3
"""Show how one timeout rule changes the action on the same synthetic case."""

from __future__ import annotations

from uncertainty_permission_simulation.process_model import TraceSpec, run_trace


def compare(review_delay: int) -> None:
    runs = {
        policy_id: run_trace(
            TraceSpec(
                trace_id=f"QUICKSTART-{policy_id}-{review_delay}",
                policy_id=policy_id,
                review_delay=review_delay,
            )
        )
        for policy_id in ("U2C", "U2O")
    }
    if len({run.held_bundle_hash for run in runs.values()}) != 1:
        raise RuntimeError("the controlled pair did not preserve its held inputs")

    completed = review_delay <= 18
    print(f"\nReview completed before the 21-day deadline: {str(completed).lower()}")
    print("policy  gate    route                final action      progression event")
    for policy_id, run in runs.items():
        progressed = any(
            event.event_type_id == "PROGRESSION_EXECUTED" for event in run.events
        )
        print(
            f"{policy_id:<7} {run.gate_state:<7} {run.route:<20} "
            f"{run.final_action:<17} {str(progressed).lower()}"
        )


def main() -> None:
    print("Same synthetic case and review requirement; only the timeout rule differs.")
    compare(review_delay=30)
    compare(review_delay=10)
    print(
        "\nWhen review misses the deadline, U2C holds the case while U2O progresses it. "
        "When review finishes in time, both request evidence."
    )


if __name__ == "__main__":
    main()
