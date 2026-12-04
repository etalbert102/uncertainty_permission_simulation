#!/usr/bin/env python3
"""Build Figure 3 from a stored pilot or frozen analysis artifact."""

from __future__ import annotations

import argparse
from collections import defaultdict
from hashlib import sha256
from html import escape
import json
from pathlib import Path
from statistics import mean


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_RECEIPT = ROOT / "outputs/confirmatory_v4/analysis/analysis_r030.json"
DEFAULT_OUTPUT = ROOT / "docs/figures/figure3_simulation_results.svg"
COLORS = {
    "blue": "#2563A6",
    "orange": "#C56A11",
    "red": "#B3382C",
    "green": "#2E7D5B",
    "purple": "#7252A3",
    "gray": "#59636E",
    "grid": "#D8DEE6",
    "ink": "#17212B",
    "panel": "#F8FAFC",
}
FONT = "Arial, Helvetica, sans-serif"


def _canonical_hash(value: object) -> str:
    return sha256(
        json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()
    ).hexdigest()


def _verify_receipt(receipt: dict[str, object]) -> None:
    field = "analysis_hash" if "analysis_hash" in receipt else "receipt_hash"
    observed = receipt.get(field)
    candidate = dict(receipt)
    candidate.pop(field, None)
    if observed != _canonical_hash(candidate):
        raise RuntimeError(f"source artifact {field} does not verify")
    if receipt.get("artifact_kind") not in {
        "confirmatory_analysis", "development_pilot_receipt"
    }:
        raise RuntimeError("unsupported Figure 3 source artifact")


def build_payload(receipt: dict[str, object]) -> dict[str, object]:
    _verify_receipt(receipt)
    cells = [dict(cell) for cell in receipt["cell_summaries"]]
    family_count = len({str(cell["family_id"]) for cell in cells})

    load_groups: dict[str, list[dict[str, object]]] = defaultdict(list)
    for cell in cells:
        if cell["policy_id"] == "U2C":
            load_groups[str(cell["factors"]["load"])].append(cell)
    panel_a = []
    for load, values in sorted(load_groups.items(), key=lambda item: float(item[0])):
        timely = sum(int(value["conditional_timely_review"]["numerator_count"]) for value in values)
        requests = sum(int(value["conditional_timely_review"]["denominator_count"]) for value in values)
        panel_a.append({
            "load": load,
            "cell_count": len(values),
            "timeout_activation_rate": mean(float(value["timeout_activation_rate"]) for value in values),
            "conditional_timely_review_rate": timely / requests if requests else None,
            "timely_review_count": timely,
            "review_request_count": requests,
        })

    state_metrics = (
        "supported_progression_rate",
        "unsupported_progression_rate",
        "evidence_requested_rate",
        "held_rate",
        "pre_action_open_rate",
    )
    panel_b = []
    for policy_id in ("U0", "U3"):
        values = [cell for cell in cells if cell["policy_id"] == policy_id]
        states = {
            metric: mean(float(value[metric]) for value in values)
            for metric in state_metrics
        }
        if abs(sum(states.values()) - 1.0) > 1e-12:
            raise RuntimeError(f"decision-state decomposition does not conserve {policy_id}")
        panel_b.append({"policy_id": policy_id, "cell_count": len(values), "states": states})

    designed = receipt.get("designed_grid_summaries")
    if isinstance(designed, dict) and "u3_evidence_stage_accounting" in designed:
        stage_estimates = designed["u3_evidence_stage_accounting"]["estimates"]
        panel_c = [
            {"stage": "Response support", "rate": stage_estimates["adequate_response_evidence_rate"]},
            {"stage": "Retrieval request", "rate": stage_estimates["retrieval_request_rate"]},
            {"stage": "Retrieved support", "rate": stage_estimates["retrieved_evidence_rate"]},
            {"stage": "Review entry", "rate": stage_estimates["unresolved_after_acquisition_rate"]},
            {"stage": "Evidence request", "rate": stage_estimates["evidence_requested_rate"]},
            {"stage": "Held", "rate": stage_estimates["held_rate"]},
        ]
        panel_c_mode = "stage_accounting"
    else:
        panel_c = []
        u3 = [cell for cell in cells if cell["policy_id"] == "U3"]
        for factor in ("access_barrier", "retrievability", "staff_access"):
            groups: dict[str, list[dict[str, object]]] = defaultdict(list)
            for cell in u3:
                groups[str(cell["factors"][factor])].append(cell)
            for level, values in sorted(groups.items()):
                panel_c.append({
                    "factor": factor,
                    "level": level,
                    "cell_count": len(values),
                    "unresolved_nonprogression_rate": mean(
                        float(value["unresolved_nonprogression_rate"]) for value in values
                    ),
                })
        panel_c_mode = "development_factor_rehearsal"
    return {
        "schema_version": 1,
        "family_count": family_count,
        "source_hash": receipt.get("analysis_hash", receipt.get("receipt_hash")),
        "panel_a": panel_a,
        "panel_b": panel_b,
        "panel_c": panel_c,
        "panel_c_mode": panel_c_mode,
    }


def _text(x: float, y: float, value: str, *, size: int = 16, weight: int = 400,
          anchor: str = "start", fill: str | None = None) -> str:
    return (
        f'<text x="{x:.1f}" y="{y:.1f}" font-family="{FONT}" font-size="{size}" '
        f'font-weight="{weight}" text-anchor="{anchor}" fill="{fill or COLORS["ink"]}">'
        f"{escape(value)}</text>"
    )


def _line(x1: float, y1: float, x2: float, y2: float, *, color: str, width: float = 1) -> str:
    return (
        f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
        f'stroke="{color}" stroke-width="{width:.1f}"/>'
    )


def _axis(parts: list[str], *, left: float, right: float, top: float, bottom: float) -> None:
    for tick in (0.0, 0.25, 0.5, 0.75, 1.0):
        y = bottom - tick * (bottom - top)
        parts.append(_line(left, y, right, y, color=COLORS["grid"]))
        parts.append(_text(left - 12, y + 5, f"{tick:.2f}", size=15, anchor="end", fill=COLORS["gray"]))
    parts.append(_line(left, top, left, bottom, color=COLORS["ink"], width=1.5))
    parts.append(_line(left, bottom, right, bottom, color=COLORS["ink"], width=1.5))


def build_svg(receipt: dict[str, object], *, development: bool = False) -> str:
    payload = build_payload(receipt)
    boundary = "Development rehearsal" if development else "Frozen core simulation"
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="700" viewBox="0 0 1200 700" role="img" aria-labelledby="title desc">',
        '<title id="title">Timeout activation, decision states, and information stages</title>',
        '<desc id="desc">Three side-by-side panels show review timing by load, the U0 and U3 decision-state partitions, and sequential U3 evidence and review stages.</desc>',
        '<rect width="1200" height="700" fill="white"/>',
    ]

    panel_xs = (20.0, 410.0, 800.0)
    for x in panel_xs:
        parts.append(
            f'<rect x="{x:.1f}" y="20" width="380" height="660" rx="10" '
            f'fill="{COLORS["panel"]}" stroke="{COLORS["grid"]}"/>'
        )

    # Panel A: different line styles and marker shapes preserve meaning without color.
    ax = panel_xs[0]
    parts.append(_text(ax + 25, 56, "A  Review timing by load", size=21, weight=700))
    parts.append(_text(ax + 25, 82, "U2C timeout per case; timely review", size=15, fill=COLORS["gray"]))
    parts.append(_text(ax + 25, 102, "conditional on a review request", size=15, fill=COLORS["gray"]))
    parts.append(_line(ax + 55, 127, ax + 95, 127, color=COLORS["orange"], width=3))
    parts.append(f'<circle cx="{ax + 75:.1f}" cy="127" r="5" fill="{COLORS["orange"]}"/>')
    parts.append(_text(ax + 105, 132, "Timeout activation", size=15, fill=COLORS["orange"]))
    parts.append(
        f'<line x1="{ax + 55:.1f}" y1="154" x2="{ax + 95:.1f}" y2="154" '
        f'stroke="{COLORS["blue"]}" stroke-width="3" stroke-dasharray="8 5"/>'
    )
    parts.append(f'<rect x="{ax + 70:.1f}" y="149" width="10" height="10" fill="{COLORS["blue"]}"/>')
    parts.append(_text(ax + 105, 159, "Timely review | request", size=15, fill=COLORS["blue"]))

    left, right, top, bottom = ax + 62, ax + 350, 195.0, 505.0
    _axis(parts, left=left, right=right, top=top, bottom=bottom)
    loads = list(payload["panel_a"])
    for index, item in enumerate(loads):
        x = left + index * (right - left) / max(1, len(loads) - 1)
        parts.append(_text(x, bottom + 28, str(item["load"]), size=16, anchor="middle"))
    series = (
        ("timeout_activation_rate", COLORS["orange"], False),
        ("conditional_timely_review_rate", COLORS["blue"], True),
    )
    for field, color, dashed in series:
        points = []
        for index, item in enumerate(loads):
            value = item[field]
            if value is None:
                continue
            x = left + index * (right - left) / max(1, len(loads) - 1)
            y = bottom - float(value) * (bottom - top)
            points.append((x, y))
        dash = ' stroke-dasharray="8 5"' if dashed else ""
        parts.append(
            f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in points)}" '
            f'fill="none" stroke="{color}" stroke-width="3"{dash}/>'
        )
        for x, y in points:
            if dashed:
                parts.append(f'<rect x="{x - 5:.1f}" y="{y - 5:.1f}" width="10" height="10" fill="{color}"/>')
            else:
                parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{color}"/>')
    parts.append(_text(ax + 25, 625, f"{boundary}; {payload['family_count']} designed families", size=15, fill=COLORS["gray"]))

    # Panel B: direct annotations make the partition readable without decoding colors.
    bx = panel_xs[1]
    parts.append(_text(bx + 25, 56, "B  Decision state at cutoff", size=21, weight=700))
    parts.append(_text(bx + 25, 82, "Unweighted designed-family means", size=15, fill=COLORS["gray"]))
    parts.append(_text(bx + 25, 102, "Each policy bar sums to 1", size=15, fill=COLORS["gray"]))
    state_order = (
        ("supported_progression_rate", COLORS["green"], "S", "Supported progression"),
        (
            "unsupported_progression_rate",
            COLORS["red"],
            "P",
            "Progression with unmet prerequisites",
        ),
        ("evidence_requested_rate", COLORS["purple"], "E", "Evidence requested"),
        ("held_rate", COLORS["orange"], "H", "Held"),
        ("pre_action_open_rate", COLORS["gray"], "O", "Pre-action open"),
    )
    bar_left, bar_width = bx + 65, 280.0
    for row_index, item in enumerate(payload["panel_b"]):
        y = 145 + row_index * 125
        parts.append(_text(bx + 25, y + 30, str(item["policy_id"]), size=19, weight=700))
        cursor = bar_left
        for metric, color, code, _ in state_order:
            value = float(item["states"][metric])
            width = value * bar_width
            parts.append(
                f'<rect x="{cursor:.1f}" y="{y:.1f}" width="{width:.1f}" height="45" '
                f'fill="{color}" stroke="#FFFFFF" stroke-width="1"/>'
            )
            if width >= 32:
                parts.append(_text(cursor + width / 2, y + 29, code, size=16, weight=700, anchor="middle", fill="#FFFFFF"))
            cursor += width
        states = item["states"]
        if item["policy_id"] == "U0":
            annotation = f"S {states['supported_progression_rate']:.3f}  |  H {states['held_rate']:.3f}"
        else:
            annotation = (
                f"S {states['supported_progression_rate']:.3f}  |  "
                f"E {states['evidence_requested_rate']:.3f}  |  H {states['held_rate']:.3f}"
            )
        parts.append(_text(bar_left, y + 70, annotation, size=15, fill=COLORS["gray"]))
    for index, (_, color, code, label) in enumerate(state_order):
        y = 430 + index * 42
        parts.append(f'<rect x="{bx + 30:.1f}" y="{y - 15:.1f}" width="18" height="18" fill="{color}"/>')
        parts.append(_text(bx + 58, y, f"{code}  {label}", size=15))

    # Panel C: horizontal bars leave enough room for stage names at print size.
    cx = panel_xs[2]
    if payload["panel_c_mode"] == "stage_accounting":
        panel_c_title = "C  U3 evidence and review stages"
        panel_c_subtitle = "Sequential rates per initiated case"
    else:
        panel_c_title = "C  Development factor rehearsal"
        panel_c_subtitle = "U3 unresolved-case summaries"
    parts.append(_text(cx + 25, 56, panel_c_title, size=21, weight=700))
    parts.append(_text(cx + 25, 82, panel_c_subtitle, size=15, fill=COLORS["gray"]))
    parts.append(_text(cx + 25, 102, "Bars are not additive effects", size=15, fill=COLORS["gray"]))
    bar_start, bar_max = cx + 155, 170.0
    parts.append(_text(bar_start, 127, "0", size=15, anchor="middle", fill=COLORS["gray"]))
    parts.append(_text(bar_start + bar_max, 127, "0.60", size=15, anchor="middle", fill=COLORS["gray"]))
    parts.append(_line(bar_start, 135, bar_start + bar_max, 135, color=COLORS["grid"]))
    entries = list(payload["panel_c"])
    row_gap = min(76.0, 425.0 / max(1, len(entries) - 1))
    for index, item in enumerate(entries):
        value = float(
            item["rate"]
            if payload["panel_c_mode"] == "stage_accounting"
            else item["unresolved_nonprogression_rate"]
        )
        label = (
            str(item["stage"])
            if payload["panel_c_mode"] == "stage_accounting"
            else f"{str(item['factor']).replace('_', ' ')}: {item['level']}"
        )
        y = 155 + index * row_gap
        width = min(value / 0.60, 1.0) * bar_max
        parts.append(_text(cx + 25, y + 18, label, size=15))
        parts.append(
            f'<rect x="{bar_start:.1f}" y="{y:.1f}" width="{width:.1f}" height="24" '
            f'fill="{COLORS["purple"]}" opacity="0.86"/>'
        )
        parts.append(_text(cx + 365, y + 18, f"{value:.3f}", size=15, weight=700, anchor="end"))
    parts.append(_text(cx + 25, 640, "Stage accounting follows one bundled sequence.", size=15, fill=COLORS["gray"]))

    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--receipt", type=Path, default=DEFAULT_RECEIPT)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--development", action="store_true")
    args = parser.parse_args()
    receipt = json.loads(args.receipt.read_text(encoding="utf-8"))
    svg = build_svg(receipt, development=args.development)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(svg, encoding="utf-8")
    print(args.output.relative_to(ROOT) if args.output.is_relative_to(ROOT) else args.output)


if __name__ == "__main__":
    main()
