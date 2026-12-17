---
name: anti-slop-content-governance
description: >-
  Executes the 3-stage Anti-Slop content pipeline: RICECO human inputs,
  deterministic Brand Voice Constraint linting (classic + 2026 lexical tics,
  em-dash ban, passive voice), and cross-family ToneBench LLM-as-a-Judge
  calibration. Don't use for media buying or legal compliance.
---

# Anti-Slop Content Engineering & Calibrated LLM-as-a-Judge Gate

Enforce zero-slop editorial rigor across all agency copy, long-form articles, emails, scripts, social posts, and GEO pages. AI slop is a **workflow architecture failure**, not a prompt adjective problem—replace prose style guides with deterministic conditional constraints and cross-family adversarial scoring.

## 1. Stage 1 — Human-Anchored RICECO Input Intake

Never draft authoritative thought leadership, brand copy, or GEO guides from an empty prompt. Require at least one human-supplied strategic input (original data study, SME voice transcript, verified customer quote, or concrete operator POV) framed via **RICECO**:
- **R**ole (exact practitioner stance)
- **I**nstruction (single commercial/editorial job)
- **C**ontext (verified Semantic Memory facts & audience awareness stage)
- **E**xamples (high-water human exemplars)
- **C**onstraints (explicit lexical, structural, and punctuation prohibitions)
- **O**utput Format (strict schema or word-count bounds)

## 2. Stage 2 — Automated Brand Voice Constraint Validator

Run the deterministic linter on EVERY draft before human or judge review:

```bash
python3 scripts/anti_slop_validator.py --file <draft.md>
```

Inspect and eliminate all violations across the four mandatory rule categories detailed in [anti-slop-rules-and-tonebench.md](./references/anti-slop-rules-and-tonebench.md):
1. **Phrase Rules:** Ban classic AI tells (*delve, dive into, landscape, realm, tapestry, crucial, critical, pivotal, robust, seamless, leverage, harness, unlock, transformative, game-changer, secret sauce, table stakes, non-negotiable, under the hood, at the end of the day*) AND subtle **2026 frontier-model lexical tics** (*genuinely, "the gap" / "that gap", quietly, "Here's the kicker/catch/twist", "That's it / That's the whole game"*).
2. **Structural Rules:** Ban throat-clearing openers (*"In today's fast-paced..."*, *"Imagine..."*), contrast formulas (*"It's not X, it's Y"*, *"more than just X"*), self-answered rhetorical questions (*"The result?"*), topic-announcing transitions (*"Now let's look at..."*), and staccato fragment stacks.
3. **Punctuation Rules:** Ban em-dashes (`—`).
4. **Frequency & Substance Rules:** Hold passive voice `<= 10%` of sentences and apply three editorial cuts:
   - **Noun-Swap Test:** Rewrite any opening or example that still reads coherently if you swap the domain nouns.
   - **Section-Swap Test:** Re-engineer any sections whose order carries no causal progression.
   - **Deletion Cut Test:** Delete any word or sentence whose removal loses no fact, mechanism, trade-off, or earned feeling.

## 3. Stage 3 — Deterministic DAG Check & Cross-Family LLM-as-a-Judge

1. **Cross-Family Requirement:** NEVER judge a draft with the same model family that generated it (prevents 10–25% self-enhancement bias). In pairwise comparisons, alternate `A-vs-B` and `B-vs-A` order to remove position bias.
2. **Evidence-Anchored 6-Dimension Rubric (`0–100` each):** Require verbatim `<= 25`-word span quotes justifying every score across: (1) *Opening Tension*, (2) *Voice & Judgment*, (3) *Sentence Craft*, (4) *Substance & Factual Accuracy*, (5) *Causal Flow*, and (6) *Anti-Slop Count*.
3. **ToneBench Hard Factual Cap & Publish Thresholds:**
   - **Single contradicted central claim** against source evidence caps *Substance & Factual Accuracy* at **`49/100`** regardless of prose polish.
   - **`>= 90/100`**: Publish as-is (after human creative edit pass if IP-sensitive).
   - **`80–89/100`**: Line-edit optimization pass.
   - **`< 80/100`**: Full regeneration from Stage 1.
4. **Judge Calibration:** Calibrate every rubric against **100–300 human-labeled production traces** across 2–3 domain annotators, requiring inter-annotator and judge-to-human **Cohen's kappa `> 0.60` (target `> 0.80`)** before deployment, and re-sample whenever rubric prompts change:

```bash
python3 scripts/anti_slop_validator.py --kappa-file <calibration_pairs.json>
```

## 4. Hard Stop Guardrails

- Never ship a LinkedIn comment, GEO guide, or email that triggers Stage 2 Phrase/Punctuation errors or scores `< 90/100` on Stage 3.
- Reject uncalibrated judge rubrics (`kappa <= 0.60`) or same-family self-judging runs immediately.
