# CXL ResearchXL CRO, CUPED Variance Reduction & 4-Step Anomaly SOP

## CXL ResearchXL Six-Input Diagnostic & MECLABS LIFT Prioritization
1. **Technical Analysis:** Cross-browser/device bugs, mobile speed, Core Web Vitals (`LCP < 2.5s`, `INP < 200ms`, `CLS < 0.1`).
2. **Heuristic Analysis:** Clarity, friction, visual hierarchy, message match.
3. **Digital Analytics (GA4):** Wide-Gap device discrepancies (e.g., iOS vs. Android CVR breaks) and navigation-loop analysis.
4. **Qualitative Surveys:** On-page / exit-intent friction polls.
5. **Behavioral Visuals:** Session replays, scroll maps, rage-click heatmaps.
6. **Customer Interviews:** **`5 to 10` recent-customer interviews** (surfaces ~85% of major UX/offer friction).

- **MECLABS LIFT Model:** Anchor on **Value Proposition**; amplify *Relevance*, *5-second Clarity*, and *Urgency*; remove *Anxiety* and *Distraction*.
- **Days 1–60 Rule:** Ship obvious technical bugs, form-field reductions, and speed fixes immediately before running controlled A/B tests.

## Pre-Locked A/B Statistical Engines & CUPED
Lock both **Minimum Detectable Effect (MDE)** and **statistical engine** before launch (never switch engines mid-test):
- **Fixed-Horizon Frequentist:** High-stakes / regulated releases with strict zero-peeking discipline.
- **Sequential Frequentist (Asymptotic Confidence Sequences):** Continuous guardrail monitoring and valid early stopping of losers.
- **Bayesian (`Probability to Be Best`):** Posterior lift distribution for rapid commercial trade-offs.

### CUPED (Controlled-Experiment Using Pre-Experiment Data)
- Apply on skewed continuous metrics (e.g., revenue per visitor) for returning logged-in users with **`2–4` weeks** of pre-experiment history (`X_pre`):
  - `theta = Cov(Y_post, X_pre) / Var(X_pre)`
  - `Y_adjusted = Y_post - theta * X_pre`
- Removes predictable pre-existing user variance without biasing the treatment effect, tightening confidence intervals and shortening runtime.
- **Segmentation Guardrail:** Analyze brand-new anonymous visitors (without `X_pre`) separately on unadjusted metrics; verify device, traffic-source, and retention guardrails prior to shipping.

## Automated Anomaly Detection & Strict 4-Step Root-Cause SOP
- **Detection Baselines:** Seasonal ML (**Holt-Winters 4-to-8-week baselines**); reserve static budget-cap alerts strictly for learning campaigns `< 14 days` old or `< 100` monthly conversions.
- **Operational Hygiene:** Maintain **Alert Acknowledge Ratio `>= 60%–70%`** and keep data-quality alerts `< 10%` of weekly volume.
- **Strict 4-Step Diagnostic Sequence:**
  1. **Data Pipeline & Attribution Freshness FIRST:** Check webhook latency, row counts, schema drift, `event_id` dedup (duplicate rows double spend / triple CTR), and attribution windows. **AUTOMATICALLY SUPPRESS all downstream CPA/ROAS alerts whenever an ingestion break fires.**
  2. **Reproduce Live Customer Journey (DIY Check):** Run headless browser test (`wait_for_load_state('networkidle')`) or human check on exact affected OS/browser.
  3. **Client-Side vs. Backend/ERP Ledger Reconciliation:** Compare GA4/ad pixels vs. ERP/Shopify/Stripe orders. Single-source drop = tracking or CMP consent failure, not real demand loss.
  4. **Multiplicative Driver Tree Decomposition:**
     `ROAS = AOV * CVR * CTR * (1000 / CPM)`
     Decompose log-ratios across channel, campaign, geo (regional holidays), device, and creative cohort to isolate:
     - *Auction Pressure* (`CPM` surge)
     - *Creative Fatigue* (`3s Hook Rate` / `CTR` drop at `Frequency > 3.0`)
     - *Landing Page Friction* (`CVR` / bounce collapse)
     - *Catalog / Buy Box Loss* (`AOV` or SKU availability drop)
