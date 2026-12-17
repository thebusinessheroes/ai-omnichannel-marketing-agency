#!/usr/bin/env python3
"""Deterministic Creative Brief, System1 Pretest & Copy-Routing Gate Validator."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any

VALID_TEMPLATES = {
    "ogilvy_smp",
    "wk_cultural_tension",
    "droga5_human_emotion",
    "bbh_zag",
}

RIGHT_BRAIN_FEATURES = {
    "whole_scenes",
    "characters_with_agency",
    "dialogue",
    "unspoken_facial_gestures",
    "tangible_place",
    "time_unfolding",
    "empathy",
    "surprise",
    "metaphor_wordplay",
    "humor",
    "melodic_music",
}

LEFT_BRAIN_ANTI_PATTERNS = {
    "deadpan_frontal_stare",
    "isolated_product_closeups_only",
    "static_symmetry",
    "rapid_fire_cuts",
    "literal_word_walls",
    "disembodied_voiceover",
    "monotonous_beats",
}

DARK_PATTERNS = {
    "fake_countdown_timer",
    "hidden_fees",
    "drip_pricing",
    "confirmshaming",
    "pre_checked_upsell",
    "manipulative_ai_persuasion",
    "fake_scarcity",
}

LEAD_BY_AWARENESS = {
    1: "Story / Proclamation / Secret Lead",
    2: "Problem-Agitation-Solution (PAS) Lead",
    3: "Promise / Mechanism Comparison Lead",
    4: "Proof & Risk-Reversal Lead",
    5: "Direct / Offer Lead",
}

SOPHISTICATION_STRATEGY = {
    1: "State direct functional claim and offer plainly",
    2: "Out-specify rivals with concrete verifiable performance metrics",
    3: "Introduce a proprietary Unique Mechanism",
    4: "Enlarge or niche the Unique Mechanism with quantified proof",
    5: "Pivot to Identity, Tribe & Experience (distrust of claims/mechanisms)",
}


def evaluate_brief(data: dict[str, Any]) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []

    template = str(data.get("brief_template", "")).lower().strip()
    if template not in VALID_TEMPLATES:
        errors.append(f"brief_template '{template}' must be one of {sorted(VALID_TEMPLATES)}.")

    objectives = data.get("funnel_objectives", [])
    if not isinstance(objectives, list) or not (2 <= len(objectives) <= 4):
        errors.append(f"funnel_objectives count ({len(objectives) if isinstance(objectives, list) else 0}) must be strictly 2 to 4 (Effie cap).")

    ceps = data.get("target_ceps", [])
    if not isinstance(ceps, list) or not (1 <= len(ceps) <= 3):
        warnings.append("Select 2-3 high-volume undercontested 7W CEPs for multi-year mental availability focus.")

    dbas = data.get("core_dbas", [])
    if not isinstance(dbas, list) or not (3 <= len(dbas) <= 5):
        errors.append(f"core_dbas count ({len(dbas) if isinstance(dbas, list) else 0}) must be 3 to 5 to avoid recall dilution or under-branding.")

    if data.get("is_short_form_video", False) and not data.get("sonic_asset_first_2s", False):
        warnings.append("Front-load sonic DBA in opening 2 seconds (+191% awareness lift; combine up to 4 DBAs for peak recognition).")

    rb_features = set(str(x).lower() for x in data.get("right_brain_features", []))
    lb_flags = set(str(x).lower() for x in data.get("left_brain_features_present", []))
    if len(rb_features & RIGHT_BRAIN_FEATURES) < 3 and data.get("campaign_tier", "brand") == "brand":
        errors.append("Brand creative requires >=3 Orlando Wood right-brain broad-beam features.")
    if lb_flags & LEFT_BRAIN_ANTI_PATTERNS:
        warnings.append(f"Suppress left-brain narrow-beam features detected: {sorted(lb_flags & LEFT_BRAIN_ANTI_PATTERNS)}.")

    dark_found = set(str(x).lower() for x in data.get("persuasion_tactics", [])) & DARK_PATTERNS
    if dark_found:
        errors.append(f"STRICT DARK-PATTERN BAN VIOLATED: {sorted(dark_found)}. Remove immediately.")

    pretest = data.get("system1_pretest")
    if isinstance(pretest, dict):
        fluency = float(pretest.get("fluency_score", 0))
        star = float(pretest.get("star_rating", 0))
        spike = float(pretest.get("spike_rating", 0))
        is_flagship = bool(data.get("is_flagship_hero", False))

        if fluency < 70.0:
            errors.append(f"VAMPIRE EFFECT BLOCK: Fluency ({fluency:.1f}) < 70%. Re-integrate Core DBAs before re-testing.")
        elif fluency < 83.0:
            warnings.append(f"Fluency ({fluency:.1f}) below Good threshold (83-90; >=95 Exceptional).")

        min_star = 4.5 if is_flagship else 3.0
        if star < min_star:
            errors.append(f"Star Rating ({star:.2f}) below {'flagship (4.5-5.9)' if is_flagship else 'general (>=3.0)'} gate.")
        if data.get("is_promotional_activation", False) and spike <= 1.19:
            warnings.append(f"Spike Rating ({spike:.2f}) below Strong promo threshold (>1.19; >=1.33 Exceptional).")

    awareness = int(data.get("schwartz_awareness_stage", 0))
    sophistication = int(data.get("market_sophistication_level", 0))
    routing = {}
    if awareness in LEAD_BY_AWARENESS:
        routing["recommended_lead"] = LEAD_BY_AWARENESS[awareness]
    if sophistication in SOPHISTICATION_STRATEGY:
        routing["sophistication_calibration"] = SOPHISTICATION_STRATEGY[sophistication]

    return {
        "approved": len(errors) == 0,
        "copy_routing": routing,
        "blocking_errors": errors,
        "warnings": warnings,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate creative brief, System1 pretest, and copy routing.")
    parser.add_argument("--brief", type=Path, required=True, help="Path to creative brief JSON.")
    args = parser.parse_args()

    try:
        data = json.loads(args.brief.read_text(encoding="utf-8"))
    except Exception as exc:
        print(json.dumps({"approved": False, "blocking_errors": [f"Invalid JSON: {exc}"]}, indent=2))
        return 1

    res = evaluate_brief(data)
    print(json.dumps(res, indent=2))
    return 0 if res["approved"] else 1


if __name__ == "__main__":
    sys.exit(main())
