# KSR-84 — claims and limitations

## Supported

- KSR-81R's 14 primary contrasts reproduce exactly from its raw seed files; its verifier passes 15/15.
- On its own raw data, a fixed human policy beats FULL with 4.1x less compute; failure-memory ablations are null.
- In a second, independent substrate, richer failure observation does not improve repair decisions.
- The repair action space, not observability, is the binding constraint (0/116 on the dominant failure class;
  ORACLE ceiling equals the arms).

## Not supported

- Recursive meta-improvement, diagnostic intelligence, generational compounding, cross-domain generalisation.
- Any external novelty or independent reproduction claim.

## Threats

- KSR-84 has 12 seeds; it can detect large effects, not small ones. The observed differences are near zero,
  which is itself evidence of no effect at the SESOI bar.
- ORACLE covers 4 seeds and is an upper bound, not a competing arm.
- Engine-level re-execution of KSR-81R remains undone; its record reproduces, its engine was not rerun today.
