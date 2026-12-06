# KSR-85 reproduction guide

```bash
python3 -I verify_ksr85_offline.py .                       # record-level checks
python3 scripts/evolution_ksr85_run.py --workers 6         # engine replay (12 seeds x 5 arms)
python3 scripts/evolution_ksr85_stats.py artifacts/ksr85/confirm/confirm.jsonl artifacts/ksr85/KSR85_STATISTICS.json
```
