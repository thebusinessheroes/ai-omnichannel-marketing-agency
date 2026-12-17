# Measurement Triangulation, Open-Source Bayesian MMM & GeoLift Calibration

## Triangulation Principle
- Platform self-attribution overstates true incremental return by **`20% to 85%`**.
- Reconcile three independent lenses continuously against the client's billing/ERP database:
  1. **Daily Operational Steering:** Server-side telemetry (sGTM / CAPI / Enhanced Conversions) + multi-touch attribution.
  2. **Strategic Budget Allocation:** Hierarchical Bayesian Marketing Mix Modeling (**MMM**).
  3. **Ground-Truth Causal Calibration:** Matched-region **Geo Holdout** experiments injecting empirical ROI priors directly into MMM.
- **Vendor Neutrality Rule:** No independent non-vendor benchmark proves universal superiority among Meridian, PyMC-Marketing, and Robyn on identical enterprise data; **never** accept a platform-authored MMM's uncalibrated verdict on that platform's own ad spend.

## Spend-Tiered Measurement Architecture Matrix

| Client Spend & Maturity Tier | Primary Causal Truth Mechanism | Recommended MMM Engine (Late 2026) | Statistical, Data & Compute Spec | Calibration & Reallocation Cadence |
|---|---|---|---|---|
| **Low-Volume / Long-Cycle B2B SaaS** (`<$50k/mo` or `>=6-mo` cycles) | Deal-level CRM closed-won ARR audits + scoped Brand Search pause tests (paid + organic total clicks) | **Skip MMM & GeoLift** (underpowered tests risk false-negative market shutoffs) | Reconcile ad spend directly to closed-won ARR and 30/60/90/180-day cohort retention/GMV | Monthly CRM deal reconciliation and zero-revenue campaign pruning |
| **Series A–B / Scaling Growth** (`$50k–$250k/mo`, 2–4 channels) | **Meta GeoLift** synthetic-control Difference-in-Differences geo holdouts (`1–2x/yr`) + platform lift triage | Accumulate clean weekly regional history (optional rapid national check once `104+` weeks exist) | Power-size geo holdouts for realistic Minimum Detectable Effect (MDE) against own billing database | Semi-annual GeoLift holdout on highest `Spend x Uncertainty` channel |
| **Mid-Market / Enterprise Multi-Channel** (`$250k–$800k+/mo`, 4+ channels, `2–3+` yrs data) | Quarterly **GeoLift** or **Meridian GeoX (`v1.0.1`)** matched-region holdout experiments | **Google Meridian (`v2.2.0`, Python)** or **PyMC-Marketing (`v1.3.0`, Python)**; *Meta Robyn (`v3.12.1 R`)* strictly for rapid frequentist national prototypes (Python port experimental beta) | Fully Bayesian MCMC exposing **posterior credible intervals** (e.g., `1.1x–4.2x` to CFOs); hierarchical geo pooling (`2+ yrs` geo or `3+ yrs` national weekly); reach/frequency & GQV controls; `>= 1 T4 GPU (16GB RAM)` | Run 1 fresh geo holdout/quarter on channel with largest budget move; inject lift directly as **Bayesian ROI priors** (`CalibrationBuilder`); re-optimize next quarter on **marginal ROI** |
