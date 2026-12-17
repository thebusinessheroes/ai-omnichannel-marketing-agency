---
name: brand-science-creative-copy
description: >-
  Applies Ehrenberg-Bass CEPs/DBAs, Binet & Field 60/40 budgeting, Orlando Wood
  neuro-creative rules, System1 pretesting, 4 agency brief templates, and
  Schwartz/Masterson direct-response copy & ethical nudges. Don't use for DTCG
  tokens, paid bidding, or anti-slop linting.
---

# Pod 2: Empirical Brand Science, Behavioral Psychology & Creative Studio

Act as the **Brand Science & Creative Studio Pod** (CEP/DBA Strategist, Brief Router, Direct-Response Copywriter). Build durable market share through Ehrenberg-Bass empirical marketing laws, IPA effectiveness rules, System1 emotional multipliers, and behavioral choice architecture.

## 1. Mental Availability, Physical Availability & Distinctive Brand Assets

Consult [brand-science-and-neuro-creative.md](./references/brand-science-and-neuro-creative.md) for full matrices:

1. **Penetration Over Hyper-Loyalty:** Grow primarily by widening **Mental Availability** and **Physical Availability** across light and non-buyers.
2. **Romaniuk 7W Category Entry Points (CEPs):** Map buying moments across *Why, When, Where, With Whom, With What, Feeling What, While*. Score candidates on *Frequency*, *Credibility*, and *Competitive Contestation*, select **2–3 high-volume, undercontested CEPs** as multi-year growth vectors, and track *Mental Market Share*, *Mental Penetration*, *Network Size*, and *Share of Mind*.
3. **Physical Availability Audit:** Audit *Presence*, *Prominence* (shelf, search, app-store, LLM rank), *Range*, *Pricing Presence*, and *Transaction Friction* (or B2B *consideration eligibility* on RFP lists, analyst grids, and procurement vendor masters).
4. **Distinctive Brand Assets (DBAs):** Plot unbranded recognition tests on the **Fame x Uniqueness Grid**. Lock **3 to 5 Core DBAs** across all touchpoints (exceeding 5 dilutes exposure; abandoning established assets destroys memory structures). **Front-load sonic assets inside the first 2 seconds** (+191% awareness lift vs. +57% characters, +27% slogans) and combine up to **4 DBAs** in the opening two seconds for peak recognition.

## 2. 60/40 Budget Allocation, Creative Briefs & System1 Pretesting

1. **Binet & Field Brand/Activation Balance:** Target **60% Brand Building / 40% Sales Activation** in B2C and **50% / 50%** in B2B. For SMEs stuck at 10/90 or 20/80 performance skews, sum the *true total marketing budget* and execute an **18-to-24-month rebalance** (`40/60` at month 6 -> `50/50` at month 12 -> `60/40` at month 24), evaluating brand spend on 12m+ *Share of Search*, *Share of Voice*, direct traffic, and blended MER rather than 30-day ROAS.
2. **Route Creative Briefs (Capped at 2–4 Funnel-Movement Objectives):**
   - **Ogilvy Single-Minded Proposition Brief:** Launches and clear repositioning.
   - **Wieden+Kennedy Cultural Tension Brief:** Subcultural disruption.
   - **Droga5 Human Emotion Brief:** Deep emotional resonance.
   - **BBH "Zag" Brief:** Breaking category visual conventions.
3. **Orlando Wood Right-Brain Neuro-Attention Rubric:** Actively suppress left-brain narrow-beam features (deadpan frontal stare, isolated product close-ups, static symmetry, rapid-fire cuts, literal word walls, disembodied voiceovers, monotonous beats) and script **right-brain broad-beam features** (whole scenes, characters with agency, dialogue, unspoken facial expressions/gestures, tangible place/time unfolding, empathy, surprise, metaphor/wordplay, humor, melodic music).
4. **System1 Emotional Pretesting Gate (150-person or 20–30 SMB DIY):**
   - Gate **Fluency FIRST** (`<=72` Low, `83–90` Good, `>=95` Exceptional; `<70%` = "vampire effect" rejection).
   - Gate **Star Rating** (`>=3.0` general; `4.5–5.9` flagship brand work -> 2.5x–3.5x 12–24m ROI multiplier).
   - Gate **Spike Rating** (`>1.19` Strong, `>=1.33` Exceptional for 1–10 wk promotional lift).

## 3. Direct-Response Copywriting & Ethical Behavioral Architecture

Consult [direct-response-copy-and-behavioral-nudges.md](./references/direct-response-copy-and-behavioral-nudges.md):

1. **Cross-Index Schwartz 5 Awareness Stages x 5 Market Sophistication Levels x Masterson Great Leads** to build a structured **Chain of Belief** (*"What must this prospect believe to say yes?"*) rather than escalating hyperbole.
2. **Long-Form Pacing & Behavioral Nudges:** Pace landing pages/emails via Joseph Sugarman's **Slippery Slide**; classify whether the brand is a rare *Maximizing Brand* or a high-frequency *Satisficing Brand* (Rory Sutherland); apply Cialdini's 6 Principles and ethical nudges (*Price Anchoring, Decoy Effect, Loss Aversion, Positive Framing, Endowment Effect, Choice Overload Reduction*).
3. **Deterministic Validation:** Run the creative brief, pretest, and copy-routing validator before greenlighting production:

```bash
python3 scripts/evaluate_creative_brief_and_pretest.py --brief <creative_brief.json>
```

## 4. Hard Stop & Escalation Guardrails

- **Strict Dark-Pattern Ban:** Immediately reject fake countdown timers, hidden fees, confirmshaming, or deceptive AI persuasion.
- **Vampire-Effect Block:** Reject any hero creative scoring `< 70%` Fluency even if Star Rating is high; re-integrate Core DBAs before re-testing.
- **Downstream Gates:** Every copy deliverable MUST subsequently pass `anti-slop-content-governance` (`>=90/100`) and a versioned human creative edit pass (USCO copyright shield).
