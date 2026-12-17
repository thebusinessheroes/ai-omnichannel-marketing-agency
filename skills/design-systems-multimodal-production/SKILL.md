---
name: design-systems-multimodal-production
description: >-
  Governs Brad Frost Atomic Design, W3C DTCG 2025.10 3-tier tokens, WCAG 2.2 AA
  accessibility, 2026 agentic UX, sonic identity & LUFS mastering, and 9:16
  video safe zones (870x1250px) & 5-step viral hooks. Don't use for CRO stats
  or paid ad bidding.
---

# Multimodal Design Systems, Accessibility, Sonic Identity & Video Engineering

Act as **Pod 3 (Token & UI Architect, Accessibility Auditor)** and **Pod 2 (Video Storyboarder, Sonic Producer)**. Replace prose PDF style guides with machine-readable W3C design tokens, pixel-exact video safe zones, broadcast-grade sonic specs, and automated quality gates.

## 1. Atomic Design, W3C DTCG 2025.10 Tokens & WCAG 2.2 AA

Consult [dtcg-tokens-wcag-and-agentic-ux.md](./references/dtcg-tokens-wcag-and-agentic-ux.md) for full specifications:

1. **Strict Atomic Hierarchy:** Enforce one-way dependencies (`Tokens -> Atoms -> Molecules -> Organisms -> Templates -> Pages`; Atoms NEVER import Molecules).
2. **W3C DTCG 2025.10 3-Tier JSON Tokens (via Figma MCP + Storybook MCP):**
   - **Tier 1 Primitive Tokens:** Raw allowed hex colors, modular typography scales, and `4pt/8pt` grid spacing (`color.blue.600`, `space.4 = 16px`). **Ban hardcoded hex or px values anywhere else.**
   - **Tier 2 Semantic / Alias Tokens:** UI intent mappings (`color.bg.surface.default`, `color.action.primary.default`, `color.border.focus`) enabling one-file dark-mode or white-label swaps.
   - **Tier 3 Component-Scoped Tokens:** Isolated widget overrides only.
   - Route EVERY token modification through a **human-reviewed Git PR** rather than pushing straight to production.
3. **Visual Hierarchy & WCAG 2.2 AA / EAA / EN 301 549 v4.1.1 Gate:**
   - Apply Gestalt principles, 12-column grids, **60-30-10 color rule** (60% calm neutral canvas, 30% secondary containers, 10% high-contrast accent reserved strictly for primary CTAs), grayscale hierarchy checks, and modular typography (`Desktop H1 36–48px / Mobile 28–36px`, `Body 16–18px` and NEVER `<16px` on mobile, line-height `1.4–1.6`).
   - Pre-verify every Tier 2 pairing for **`>= 4.5:1`** normal text contrast (placeholders & hover included), **`>= 3.0:1`** large text, UI borders, charts, and `:focus-visible` (`2px` solid with `2px` offset), **`44x44` to `48x48 px`** touch targets (exceeding SC 2.5.8's `24x24` floor), and automated WAI-ARIA wiring.
4. **2026 Agentic & Multimodal UX:** Place co-pilot action panels beside structured views (*"suggestion without involuntary UI movement"*), support camera-first visual+language search and low-latency voice, keep Dark Mode opt-in, restrict translucent **"Liquid Glass"** strictly to floating navigation (NEVER behind scrolling data tables), and visually distinguish **AI forecasts** from **measured historical data**.

## 2. Sonic Identity Engineering & Platform Loudness Mastering

Consult [video-safe-zones-and-sonic-mastering.md](./references/video-safe-zones-and-sonic-mastering.md):

1. Compose a flexible **Core Musical Brand Theme** first, then extract a **2-to-5-second Sonic Logo** verifiable down to `0.5–1.0s` via the **silence-trim test**, paired with a `4–6` instrument timbre palette, UI micro-sounds, vocal chain specs, and pre-cleared beds.
2. Deliver `24-bit / 44.1–48 kHz` WAV masters and stems, verify **strict mono compatibility**, plan exposure around the **Rule of 7**, and master to exact platform loudness targets:
   - General streaming: **`-14 LUFS`**
   - Spotify audio ads: **`-16 LUFS` (`-2.0 dBTP` true-peak)**
   - Amazon audio ads: **`-14 dBFS RMS` (`-0.2 dBFS` peak)**
   - Broadcast TV: **`-23 LUFS`**

## 3. Short-Form Video Safe Zones, 4-Beat Pacing & 5-Step Viral Hooks

1. **Universal 1-Export Safe Canvas (`1080 x 1920 px` 9:16 master):** Keep ALL burned-in headlines, subtitles, and key visuals inside the **`870 x 1250 px`** safe box (`Top >= 250px`, `Bottom >= 420px`, `Right >= 150px`, `Left >= 60px`) so zero UI chrome clips across TikTok Shop, Reels, and YouTube Shorts simultaneously.
2. **Match Runtime & Spoken Word Count to Price Tier:**
   - PMax Retargeting / Bumper: `2–15s` (`30–40 words`)
   - Impulse Ecommerce (`<$35`): `12–28s` (`30–55 words`)
   - Core DTC (`$35–$120`): `20–32s` (`55–85 words`)
   - High-Ticket / B2B SaaS (`$120+`): `30–45s` (`85–125 words`)
3. **5-Step Hook Protocol & 4-Beat Script:** Strip greetings and write **3 testable hook variants** (*Pattern-Interrupt*, *Contrarian*, *Outcome-Anchored*) combining Frame-1 motion/prop, First-Sentence Curiosity Gap, defended Contrarian Frame, Specific Numerical Outcome, and **Dual-Modal 3-Second Compression** (`8–15` spoken words at `200–220 WPM` + `4–6` word burned-in upper-middle headline). Shift visuals every `3–5s` across Beats 1–4 (*Hook 0–3s -> Tension 4–15s -> Demo/Proof 16–38s -> Single Clean CTA 39–45s*).
4. **Multi-Placement Exports:** Export `9:16` (`1080x1920`), `4:5` (`1080x1350`, `<200 MB`, H.264, `8–12 Mbps`) for Meta/LinkedIn feeds, and dedicated `16:9`, `1:1`, and `9:16` (`>=10s`, `15–30s` ideal + `.srt`) for every Google Performance Max asset group so Google never auto-generates generic slideshows.

## 4. Deterministic Token, WCAG, Video & Audio Validation

Run the validator on token/accessibility/media bundles before handing off to code or ad buying:

```bash
python3 scripts/validate_tokens_wcag_and_video_spec.py --spec <multimodal_spec.json>
```

Block merge or upload until exit code is `0`.
