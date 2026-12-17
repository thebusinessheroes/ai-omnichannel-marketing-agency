#!/usr/bin/env python3
"""Deterministic Unit-Economics (CM1/CM2/CM3, LTV, MER) & WTP Bias Calculator."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any

CM1_CATEGORY_FLOORS = {
    "beauty": 0.80,
    "supplements": 0.75,
    "apparel": 0.65,
    "cpg": 0.50,
}

WTP_MIN_DIVISORS = {
    "general": 1.21,
    "specialty_direct": 1.28,
    "conjoint": 1.40,
}


def evaluate(data: dict[str, Any]) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []
    triggers: list[str] = []

    net_rev = float(data["net_revenue_usd"])
    cogs = float(data["cogs_usd"])
    write_offs = float(data.get("inventory_write_offs_usd", 0.0))
    shipping = float(data.get("shipping_pick_pack_usd", 0.0))
    gateway = float(data.get("payment_gateway_fees_usd", 0.0))
    returns_res = float(data.get("returns_reserve_usd", 0.0))
    mkt_spend = float(data["total_marketing_spend_usd"])
    new_buyers = int(data["new_buyers"])
    new_buyer_rev = float(data.get("new_buyer_revenue_usd", 0.0))

    if net_rev <= 0 or mkt_spend <= 0 or new_buyers <= 0:
        return {"approved": False, "errors": ["net_revenue_usd, total_marketing_spend_usd, and new_buyers must be > 0."]}

    cm1 = net_rev - cogs - write_offs
    cm1_pct = cm1 / net_rev
    cm2 = cm1 - (shipping + gateway + returns_res)
    cm2_pct = cm2 / net_rev
    cm3 = cm2 - mkt_spend
    cm3_pct = cm3 / net_rev

    category = str(data.get("category", "")).lower().strip()
    if category in CM1_CATEGORY_FLOORS and cm1_pct < CM1_CATEGORY_FLOORS[category]:
        triggers.append(
            f"CM1 ({cm1_pct*100:.1f}%) below {category} floor ({CM1_CATEGORY_FLOORS[category]*100:.0f}%): trigger BCG pricing audit, AOV bundling, or COGS renegotiation."
        )

    if cm2_pct <= 0:
        errors.append(f"CM2 margin is non-positive ({cm2_pct*100:.1f}%): cannot sustain paid acquisition.")
        break_even_mer = None
    else:
        break_even_mer = 1.0 / cm2_pct
        if cm2_pct < 0.30:
            triggers.append(
                f"CM2 ({cm2_pct*100:.1f}%) < 30% DTC threshold: paid media scaling will struggle profitably."
            )

    target_net_margin = float(data.get("target_net_margin_share", 0.15))
    target_mer = None
    if cm2_pct > target_net_margin:
        target_mer = 1.0 / (cm2_pct - target_net_margin)
    else:
        errors.append(
            f"CM2 ({cm2_pct*100:.1f}%) <= target_net_margin_share ({target_net_margin*100:.1f}%): impossible Target MER."
        )

    ncac = mkt_spend / new_buyers
    mer = net_rev / mkt_spend
    nmer = (new_buyer_rev / mkt_spend) if new_buyer_rev > 0 else None

    if nmer is not None:
        if mer >= 3.5 and nmer < 1.2:
            triggers.append(
                f"Over-retargeting signal: strong blended MER ({mer:.2f}x) paired with weak nMER ({nmer:.2f}x)."
            )
        if abs(mer - nmer) / max(mer, 1e-9) < 0.15:
            triggers.append(
                f"Weak retention/CRM signal: MER ({mer:.2f}x) is nearly equal to first-order nMER ({nmer:.2f}x)."
            )

    biz_model = str(data.get("business_model", "transactional")).lower()
    if biz_model == "subscription":
        arpu = float(data["monthly_arpu_usd"])
        churn = float(data["monthly_churn_rate"])
        if churn <= 0 or churn >= 1:
            errors.append("monthly_churn_rate must be between 0 and 1 (exclusive).")
            ltv_cm2 = 0.0
            payback_months = None
        else:
            ltv_cm2 = arpu * cm2_pct * (1.0 / churn)
            monthly_cm2_per_cust = arpu * cm2_pct
            payback_months = (ncac / monthly_cm2_per_cust) if monthly_cm2_per_cust > 0 else None
            if payback_months is not None and payback_months > 18.0:
                triggers.append(f"B2B/Subscription CAC Payback ({payback_months:.1f} mo) exceeds 12-18 mo ceiling.")
        payback_days = payback_months * 30.0 if payback_months is not None else None
    else:
        aov = float(data.get("aov_usd", net_rev / max(int(data.get("total_orders", new_buyers)), 1)))
        avg_orders = float(data.get("avg_lifetime_orders", 1.0))
        cm2_per_order = aov * cm2_pct
        ltv_cm2 = cm2_per_order * avg_orders
        daily_cm2 = float(data.get("avg_daily_cm2_per_customer_usd", cm2_per_order / 90.0))
        payback_days = (ncac / daily_cm2) if daily_cm2 > 0 else None
        payback_months = payback_days / 30.0 if payback_days is not None else None
        if payback_days is not None and payback_days > 180.0:
            errors.append(
                f"DTC CAC Payback ({payback_days:.0f} days) exceeds 180-day working-capital starvation ceiling."
            )
        elif payback_days is not None and payback_days > 90.0:
            warnings.append(f"DTC CAC Payback ({payback_days:.0f} days) exceeds 90-day healthy target.")

    ltv_cac = (ltv_cm2 / ncac) if ncac > 0 else 0.0
    if ltv_cac < 1.0:
        errors.append(f"Contribution LTV:CAC ({ltv_cac:.2f}:1) < 1.0: losing money per customer lifetime.")
    elif ltv_cac < 3.0:
        warnings.append(f"Contribution LTV:CAC ({ltv_cac:.2f}:1) below 3:1-5:1 scaling band (acceptable only in Seed 1-2:1).")
    elif ltv_cac > 6.0:
        warnings.append(f"Contribution LTV:CAC ({ltv_cac:.2f}:1) > 6:1 signals potential under-investment in market share.")

    if "validated_12m_cm2_ltv_usd" in data:
        ltv_12m = float(data["validated_12m_cm2_ltv_usd"])
        if ltv_12m > 0 and ncac > 0.40 * ltv_12m:
            triggers.append(
                f"Fully-loaded nCAC (${ncac:.2f}) exceeds 30-40% of validated 12-mo CM2 LTV (${ltv_12m:.2f})."
            )

    wtp_out = None
    if "raw_survey_wtp_usd" in data:
        raw_wtp = float(data["raw_survey_wtp_usd"])
        wtp_method = str(data.get("wtp_method", "general")).lower()
        min_div = WTP_MIN_DIVISORS.get(wtp_method, 1.21)
        applied_div = float(data.get("wtp_bias_divisor", min_div))
        if applied_div < min_div:
            errors.append(
                f"Hypothetical WTP bias divisor ({applied_div:.2f}x) below mandatory Schmidt & Bijmolt floor ({min_div:.2f}x for '{wtp_method}')."
            )
        wtp_out = {
            "method": wtp_method,
            "raw_survey_wtp_usd": round(raw_wtp, 2),
            "mandatory_min_divisor": min_div,
            "applied_divisor": applied_div,
            "calibrated_real_wtp_usd": round(raw_wtp / max(applied_div, 1e-9), 2),
        }

    return {
        "approved": len(errors) == 0,
        "denominator_scope": data.get("mer_denominator_scope", "UNLABELED_WARNING"),
        "metrics": {
            "cm1_usd": round(cm1, 2),
            "cm1_pct": round(cm1_pct * 100.0, 2),
            "cm2_usd": round(cm2, 2),
            "cm2_pct": round(cm2_pct * 100.0, 2),
            "cm3_usd": round(cm3, 2),
            "cm3_pct": round(cm3_pct * 100.0, 2),
            "fully_loaded_ncac_usd": round(ncac, 2),
            "cm2_ltv_usd": round(ltv_cm2, 2),
            "ltv_to_cac_ratio": round(ltv_cac, 2),
            "cac_payback_days": round(payback_days, 1) if payback_days is not None else None,
            "break_even_mer": round(break_even_mer, 2) if break_even_mer is not None else None,
            "target_mer": round(target_mer, 2) if target_mer is not None else None,
            "actual_mer": round(mer, 2),
            "actual_nmer": round(nmer, 2) if nmer is not None else None,
        },
        "calibrated_wtp": wtp_out,
        "blocking_errors": errors,
        "diagnostic_triggers": triggers,
        "warnings": warnings,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Compute CM1/CM2/CM3, LTV, MER, and bias-discounted WTP.")
    parser.add_argument("--input", type=Path, required=True, help="Path to unit-economics JSON input.")
    args = parser.parse_args()

    try:
        data = json.loads(args.input.read_text(encoding="utf-8"))
    except Exception as exc:
        print(json.dumps({"approved": False, "blocking_errors": [f"Invalid JSON: {exc}"]}, indent=2))
        return 1

    res = evaluate(data)
    print(json.dumps(res, indent=2))
    return 0 if res["approved"] else 1


if __name__ == "__main__":
    sys.exit(main())
