#!/usr/bin/env python3
"""Deterministic GEO/AEO Page & 1-to-10 Omnichannel Atomization Plan Auditor."""

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

PROMO_SUPERLATIVES = [
    r"\bworld[- ]class\b", r"\bbest[- ]in[- ]class\b", r"\b#1\b", r"\bnumber one\b",
    r"\brevolutionary\b", r"\bunmatched\b", r"\bunrivaled\b", r"\bcutting[- ]edge\b",
    r"\bindustry[- ]leading\b", r"\bnext[- ]gen(?:eration)?\b", r"\bmarket[- ]leading\b",
]


def audit_geo_markdown(text: str) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []

    promo_hits: list[str] = []
    for pat in PROMO_SUPERLATIVES:
        promo_hits.extend(re.findall(pat, text, flags=re.IGNORECASE))
    if promo_hits:
        errors.append(
            f"Unsubstantiated promotional superlatives trigger -31.2% GEO penalty ({len(promo_hits)} found): {sorted(set(p.lower() for p in promo_hits))}"
        )

    # Check question-based H2/H3 headers and immediate ~40-word BLUF paragraph
    lines = text.splitlines()
    q_headers = 0
    bluf_ok = 0
    for idx, line in enumerate(lines):
        if re.match(r"^#{2,3}\s+.+\?\s*$", line.strip()):
            q_headers += 1
            # Find first non-empty paragraph after header
            para_lines: list[str] = []
            for nxt in lines[idx + 1 :]:
                if not nxt.strip():
                    if para_lines:
                        break
                    continue
                if nxt.strip().startswith("#"):
                    break
                para_lines.append(nxt.strip())
            words = re.findall(r"[A-Za-z0-9'-]+", " ".join(para_lines))
            if 25 <= len(words) <= 65:
                bluf_ok += 1

    if q_headers == 0:
        errors.append("No question-based H2/H3 headers found for AEO/GEO answer extraction.")
    elif bluf_ok < q_headers:
        warnings.append(f"Only {bluf_ok}/{q_headers} question headers are followed by a concise ~40-word (25-65w) BLUF block.")

    has_stats = len(re.findall(r"\b\d+(?:\.\d+)?%|\$\d+|\b\d+(?:\.\d+)?x\b", text)) >= 3
    has_citations = len(re.findall(r"\[[^\]]+\]\(https?://|\(\w+[^)]*202[0-9]\)", text)) >= 2
    has_quotes = len(re.findall(r"\"[^\"]{25,}\"", text)) >= 1
    has_last_updated = bool(re.search(r"last updated", text, flags=re.IGNORECASE))
    has_jsonld = bool(re.search(r"application/ld\+json|\"@type\"\s*:\s*\"(?:FAQPage|HowTo|TechArticle|Organization)\"", text))

    if not has_stats:
        warnings.append("Low quantitative statistic density (<3 metrics); stats lift GEO visibility by +37.2%.")
    if not has_citations:
        warnings.append("Low primary-source citation density (<2 citations); primary citations lift GEO visibility by +40.3%.")
    if not has_quotes:
        warnings.append("No attributable expert quotation detected (+39.5% GEO lift).")
    if not has_last_updated:
        warnings.append("Missing visible 'Last Updated' timestamp.")
    if not has_jsonld:
        warnings.append("Missing FAQPage/HowTo/TechArticle/Organization JSON-LD block.")

    return {
        "geo_approved": len(errors) == 0,
        "question_headers": q_headers,
        "bluf_compliant_headers": bluf_ok,
        "promo_superlative_hits": promo_hits,
        "signals": {
            "quantitative_stats": has_stats,
            "primary_citations": has_citations,
            "expert_quotes": has_quotes,
            "last_updated": has_last_updated,
            "jsonld_present": has_jsonld,
        },
        "blocking_errors": errors,
        "warnings": warnings,
    }


def audit_atomization_plan(plan: dict[str, Any]) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []

    derivatives = plan.get("derivatives", [])
    if len(derivatives) < 8:
        warnings.append(f"Atomization ratio is {len(derivatives)}:1 (target 8:1 to 10:1 from Monday anchor pillar).")

    for d in derivatives:
        plat = str(d.get("platform", "unknown")).lower()
        if d.get("has_rival_watermark", False):
            errors.append(f"Derivative for '{plat}' contains rival platform watermark (fatal algorithmic suppressor).")
        if d.get("is_unedited_crosspost", False):
            errors.append(f"Derivative for '{plat}' is a lazy cross-post; transform natively instead.")
        if plat in {"reddit", "discord"} and d.get("uses_automated_bot_comments", False):
            errors.append(f"Automated comment bots banned on '{plat}'; require human-in-the-loop SME account.")
        if plat == "x" and d.get("has_outbound_link_in_main_post", False):
            warnings.append("X/Twitter main post contains outbound link (near-zero reach on regular accounts).")

    drip_days = float(plan.get("drip_window_days", 0))
    if drip_days < 14:
        warnings.append(f"Drip window ({drip_days:.0f} days) shorter than recommended 14-28 day distribution cadence.")

    if "som_prompt_runs_per_query" in plan and int(plan["som_prompt_runs_per_query"]) < 5:
        errors.append(
            f"GEO Share-of-Model runs ({plan['som_prompt_runs_per_query']}) too low: single/low-N spot checks are invalid due to LLM stochasticity (require pooled >=5-10 runs)."
        )

    cwv = plan.get("core_web_vitals")
    if isinstance(cwv, dict):
        if float(cwv.get("lcp_sec", 0)) >= 2.5:
            errors.append(f"LCP ({cwv['lcp_sec']}s) fails <2.5s Core Web Vitals threshold.")
        if float(cwv.get("inp_ms", 0)) >= 200:
            errors.append(f"INP ({cwv['inp_ms']}ms) fails <200ms Core Web Vitals threshold.")
        if float(cwv.get("cls", 0)) >= 0.1:
            errors.append(f"CLS ({cwv['cls']}) fails <0.1 Core Web Vitals threshold.")

    return {
        "plan_approved": len(errors) == 0,
        "derivative_count": len(derivatives),
        "blocking_errors": errors,
        "warnings": warnings,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit GEO/AEO Markdown page and/or 1-to-10 atomization plan JSON.")
    parser.add_argument("--geo-file", type=Path, help="Path to Markdown GEO web guide.")
    parser.add_argument("--plan", type=Path, help="Path to atomization & GEO monitoring plan JSON.")
    args = parser.parse_args()

    if not args.geo_file and not args.plan:
        print(json.dumps({"approved": False, "blocking_errors": ["Provide --geo-file and/or --plan."]}, indent=2))
        return 1

    out: dict[str, Any] = {"approved": True}
    if args.geo_file:
        g = audit_geo_markdown(args.geo_file.read_text(encoding="utf-8"))
        out["geo_audit"] = g
        out["approved"] = out["approved"] and g["geo_approved"]
    if args.plan:
        p = audit_atomization_plan(json.loads(args.plan.read_text(encoding="utf-8")))
        out["plan_audit"] = p
        out["approved"] = out["approved"] and p["plan_approved"]

    print(json.dumps(out, indent=2))
    return 0 if out["approved"] else 1


if __name__ == "__main__":
    sys.exit(main())
