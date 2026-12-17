# Pricing Strategy, Calibrated WTP & Contribution-Margin Unit Economics

## McKinsey Pricing Triangle & BCG Strategic Pricing Hexagon
- **McKinsey Pricing Triangle:**
  1. *Price Strategy:* Segment value positioning + Good-Better-Best tiers with explicit buyer fences.
  2. *Price Setting:* Analytical price points, promo ROI thresholds, B2B deal bands (median, stretch, walk-away).
  3. *Price Realization:* Price Waterfall diagnosing off-invoice discounts, rebates, and rogue sales concessions from list price to pocket margin.
- **BCG Strategic Pricing Hexagon (7 Pricing Games):** *Value*, *Uniform*, *Cost*, *Power / Negotiation*, *Custom*, *Choice*, and *Dynamic* real-time pricing.

## Calibrated Willingness-to-Pay (WTP) Research Protocol
- **Banned Question:** Never ask *"How much would you pay?"*
- **Method Selection (anchor in buyer problem & current spend first):**
  - *Van Westendorp Price Sensitivity Meter (PSM):* Exploring a new market; yields acceptable corridor from Point of Marginal Cheapness (PMC) to Point of Marginal Expensiveness (PME).
  - *Gabor-Granger:* Defined products; randomized mid-ladder price walks mapping elasticity and single revenue-maximizing price.
  - *Choice-Based Conjoint:* Tier bundling; forced multi-attribute package/price trade-offs assigning dollar WTP per feature.
- **Mandatory Hypothetical Bias Discount (Schmidt & Bijmolt, 2020 meta-analysis of 77 empirical studies):**
  - General survey WTP runs **+21% above real payment** -> divide raw WTP by **`>= 1.21`**.
  - Direct specialty goods run **+28% above real payment** -> divide raw WTP by **`1.28`**.
  - Indirect conjoint runs **+40% above real payment** -> divide raw WTP by **`1.40`**.
- **Rollout Control:** Benchmark against historical price-change elasticities and stage rollouts in isolated regions or new-customer cohorts with pre-agreed volume-drop stop rules.

## Contribution-Margin Cascade & Efficiency Formulas
Reconcile exclusively against client billing, ERP, or commerce databases:

- `CM1 = Net Revenue (ex-tax, post-discounts/refunds) - COGS - Inventory Write-offs`
- `CM2 = CM1 - (Shipping + Pick & Pack + Payment Gateway Fees + Returns Reserve)`
- `CM3 = CM2 - Total Marketing & Acquisition Spend`
- `LTV_Subscription = ARPU * CM2_pct * (1 / Monthly_Churn_Rate)`
- `LTV_Transactional = CM2_per_Order * Avg_Orders_per_Customer_Lifetime`
- `Break-Even MER = 1 / CM2_pct`
- `Target MER = 1 / (CM2_pct - Target_Net_Margin_Share)`

## Denominator-Locking Rule (MER / nMER / aMER)
Lock and explicitly label one denominator across trailing **90-day** windows:
- **Marketing MER** (all marketing spend: media + agency retainers + creators + production + tools) vs. **Media MER** (ad spend only).
- **nMER / aMER** (first-time/new-customer revenue / total marketing or ad spend; optionally 60-day aMER).
- Always track **Marginal aMER** across incremental spend tranches; marginal acquisition turns unprofitable well before blended MER crosses break-even.

## 2026 Financial Benchmarks & Diagnostic Action Triggers

| Metric | Definition | 2026 Healthy Target | Diagnostic Action Trigger |
|---|---|---|---|
| **CM1 (Product Margin)** | Net rev minus landed COGS, refunds, write-offs | Beauty `80%+`, Supplements `75–85%`, Apparel `65–75%`, CPG `50–60%` | Below category floor -> BCG pricing audit, AOV bundling, or COGS renegotiation |
| **CM2 (Pre-Marketing Margin)** | Realized cash margin after fulfillment, shipping, gateway, returns | `35%–60%` healthy DTC; `<30%` struggles to scale paid media | Sets Break-Even MER/ROAS (`1 / CM2_decimal`, e.g., `45% CM2 = 2.22x`) |
| **Fully-Loaded nCAC** | `(Media + retainers + creators + tools + allocated salaries) / new buyers` | `<= 30%–40%` of validated 12-mo CM2 LTV | If `nCAC > 60-day CM2 LTV` in cash-constrained DTC -> throttle cold prospecting or fix CRO |
| **LTV : CAC Ratio** | Contribution-basis LTV / fully-loaded nCAC | `3:1 to 5:1` (Seed `1–2:1`; `>6:1` under-investing in market share) | `< 1.0` loses money per lifetime; +5-pt monthly churn jump halves 10%-churn SaaS LTV |
| **CAC Payback** | `nCAC / monthly (or daily) CM2 per customer` | DTC `< 90 days` (max `180 days`); Series A+ B2B SaaS `< 12–18 months` | DTC payback `> 180 days` causes severe working-capital starvation during scaling |
| **MER vs. nMER (90-Day)** | Net Rev / Total Marketing Spend (All vs. First-Time) | Scaling DTC ($200k–$2M/mo): MER `3.5x–5.0x` (median `4.0x`), nMER `1.5x–2.2x` (Sub `0.9x–1.6x`) | High MER + collapsing nMER = over-retargeting existing base; `MER ≈ nMER` = weak retention/CRM |
