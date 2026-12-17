# Volume-Gated Paid Media, B2B LinkedIn TLAs, Retail Media & Conversational AI Ads

## First-Party Signal Stack (Recovers 30%–50% Privacy-Lost Conversions)
1. Server-Side Google Tag Manager (**sGTM**) on custom first-party subdomain with multi-region edge dispatch
2. **Meta Conversions API (CAPI)** with strict Pixel `event_id` deduplication
3. **Google Enhanced Conversions** + currency normalization + lead-form bot/spam filtering
4. **Google Consent Mode v2 + IAB TCF v2.3** verified live before ad spend

## Volume-Gated Algorithmic Campaign Selection

| Weekly Conversion Density | Approved Campaign Architecture | Hard Guardrails |
|---|---|---|
| **`< 50 conv/wk`** (`<30/mo` PMax floor) | Manual CPC / Target CPA on tight Exact/Phrase Search (global negative lists) + manual social | Avoid Advantage+/PMax stalling; manual Meta yields `12%–36%` better ROAS at `<$1k/day` or `€500+` AOV |
| **`50–200+ conv/wk`** | Meta Advantage+/Andromeda (`50%–60%`, `>=10–12` creatives, Reels priority) + Google Ads (`40%–50%`, Exact/Phrase + AI Max for Search [`+14%` net-new queries] + margin-grouped PMax on tROAS/profit) | Meta existing-customer cap `15%–20%`; strict PMax brand-keyword exclusions; PMax Display `<30%–35%`; budget step **`<= +20%` every `3–4` days** |
| **`200+ conv/wk`** or **`€50k+/mo`** | Add **TikTok Smart+** (`$50/day` floor; `-10%–15%` CPA in 80%+ tests; TikTok Shop loop) + **Programmatic DSPs / CTV** (TTD/DV360 enterprise; StackAdapt `$5k–$10k/mo`; Vibe `$50/day`) | Check government/regulated TikTok governance; target `97%` CTV video completion with `3/week` household frequency cap |

## B2B ABM & LinkedIn Thought Leader Ads (TLAs — Deals `>$5k ACV`)
- **Performance Edge:** Personal operator TLAs average `4.65%` CTR (`6.9x` lift vs. `0.68%` company ads) and `$0.51` CPC (`79%` lower vs. `$2.42` in Fractional Demand's 15-mo `$3.5M` SaaS portfolio; ZenABM 211-company benchmark median `$2.29` CPC / `$49.37` CPM).
- **Budget & Objective:** Allocate **`25%–40%`** of LinkedIn budget across `2–4` exec/practitioner/customer profiles. Optimize under **Engagement objective** (not Brand Awareness—cuts landing-page CPC from `£7.90–£12+` down to `£4.80`).
- **Screening & Lifespan:** Screen posts organically `24–48h` -> upload named ICP accounts via Matched Audiences -> let winners run through **Weeks 8–12** (`>8%` peak CTR) rather than rotating at Week 4; retire near **Week 19**.
- **3-Layer Funnel:**
  - *Layer 1 (`50%`):* Zero-CTA high-value operator insight posts
  - *Layer 2 (`30%`):* Retargeting `300+` engagers
  - *Layer 3 (`20%`):* Conversion via Document Ads, Lead Gen Forms, Conversation Ads
- **Intent Routing:** Fire webhooks on accounts hitting `5+ clicks` or `10+ engagements` (ZenABM/Trigify) into **Clay** -> **HeyReach / Instantly** outbound -> measure CRM pipeline influence.

## Retail Media Networks (Amazon PPC + DSP + AMC)
- Separate Amazon PPC into **Launch**, **Scale**, and **Defense** portfolios (including Rufus Sponsored Products).
- Mine queries via Auto/Broad (**Dynamic Bids — Down Only**); promote winners to Manual Exact & ASIN conquesting (**Dynamic Up-and-Down** [can double bids `+100%` across all placements] or **Fixed/Rule-Based**).
- Automate **inventory & Buy Box loss pausing** (Buy Box drives `80%+` of conversions).
- Pair **Amazon DSP + Amazon Marketing Cloud (AMC)** clean-room queries to eliminate retargeting waste; govern on **`TACoS = Ad Spend / Total Sales`** + **SKU Contribution Margin**.

## Conversational AI Advertising Boundaries (Late 2026)
- **Perplexity:** Exited advertising by February 2026 (organic GEO only).
- **Anthropic:** Runs zero ads.
- **Google AI Mode / AI Overviews:** Served via existing AI Max for Search & PMax.
- **OpenAI ChatGPT Ads (`ads.openai.com`, 89 countries):** Self-serve `$25/day` US floor, `$3–$5` suggested CPC, Target CPA/CPC bidding; Title **`3–50` chars**, Body **`<= 100` chars**; situational **Context Hints** & **Negative Phrases**; OpenAI Pixel/CAPI view-through & brand-search lift. **CRITICAL AUDIENCE BOUNDARY:** Renders ONLY to logged-out, Free, and Go (`$8/mo`) adult users—Plus, Pro, Business, Enterprise, and Education tiers are **100% ad-free** (corporate B2B buyers are unreachable via ChatGPT Ads).
