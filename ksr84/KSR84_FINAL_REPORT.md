# KSR-84 — the observation was not the bottleneck

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

**Overall: PARTIAL · Breakthrough: NOT ESTABLISHED · External novelty: PENDING · Independent reproduction: PENDING**

## 1. KSR-81R reproduces, and its own secondary result changes the conclusion

All 14 primary contrasts recompute **exactly** from the 40 raw seed files (no mismatch), and the published
offline verifier passes 15/15. But the strongest baseline in its own table is not one of its 14:

| paired by seed | FULL_RECURSIVE_META | HUMAN_DESIGNED_META | diff | p |
|---|---|---|---|---|
| held-out all | 0.726 | **0.767** | −0.041 | 1.4e-03 |
| inventions admitted | 17.5 | **20.3** | −2.8 | 3.0e-08 |
| total eval ops | 26,715 | **6,560** | +20,155 | 4.6e-34 |

The hand-written policy is better, invents more, and costs 4.1× less. Failure-memory ablations are null
(S3 −0.023 p=0.13; S4 −0.003 p=0.89). So KSR-81R establishes *better than weak controls*, not recursive
meta-improvement. KSR-83's no-headroom result is the same fact in a substrate where the meta-policy has no
leverage. They are compatible; they answer different questions and are never averaged.

## 2. The diagnostic experiment

Loop: failed task → observe failure reason + algebraic fingerprint → choose one of 8 repair actions →
test → retain. 12 fresh seeds, 5 arms, 5 generations, plus an ORACLE upper bound on 4 seeds.

| contrast | RICH | control | diff | 95% CI | p | Holm | gate |
|---|---|---|---|---|---|---|---|
| D1_rich_vs_no_repair | 0.514 | 0.502 | +0.012 | [-0.040, +0.063] | 6.23e-01 | 1.00e+00 | null |
| D2_rich_vs_random_repair | 0.514 | 0.517 | -0.003 | [-0.033, +0.028] | 8.46e-01 | 1.00e+00 | null |
| D3_rich_vs_shuffled_evidence | 0.514 | 0.494 | +0.020 | [-0.018, +0.058] | 2.68e-01 | 1.00e+00 | null |
| D4_rich_vs_coarse_held | 0.514 | 0.521 | -0.007 | [-0.041, +0.027] | 6.64e-01 | 1.00e+00 | null |

The richer observation layer does **not** change decisions usefully. And the decomposition by failure reason
explains why:

| failure reason | retried | repaired |
|---|---|---|
| admitted | 331 | 311 (0.94) |
| duplicate | 36 | 35 (0.97) |
| holdback_fail | 12 | 2 (0.17) |
| inside_frozen_closure | 33 | 29 (0.88) |
| no_consistent_decomposition | 116 | 0 (0.00) |

Repairs work when any retry works (`inside_frozen_closure` 0.88, `duplicate` 0.97) and never work on
`no_consistent_decomposition` (**0/116**). The ORACLE upper bound, which knows the domain, scores
**0.496**, no better than the arms: the binding constraint is the **repair
action space**, not the observability of the failure.

## 3. Verdicts

| # | objective | verdict |
|---|---|---|
| 1 | autonomous primitive invention | **PASS** |
| 2 | genuine new capability | **PASS** |
| 3 | failure directed discovery | **NULL** |
| 4 | diagnostic observability | **FAIL** |
| 5 | research efficiency | **FAIL** |
| 6 | second order meta improvement | **FAIL** |
| 7 | knowledge inheritance | **PASS** |
| 8 | cross domain transfer | **FAIL** |
| 9 | generational improvement | **NULL** |
| 10 | generational compounding | **FAIL** |
| 11 | reliability | **PASS** |
| 12 | independent novelty validation | **PENDING** |
| 13 | independent reproduction | **PENDING** |

## 4. Cost

API **$0.00 / $5.00**, 0 calls. 0.81 CPU-hours, 64 lineages.

## 5. What this changes

The bottleneck moved: it is not *seeing* the failure better, it is *having actions that can repair it*.
Any future meta-improver must be able to invent new repair actions, not merely select among eight known ones.
Until then, claims of recursive diagnostic intelligence are unsupported.
