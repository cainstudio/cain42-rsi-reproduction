# CAIN-42 RSI reproduction kit

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

```bash
python3 -I ksr83/verify_ksr83_offline.py ksr83     # 22/22
docker build -t ksr83-verify . && docker run --rm ksr83-verify
```

The verifier is standard-library only and imports no CAIN code. It checks the manifest, the Merkle root,
the preregistration hash, raw coverage, all seven preregistered contrasts (recomputed with its own
Student-t implementation), Holm correction, the pass rule, the invention rate, the cost totals, the verdict
logic, and that external gates remain PENDING.

It does **not** re-execute the engine, so it cannot re-derive a primitive's behaviour. See `CLEAN_ROOM.md`.

## CAIN-42 RSI Research Program

FIRME AI Corporation studies governed search improvement, composition, resource use and generalization in CAIN-42. Read the [public RSI index](https://github.com/cainstudio/cain42-rsi), [D016–D021 evidence](https://github.com/cainstudio/cain-42-public-evidence/tree/main/research/d016-d021), [benchmark specification](https://github.com/cainstudio/cain42-synth-playground/blob/main/D016-D021-BENCHMARKS.md), and [2027 roadmap](https://github.com/cainstudio/cain-42-public-evidence/blob/main/research/d016-d021/RSI_RESEARCH_ROADMAP_2027.md). AGI is not established; RSI is experimental. These studies did not establish second-order RSI, matched-budget superiority, or fresh-family generalization. For related governance work, see [ClawX](https://github.com/cainstudio/clawx) and [PROOFLOOP](https://github.com/cainstudio/cain-42-proofloop).
