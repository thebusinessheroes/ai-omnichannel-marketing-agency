#!/usr/bin/env python3
"""Deterministic DTCG 2025.10 Token, WCAG 2.2 AA Contrast, Video Safe-Zone & Audio LUFS Validator."""

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

HEX_RE = re.compile(r"^#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6})$")
RAW_PX_RE = re.compile(r"^\d+(?:\.\d+)?px$", re.IGNORECASE)

PRICE_TIER_BANDS = {
    "pmax_bumper": (2, 15, 30, 40),
    "impulse_under_35": (12, 28, 30, 55),
    "core_dtc_35_120": (20, 32, 55, 85),
    "high_ticket_b2b_120_plus": (30, 45, 85, 125),
}

LOUDNESS_TARGETS = {
    "general_streaming": (-14.0, 1.0, -1.0),
    "spotify_audio_ad": (-16.0, 0.5, -2.0),
    "amazon_audio_ad": (-14.0, 0.5, -0.2),
    "broadcast_tv": (-23.0, 0.5, -1.0),
}


def hex_to_rgb(h: str) -> tuple[float, float, float]:
    h = h.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return tuple(int(h[i : i + 2], 16) / 255.0 for i in (0, 2, 4))


def relative_luminance(rgb: tuple[float, float, float]) -> float:
    def lin(c: float) -> float:
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4

    r, g, b = (lin(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(fg: str, bg: str) -> float:
    l1 = relative_luminance(hex_to_rgb(fg))
    l2 = relative_luminance(hex_to_rgb(bg))
    lighter, darker = max(l1, l2), min(l1, l2)
    return (lighter + 0.05) / (darker + 0.05)


def walk_tokens(obj: Any, prefix: str = "") -> list[tuple[str, Any]]:
    items: list[tuple[str, Any]] = []
    if isinstance(obj, dict):
        if "$value" in obj:
            items.append((prefix, obj["$value"]))
        else:
            for k, v in obj.items():
                if not k.startswith("$"):
                    items.extend(walk_tokens(v, f"{prefix}.{k}" if prefix else k))
    return items


def validate_spec(data: dict[str, Any]) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []

    # 1. DTCG 2025.10 Token Tier Separation
    tokens = data.get("dtcg_tokens", {})
    for tier_name in ("semantic", "component"):
        for path, val in walk_tokens(tokens.get(tier_name, {}), tier_name):
            sval = str(val).strip()
            if HEX_RE.match(sval) or RAW_PX_RE.match(sval):
                errors.append(
                    f"Hardcoded value '{sval}' forbidden in Tier '{tier_name}' token '{path}'; reference a Tier 1 Primitive alias."
                )

    if data.get("liquid_glass_behind_data_table", False):
        errors.append("Liquid Glass translucent surface forbidden behind scrolling data tables (WCAG contrast violation).")

    mobile_body = data.get("mobile_body_font_px")
    if mobile_body is not None and float(mobile_body) < 16.0:
        errors.append(f"mobile_body_font_px ({mobile_body}px) violates >=16px mobile readability floor.")

    touch_px = data.get("touch_target_px")
    if touch_px is not None and float(touch_px) < 44.0:
        errors.append(f"touch_target_px ({touch_px}px) below 44x44px agency minimum (44-48px standard).")

    # 2. WCAG 2.2 AA Contrast Pair Checks
    contrast_results: list[dict[str, Any]] = []
    for pair in data.get("wcag_contrast_pairs", []):
        fg, bg = pair["fg"], pair["bg"]
        kind = str(pair.get("kind", "normal_text")).lower()
        ratio = contrast_ratio(fg, bg)
        threshold = 4.5 if kind == "normal_text" else 3.0
        passed = ratio >= threshold
        contrast_results.append(
            {"name": pair.get("name", f"{fg}/{bg}"), "ratio": round(ratio, 2), "required": threshold, "passed": passed}
        )
        if not passed:
            errors.append(
                f"WCAG 2.2 AA contrast failure on '{pair.get('name', fg + '/' + bg)}': {ratio:.2f}:1 < {threshold:.1f}:1 ({kind})."
            )

    # 3. 9:16 Universal Safe-Zone & Runtime/Word-Count Validation
    video = data.get("video_spec")
    if isinstance(video, dict):
        w = int(video.get("width", 1080))
        h = int(video.get("height", 1920))
        if (w, h) == (1080, 1920):
            for el in video.get("overlays", []):
                x1, y1 = int(el["x"]), int(el["y"])
                x2, y2 = x1 + int(el["width"]), y1 + int(el["height"])
                name = el.get("name", "overlay")
                if x1 < 60 or x2 > 930 or y1 < 250 or y2 > 1500:
                    errors.append(
                        f"Video overlay '{name}' ({x1},{y1})-({x2},{y2}) breaches 870x1250 Universal Safe Box (x:[60..930], y:[250..1500])."
                    )
        tier = str(video.get("price_tier", "")).lower()
        if tier in PRICE_TIER_BANDS:
            min_s, max_s, min_w, max_w = PRICE_TIER_BANDS[tier]
            dur = float(video.get("duration_sec", 0))
            wc = int(video.get("script_word_count", 0))
            if not (min_s <= dur <= max_s):
                warnings.append(f"Video duration {dur}s outside '{tier}' optimal band ({min_s}-{max_s}s).")
            if not (min_w <= wc <= max_w):
                warnings.append(f"Script word count {wc} outside '{tier}' optimal band ({min_w}-{max_w} words).")
        hook_words = video.get("hook_headline_words")
        if hook_words is not None and not (4 <= int(hook_words) <= 6):
            warnings.append(f"Burned-in hook headline ({hook_words} words) should be 4-6 words.")
        if video.get("pmax_asset_group", False):
            ratios = set(video.get("uploaded_aspect_ratios", []))
            missing_ratios = {"16:9", "1:1", "9:16"} - ratios
            if missing_ratios:
                errors.append(f"PMax video asset group missing mandatory aspect ratios: {sorted(missing_ratios)}.")

    # 4. Sonic Loudness & Mono Check
    audio = data.get("audio_spec")
    if isinstance(audio, dict):
        channel = str(audio.get("channel", "general_streaming")).lower()
        if channel in LOUDNESS_TARGETS:
            target_lufs, tol, max_peak = LOUDNESS_TARGETS[channel]
            measured = float(audio.get("measured_lufs", 0))
            peak = float(audio.get("true_peak_db", 0))
            if abs(measured - target_lufs) > tol:
                errors.append(
                    f"Audio loudness ({measured:.1f}) misses '{channel}' target ({target_lufs:.1f} +/- {tol:.1f})."
                )
            if peak > max_peak:
                errors.append(f"Audio peak ({peak:.1f} dB) exceeds '{channel}' ceiling ({max_peak:.1f} dB).")
        if not audio.get("mono_compatible", True):
            errors.append("Audio master fails mandatory mono compatibility verification.")

    return {
        "approved": len(errors) == 0,
        "contrast_checks": contrast_results,
        "blocking_errors": errors,
        "warnings": warnings,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate DTCG tokens, WCAG 2.2 AA contrast, video safe zones, and sonic loudness.")
    parser.add_argument("--spec", type=Path, required=True, help="Path to multimodal spec JSON.")
    args = parser.parse_args()

    try:
        data = json.loads(args.spec.read_text(encoding="utf-8"))
    except Exception as exc:
        print(json.dumps({"approved": False, "blocking_errors": [f"Invalid JSON: {exc}"]}, indent=2))
        return 1

    res = validate_spec(data)
    print(json.dumps(res, indent=2))
    return 0 if res["approved"] else 1


if __name__ == "__main__":
    sys.exit(main())
