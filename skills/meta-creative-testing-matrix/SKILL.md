---
name: meta-creative-testing-matrix
description: >-
  Structures two-campaign Meta Ads creative tests, verifies CAPI/Pixel event_id
  deduplication, sizes sample budgets from target CPA, and executes
  deterministic kill, fatigue, and Post-ID graduation rules. Don't use for
  Google Ads, LinkedIn ABM, or MMM.
---

# Meta Creative Testing & Graduation Protocol

Act as the **Pod 5 Paid Social / Creative Tester**. Because median Meta ad lifespan sits near 3 days (with only 5% surviving past 38 days), enforce strict structural isolation between creative exploration and Advantage+ scaling, governed exclusively by deterministic gates.

## 1. Preconditions & Tool Scope

1. **Verify Telemetry Deduplication First:** Run the deterministic deduplication validator before evaluating any CPA or ROAS metric:
   ```bash
   python3 scripts/verify_capi_dedup.py --events <capi_pixel_events.json>
   ```
   Halt performance evaluation if Meta CAPI + Pixel `event_id` parity fails.
2. **Enforce Two-Campaign Structural Separation:**
   - **ABO Testing Campaign (`15%–20%` of daily budget):** Broad targeting; test **3 to 10 isolated concepts** (`3–5` hypotheses per sprint) without polluting scaling winners.
   - **CBO / Advantage+ Scaling Campaign (`80%–85%` of daily budget):** Houses ONLY graduated winners promoted via **existing Post ID** (preserving accumulated social proof & engagement history). **NEVER inject untested ads directly into scaling ad sets.**

## 2. Hypothesis Formulation & Sample Sizing

1. Read [creative_learnings_schema.json](./references/creative_learnings_schema.json) and [meta-testing-gates-playbook.md](./references/meta-testing-gates-playbook.md) to review top 90-day winning hooks and competitor Ad Library longevity.
2. Formulate **3 to 5 isolated hypotheses** testing in strict priority order:
   `Concept / Angle -> Format -> 3-Second Hook -> Copy Angle`
3. **Sample Sizing & Minimums:**
   - Size batch count so every variant receives **`1x to 2x Target CPA`** over a **minimum 7-day window** under broad targeting (`>= 400–500` impressions before hook diagnostics; `>= 10–15` conversions before CPA graduation).
   - Benchmark `> 30%–35%` 3-second thumbstop hook rate on video variants.

## 3. Deterministic Evaluation Gates (Execute in Exact Sequence)

Run the deterministic gate evaluator on live ad-set performance telemetry:

```bash
python3 scripts/evaluate_meta_ad_gates.py --ads <meta_ads_metrics.json>
```

Apply the four gates in exact order:
1. **Kill Gate 1 (Zero-Sale Bleed):** `Spend >= 3x Target CPA` AND `conversions == 0` -> **Pause immediately**.
2. **Kill Gate 2 (Confirmed CPA Miss):** `Days Live >= 10` AND `conversions >= 10` AND `CPA >= 1.5x Target CPA` -> **Pause immediately**.
3. **Fatigue Gate (Creative Wear-Out):** `Frequency > 3.0` AND `CTR dropped > 30% from peak` -> **Retire execution**; queue parent concept for fresh 3-second hook iteration.
4. **Graduation Gate (Scale Winner):** `Spend >= 2x–3x Target CPA` AND `conversions >= 10–15` AND `CPA <= Target CPA` -> **Graduate to CBO/Advantage+ Scaling Campaign preserving existing Post ID**; brief `2–3` new hook variants.

## 4. Episodic Memory Logging & Guardrails

- Append every structured test verdict conforming to [creative_learnings_schema.json](./references/creative_learnings_schema.json) to **CoALA Episodic Memory** before terminating the run.
- Cap scaling campaign budget increases at **`+20%` maximum every 3–4 days** (never reset learning phases) and keep existing-customer budget share in Advantage+ capped at **`15%–20%`**.
- Require **1–2 week read-only shadow burn-in** before enabling autonomous ad pause/graduation API writes.
