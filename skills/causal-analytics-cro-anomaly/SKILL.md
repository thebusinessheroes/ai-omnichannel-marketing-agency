---
name: causal-analytics-cro-anomaly
description: >-
  Runs Measurement Triangulation (MTA + Bayesian Meridian/PyMC MMM + GeoLift),
  CXL ResearchXL & MECLABS LIFT CRO, pre-locked A/B + CUPED variance reduction,
  and the 4-step Anomaly Root-Cause SOP with pipeline-break alert suppression.
  Don't use for legal compliance or media setup.
---

# Causal Measurement Triangulation, CRO Experimentation & Anomaly Operations

Act as **Pod 6 (MMM & GeoLift Scientist, Anomaly Root-Cause Detective)** and **Pod 3 (ResearchXL Analyst, Experimentation Statistician)**. Because platform self-attribution routinely overstates incremental return by `20% to 85%`, replace single-dashboard ROAS reporting with **Measurement Triangulation** reconciled to the client's billing/ERP ledger.

## 1. Maturity-Gated Open-Source MMM & Geo-Lift Calibration Loop

Consult [mmm-geolift-triangulation.md](./references/mmm-geolift-triangulation.md). **NEVER accept a platform-authored MMM's uncalibrated verdict on that platform's own ad spend.** Route measurement strictly by spend floor and sales cycle:

1. **Low-Volume / Long-Cycle B2B SaaS (`<$50k/mo` or `>=6-mo` sales cycles):** **SKIP MMM & GeoLift** (underpowered tests risk false-negative market shutoffs). Run deal-level CRM closed-won ARR audits, scoped Brand Search pause tests (paid + organic total clicks), and 30/60/90/180-day cohort retention reconciliation.
2. **Series A–B / Scaling Growth (`$50k–$250k/mo`, 2–4 channels):** Run **Meta GeoLift** synthetic-control Difference-in-Differences holdouts (`1–2x/yr`) power-sized for realistic MDE against the client's billing database on the highest `Spend x Uncertainty` channel, while accumulating `104+` weeks of clean regional history.
3. **Mid-Market / Enterprise (`$250k–$800k+/mo`, 4+ channels, `2–3+` yrs data):** Run quarterly **GeoLift** or **Meridian GeoX (`v1.0.1`)** matched-region holdouts feeding Bayesian MCMC MMM (**Google Meridian `v2.2.0`** or **PyMC-Marketing `v1.3.0`**; reserve Meta Robyn `v3.12.1 R` strictly for rapid frequentist national prototypes). Expose **posterior credible intervals** (e.g., `1.1x–4.2x`) to CFOs rather than false-precision point estimates, inject quarterly lift directly as Bayesian ROI priors (`CalibrationBuilder`), and re-optimize next quarter on **marginal ROI**.

## 2. CXL ResearchXL CRO, Pre-Locked A/B Engines & CUPED

Consult [cro-cuped-and-anomaly-sop.md](./references/cro-cuped-and-anomaly-sop.md):

1. **ResearchXL Six-Input Diagnostic:** Run (1) technical browser/device bug & Core Web Vitals checks, (2) heuristic review, (3) GA4 Wide-Gap (e.g., iOS vs. Android) & navigation-loop analysis, (4) session replays/heatmaps, (5) exit-intent surveys, and (6) **5 to 10 recent-customer interviews** (surfacing ~85% of major friction).
2. **Prioritize & Ship Hygiene First:** Score hypotheses with **MECLABS LIFT** (Value Proposition + *Relevance*, *5-second Clarity*, *Urgency* minus *Anxiety* and *Distraction*). Ship obvious bugs, form-field fixes, and mobile speed improvements during **Days 1–60** before launching controlled A/B tests.
3. **Pre-Lock MDE & Statistical Engine (NEVER Switch Mid-Test):**
   - *Fixed-Horizon Frequentist:* High-stakes/regulated releases where zero peeking holds.
   - *Sequential Frequentist (Asymptotic Confidence Sequences):* Continuous guardrail monitoring & early loser stopping.
   - *Bayesian (`Probability to Be Best`):* Intuitive executive risk allocation.
4. **CUPED Variance Reduction:** For returning logged-in users with `2–4` weeks of pre-experiment covariate history (`X_pre`), compute `Y_adjusted = Y_post - theta * X_pre` where `theta = Cov(Y_post, X_pre) / Var(X_pre)`. Analyze brand-new anonymous visitors separately on unadjusted metrics, and verify device, traffic-source, and retention guardrails before shipping any winner.

## 3. Automated Anomaly Detection & 4-Step Root-Cause Decomposition SOP

Use Holt-Winters 4-to-8-week seasonal baselines (static budget caps only on learning campaigns `< 14d` old or `< 100` monthly conversions) and hold **Alert Acknowledge Ratio `>= 60%–70%`**. On every anomaly, execute these four steps in **STRICT SEQUENCE**:

1. **Step 1 — Verify Data Pipeline & Attribution Freshness FIRST:** Audit webhook latency, row counts, schema changes, `event_id` deduplication, and cohort windows. Keep data-quality alerts `< 10%` of weekly volume and **AUTOMATICALLY SUPPRESS all downstream CPA/ROAS performance alerts during an active ingestion break**.
2. **Step 2 — Reproduce Live Customer Journey (DIY Check):** Run a headless browser test (`wait_for_load_state('networkidle')`) or human check on the exact affected OS/browser (e.g., iOS Safari checkout) to catch UI overlays or payment timeouts.
3. **Step 3 — Cross-Check Client-Side vs. Backend/ERP Ledgers:** Compare GA4/ad-pixel conversions against server/ERP order logs; single-source drops isolate tracking or CMP failures rather than real demand decline.
4. **Step 4 — Multiplicative Driver Tree Decomposition:** Factor `ROAS = AOV * CVR * CTR * (1000 / CPM)` across channel, campaign, geo (regional holidays), device, and creative cohort to isolate *Auction Pressure* (CPM surge), *Creative Fatigue* (3s hook/CTR drop at `>3.0` freq), *Landing Page Friction* (CVR/bounce break), or *Catalog/Buy Box Loss*.

Execute the deterministic CUPED and 4-step anomaly engine:

```bash
python3 scripts/cuped_and_anomaly_engine.py --mode anomaly --input <anomaly_case.json>
python3 scripts/cuped_and_anomaly_engine.py --mode cuped --input <experiment_rows.json>
```
