# KSR-84 — failures and nulls

1. **Observability hypothesis: NULL.** RICH − COARSE = -0.007 (p=0.66); RICH − RANDOM = -0.003.
2. **Shuffled diagnostic evidence: NULL.** +0.020 (p=0.27) — destroying the identifying fields did not hurt.
3. **Repair vs no repair: NULL on capability.** +0.012 (p=0.62), despite a 72% task-level repair rate.
4. **ORACLE ceiling: NULL.** Knowing the domain gives 0.496, so information was not the constraint.
5. **Unrepairable class: 0/116** `no_consistent_decomposition` failures repaired by any of the 8 actions.
6. **KSR-81R human baseline:** the fixed human policy beats the evolving one on score, inventions and cost.
7. **Engine-level KSR-81R re-execution was not run**; only record-level recomputation. Reproduction stays PENDING.
