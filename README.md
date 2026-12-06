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
