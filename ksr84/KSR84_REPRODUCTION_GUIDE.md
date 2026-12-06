# KSR-84 reproduction guide

```bash
python3 -I verify_ksr84_offline.py .
# record-level: manifest, Merkle, prereg hash, coverage, D1-D5 recomputation, verdict logic

python3 scripts/evolution_ksr84_ksr81r_recompute.py
# recomputes KSR-81R's 14 primary contrasts from its 40 raw seed files
```

Engine-level KSR-84 replay (engine in `cain/ksr84/`):

```bash
python3 scripts/evolution_ksr84_run.py --workers 6
python3 scripts/evolution_ksr84_stats.py artifacts/ksr84/confirm/confirm.jsonl artifacts/ksr84/KSR84_STATISTICS.json
```
