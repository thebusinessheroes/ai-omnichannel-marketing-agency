#!/usr/bin/env python3
"""Deterministic Anti-Slop Brand Voice Validator & Cohen's Kappa Calibration Tool."""

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

CLASSIC_PHRASES = [
    r"\bdelve\b", r"\bdive into\b", r"\blandscape\b", r"\brealm\b", r"\btapestry\b",
    r"\bcrucial\b", r"\bcritical\b", r"\bpivotal\b", r"\brobust\b", r"\bseamless(?:ly)?\b",
    r"\bleverage\b", r"\bharness\b", r"\bunlock(?:ing|s|ed)?\b", r"\btransformative\b",
    r"\bgame[- ]changer\b", r"\bsecret sauce\b", r"\btable stakes\b",
    r"\bnon[- ]negotiable\b", r"\bunder the hood\b", r"\bat the end of the day\b",
]

FRONTIER_2026_TICS = [
    r"\bgenuinely\b",
    r"\b(?:the|that) gap\b",
    r"\bquietly\b",
    r"\bhere['’]s the (?:kicker|catch|twist)\b",
    r"\bthat['’]s (?:it|the whole game)\b",
]

STRUCTURAL_PATTERNS = [
    ("throat_clearing_opener", r"(?:^|\n)\s*(?:In today['’]s fast[- ]paced|Imagine\b|In an era of\b)"),
    ("contrast_formula", r"\b(?:it['’]s not [^.!?\n]{2,60},?\s*it['’]s\b|more than just\b|not just [^.!?\n]{2,50},?\s*but\b)"),
    ("self_answered_question", r"(?:^|[.!?]\s+)(?:The result|The takeaway|The bottom line|Why does this matter)\?"),
    ("topic_announcing_transition", r"\b(?:Now let['’]s look at|Let['’]s explore|Next, we will examine)\b"),
]

PASSIVE_RE = re.compile(
    r"\b(?:am|is|are|was|were|be|been|being)\s+(?:[a-z]+ed|built|made|done|driven|seen|known|given|taken|shown|written|used)\b",
    re.IGNORECASE,
)


def lint_text(text: str) -> dict[str, Any]:
    classic_hits: list[str] = []
    for pat in CLASSIC_PHRASES:
        matches = re.findall(pat, text, flags=re.IGNORECASE)
        if matches:
            classic_hits.extend(matches)

    frontier_hits: list[str] = []
    for pat in FRONTIER_2026_TICS:
        matches = re.findall(pat, text, flags=re.IGNORECASE)
        if matches:
            frontier_hits.extend(matches)

    structural_hits: list[dict[str, str]] = []
    for label, pat in STRUCTURAL_PATTERNS:
        for m in re.finditer(pat, text, flags=re.IGNORECASE):
            structural_hits.append({"rule": label, "excerpt": m.group(0).strip()[:80]})

    em_dash_count = text.count("—") + text.count("--")

    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s.strip()]
    total_sentences = max(len(sentences), 1)
    passive_sentences = sum(1 for s in sentences if PASSIVE_RE.search(s))
    passive_pct = passive_sentences / total_sentences * 100.0

    # Detect staccato fragment stacks (>=3 consecutive <=5-word sentences)
    staccato_stacks = 0
    run_len = 0
    for s in sentences:
        words = re.findall(r"[A-Za-z0-9']+", s)
        if 0 < len(words) <= 5:
            run_len += 1
            if run_len == 3:
                staccato_stacks += 1
        else:
            run_len = 0

    errors: list[str] = []
    if classic_hits:
        errors.append(f"Classic AI phrase tells detected ({len(classic_hits)}): {sorted(set(x.lower() for x in classic_hits))}")
    if frontier_hits:
        errors.append(f"2026 frontier lexical tics detected ({len(frontier_hits)}): {sorted(set(x.lower() for x in frontier_hits))}")
    if structural_hits:
        errors.append(f"Structural slop patterns detected ({len(structural_hits)}).")
    if em_dash_count > 0:
        errors.append(f"Em-dash ban violated: found {em_dash_count} em-dash/double-hyphen instances.")
    if passive_pct > 10.0:
        errors.append(f"Passive voice ratio ({passive_pct:.1f}%) exceeds <=10% cap.")
    if staccato_stacks > 0:
        errors.append(f"Staccato fragment stacks detected ({staccato_stacks}).")

    total_violations = len(classic_hits) + len(frontier_hits) + len(structural_hits) + em_dash_count + staccato_stacks
    anti_slop_score = max(0, 100 - total_violations * 8 - (10 if passive_pct > 10.0 else 0))

    return {
        "approved": len(errors) == 0,
        "anti_slop_lint_score": anti_slop_score,
        "total_sentences": len(sentences),
        "passive_voice_pct": round(passive_pct, 1),
        "em_dash_count": em_dash_count,
        "classic_phrase_hits": classic_hits,
        "frontier_2026_hits": frontier_hits,
        "structural_hits": structural_hits,
        "staccato_stacks": staccato_stacks,
        "blocking_errors": errors,
    }


def compute_cohens_kappa(pairs: list[dict[str, Any]]) -> dict[str, Any]:
    if not pairs:
        return {"approved": False, "blocking_errors": ["Empty calibration dataset."]}

    labels = sorted({str(p["human"]) for p in pairs} | {str(p["judge"]) for p in pairs})
    n = len(pairs)
    po = sum(1 for p in pairs if str(p["human"]) == str(p["judge"])) / n
    pe = 0.0
    for lbl in labels:
        p_h = sum(1 for p in pairs if str(p["human"]) == lbl) / n
        p_j = sum(1 for p in pairs if str(p["judge"]) == lbl) / n
        pe += p_h * p_j

    kappa = 1.0 if abs(1.0 - pe) < 1e-12 else (po - pe) / (1.0 - pe)
    errors: list[str] = []
    warnings: list[str] = []
    if n < 100:
        warnings.append(f"Sample size n={n} is below recommended 100-300 human-labeled production traces.")
    if kappa <= 0.60:
        errors.append(f"Cohen's kappa ({kappa:.3f}) fails mandatory >0.60 production gate (target >0.80).")
    elif kappa <= 0.80:
        warnings.append(f"Cohen's kappa ({kappa:.3f}) clears >0.60 floor but is below >0.80 target.")

    return {
        "approved": len(errors) == 0,
        "n_traces": n,
        "observed_agreement": round(po, 4),
        "cohens_kappa": round(kappa, 4),
        "blocking_errors": errors,
        "warnings": warnings,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Lint draft for AI slop or compute judge calibration Cohen's kappa.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--file", type=Path, help="Path to Markdown or text draft.")
    group.add_argument("--kappa-file", type=Path, help="Path to JSON array of {human, judge} label pairs.")
    args = parser.parse_args()

    if args.file:
        text = args.file.read_text(encoding="utf-8")
        res = lint_text(text)
    else:
        pairs = json.loads(args.kappa_file.read_text(encoding="utf-8"))
        res = compute_cohens_kappa(pairs)

    print(json.dumps(res, indent=2))
    return 0 if res["approved"] else 1


if __name__ == "__main__":
    sys.exit(main())
