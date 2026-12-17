# Atomic Design, W3C DTCG 2025.10 Tokens, WCAG 2.2 AA & 2026 Agentic UX

## Brad Frost Atomic Design Dependency Contract
- Strict one-way dependency: `Tokens -> Atoms -> Molecules -> Organisms -> Templates -> Pages`.
- **Forbidden:** Atoms importing Molecules; Molecules importing Organisms; raw hex or pixel literals in component CSS/JSX/SwiftUI/Flutter code.

## W3C DTCG 2025.10 Three-Tier Token Architecture
1. **Tier 1 — Primitive Tokens:** Canonical allowed palette, modular type scale, and `4pt/8pt` spacing units (e.g., `color.blue.600`, `space.4 = 16px`).
2. **Tier 2 — Semantic / Alias Tokens:** Intent references strictly pointing to Tier 1 aliases (e.g., `color.bg.surface.default: "{color.neutral.50}"`, `color.action.primary.default`, `color.border.focus`). Enables instant dark-mode and white-label sub-brand swaps in one file.
3. **Tier 3 — Component-Scoped Tokens:** Sparse component overrides pointing strictly to Tier 2 or Tier 1 references.
- **Delivery Workflow:** Expose tokens to coding/design subagents through **Figma MCP** and **Storybook MCP**; require **human-reviewed Git PR approval** for every token edit.

## Visual Hierarchy & Typography Floors
- **60-30-10 Color Rule:** 60% calm neutral canvas, 30% secondary structural containers/cards, 10% high-contrast brand accent reserved strictly for primary CTAs.
- **Grid & Type Scale:** 12-column responsive grid; Desktop H1 `36–48px` / Mobile `28–36px`; H2 `24–32px` / Mobile `20–28px`; Body `16–18px` (**never `<16px` on mobile**); body line-height `1.4–1.6`.
- **Verification:** Perform grayscale hierarchy verification so visual priority survives without color cues.

## WCAG 2.2 AA, EAA & EN 301 549 v4.1.1 Compliance Gates
- **Text Contrast (SC 1.4.3):** `>= 4.5:1` for normal text (including placeholders, disabled-readable labels, and hover states).
- **Non-Text & Large Text Contrast (SC 1.4.11):** `>= 3.0:1` for large text (`>=18pt` / `24px` or `>=14pt` / `18.66px` bold), UI borders, form controls, charts, and icons.
- **Focus Appearance (SC 2.4.7 / 2.4.11):** `:focus-visible` ring `>= 2px` solid with `2px` offset at `>= 3.0:1` contrast, never obscured by sticky headers.
- **Touch Targets:** **`44x44` to `48x48 px`** default interactive targets (exceeding SC 2.5.8 `24x24` CSS px floor).
- **WAI-ARIA:** Automated keyboard-tab, focus-trap, and error-announcement wiring required before ship.

## 2026 Agentic & Multimodal UX Patterns
- **Co-Pilot Side Panels:** Pair AI action panels beside structured data views following *"suggestion without involuntary UI movement"*.
- **Multimodal Input:** Support camera-first visual-plus-language search and low-latency voice entry where relevant.
- **Dark Mode:** Opt-in toggle backed by Tier 2 semantic swap (never forced without light fallback).
- **Liquid Glass Restraint:** Restrict translucent glassmorphism strictly to floating navigation surfaces; **never** place behind scrolling data tables where background luminance shifts break WCAG contrast.
- **Forecast Provenance UI:** Visually differentiate **AI-generated forecasts** (e.g., dashed styling, provenance badge, credible interval band) from **measured historical telemetry**.
