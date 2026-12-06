# KSR-86 — scaling the repair does not close the gap

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

**Overall: PARTIAL · Breakthrough: NOT ESTABLISHED · External novelty: PENDING · Reproduction: PENDING**

Owner directive applied: **compute unconstrained, the bar is beating the hand-written human rule**, not efficiency.
The preregistration was amended before any lineage completed (v2 sha `041cdc008476cd47…`).

## 1. What was scaled

| axis | KSR-85 | KSR-86 |
|---|---|---|
| depth-1 terms sampled for composition | 12 | 24 |
| candidate pairs evaluated | 8 | 20 |
| diagnosis | full check | staged screen, exact on survivors |
| compute | bounded | reported, never traded against capability |

## 2. Results (10 fresh seeds × 4 arms)

| contrast | SYNTH | control | diff | 95% CI | p | Holm |
|---|---|---|---|---|---|---|
| P1 beat human (held-out) | 0.499 | 0.504 | -0.005 | [-0.011, +0.001] | 1.11e-01 | 0.111 |
| P2 vs no synthesis | 0.499 | 0.475 | +0.024 | [+0.003, +0.045] | 2.92e-02 | 0.058 |
| P3 hard-class repair vs none | 0.174 | 0.000 | +0.174 | [+0.096, +0.251] | 6.58e-04 | — |
| P4 hard-class repair vs human | 0.174 | 0.166 | +0.008 | [-0.015, +0.030] | 4.74e-01 | — |

**The three pre-registered bars:**
1. repair ≥ 50% of the hard class → **17.4% (FAIL)**
2. held-out ≥ +0.05 → **+0.024 (FAIL)**
3. beat the human rule → **-0.005 (FAIL)**, and repair is statistically identical to the human rule
   (0.174 vs 0.166, p=0.47).

Scaling the basis moved repair from 13.3% to 17.4% — real but nowhere near the bar. The residual
failures are not "more search" problems: their required argument term is a missing operator, not a deeper
composition of the operators that exist.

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

## 4. Cost

API **$0.00 / $5.00**, 0 calls. 1.97 CPU-hours, 40 lineages.
Compute ratio vs the human rule: 0.877× (reported; not a gate).
