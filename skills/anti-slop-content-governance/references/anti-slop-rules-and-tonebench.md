# Anti-Slop Constraint Rules, ToneBench Rubric & Judge Calibration

## Stage 2: Four Conditional Constraint Categories

### 1. Phrase Rules (Zero Tolerance Unless Direct Verbatim Quote)
- **Classic AI Tells:** `delve`, `dive into`, `landscape`, `realm`, `tapestry`, `crucial`, `critical`, `pivotal`, `robust`, `seamless`, `leverage`, `harness`, `unlock`, `transformative`, `game-changer`, `secret sauce`, `table stakes`, `non-negotiable`, `under the hood`, `at the end of the day`.
- **2026 Frontier-Model Lexical Tics (ToneBench Empirical Frequencies):**
  - `genuinely` (45% of top-quartile LLM drafts once classic tells are suppressed)
  - `the gap` / `that gap` (41%)
  - `quietly` (38%)
  - `Here's the kicker` / `Here's the catch` / `Here's the twist`
  - `That's it` / `That's the whole game`

### 2. Structural Rules
- **Throat-Clearing Openers:** `"In today's fast-paced..."`, `"In an era of..."`, `"Imagine..."`, `"Have you ever wondered..."`.
- **Contrast Formulas (63% of judge complaints):** `"It's not X, it's Y"`, `"Not just X, but Y"`, `"more than just X"`.
- **Self-Answered Rhetorical Questions:** `"The result?"`, `"The takeaway?"`, `"Why does this matter?"`, `"The bottom line?"`.
- **Topic-Announcing Transitions:** `"Now let's look at..."`, `"Let's explore..."`, `"Next, we will examine..."`.
- **Staccato Fragment Stacks:** Three or more consecutive ultra-short sentence fragments mimicking pseudo-punchy LinkedIn cadence.

### 3. Punctuation Rules
- **Em-Dash Ban (`—`):** `> 3` em-dashes appeared in **56%** of lowest-quartile LLM drafts vs. **0.1%** of top human-caliber drafts. Replace with periods, commas, parentheses, or colons.

### 4. Frequency & Substance Tests
- **Passive Voice Ceiling:** `<= 10%` of sentences.
- **Noun-Swap Test:** If swapping the product/industry noun leaves the opening or claim intact, delete and rewrite with domain-specific evidence.
- **Section-Swap Test:** Re-order two adjacent sections mentally; if meaning doesn't break, causal progression is missing—rebuild the argument chain.
- **Deletion Cut Test:** Cut any word/sentence whose deletion sacrifices zero facts, mechanisms, trade-offs, or earned emotion.

## Stage 3: Cross-Family ToneBench LLM-as-a-Judge Scoring

| Dimension | Weight / Scale | Evidence Requirement |
|---|---|---|
| **1. Opening Tension** | `0–100` | Verbatim `<=25w` quote of hook/opening friction |
| **2. Voice & Judgment** | `0–100` | Verbatim `<=25w` quote showing concrete POV / trade-off |
| **3. Sentence Craft** | `0–100` | Verbatim `<=25w` quote checking rhythm, active verbs, zero fragments |
| **4. Substance & Factual Accuracy** | `0–100` (**Hard Cap `49` if ANY central claim contradicts source evidence**) | Verbatim `<=25w` quote paired with source citation |
| **5. Causal Flow** | `0–100` | Verbatim `<=25w` transition demonstrating non-swappable causality |
| **6. Anti-Slop Count** | `0–100` | Exact count from Stage 2 deterministic validator |

### Decision Routing & Calibration Gates
- **`>= 90/100`:** Approved for publish (subject to human creative edit pass & legal gates).
- **`80–89/100`:** Targeted line-edit optimization pass.
- **`< 80/100`:** Discard and regenerate from Stage 1 RICECO brief.
- **Bias Mitigation:** Strict cross-family judge (e.g., Anthropic drafts judged by OpenAI/Google, or vice versa) preventing 10–25% self-enhancement bias; swap A/B positions on pairwise evaluations.
- **Calibration Standard:** 100–300 human-labeled production traces across 2–3 domain annotators; require **Cohen's kappa `> 0.60` (target `> 0.80`)** before production launch and after every rubric prompt change.
