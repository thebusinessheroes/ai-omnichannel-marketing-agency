#!/usr/bin/env python3
"""Deterministic 6-Jurisdiction Compliance, USCO IP / C2PA & 15-20-60-90 Crisis Gate."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any


def audit_compliance_and_crisis(data: dict[str, Any]) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []
    required_actions: list[str] = []

    jurisdictions = {str(j).upper() for j in data.get("target_jurisdictions", [])}

    # 1. Six-Jurisdiction 2026 Regulatory Checks
    if "EU" in jurisdictions or "EEA" in jurisdictions:
        if data.get("uses_realistic_synthetic_media_or_chatbot", False):
            if not data.get("eu_human_perceivable_first_exposure_disclosure", False):
                errors.append(
                    "EU AI Act Art. 50 breach (up to EUR 15M / 3% turnover): requires clear human-perceivable disclosure at first exposure; C2PA or platform toggles alone do NOT satisfy deployer law."
                )
        if data.get("uses_tracking_or_capi", False):
            if not (data.get("tcf_v2_3_cmp_verified", False) and data.get("blocks_all_tags_pre_consent", False)):
                errors.append("GDPR / IAB TCF v2.3 breach: Google-certified TCF v2.3 CMP must block ALL tags pre-consent with equal-ease refusal.")

    if "US" in jurisdictions or "USA" in jurisdictions:
        if data.get("uses_synthetic_testimonials_from_nonexistent_people", False):
            errors.append("U.S. FTC Act Sec. 5 breach ($53,088/violation): testimonials from non-existent AI people are strictly prohibited.")
        if data.get("is_paid_creator_or_affiliate_post", False):
            if not data.get("ad_disclosure_embedded_inside_creative", False):
                errors.append("FTC Endorsement Guides breach: #ad and synthetic identity disclosures must be embedded INSIDE the creative (Meta Partnership toggle alone fails FTC).")
        if not data.get("claims_substantiated", True):
            errors.append("FTC Sec. 5 breach: all product/AI performance claims must be substantiated before publish.")

    if "CA" in jurisdictions or "CALIFORNIA" in jurisdictions:
        if data.get("uses_behavioral_targeting_or_admt", False):
            if not (data.get("honors_gpc_gpp_opt_out", False) and data.get("admt_point_of_decision_notice", False)):
                errors.append("California CCPA ADMT / GPP breach: must honor GPC & GPP opt-out signals automatically and provide plain-language ADMT notices.")

    if "SG" in jurisdictions or "SINGAPORE" in jurisdictions:
        if data.get("uses_synthetic_media", False) and not data.get("asas_synthetic_label", False):
            errors.append("Singapore ASAS 2025 AI rules breach: synthetic media must carry clear disclosure label.")
        if data.get("uses_outbound_sms_or_calls", False) and not data.get("imda_dnc_checked", False):
            errors.append("Singapore PDPA / IMDA breach: DNC Registry check mandatory before prospecting calls/SMS.")
        if data.get("uses_dark_pattern_timers_or_drip_fees", False):
            errors.append("Singapore PDPA / consumer compliance breach: deceptive dark-pattern timers or drip fees prohibited.")

    if "UK" in jurisdictions:
        if data.get("uses_ai_influencer", False) and not data.get("uk_asa_ai_influencer_labeled", False):
            errors.append("UK ASA / CAP breach: AI influencer endorsements must be explicitly labeled and substantiated.")
        if data.get("targets_under_16_recommender_feeds", False):
            errors.append("UK Under-16 Social Regulations breach (eff. May 26, 2027; up to GBP 18M / 10% rev): re-architect youth media off account-gated infinite feeds.")

    # 2. Five-Measure IP Protection & C2PA v2.3 Shield
    ip = data.get("ip_provenance")
    if isinstance(ip, dict):
        if ip.get("ai_assisted_hero_asset", False):
            if not ip.get("versioned_human_creative_pass_archived", False):
                errors.append("USCO IP Shield breach: raw unedited machine output gets zero copyright; archive a timestamped substantive human creative edit pass.")
            if not ip.get("provenance_ledger_complete", False):
                errors.append("Per-Asset AI Provenance Ledger incomplete (require tool, model version, prompts, date, human edits, reviewer).")
            if not ip.get("enterprise_indemnified_model", False):
                warnings.append("Restrict agency production to enterprise-tier AI models with contractual IP indemnification & vetted training policies.")
        if ip.get("is_official_press_or_exec_release", False):
            if not (ip.get("c2pa_v2_3_signed", False) and ip.get("signed_master_hosted_on_pressroom", False)):
                errors.append("C2PA v2.3 Shield breach: official press/executive visuals must be C2PA-signed AND hosted on the official pressroom.")

    # 3. Affiliate Audit Severity Routing
    aff = data.get("affiliate_audit")
    if isinstance(aff, dict):
        if aff.get("unsubstantiated_claim_sensitive_vertical", False):
            errors.append("Affiliate Audit SEVERITY 1: Trigger IMMEDIATE takedown and partner suspension + log archive.")
        elif aff.get("missing_platform_disclosure_label", False):
            warnings.append("Affiliate Audit SEVERITY 2: Enforce 72-hour remediation SLA and verify re-check on cloned campaigns.")

    # 4. 15-20-60-90 Crisis Escalation Protocol
    crisis = data.get("crisis_event")
    crisis_dispatch = None
    if isinstance(crisis, dict):
        level = int(crisis.get("severity_level", 1))
        kill_switch = level >= 3
        if kill_switch:
            required_actions.extend([
                "MIN 0-15: ENGAGE AUTOMATION KILL-SWITCH NOW (pause all organic social posts, creator whitelisting boosts, and promo email/SMS across ALL channels).",
                "MIN 0-15: Audit C2PA pressroom master provenance and internal logs; publish brief empathetic acknowledgment.",
                "MIN 15-20: Convene War Room (PR Lead, Legal, BU Fact-Owner, CS Lead, CEO or Backup Approver - never stall on 1 exec); release pre-approved template statement.",
                "MIN 20-60: Escalate sentiment monitoring to 15-minute intervals; arm moderators with unified scripts; publish simultaneously to social + C2PA newsroom.",
                "MIN 60-90+: Hold discipline on <=3 core messages; run post-mortem updating escalation matrices & CoALA Episodic Memory.",
            ])
            if not crisis.get("automations_paused", False):
                errors.append(f"LEVEL {level} CRISIS VIOLATION: scheduled posts/whitelisting/CRM automations are NOT yet paused!")
            if not crisis.get("backup_approver_designated", True):
                warnings.append("Designate a Backup Approver so urgent safety steps never stall on one unavailable executive.")
        crisis_dispatch = {
            "severity_level": level,
            "kill_switch_mandatory": kill_switch,
            "monitoring_interval_minutes": 15 if kill_switch else 60,
            "max_core_messages": 3,
        }

    return {
        "approved": len(errors) == 0,
        "blocking_errors": errors,
        "warnings": warnings,
        "crisis_dispatch": crisis_dispatch,
        "required_actions": required_actions,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit 6-jurisdiction 2026 compliance, USCO/C2PA IP shield, and 15-20-60-90 crisis ops.")
    parser.add_argument("--manifest", type=Path, required=True, help="Path to compliance/crisis JSON manifest.")
    args = parser.parse_args()

    try:
        data = json.loads(args.manifest.read_text(encoding="utf-8"))
    except Exception as exc:
        print(json.dumps({"approved": False, "blocking_errors": [f"Invalid JSON: {exc}"]}, indent=2))
        return 1

    res = audit_compliance_and_crisis(data)
    print(json.dumps(res, indent=2))
    return 0 if res["approved"] else 1


if __name__ == "__main__":
    sys.exit(main())
