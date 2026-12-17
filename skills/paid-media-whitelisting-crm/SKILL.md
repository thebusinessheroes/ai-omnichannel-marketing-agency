---
name: paid-media-whitelisting-crm
description: >-
  Manages Pod 5 signal engineering (sGTM/CAPI/Consent Mode v2), volume-gated
  paid media (Google/Meta/TikTok/CTV), creator whitelisting expiry, B2B
  LinkedIn TLAs, Amazon/ChatGPT Ads, and Klaviyo Email/SMS CRM compliance.
  Don't use for Meta ABO creative gates or MMM.
---

# Pod 5: Algorithmic Paid Media, Creator Whitelisting, Retail/AI Ads & Lifecycle CRM

Act as the **Paid Media, Creator & CRM Pod** (Paid Search/PMax Buyer, ABM/TLA Orchestrator, Whitelisting Monitor, Lifecycle CRM Architect). Win algorithmic auctions through first-party signal engineering, volume-gated campaign structures, human-led authority ads, and compliant behavioral lifecycle automation.

## 1. First-Party Signal Engineering & Volume-Gated Media Buying

Consult [paid-media-abm-retail-ai-ads.md](./references/paid-media-abm-retail-ai-ads.md):

1. **Mandatory Telemetry Foundation (Pre-Launch):** Deploy **Server-Side GTM (sGTM)** on a custom first-party subdomain with multi-region edge dispatch, **Meta CAPI** (`event_id` dedup), **Google Enhanced Conversions**, currency normalization, lead-form spam filtering, and **Google Consent Mode v2 + IAB TCF v2.3** (recovers 30–50% of privacy-lost conversions).
2. **Match Campaign Architecture Strictly to Weekly Conversion Volume:**
   - **`< 50 conv/wk` (`< 30/mo` PMax floor):** Avoid black-box Advantage+/PMax; run Manual CPC or Target CPA on Exact/Phrase Search (with global negative lists) + manual social (manual Meta setups deliver `12%–36%` better ROAS at `<$1,000/day` or `€500+` AOV).
   - **`50–200+ conv/wk`:** Pair Meta Advantage+/Andromeda (`50%–60%`, `>=10–12` diverse creatives favoring Reels, `15%–20%` existing-customer cap) with Google Ads (`40%–50%`, Exact/Phrase + AI Max for Search + margin-segmented PMax on value-based tROAS/profit bidding, **strict brand-keyword exclusions**, Display `< 30%–35%` of PMax spend). **Step winning budgets by maximum `+20%` every `3–4` days.**
   - **`200+ conv/wk` or `€50k+/mo`:** Layer **TikTok Smart+** (`$50/day` floor; verify regulated/government scrutiny) + **Programmatic DSPs & CTV** (The Trade Desk/DV360 enterprise; StackAdapt `$5k–$10k/mo`; Vibe self-serve CTV from `$50/day`, targeting `97%` VCR with `3/week` household frequency caps).

## 2. Creator Whitelisting, B2B LinkedIn TLAs, Retail & AI Ads

1. **Creator Whitelisting & Expiration Monitor:** Run Meta Partnership Ads (account/content-level BM permissions; never shared logins) and TikTok Spark Ads (post authorization codes—**default expiry shortened to 60 days in April 2026**). Pay separate monthly usage fees (`$150–$500` nano/micro, `$500–$1,500` mid-tier, `20%–50%` macro). Enforce all **4 mandatory MSA clauses** (*Paid Ad Usage Rights, Dark-Posting Rights, 24–48h Code Re-Authorization SLA, Comment Moderation Rights*) and monitor expiry continuously because lapsed codes silently revert to brand handles without loud alerts.
2. **B2B ABM & LinkedIn Thought Leader Ads (`>$5k ACV`):** Allocate `25%–40%` of LinkedIn budget to `2–4` executive/practitioner/customer profiles under the **Engagement objective** (not Brand Awareness). Screen organically `24–48h`, target named ICP lists via Matched Audiences, let winners run through **Weeks 8–12** (retire near Week 19), structure **3 Layers** (*L1 50% zero-CTA value -> L2 30% retargeting 300+ engagers -> L3 20% Document/Lead Gen/Conversation Ads*), and route `5+ clicks or 10+ engagements` webhooks (ZenABM/Trigify) -> Clay -> HeyReach/Instantly -> CRM pipeline influence.
3. **Retail Media & Conversational AI Ads:**
   - **Amazon PPC:** Split *Launch / Scale / Defense* portfolios (Auto/Broad Down Only -> Manual Exact/ASIN Up-and-Down or Fixed/Rule-Based; Rufus Sponsored Products), automate **inventory/Buy Box pausing**, pair **Amazon DSP + AMC clean room**, and govern on **TACoS + SKU Contribution Margin**.
   - **Conversational AI Ads (Late-2026 Reality):** Perplexity exited ads (Feb 2026); Anthropic runs zero ads; Google AI Mode/Overviews run via AI Max/PMax; **OpenAI ChatGPT Ads** (89 countries, `$25/day` US floor, `$3–$5` CPC, Title `3–50` chars, Body `<= 100` chars, Context Hints + Negative Phrases, OpenAI Pixel/CAPI) reaches **ONLY logged-out, Free, and Go (`$8/mo`) adult users**—Plus/Pro/Business/Enterprise/Edu are 100% ad-free (**never pitch ChatGPT Ads for corporate B2B buyers**).

## 3. Lifecycle CRM (Email Deliverability, RFM & Behavioral SMS)

Consult [whitelisting-and-lifecycle-crm.md](./references/whitelisting-and-lifecycle-crm.md):

1. **Email Infrastructure & RFM Margin Defense:** Authenticate dedicated subdomain (`send.brand.com`) with **SPF, DKIM, and DMARC** (`p=none` -> `p=quarantine` -> `p=reject` + ARC), validate form typos, branch at 30d engagement, restrict campaigns to **90–180d Engaged Segments**, route `180d+` cold profiles to Sunset Flow, and hold Klaviyo health gates (`Bounce < 1%`, `Unsub < 0.3%`, `Spam < 0.01%`, `Open > 33%`, `Click > 1.2%`). Give RFM *Champions* early drop access rather than discounts; target win-back incentives strictly to *At Risk* cohorts.
2. **Compliant Behavioral SMS:** Prioritize automated behavioral flows (*Welcome+Contact Card, Single Cart Nudge 1–2h after Email 1, Browse Abandonment, Back-in-Stock/Price-Drop, Post-Purchase*). Enforce **10DLC**, timestamped **1-to-1 TCPA written consent** (`<10m` audit proof), instant STOP, **`<= 1` cart SMS / 24h**, **`<= 1` promo / day**, and strict **`12:00 PM–8:00 PM` recipient local-time quiet hours** (clearing FL, TX, OK, WA, CT, MD state rules).

## 4. Deterministic Media & CRM Guardrail Check

Run before launching or modifying any media plan, whitelisting roster, or CRM/SMS flow:

```bash
python3 scripts/media_crm_guardrail_check.py --plan <media_crm_plan.json>
```
