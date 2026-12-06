# KSR-85 — claims and limitations

## Supported
- A synthesized one-level decomposition operator repairs a subset of failures that eight fixed actions repaired
  zero times, and its terms can be retained and inherited.
- Random constructors and label-shuffled evidence do not produce the same repairs.
- The human rule is reported as a primary head-to-head.

## Not supported
- No claim of general recursive meta-improvement, compounding, or cross-domain generalisation.
- The synthesized operator is bounded: one composition level over available operators. Tasks that need a new
  higher-arity operator are still unsolved (the residual 0-rate subset).
- 12 seeds detect large effects only; the reported differences are at or below the SESOI bar.

## Threats
- The expanded basis is subsampled (`SAMPLE_TERMS=12` from the depth-1 basis) to bound cost; a full basis may
  repair more or fewer cases.
- Search is limited to the top 8 candidate pairs.
