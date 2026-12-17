#!/usr/bin/env python3
"""Verify Meta CAPI and Browser Pixel event_id Deduplication Precondition."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any


def verify_dedup(data: dict[str, Any]) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []

    pixel_events = data.get("pixel_events", [])
    capi_events = data.get("capi_events", [])

    if not pixel_events or not capi_events:
        return {
            "approved": False,
            "blocking_errors": ["Both pixel_events and capi_events must be non-empty to verify deduplication."],
        }

    pixel_ids = [e.get("event_id") for e in pixel_events]
    capi_ids = [e.get("event_id") for e in capi_events]

    missing_pixel_ids = sum(1 for eid in pixel_ids if not eid)
    missing_capi_ids = sum(1 for eid in capi_ids if not eid)

    if missing_pixel_ids > 0:
        errors.append(f"{missing_pixel_ids} Pixel events are missing event_id (cannot deduplicate).")
    if missing_capi_ids > 0:
        errors.append(f"{missing_capi_ids} CAPI events are missing event_id (cannot deduplicate).")

    pixel_set = {eid for eid in pixel_ids if eid}
    capi_set = {eid for eid in capi_ids if eid}
    dup_pixel = len([e for e in pixel_ids if e]) - len(pixel_set)
    dup_capi = len([e for e in capi_ids if e]) - len(capi_set)

    if dup_pixel > 0:
        errors.append(f"Duplicate event_id rows within Pixel stream ({dup_pixel}): risks doubled conversions.")
    if dup_capi > 0:
        errors.append(f"Duplicate event_id rows within CAPI stream ({dup_capi}): risks doubled conversions.")

    matched = pixel_set & capi_set
    match_rate = (len(matched) / len(pixel_set) * 100.0) if pixel_set else 0.0
    if match_rate < 85.0:
        errors.append(
            f"CAPI-to-Pixel event_id overlap rate ({match_rate:.1f}%) below 85% reliability floor; inspect sGTM forwarding before reading CPA."
        )
    elif match_rate < 95.0:
        warnings.append(f"CAPI-to-Pixel event_id overlap ({match_rate:.1f}%) below ideal >=95% target.")

    # Check event_name consistency on matched IDs
    pixel_names = {e["event_id"]: e.get("event_name") for e in pixel_events if e.get("event_id")}
    capi_names = {e["event_id"]: e.get("event_name") for e in capi_events if e.get("event_id")}
    name_mismatches = [eid for eid in matched if pixel_names.get(eid) != capi_names.get(eid)]
    if name_mismatches:
        errors.append(f"{len(name_mismatches)} matched event_id pairs have mismatched event_name between Pixel and CAPI.")

    return {
        "approved": len(errors) == 0,
        "pixel_unique_events": len(pixel_set),
        "capi_unique_events": len(capi_set),
        "matched_dedup_events": len(matched),
        "dedup_match_rate_pct": round(match_rate, 2),
        "blocking_errors": errors,
        "warnings": warnings,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify Meta Pixel and CAPI event_id deduplication.")
    parser.add_argument("--events", type=Path, required=True, help="Path to JSON with pixel_events and capi_events.")
    args = parser.parse_args()

    try:
        data = json.loads(args.events.read_text(encoding="utf-8"))
    except Exception as exc:
        print(json.dumps({"approved": False, "blocking_errors": [f"Invalid JSON: {exc}"]}, indent=2))
        return 1

    res = verify_dedup(data)
    print(json.dumps(res, indent=2))
    return 0 if res["approved"] else 1


if __name__ == "__main__":
    sys.exit(main())
