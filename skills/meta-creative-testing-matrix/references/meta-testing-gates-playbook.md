# Meta Two-Campaign Creative Testing & Graduation Playbook

## Campaign Split & Andromeda / Advantage+ Architecture
- **ABO Testing Campaign (`15%–20%` of daily Meta budget):**
  - Broad targeting (avoid narrow interest stacking).
  - Test `3–10` concepts (`3–5` isolated hypotheses per sprint) in priority order: `Concept/Angle -> Format -> 3-Second Hook -> Copy Angle`.
  - Allocate daily budget so each variant spends `1x–2x Target CPA` over `>= 7 days`.
  - Minimum read thresholds: `>= 400–500` impressions for early 3s hook diagnostics (target `>30%–35%` 3s hook rate); `>= 10–15` conversions for CPA graduation.
- **CBO / Advantage+ Scaling Campaign (`80%–85%` of daily Meta budget):**
  - Maintain `>= 10–12` diverse active creatives spanning Reels video, 4:5 video, static, and carousel formats.
  - Cap **existing-customer budget share at `15%–20%`** to prevent blended ROAS inflation from over-retargeting.
  - Promote winners strictly via **existing Post ID** so likes, comments, and shares carry over.
  - Scale winning campaign budgets by **maximum `+20%` every `3–4` days** to avoid resetting Meta's learning phase.

## Exact Deterministic Evaluation Order
1. **Kill Gate 1:** `Spend >= 3.0 * Target_CPA` AND `Conversions == 0` -> `PAUSE_IMMEDIATELY`.
2. **Kill Gate 2:** `Days_Live >= 10` AND `Conversions >= 10` AND `CPA >= 1.5 * Target_CPA` -> `PAUSE_IMMEDIATELY`.
3. **Fatigue Gate:** `Frequency > 3.0` AND `Current_CTR < 0.70 * Peak_CTR` (CTR dropped `> 30%` from peak) -> `RETIRE_AND_REHOOK` (queue parent concept for 2–3 new 3s hooks).
4. **Graduation Gate:** `Spend >= 2.0 * Target_CPA` AND `Conversions >= 10` (prefer `10–15`) AND `CPA <= Target_CPA` -> `GRADUATE_PRESERVE_POST_ID` + brief `2–3` fresh hook variants.
5. **Otherwise:** `HOLD_LEARNING` (`CONTINUE_TEST`).

## Volume Exception Rule
- Accounts generating **`< 50` conversions/week** or spending **`< $1,000/day`** with high-ticket AOVs (`€500+`) should validate manual campaigns alongside Advantage+ Shopping, as manual Meta setups frequently outperform black-box Advantage+ by `12%–36%` ROAS at low signal volume.
