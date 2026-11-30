#!/usr/bin/env python3
"""Portable integrity check for the public research repository.

This tool deliberately sits outside the immutable scientific inventory. It
checks the frozen files, their commit binding, the historical attestations,
negative controls, and the compact result chains. Environment identity is
reported but is blocking only when ``--strict-environment`` is supplied.
"""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
from typing import Mapping

import yaml


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from uncertainty_permission_simulation.experiments import (  # noqa: E402
    canonical_hash,
    validate_experiment_config,
)
from uncertainty_permission_simulation.freeze import (  # noqa: E402
    environment_identity,
    verify_freeze_manifest,
    verify_historical_freeze_attestations,
)
from uncertainty_permission_simulation.negative_controls import (  # noqa: E402
    verify_stored_negative_control_receipt,
)
from uncertainty_permission_simulation.schemas import ContractError  # noqa: E402


CONFIG_PATHS = (
    Path("experiments/configs/confirmatory_v1.yaml"),
    Path("experiments/configs/sensitivity_information_latency_v1.yaml"),
)


def _environment_differences(
    recorded: Mapping[str, object],
    current: Mapping[str, object],
) -> dict[str, object]:
    differences: dict[str, object] = {}
    for key in sorted(set(recorded) | set(current)):
        recorded_value = recorded.get(key)
        current_value = current.get(key)
        if recorded_value == current_value:
            continue
        if (
            key == "dependency_versions"
            and isinstance(recorded_value, dict)
            and isinstance(current_value, dict)
        ):
            differences[key] = {
                dependency: {
                    "recorded": recorded_value.get(dependency),
                    "current": current_value.get(dependency),
                }
                for dependency in sorted(set(recorded_value) | set(current_value))
                if recorded_value.get(dependency) != current_value.get(dependency)
            }
        else:
            differences[key] = {
                "recorded": recorded_value,
                "current": current_value,
            }
    return differences


def _require_complete_history() -> None:
    result = subprocess.run(
        ["git", "rev-parse", "--is-shallow-repository"],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    if result.returncode:
        raise ContractError(
            "PUBLIC_VERIFY_GIT_REQUIRED",
            "verification requires a Git clone rather than a source archive",
        )
    if result.stdout.strip() == "true":
        raise ContractError(
            "PUBLIC_VERIFY_HISTORY_REQUIRED",
            "the freeze cites earlier commits; run `git fetch --unshallow` and retry",
        )


def _load_self_hashed(path: Path, hash_field: str) -> dict[str, object]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError) as exc:
        raise ContractError(
            "PUBLIC_RESULT_INVALID",
            f"required artifact is unreadable: {path.relative_to(ROOT)}",
        ) from exc
    if not isinstance(value, dict):
        raise ContractError(
            "PUBLIC_RESULT_INVALID",
            f"required artifact is not a mapping: {path.relative_to(ROOT)}",
        )
    observed = value.get(hash_field)
    candidate = dict(value)
    candidate.pop(hash_field, None)
    if observed != canonical_hash(candidate):
        raise ContractError(
            "PUBLIC_RESULT_INVALID",
            f"artifact hash mismatch: {path.relative_to(ROOT)}",
        )
    return value


def _verify_compact_result_chain(
    config_path: Path,
    manifest_hash: str,
) -> dict[str, object]:
    config = yaml.safe_load(config_path.read_text(encoding="utf-8"))
    validated = validate_experiment_config(config_path)
    outputs = config["outputs"]
    run_index = _load_self_hashed(ROOT / outputs["run_index_path"], "run_index_hash")
    reconciliation = _load_self_hashed(
        ROOT / outputs["reconciliation_path"], "reconciliation_hash"
    )
    replications = int(reconciliation["target_replications"])
    analysis_path = (
        ROOT / outputs["analysis_directory"] / f"analysis_r{replications:03d}.json"
    )
    analysis = _load_self_hashed(analysis_path, "analysis_hash")

    expected_attempts = (
        int(validated["family_count"])
        * int(validated["policy_count"])
        * replications
    )
    if reconciliation.get("status") != "complete":
        raise ContractError(
            "PUBLIC_RESULT_INCOMPLETE",
            f"reconciliation is incomplete: {config['config_id']}",
        )
    if (
        run_index.get("config_id") != config["config_id"]
        or run_index.get("manifest_hash") != manifest_hash
        or run_index.get("attempt_count") != expected_attempts
        or len(run_index.get("attempts", ())) != expected_attempts
        or reconciliation.get("config_id") != config["config_id"]
        or reconciliation.get("manifest_hash") != manifest_hash
        or reconciliation.get("run_index_hash") != run_index.get("run_index_hash")
        or reconciliation.get("observed_attempt_count") != expected_attempts
        or reconciliation.get("expected_attempt_count") != expected_attempts
        or reconciliation.get("missing_attempt_ids") != []
        or reconciliation.get("unexpected_attempt_ids") != []
    ):
        raise ContractError(
            "PUBLIC_RESULT_CHAIN_MISMATCH",
            f"run index and reconciliation disagree: {config['config_id']}",
        )
    if (
        analysis.get("config_id") != config["config_id"]
        or analysis.get("manifest_hash") != manifest_hash
        or analysis.get("run_index_hash") != run_index.get("run_index_hash")
        or analysis.get("reconciliation_hash")
        != reconciliation.get("reconciliation_hash")
        or analysis.get("attempt_count") != expected_attempts
    ):
        raise ContractError(
            "PUBLIC_ANALYSIS_CHAIN_MISMATCH",
            f"analysis is not bound to the compact run chain: {config['config_id']}",
        )

    attempts_directory = ROOT / outputs["attempts_directory"]
    local_attempt_count = (
        sum(1 for _ in attempts_directory.glob("*.json"))
        if attempts_directory.is_dir()
        else 0
    )
    return {
        "config_id": config["config_id"],
        "expected_attempt_count": expected_attempts,
        "local_raw_attempt_count": local_attempt_count,
        "run_index_hash": run_index["run_index_hash"],
        "reconciliation_hash": reconciliation["reconciliation_hash"],
        "analysis_hash": analysis["analysis_hash"],
    }


def _run_gate(arguments: list[str]) -> str:
    environment = dict(os.environ)
    environment["PYTHONPATH"] = str(ROOT / "src")
    result = subprocess.run(
        arguments,
        cwd=ROOT,
        env=environment,
        capture_output=True,
        text=True,
    )
    if result.returncode:
        detail = (result.stdout + result.stderr).strip()
        raise ContractError(
            "PUBLIC_GATE_FAILED",
            f"gate failed ({' '.join(arguments)}): {detail}",
        )
    return result.stdout.strip()


def verify_repository(
    *,
    strict_environment: bool,
    run_gates: bool,
) -> Mapping[str, object]:
    _require_complete_history()
    manifest = verify_freeze_manifest(
        ROOT,
        ROOT / "docs/FREEZE_MANIFEST.json",
        verify_environment=strict_environment,
    )
    current_environment = environment_identity()
    recorded_environment = manifest.get("environment", {})
    environment_differences = _environment_differences(
        recorded_environment, current_environment
    )
    historical = verify_historical_freeze_attestations(ROOT)
    negative_controls = verify_stored_negative_control_receipt(
        ROOT, ROOT / CONFIG_PATHS[0]
    )
    chains = [
        _verify_compact_result_chain(ROOT / path, str(manifest["manifest_hash"]))
        for path in CONFIG_PATHS
    ]

    gate_outputs: dict[str, str] = {}
    if run_gates:
        gate_outputs = {
            "plan": _run_gate([sys.executable, "scripts/validate_plan.py"]),
            "slice0": _run_gate([sys.executable, "scripts/validate_slice0.py"]),
            "slice3": _run_gate(
                [
                    sys.executable,
                    "scripts/validate_slice3.py",
                    "--allow-confirmatory-output",
                ]
            ),
            "tests": _run_gate([sys.executable, "-m", "pytest", "-q"]),
        }

    return {
        "status": "pass",
        "verification_scope": "strict_environment"
        if strict_environment
        else "portable_integrity",
        "environment_match": not environment_differences,
        "environment_differences": environment_differences,
        "environment_enforced": strict_environment,
        "manifest_hash": manifest["manifest_hash"],
        "frozen_file_count": len(manifest["files"]),
        "historical_attestation_hash": historical["attestation_hash"],
        "negative_control_receipt_hash": negative_controls["receipt_hash"],
        "compact_result_chains": chains,
        "raw_attempts_recomputed": False,
        "gates": gate_outputs,
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Verify frozen files and compact results on any supported platform; "
            "optionally require the exact recorded execution environment."
        )
    )
    parser.add_argument(
        "--strict-environment",
        action="store_true",
        help="fail unless interpreter, platform, machine, and dependencies match the freeze",
    )
    parser.add_argument(
        "--run-gates",
        action="store_true",
        help="also run plan, source, pilot, and complete pytest gates",
    )
    args = parser.parse_args()
    try:
        result = verify_repository(
            strict_environment=args.strict_environment,
            run_gates=args.run_gates,
        )
    except (ContractError, OSError, subprocess.SubprocessError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
