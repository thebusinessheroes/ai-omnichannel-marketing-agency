#!/usr/bin/env python3
"""Deterministic Meta Ads Two-Campaign Kill, Fatigue & Post-ID Graduation Evaluator."""

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def evaluate_ad(ad: dict[str, Any], target_cpa: float) -> dict[str, Any]:
    spend = float(ad["spend_usd"])
    days = float(ad["days_live"])
    impr = int(ad.get("impressions", 0))
    conv = int(ad["conversions"])
    freq = float(ad.get("frequency", 0.0))
    peak_ctr = float(ad.get("peak_ctr_pct", 0.0))
    curr_ctr = float(ad.get("current_ctr_pct", 0.0))
    hook_3s = float(ad.get("hook_rate_3s_pct", 0.0))
    cpa = (spend / conv) if conv > 0 else None
    ctr_drop_pct = ((peak_ctr - curr_ctr) / peak_ctr * 100.0) if peak_ctr > 0 else 0.0

    # Deterministic evaluation order per SKILL.md
    if spend >= 3.0 * target_cpa and conv == 0:
        gate = "KILL_GATE_1"
        action = "PAUSE_IMMEDIATELY"
        next_brief = "Log failed concept/angle to Episodic Memory; rotate next isolated hypothesis."
    elif days >= 10.0 and conv >= 10 and cpa is not None and cpa >= 1.5 * target_cpa:
        gate = "KILL_GATE_2"
        action = "PAUSE_IMMEDIATELY"
        next_brief = "CPA >=1.5x Target after >=10d and >=10 conv; pause and inspect hook/landing friction."
    elif freq > 3.0 and ctr_drop_pct > 30.0:
        gate = "FATIGUE_GATE"
        action = "RETIRE_AND_REHOOK"
        next_brief = "Retire worn-out execution; brief 2-3 fresh 3-second visual hooks on this winning concept."
    elif spend >= 2.0 * target_cpa and conv >= 10 and cpa is not None and cpa <= target_cpa:
        gate = "GRADUATION_GATE"
        action = "GRADUATE_PRESERVE_POST_ID"
        next_brief = f"Promote Post ID '{ad.get('post_id', 'MISSING')}' into CBO/Advantage+ Scaling Campaign and brief 2-3 new hook variants."
    else:
        gate = "HOLD_LEARNING"
        action = "CONTINUE_TEST"
        next_brief = "Maintain isolated ABO budget until 7d / 1-2x Target CPA / >=10 conversions signal matures."

    warnings: list[str] = []
    if impr >= 400 and hook_3s > 0 and hook_3s < 30.0:
        warnings.append(f"3-second hook rate ({hook_3s:.1f}%) below 30-35% benchmark; prioritize hook iteration.")
    if gate == "GRADUATION_GATE" and not ad.get("post_id"):
        warnings.append("Missing post_id: never graduate an ad without preserving its existing Post ID.")

    return {
        "ad_id": ad["ad_id"],
        "post_id": ad.get("post_id", ""),
        "campaign_tier": ad.get("campaign_tier", "ABO_TESTING"),
        "cpa_usd": round(cpa, 2) if cpa is not None else None,
        "target_cpa_usd": round(target_cpa, 2),
        "ctr_drop_from_peak_pct": round(ctr_drop_pct, 1),
        "gate_triggered": gate,
        "action": action,
        "next_iteration_brief": next_brief,
        "warnings": warnings,
        "evaluated_at_iso": datetime.now(timezone.utc).isoformat(),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Evaluate Meta Ads creative tests against deterministic kill/fatigue/graduation gates.")
    parser.add_argument("--ads", type=Path, required=True, help="Path to JSON containing account/campaign budget split and ads[].")
    args = parser.parse_args()

    try:
        data = json.loads(args.ads.read_text(encoding="utf-8"))
    except Exception as exc:
        print(json.dumps({"approved": False, "blocking_errors": [f"Invalid JSON: {exc}"]}, indent=2))
        return 1

    structural_errors: list[str] = []
    abo_pct = float(data.get("abo_testing_budget_share_pct", 20.0))
    if not (15.0 <= abo_pct <= 20.0):
        structural_errors.append(
            f"ABO Testing budget share ({abo_pct:.1f}%) outside mandatory 15%-20% band (Scaling must hold 80%-85%)."
        )
    if data.get("untested_ads_in_scaling_campaign", False):
        structural_errors.append("Structural violation: untested ads injected directly into Scaling Campaign.")

    target_cpa = float(data["target_cpa_usd"])
    verdicts = [evaluate_ad(ad, target_cpa) for ad in data.get("ads", [])]

    output = {
        "structural_valid": len(structural_errors) == 0,
        "structural_errors": structural_errors,
        "verdict_count": len(verdicts),
        "verdicts": verdicts,
    }
    print(json.dumps(output, indent=2))
    return 0 if output["structural_valid"] else 1


if __name__ == "__main__":
    sys.exit(main())
