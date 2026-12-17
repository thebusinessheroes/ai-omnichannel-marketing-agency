#!/usr/bin/env python3
"""Deterministic Control-Plane Pre-Flight & Budget Gate Validator.

Validates campaign launch / budget-change manifests against the AI Omnichannel
Marketing Agency Layer 3/5 control plane and Dual-Verified Pre-Flight SOP.
"""

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

TAXONOMY_RE = re.compile(r"^[A-Z0-9]{2,12}-[A-Z0-9_]{2,24}-(0[1-9]|1[0-2])[0-9]{2}$")
OFFLINE_CHANNELS = {"linear_tv_upfront", "print_rate_card", "radio_io", "ooh_manual_io"}
REQUIRED_UTMS = ("utm_source", "utm_medium", "utm_campaign")


def validate_manifest(data: dict[str, Any]) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []
    escalations: list[str] = []

    channel = str(data.get("channel", "")).lower().strip()
    if channel in OFFLINE_CHANNELS:
        escalations.append(
            f"Channel '{channel}' is outside digital control-plane scope; route to specialized offline media-buying partner."
        )

    campaign_name = str(data.get("campaign_name", "")).strip()
    if not TAXONOMY_RE.match(campaign_name):
        errors.append(
            f"campaign_name '{campaign_name}' fails required taxonomy [ClientCode]-[Objective]-[MMYY] (e.g. ACME-PROSPECTING-1226)."
        )

    shadow_days = float(data.get("shadow_burn_in_days_completed", 0))
    mode = str(data.get("execution_mode", "write")).lower()
    if mode == "write" and shadow_days < 7:
        errors.append(
            f"Write mode blocked: account has completed {shadow_days:.1f} shadow burn-in days (< 7 day mandatory minimum; target 7-14 days)."
        )

    if data.get("write_concurrency", 1) != 1 and mode == "write":
        errors.append("External platform write operations must be strictly single-threaded (write_concurrency == 1).")

    prev_budget = float(data.get("previous_daily_budget_usd", 0))
    new_budget = float(data.get("proposed_daily_budget_usd", 0))
    daily_ceiling = float(data.get("account_daily_ceiling_usd", 0))
    days_since_edit = float(data.get("days_since_last_budget_change", 999))

    if new_budget <= 0:
        errors.append("proposed_daily_budget_usd must be > 0.")
    if daily_ceiling > 0 and new_budget > daily_ceiling:
        errors.append(
            f"Spend-ceiling breach intercepted: proposed ${new_budget:,.2f}/day exceeds account ceiling ${daily_ceiling:,.2f}/day."
        )
    if prev_budget > 0 and new_budget > prev_budget:
        pct_step = (new_budget - prev_budget) / prev_budget * 100.0
        if pct_step > 20.0:
            errors.append(
                f"Budget step +{pct_step:.1f}% exceeds +20% deterministic limit (prev ${prev_budget:,.2f} -> proposed ${new_budget:,.2f})."
            )
            escalations.append("Requires human partner budget override sign-off if intentionally stepping >20%.")
        if days_since_edit < 3.0:
            errors.append(
                f"Budget cadence violation: only {days_since_edit:.1f} days since last budget step (minimum 3-4 days to avoid resetting ML learning)."
            )

    if not data.get("second_person_budget_verified", False):
        errors.append("Dual-Verified Pre-Flight failed: second_person_budget_verified must be true.")
    if not data.get("human_partner_signoff", False) and mode == "write":
        escalations.append("Human partner sign-off required before transitioning live budget commitment.")

    dest_url = str(data.get("destination_url", ""))
    missing_utms = [u for u in REQUIRED_UTMS if f"{u}=" not in dest_url]
    if missing_utms:
        errors.append(f"Destination URL missing required UTM parameters: {', '.join(missing_utms)}.")

    if not data.get("consent_mode_v2_verified", False):
        errors.append("Live destination Google Consent Mode v2 / IAB TCF v2.3 check not verified.")
    if not data.get("server_side_pixel_verified", False):
        errors.append("Live destination sGTM/CAPI pixel firing not verified.")
    if not data.get("creative_in_approved_folder", False):
        errors.append("Creatives must pass 48h approval gate and reside in Approved_for_Publish before launch.")

    if data.get("active_crisis_level", 0) >= 3:
        errors.append("ACTIVE LEVEL 3/4 CRISIS KILL-SWITCH ENGAGED: All campaign launches and automations are paused.")

    if not data.get("max_steps_configured", True):
        warnings.append("FinOps warning: configure explicit max_steps cap and prompt caching on orchestration run.")

    return {
        "approved": len(errors) == 0 and len(escalations) == 0,
        "blocking_errors": errors,
        "human_escalations": escalations,
        "warnings": warnings,
        "campaign_name": campaign_name,
        "execution_mode": mode,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate campaign pre-flight manifest against agency control-plane rules.")
    parser.add_argument("--manifest", type=Path, required=True, help="Path to pre-flight JSON manifest.")
    args = parser.parse_args()

    try:
        data = json.loads(args.manifest.read_text(encoding="utf-8"))
    except Exception as exc:
        print(json.dumps({"approved": False, "blocking_errors": [f"Invalid JSON: {exc}"]}, indent=2))
        return 1

    result = validate_manifest(data)
    print(json.dumps(result, indent=2))
    return 0 if result["approved"] else 1


if __name__ == "__main__":
    sys.exit(main())
