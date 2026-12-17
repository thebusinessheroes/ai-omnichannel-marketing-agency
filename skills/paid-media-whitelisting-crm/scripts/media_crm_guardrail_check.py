#!/usr/bin/env python3
"""Deterministic Guardrail Validator for Paid Media, Whitelisting, AI Ads & Lifecycle CRM."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any

REQUIRED_MSA_CLAUSES = {
    "paid_ad_usage_rights",
    "dark_posting_rights",
    "reauthorization_sla_24_48h",
    "comment_moderation_rights",
}


def validate_plan(data: dict[str, Any]) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []

    # 1. Volume-Gated Paid Media Check
    media = data.get("paid_media")
    if isinstance(media, dict):
        weekly_conv = float(media.get("weekly_conversions", 0))
        camp_type = str(media.get("campaign_type", "")).lower()
        if weekly_conv < 50 and camp_type in {"advantage_plus", "pmax", "performance_max"}:
            errors.append(
                f"Volume gate violation: {weekly_conv:.0f} conv/wk (<50/wk floor) cannot launch black-box '{camp_type}'; use Manual CPC/tCPA Exact/Phrase or manual social."
            )
        if camp_type in {"pmax", "performance_max"}:
            if not media.get("brand_exclusions_applied", False):
                errors.append("PMax requires strict brand-keyword exclusions to prevent brand cannibalization.")
            if float(media.get("display_spend_share_pct", 0)) > 35.0:
                warnings.append(f"PMax Display share ({media['display_spend_share_pct']}%) exceeds 30-35% cap.")
        if camp_type == "advantage_plus" and float(media.get("existing_customer_budget_cap_pct", 100)) > 20.0:
            errors.append("Meta Advantage+ existing-customer budget cap must be <= 15-20%.")
        if float(media.get("proposed_budget_step_pct", 0)) > 20.0:
            errors.append(f"Budget increase +{media['proposed_budget_step_pct']}% exceeds +20% max step per 3-4 days.")

    # 2. Creator Whitelisting & Spark 60-Day Expiry Monitor
    for wl in data.get("whitelisting_creators", []):
        cid = wl.get("creator_id", "unknown")
        days_left = float(wl.get("days_until_code_expiry", 999))
        if days_left <= 0:
            errors.append(f"Creator '{cid}' authorization expired ({days_left}d): live ad risks silent brand-handle reversion. Pause or re-authorize immediately.")
        elif days_left <= 14:
            warnings.append(f"Creator '{cid}' Spark/Partnership code expires in {days_left:.0f} days: trigger 24-48h re-authorization SLA.")
        clauses = set(str(c).lower() for c in wl.get("msa_clauses", []))
        missing = REQUIRED_MSA_CLAUSES - clauses
        if missing:
            errors.append(f"Creator '{cid}' MSA missing mandatory clauses: {sorted(missing)}.")
        if wl.get("uses_shared_creator_login", False):
            errors.append(f"Creator '{cid}' uses shared password login; switch to Business Manager Partnership Ads or Spark code.")

    # 3. Conversational AI Ads Boundary Check
    ai_ads = data.get("conversational_ai_ads")
    if isinstance(ai_ads, dict):
        plat = str(ai_ads.get("platform", "")).lower()
        if plat in {"perplexity", "anthropic", "claude"}:
            errors.append(f"Platform '{plat}' does not support paid ads in late 2026 (Perplexity exited Feb 2026; Anthropic has no ads).")
        elif plat in {"openai", "chatgpt"}:
            if ai_ads.get("targets_corporate_b2b_paid_tiers", False):
                errors.append("ChatGPT Ads render ONLY to logged-out/Free/Go adult users; corporate Plus/Pro/Business/Enterprise users are 100% ad-free.")
            title = str(ai_ads.get("title", ""))
            body = str(ai_ads.get("body", ""))
            if title and not (3 <= len(title) <= 50):
                errors.append(f"ChatGPT Ad title length ({len(title)}) outside 3-50 char limit.")
            if body and len(body) > 100:
                errors.append(f"ChatGPT Ad body length ({len(body)}) exceeds 100 char limit.")
            if float(ai_ads.get("daily_budget_usd", 25)) < 25.0:
                errors.append("OpenAI ChatGPT Ads US daily floor is $25/day.")

    # 4. Email Deliverability & RFM Guardrails
    email = data.get("email_crm")
    if isinstance(email, dict):
        if not (email.get("spf_aligned") and email.get("dkim_aligned") and email.get("dmarc_policy") in {"quarantine", "reject"}):
            warnings.append("Email authentication should reach aligned SPF + DKIM + DMARC p=quarantine/reject on dedicated subdomain.")
        if float(email.get("bounce_rate_pct", 0)) >= 1.0:
            errors.append(f"Email bounce rate ({email['bounce_rate_pct']}%) breaches <1.0% Klaviyo health ceiling.")
        if float(email.get("unsubscribe_rate_pct", 0)) >= 0.3:
            errors.append(f"Email unsubscribe rate ({email['unsubscribe_rate_pct']}%) breaches <0.3% health ceiling.")
        if float(email.get("spam_complaint_rate_pct", 0)) >= 0.01:
            errors.append(f"Email spam complaint rate ({email['spam_complaint_rate_pct']}%) breaches <0.01% ceiling.")
        if email.get("discounts_sent_to_rfm_champions", False):
            warnings.append("Margin leak: do not discount RFM Champions; reward with early drop access instead.")

    # 5. SMS Statutory Compliance & Quiet-Hours Gate
    sms = data.get("sms_crm")
    if isinstance(sms, dict):
        if not sms.get("ten_dlc_registered", False):
            errors.append("SMS blocked: active 10DLC registration required.")
        if not sms.get("one_to_one_tcpa_consent_timestamped", False):
            errors.append("SMS blocked: timestamped 1-to-1 TCPA written consent (<10m audit retrieval) required.")
        if int(sms.get("cart_sms_per_24h", 0)) > 1:
            errors.append("SMS frequency breach: maximum 1 cart-abandonment SMS per 24 hours.")
        if int(sms.get("promo_sms_per_day", 0)) > 1:
            errors.append("SMS frequency breach: maximum 1 promotional SMS per day.")
        start_hr = float(sms.get("send_window_local_start_hour", 12))
        end_hr = float(sms.get("send_window_local_end_hour", 20))
        if start_hr < 12.0 or end_hr > 20.0 or start_hr >= end_hr:
            errors.append(
                f"SMS quiet-hours violation: local window {start_hr:g}:00-{end_hr:g}:00 breaches mandatory 12:00 PM-8:00 PM recipient local-time guardrail (FL/TX/OK/WA/CT/MD)."
            )

    return {
        "approved": len(errors) == 0,
        "blocking_errors": errors,
        "warnings": warnings,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate paid media, whitelisting, AI ads, and CRM/SMS guardrails.")
    parser.add_argument("--plan", type=Path, required=True, help="Path to JSON media & CRM plan.")
    args = parser.parse_args()

    try:
        data = json.loads(args.plan.read_text(encoding="utf-8"))
    except Exception as exc:
        print(json.dumps({"approved": False, "blocking_errors": [f"Invalid JSON: {exc}"]}, indent=2))
        return 1

    res = validate_plan(data)
    print(json.dumps(res, indent=2))
    return 0 if res["approved"] else 1


if __name__ == "__main__":
    sys.exit(main())
