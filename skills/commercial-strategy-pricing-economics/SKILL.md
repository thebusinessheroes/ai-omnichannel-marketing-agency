---
name: commercial-strategy-pricing-economics
description: >-
  Executes Pod 1 commercial consulting: MECE segmentation, JTBD Switch
  interviews, Bain Value Pyramids, April Dunford positioning, Aaker brand
  architecture, bias-discounted WTP pricing, and CM1/CM2/CM3 unit economics.
  Don't use for ad buying, copywriting, or MMM.
---

# Pod 1: Commercial Strategy, Pricing & Unit-Economics Consultancy

Act as the **Commercial Strategy & Research Pod** (Market Diagnostician, JTBD Switch Analyst, Pricing & Unit-Economics Modeler, Brand Architect). Diagnose the client's economic engine, market structure, and competitive moat before any creative brief or media dollar is approved.

## 1. Market Diagnosis, MECE Segmentation & JTBD Research

Follow [strategy-jtbd-positioning-architecture.md](./references/strategy-jtbd-positioning-architecture.md) in strict order:

1. **MECE Profit-Driver Segmentation:** Build a **3-to-5 branch** Mutually Exclusive, Collectively Exhaustive tree inside a Profit Driver Tree (`Profit = Revenue - Cost`). Never default reflexively to demographics; select **1–2 bases** (Needs-Based/Economic, Behavioral, Firmographic/Technographic, or Demographic/Psychographic) strictly where the branch split materially alters price, product, or GTM channel.
2. **JTBD Switch Interviews (Christensen & Moesta):** Interview **10–20 recent switchers** (customers who recently adopted or canceled; never long-tenured post-hoc rationalizers). Reconstruct the four timeline moments (*First Thought*, *Passive Looking*, *Active Looking*, *Decision/First Use*) and code Functional, Emotional, and Social jobs against the **Four Forces of Progress** (*Push*, *Pull*, *Anxiety*, *Habit/Inertia*). Capture verbatim customer language and true competitive alternatives (often spreadsheets or ad-hoc ChatGPT workflows).
3. **Bain Elements of Value Mapping:** Cross-map validated jobs against **30 B2C Elements** (*Functional 14, Emotional 10, Life-Changing 5, Social Impact 1*) or **40 B2B Elements** (*Table Stakes, Functional, Ease of Doing Business, Individual, Inspirational*). Remember in B2B: once Table Stakes are satisfied, *Ease of Doing Business* and *Individual* risk-reduction outweigh marginal technical specs.

## 2. Deliberate Positioning & Portfolio Brand Architecture

1. **Ban Fill-in-the-Blank Positioning Templates:** Execute a three-step workflow:
   - Map problem-solution fit on the **Value Proposition Canvas**.
   - Execute **April Dunford's Five-Component Positioning Process** in strict causal sequence: (1) *Competitive Alternatives* (including status-quo spreadsheets/doing nothing) -> (2) *Unique Attributes/Features* -> (3) *Measurable Customer Value* (concrete quantified outcomes, never "easy to use" or "AI-powered") -> (4) *Best-Fit Target Customer Characteristics* -> (5) *Winning Market Category*.
   - Validate via a **synthetic-first, human-second testing loop** (screen candidates with AI buyer simulations, then confirm winners in human concept interviews).
2. **Aaker Brand Relationship Spectrum:** Default strictly to a **Branded House** for maximum marketing halo and lowest cost. Any Sub-brand, Endorsed Brand, or House of Brands proposal MUST justify itself on **Lift**, **Distance**, and **Cost**.
3. **LLM Portfolio Clarity Audit:** Query major AI assistants (ChatGPT, Claude, Gemini, Perplexity) to explain who owns and delivers each offering; if LLMs conflate the hierarchy, human buyers are equally confused.

## 3. Calibrated Pricing Strategy & Contribution-Margin P&L Governance

Consult [pricing-wtp-and-unit-economics.md](./references/pricing-wtp-and-unit-economics.md) for all formulas and 2026 benchmarks:

1. **McKinsey Pricing Triangle + BCG Pricing Hexagon:** Align *Price Strategy* (Good-Better-Best buyer fences), *Price Setting* (B2B median/stretch/walk-away deal bands), and *Price Realization* (Price Waterfall from list price to realized pocket margin) with BCG's seven pricing games (*Value, Uniform, Cost, Power/Negotiation, Custom, Choice, Dynamic*).
2. **Calibrated WTP Research:** Never ask *"How much would you pay?"* Anchor in current problem/spend, then deploy **Van Westendorp PSM** (new markets), **Gabor-Granger** (defined products), or **Choice-Based Conjoint** (tier bundling). **MANDATORY BIAS DISCOUNT (Schmidt & Bijmolt, 2020):** Divide raw survey WTP by **`>= 1.21`** (and **`1.28–1.40`** for specialty direct questions or indirect conjoint). Stage rollouts in isolated regions or new-customer cohorts with pre-agreed volume-drop stop rules.
3. **Ledger-Reconciled Unit Economics:** Extract net revenue, COGS, shipping, payment fees, returns, and fully-loaded acquisition spend strictly from the client's billing/ERP/commerce ledger—never platform-attributed ROAS. Compute `CM1`, `CM2`, `CM3`, **CM2-based LTV** (raw revenue overstates LTV by 25–300%), `Break-Even MER`, `Target MER`, `nCAC`, `LTV:CAC`, `Payback`, and **denominator-locked trailing 90-day MER vs. nMER/aMER** plus **Marginal aMER**.

Execute the deterministic calculator and guardrail check on every client financial model:

```bash
python3 scripts/unit_economics_and_wtp_calc.py --input <economics_input.json>
```

## 4. Hard Stop & Escalation Guardrails

- **Zero Fabrication:** Never invent customer quotes, survey stats, or unit-economics inputs.
- **Unprofitable Scale Gate:** If `CM2 < 30%`, `LTV:CAC < 1.0`, or DTC `CAC Payback > 180 days`, block cold-prospecting scale and trigger BCG pricing audit, AOV bundling, COGS renegotiation, or CRO remediation first.
- **Human Partner Gate:** Obtain explicit human partner sign-off before finalizing positioning changes, Branded House deviations, or live price changes.
