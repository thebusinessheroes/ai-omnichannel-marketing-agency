# AI Omnichannel Marketing Agency — Multi-Agent Operating System & Skill Pack

Developed by [Business Heroes®](https://www.thebusinessheroes.com) · Repository: [thebusinessheroes/ai-omnichannel-marketing-agency](https://github.com/thebusinessheroes/ai-omnichannel-marketing-agency)

Production-grade **Open Agent Skills (`SKILL.md`)** bundle and Antigravity plugin implementing the **Enterprise Blueprint and Multi-Agent Operating System for a World-Class Marketing Consultancy and Omnichannel Agency** (four-pillar hybrid consultancy-agency, 5-layer multi-agent control plane, CoALA atomic memory, and 6 specialized agency pods).

## Quick Install

```bash
git clone https://github.com/thebusinessheroes/ai-omnichannel-marketing-agency.git
agy plugin validate --strict ./ai-omnichannel-marketing-agency
agy plugin install ./ai-omnichannel-marketing-agency
```

Compatible with **Google Antigravity**, **OpenAI Codex / ChatGPT**, **Claude Code / Claude**, **Cursor**, and **GitHub / VS Code** via the Agentic AI Foundation Open Agent Skills (`SKILL.md`) standard.

## Architecture Overview

- **Standing Control-Plane Rules (`rules/AGENTS.md`)**: Enforces the 80–90% autonomous / 10–20% human-anchored HITL boundary, zero-fabrication P&L reconciliation, `>=1.21x` WTP bias discounting, cross-family anti-slop judging, 1–2 week read-only shadow burn-in, EU AI Act Art. 50 / FTC / TCF v2.3 / CCPA / PDPA / UK ASA compliance, C2PA v2.3 signing, and Level 3/4 crisis kill-switches.
- **6 Specialized Pod Subagents (`agents/`)**:
  1. `agency-strategy-pod` — Pod 1: Commercial Strategy & Research (MECE, JTBD Switch, Bain Value Pyramids, April Dunford Positioning, Aaker Architecture, WTP Pricing, Unit Economics)
  2. `agency-creative-pod` — Pod 2: Brand Science & Creative Studio (Ehrenberg-Bass CEPs/DBAs, Binet & Field 60/40, Orlando Wood/System1, Schwartz/Masterson Copy, Video/Sonic, Anti-Slop)
  3. `agency-design-cro-pod` — Pod 3: Design Systems & UX/CRO (Atomic Design, W3C DTCG 2025.10 Tokens, WCAG 2.2 AA, Agentic UX, ResearchXL, LIFT, CUPED)
  4. `agency-social-geo-pod` — Pod 4: Organic Social, GEO & PR (1-to-10 Atomization, 2026 Platform Algorithms, SEO+AEO+GEO, AI-Era Digital PR, Reddit/Discord/Slack/Substack Communities)
  5. `agency-paid-crm-pod` — Pod 5: Paid Media, Creator & CRM (sGTM/CAPI, Volume-Gated Buying, Meta Testing Matrix, Whitelisting Expiry, B2B LinkedIn TLAs, Amazon/ChatGPT Ads, Lifecycle Email/SMS)
  6. `agency-causal-legal-pod` — Pod 6: Causal Analytics, Legal & Crisis (Triangulation, Bayesian Meridian/PyMC MMM + GeoLift, 4-Step Anomaly SOP, 6-Jurisdiction Compliance, IP/C2PA Shield, 15-20-60-90 Crisis SOP)

## 10 Modular Procedural Skills (`skills/`)

Every skill follows strict three-level progressive disclosure (`SKILL.md < 350 lines`, `description <= 300 chars` with positive + negative triggers, 1-level-deep `references/`, stdlib-only deterministic Python validators in `scripts/`, and parallel A/B benchmark prompts in `evals/evals.json`):

| # | Skill Name | Primary Pod(s) | Deterministic Validator(s) |
|---|---|---|---|
| 1 | `agency-orchestrator-control-plane` | Supervisor | `scripts/validate_campaign_preflight.py` |
| 2 | `commercial-strategy-pricing-economics` | Pod 1 | `scripts/unit_economics_and_wtp_calc.py` |
| 3 | `brand-science-creative-copy` | Pod 2 | `scripts/evaluate_creative_brief_and_pretest.py` |
| 4 | `anti-slop-content-governance` | Pod 2, Pod 4 | `scripts/anti_slop_validator.py` |
| 5 | `design-systems-multimodal-production` | Pod 3, Pod 2 | `scripts/validate_tokens_wcag_and_video_spec.py` |
| 6 | `omnichannel-social-geo-community` | Pod 4 | `scripts/geo_page_and_atomization_audit.py` |
| 7 | `meta-creative-testing-matrix` | Pod 5 | `scripts/verify_capi_dedup.py`, `scripts/evaluate_meta_ad_gates.py` |
| 8 | `paid-media-whitelisting-crm` | Pod 5 | `scripts/media_crm_guardrail_check.py` |
| 9 | `causal-analytics-cro-anomaly` | Pod 6, Pod 3 | `scripts/cuped_and_anomaly_engine.py` |
| 10 | `regulatory-ip-c2pa-crisis` | Pod 6 | `scripts/compliance_and_crisis_gate.py` |
