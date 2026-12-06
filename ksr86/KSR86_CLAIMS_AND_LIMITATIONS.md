# KSR-86 — claims and limitations

## Supported
- Scaling the basis raises hard-class repair from 13.3% to 17.4% (p=6.6e-04 vs no synthesis).
- The mechanism is cheap relative to the human rule (0.877x) — reported, not gating.

## Not supported
- No claim that basis scaling closes the capability gap: held-out +0.024 (Holm 0.059), below the 0.05 bar.
- No claim of beating the hand-written rule: -0.005, p=0.11.
- No compounding, transfer, or meta-improvement claim.
- 10 seeds detect large effects only.

## Interpretation (falsification)
The pre-registered hypothesis was that repairing >= 50% of the hard class would move held-out success. Repair
reached 17.4%, not 50%, and the residual failures need a *new operator*, not a larger composition basis. The
hypothesis that "the hard class is the binding constraint" is therefore **not supported**; the constraint is the
operator family itself.
