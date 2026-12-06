# Internal clean-room reproduction

A fresh clone of `cainstudio/cain42-ksr83` on the public record, executed with `python3 -I`
(isolated mode, no site packages, no CAIN imports):

```
python3 -I verify_ksr83_offline.py .
22/22 checks passed
```

This reproduces every statistic in the record from the raw lineages. It is **not** an independent
third-party reproduction: the same organisation produced the engine and the verifier, and the engine
source is withheld from the public bundle. Status remains **PENDING** for external reproduction.
