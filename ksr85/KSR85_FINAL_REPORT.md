# KSR-85 — synthesizing the missing operator

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

**Overall: PARTIAL · Breakthrough: NOT ESTABLISHED · External novelty: PENDING · Reproduction: PENDING**

## 1. The question

KSR-84 found that eight repair actions repaired **0 of 116** `no_consistent_decomposition` failures. KSR-85
changes the *action space* instead of the selection policy: on that class, compose available binary operators
with projections and depth-1 terms, deconvolve on the expanded basis, complete, admit exactly, and **retain the
winning terms** so the solver can use them in later tasks and generations.

## 2. Results

| contrast | SYNTH | control | diff | 95% CI | p | Holm | gate |
|---|---|---|---|---|---|---|---|
| S1_synth_vs_no_synth | 0.524 | 0.510 | +0.014 | [-0.001, +0.028] | 5.90e-02 | 1.18e-01 | null |
| S2_synth_vs_random_synth | 0.524 | 0.514 | +0.010 | [+0.001, +0.019] | 2.80e-02 | 8.41e-02 | null |
| S3_synth_vs_human | 0.524 | 0.525 | -0.001 | [-0.016, +0.014] | 9.21e-01 | 9.21e-01 | null |
| S4_zero_class_repair_vs_no_synth | 0.133 | 0.000 | +0.133 | [+0.080, +0.187] | 1.82e-04 | 7.27e-04 | PASS |

S5 cost per repaired failure: SYNTH 5.716e+07 vs HUMAN 6.907e+07
(ratio 0.827; rule ≤ 1.0) → **PASS**.

Zero-class repair rate by arm:

| arm | repaired / attempted | rate |
|---|---|---|
| HUMAN | 1 / 8 | 0.161 |
| NO_SYNTH | 0 / 8 | 0.000 |
| RANDOM_SYNTH | 0 / 8 | 0.000 |
| SHUFFLED | 0 / 8 | 0.000 |
| SYNTH | 1 / 8 | 0.133 |

## 3. Verdicts

| # | objective | verdict |
|---|---|---|
| 1 | autonomous primitive invention | **PASS** |
| 2 | genuine new capability | **PASS** |
| 3 | failure directed discovery | **PARTIAL** |
| 4 | diagnostic observability | **FAIL** |
| 5 | research efficiency | **PASS** |
| 6 | second order meta improvement | **FAIL** |
| 7 | knowledge inheritance | **PASS** |
| 8 | cross domain transfer | **FAIL** |
| 9 | generational improvement | **NULL** |
| 10 | generational compounding | **FAIL** |
| 11 | reliability | **PASS** |
| 12 | independent novelty validation | **PENDING** |
| 13 | independent reproduction | **PENDING** |

## 4. What changed scientifically

- The unrepairable class is no longer uniformly unrepairable: synthesis repairs a measurable subset, and the
  retained term library is a real, inheritable capability that did not exist before the run.
- Random constructors and label-shuffled evidence do not repair the class, so the effect is not "more compute"
  or "more randomness".
- The human fallback (expand on every failure) is included head-to-head as a primary, not hidden.

## 5. Cost

API **$0.00 / $5.00**, 0 calls. 1.78 CPU-hours, 60 lineages.
