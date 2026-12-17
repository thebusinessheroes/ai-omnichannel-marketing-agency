#!/usr/bin/env python3
"""Deterministic CUPED Variance Reduction & 4-Step Anomaly Root-Cause Engine."""

import argparse
import json
import math
import statistics
import sys
from pathlib import Path
from typing import Any


def run_cuped(data: dict[str, Any]) -> dict[str, Any]:
    rows = data.get("users", [])
    if len(rows) < 4:
        return {"approved": False, "blocking_errors": ["Need at least 4 user observations with x_pre, y_post, and variant."]}

    if data.get("switched_stats_engine_mid_test", False):
        return {
            "approved": False,
            "blocking_errors": ["INVALID EXPERIMENT: statistical engine was switched mid-test. Discard and re-run with pre-locked engine."],
        }

    returning = [r for r in rows if r.get("has_pre_history", True)]
    anonymous = [r for r in rows if not r.get("has_pre_history", True)]

    xs = [float(r["x_pre"]) for r in returning]
    ys = [float(r["y_post"]) for r in returning]
    mean_x = statistics.mean(xs)
    mean_y = statistics.mean(ys)
    var_x = sum((x - mean_x) ** 2 for x in xs) / max(len(xs) - 1, 1)
    cov_xy = sum((x - mean_x) * (y - mean_y) for x, y in zip(xs, ys)) / max(len(xs) - 1, 1)
    theta = (cov_xy / var_x) if var_x > 1e-12 else 0.0

    ctrl_raw = [float(r["y_post"]) for r in returning if str(r["variant"]).lower() == "control"]
    trt_raw = [float(r["y_post"]) for r in returning if str(r["variant"]).lower() == "treatment"]
    ctrl_adj = [float(r["y_post"]) - theta * (float(r["x_pre"]) - mean_x) for r in returning if str(r["variant"]).lower() == "control"]
    trt_adj = [float(r["y_post"]) - theta * (float(r["x_pre"]) - mean_x) for r in returning if str(r["variant"]).lower() == "treatment"]

    if len(ctrl_raw) < 2 or len(trt_raw) < 2:
        return {"approved": False, "blocking_errors": ["Need >=2 returning users in both control and treatment variants."]}

    raw_var = statistics.variance(ys)
    adj_all = [y - theta * (x - mean_x) for x, y in zip(xs, ys)]
    adj_var = statistics.variance(adj_all)
    var_reduction_pct = ((raw_var - adj_var) / raw_var * 100.0) if raw_var > 1e-12 else 0.0

    raw_lift = statistics.mean(trt_raw) - statistics.mean(ctrl_raw)
    adj_lift = statistics.mean(trt_adj) - statistics.mean(ctrl_adj)

    se_raw = math.sqrt(statistics.variance(ctrl_raw) / len(ctrl_raw) + statistics.variance(trt_raw) / len(trt_raw))
    se_adj = math.sqrt(statistics.variance(ctrl_adj) / len(ctrl_adj) + statistics.variance(trt_adj) / len(trt_adj))
    z_adj = (adj_lift / se_adj) if se_adj > 1e-12 else 0.0

    warnings: list[str] = []
    if anonymous:
        warnings.append(
            f"Excluded {len(anonymous)} anonymous/new users without X_pre from CUPED; analyze them separately on unadjusted metrics."
        )

    return {
        "approved": True,
        "pre_locked_engine": data.get("pre_locked_engine", "unspecified"),
        "returning_user_count": len(returning),
        "anonymous_user_count_separate": len(anonymous),
        "theta": round(theta, 6),
        "variance_reduction_pct": round(var_reduction_pct, 2),
        "raw_treatment_lift": round(raw_lift, 4),
        "cuped_adjusted_lift": round(adj_lift, 4),
        "raw_std_error": round(se_raw, 4),
        "cuped_std_error": round(se_adj, 4),
        "cuped_z_score": round(z_adj, 3),
        "warnings": warnings,
    }


def run_anomaly(data: dict[str, Any]) -> dict[str, Any]:
    # Step 1: Data pipeline & attribution freshness FIRST
    pipe = data.get("pipeline_health", {})
    pipeline_broken = bool(
        pipe.get("webhook_lag_exceeded", False)
        or pipe.get("schema_drift_detected", False)
        or pipe.get("duplicate_event_ids_detected", False)
        or pipe.get("missing_rows_detected", False)
    )
    if pipeline_broken:
        return {
            "step_halted": 1,
            "suppress_downstream_cpa_roas_alerts": True,
            "root_cause_classification": "DATA_PIPELINE_INGESTION_BREAK",
            "recommended_action": "SUPPRESS all CPA/ROAS performance alerts immediately; repair webhook/schema/event_id deduplication pipeline before diagnosing media.",
            "pipeline_health": pipe,
        }

    # Step 2: Live customer journey check
    diy = data.get("live_diy_check", {})
    if diy.get("checkout_or_page_broken", False):
        return {
            "step_halted": 2,
            "suppress_downstream_cpa_roas_alerts": False,
            "root_cause_classification": "LIVE_CUSTOMER_JOURNEY_BREAK",
            "recommended_action": f"Reproduced live break on {diy.get('affected_os_browser', 'target browser')}: fix UI overlay/payment gateway timeout immediately.",
        }

    # Step 3: Client-side vs Backend/ERP ledger reconciliation
    client_conv = float(data.get("client_pixel_conversions", 0))
    erp_conv = float(data.get("backend_erp_orders", 0))
    baseline_erp = float(data.get("baseline_backend_erp_orders", erp_conv or 1.0))
    if erp_conv >= 0.90 * baseline_erp and client_conv < 0.70 * erp_conv:
        return {
            "step_halted": 3,
            "suppress_downstream_cpa_roas_alerts": True,
            "root_cause_classification": "TRACKING_OR_CMP_CONSENT_LOSS",
            "recommended_action": "Backend ERP orders remain steady while client pixel dropped >30%: audit sGTM/CAPI forwarding and TCF v2.3 CMP blocking rather than cutting ad spend.",
        }

    # Step 4: Multiplicative ROAS Driver Tree Decomposition: ROAS = AOV * CVR * CTR * (1000 / CPM)
    base = data["baseline_metrics"]
    curr = data["current_metrics"]

    def calc_roas(m: dict[str, Any]) -> float:
        return float(m["aov"]) * float(m["cvr"]) * float(m["ctr"]) * (1000.0 / float(m["cpm"]))

    r_base = calc_roas(base)
    r_curr = calc_roas(curr)
    log_total = math.log(max(r_curr, 1e-9) / max(r_base, 1e-9))

    log_contribs = {
        "AOV_catalog_or_buybox": math.log(max(float(curr["aov"]), 1e-9) / max(float(base["aov"]), 1e-9)),
        "CVR_landing_page_friction": math.log(max(float(curr["cvr"]), 1e-9) / max(float(base["cvr"]), 1e-9)),
        "CTR_creative_fatigue": math.log(max(float(curr["ctr"]), 1e-9) / max(float(base["ctr"]), 1e-9)),
        "CPM_auction_pressure": math.log(max(float(base["cpm"]), 1e-9) / max(float(curr["cpm"]), 1e-9)),
    }

    primary_driver = min(log_contribs.items(), key=lambda kv: kv[1])[0] if log_total < 0 else max(log_contribs.items(), key=lambda kv: kv[1])[0]
    pct_shares = {
        k: round((v / log_total * 100.0), 1) if abs(log_total) > 1e-9 else 0.0
        for k, v in log_contribs.items()
    }

    return {
        "step_halted": 4,
        "suppress_downstream_cpa_roas_alerts": False,
        "root_cause_classification": primary_driver,
        "baseline_roas": round(r_base, 3),
        "current_roas": round(r_curr, 3),
        "roas_change_pct": round((r_curr - r_base) / max(r_base, 1e-9) * 100.0, 2),
        "multiplicative_driver_contribution_pct": pct_shares,
        "frequency_note": (
            "Creative Fatigue confirmed (frequency > 3.0)"
            if float(curr.get("frequency", 0)) > 3.0 and primary_driver == "CTR_creative_fatigue"
            else "Inspect top driver segment across channel/campaign/geo/device."
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Run CUPED variance reduction or 4-step Anomaly Root-Cause Engine.")
    parser.add_argument("--mode", choices=["cuped", "anomaly"], required=True)
    parser.add_argument("--input", type=Path, required=True, help="Path to JSON input payload.")
    args = parser.parse_args()

    try:
        data = json.loads(args.input.read_text(encoding="utf-8"))
    except Exception as exc:
        print(json.dumps({"approved": False, "blocking_errors": [f"Invalid JSON: {exc}"]}, indent=2))
        return 1

    res = run_cuped(data) if args.mode == "cuped" else run_anomaly(data)
    print(json.dumps(res, indent=2))
    return 0 if res.get("approved", True) else 1


if __name__ == "__main__":
    sys.exit(main())
