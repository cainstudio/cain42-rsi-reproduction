# KSR-84R — engine-level replay of KSR-81R

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

KSR-84 recomputed KSR-81R's statistics from its raw seed files. This record goes further: it **re-executes
the published engine** (`cain-42-ksr81r-autonomous-invention/src`) for **8 of the 40 confirmatory seeds**,
all 16 arms, 10 generations, base budget 260 ops, and compares every summary field to the sealed raw files.

## Result

- **15 of 16 arms reproduce bit-for-bit** on all compared fields (solve rates, inventor-only, transfer,
  inventions, meta adoptions, false positives, eval_ops, ops/invention, compounding).
- **`SHUFFLED_FAILURE_MEMORY` is hash-seed dependent.** `diagnosis.py` picks its memory key with
  `(hash(lookup_key) + 1) % len(keys)`; Python randomises string hashing per process. Only
  `eval_ops_total` moves (25,637–25,893 on seed 1000); solve rate (0.7667) and inventions (19) are invariant.
  It is a secondary null control and changes no primary contrast.
- Verdict: **PASS for the 15 deterministic arms**, with the 16th disclosed rather than hidden.

## Scope (stated, not implied)

8/40 seeds. This is an engine replay of a subset, not a full rerun and not an independent reproduction.
External reproduction remains **PENDING**.

## Reproduce

```bash
python3 -I verify_ksr84r_offline.py .
PYTHONHASHSEED=0 python3 replay_ksr81r.py 1000 1001 1002 1003 1004 1005 1006 1007
```
