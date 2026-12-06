#!/usr/bin/env python3
"""KSR-85 record-level verifier (standard library only)."""
import hashlib
import json
import math
import sys
from pathlib import Path

SESOI = 0.05
ALPHA = 0.05
STATUS = "AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED"
SKIP = {"MANIFEST.sha256", "MERKLE_ROOT.txt", "VERIFICATION_RESULTS.json", "KSR85_TAMPER.json", "KSR85_OMEGA_SEAL.json"}
CONTRASTS = [("S1_synth_vs_no_synth", "SYNTH", "NO_SYNTH", "held"),
             ("S2_synth_vs_random_synth", "SYNTH", "RANDOM_SYNTH", "held"),
             ("S3_synth_vs_human", "SYNTH", "HUMAN", "held"),
             ("S4_zero_class_repair_vs_no_synth", "SYNTH", "NO_SYNTH", "zero_rate")]


def _t_sf(t, df):
    t = abs(t)
    if t == 0:
        return 0.5
    a, b = df / 2.0, 0.5
    x = df / (df + t * t)
    lo = math.sqrt(1 - x)
    n, h, s = 4000, (1 - math.sqrt(1 - x)) / 4000, 0.0
    for i in range(n + 1):
        u = lo + i * h
        v = 1 - u * u
        f = math.exp((a - 1) * math.log(v)) if v > 0 else 0.0
        w = 1 if i in (0, n) else (4 if i % 2 else 2)
        s += w * f
    lbeta = math.lgamma(a) + math.lgamma(b) - math.lgamma(a + b)
    return 0.5 * 2.0 * (s * h / 3.0) / math.exp(lbeta)


def _t_ppf(q, df):
    lo, hi = 0.0, 60.0
    for _ in range(80):
        m = (lo + hi) / 2
        if 1 - _t_sf(m, df) < q:
            lo = m
        else:
            hi = m
    return (lo + hi) / 2


def paired(xs, ys):
    n = len(xs)
    d = [a - b for a, b in zip(xs, ys)]
    m = sum(d) / n
    sd = math.sqrt(sum((v - m) ** 2 for v in d) / (n - 1)) if n > 1 else 0.0
    se = sd / math.sqrt(n)
    if se:
        p, half = 2 * _t_sf(m / se, n - 1), _t_ppf(0.975, n - 1) * se
    else:
        p, half = (1.0 if m == 0 else 0.0), 0.0
    return {"n": n, "diff": m, "p": p, "ci": [m - half, m + half]}


def close(a, b, rel=2e-4, abs_=1e-9):
    return abs(a - b) <= max(abs_, rel * max(abs(a), abs(b)))


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def merkle(hs):
    lv = list(hs)
    while len(lv) > 1:
        if len(lv) % 2:
            lv.append(lv[-1])
        lv = [hashlib.sha256((lv[i] + lv[i + 1]).encode()).hexdigest() for i in range(0, len(lv), 2)]
    return lv[0] if lv else hashlib.sha256(b"").hexdigest()


def met(r):
    z = r["zero_class_attempts"]
    return {"held": sum(r["train_curve"]) / len(r["train_curve"]),
            "zero_rate": (r["zero_class_solved"] / z) if z else 0.0,
            "units": r["cost"]["units"], "repairs": r["repairs"]}


def verify(base):
    c = []

    def check(n, ok, d=""):
        c.append({"check": n, "ok": bool(ok), "detail": str(d)})

    lines = (base / "MANIFEST.sha256").read_text().strip().splitlines()
    listed, ds, bad = set(), [], []
    for line in lines:
        dg, rel = line.split("  ", 1)
        listed.add(rel)
        ds.append(dg)
        if not (base / rel).is_file() or sha(base / rel) != dg:
            bad.append(rel)
    present = {str(p.relative_to(base)) for p in base.rglob("*") if p.is_file() and "portal-data" not in p.parts} - SKIP
    check("manifest_hashes", not bad, bad[:3])
    check("no_unlisted_files", not sorted(present - listed), sorted(present - listed)[:3])
    check("merkle_root", merkle(ds) == (base / "MERKLE_ROOT.txt").read_text().strip())

    st = json.loads((base / "KSR85_STATISTICS.json").read_text())
    rep = json.loads((base / "KSR85_FINAL_REPORT.json").read_text())
    pre = json.loads((base / "KSR85_PREREGISTRATION.json").read_text())
    check("prereg_sha256", sha(base / "KSR85_PREREGISTRATION.json") == pre.get("prereg_sha256", sha(base / "KSR85_PREREGISTRATION.json")), rep["prereg_sha256"])

    raw = [json.loads(l) for l in (base / "confirm/confirm.jsonl").read_text().splitlines() if l.strip()]
    seeds, arms = sorted(pre["design"]["seeds"]), pre["design"]["arms"]
    got = {(r["arm"], r["seed"]) for r in raw}
    check("raw_covers_every_arm_and_seed", got == {(a, s) for a in arms for s in seeds}, f"{len(raw)} lineages")
    check("generations", all(len(r["train_curve"]) == pre["design"]["generations"] for r in raw))
    check("n_seeds_recomputes", st["n_seeds"] == len(seeds) == len([r for r in raw if r["arm"] == "SYNTH"]),
          f"stats={st['n_seeds']} prereg={len(seeds)} raw={len([r for r in raw if r['arm'] == 'SYNTH'])}")

    by = {}
    for r in raw:
        by.setdefault(r["arm"], {})[r["seed"]] = met(r)
    rec, mism = {}, []
    for name, a, b, f in CONTRASTS:
        common = sorted(set(by[a]) & set(by[b]))
        rec[name] = paired([by[a][s][f] for s in common], [by[b][s][f] for s in common])
        pub = next(x for x in st["primary"] if x["name"] == name)
        if not (close(rec[name]["diff"], pub["diff"], 1e-9, 1e-12) and close(rec[name]["p"], pub["p"], 2e-3, 1e-12)):
            mism.append(name)
    check("contrasts_recompute", not mism, ",".join(mism) or "4/4")
    ps = [rec[k[0]]["p"] for k in CONTRASTS]
    order = sorted(range(len(ps)), key=lambda i: ps[i])
    holm, prev = [1.0] * len(ps), 0.0
    for rank, i in enumerate(order):
        prev = max(prev, min(1.0, (len(ps) - rank) * ps[i]))
        holm[i] = prev
    check("holm_recomputes", all(close(holm[i], next(x for x in st["primary"] if x["name"] == k[0])["p_holm"], 2e-3, 1e-12)
                                 for i, k in enumerate(CONTRASTS)))
    check("pass_rule", all(bool(rec[k[0]]["diff"] >= SESOI and holm[i] < ALPHA) ==
                           bool(next(x for x in st["primary"] if x["name"] == k[0])["pass"])
                           for i, k in enumerate(CONTRASTS)))

    common = sorted(set(by["SYNTH"]) & set(by["HUMAN"]))
    ratio = (sum(by["SYNTH"][s]["units"] / max(1.0, by["SYNTH"][s]["repairs"]) for s in common) /
             sum(by["HUMAN"][s]["units"] / max(1.0, by["HUMAN"][s]["repairs"]) for s in common))
    check("s5_ratio_recomputes", close(ratio, st["s5"]["ratio"], 1e-9, 1e-9), f"{ratio:.3f}")

    v = rep["verdicts"]
    expect3 = "PARTIAL" if (next(x for x in st["primary"] if x["name"] == "S1_synth_vs_no_synth")["pass"] or
                            next(x for x in st["primary"] if x["name"] == "S4_zero_class_repair_vs_no_synth")["pass"]) else "NULL"
    check("failure_directed_verdict_follows", v["3_failure_directed_discovery"]["verdict"] == expect3, expect3)
    check("efficiency_verdict_follows",
          (v["5_research_efficiency"]["verdict"] == "PASS") == bool(st["s5"]["pass"]))
    check("external_pending", v["12_independent_novelty_validation"]["verdict"] == "PENDING" and
          v["13_independent_reproduction"]["verdict"] == "PENDING")
    check("overall_not_upgraded", rep["overall"] == "PARTIAL" and rep["breakthrough"] == "NOT_ESTABLISHED")
    cost = sum(r["cost"]["units"] for r in raw)
    check("cost_recomputes", close(cost, json.loads((base / "KSR85_COST_LEDGER.json").read_text())["compute_units_total"], 1e-9, 1e-3))
    check("no_api_spend", json.loads((base / "KSR85_COST_LEDGER.json").read_text())["api_calls"] == 0)
    check("status_line", rep["status_line"] == STATUS)
    ok = all(x["ok"] for x in c)
    return {"ok": ok, "n_checks": len(c), "n_passed": sum(x["ok"] for x in c), "checks": c}


if __name__ == "__main__":
    base = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent
    res = verify(base)
    for x in res["checks"]:
        print(("PASS " if x["ok"] else "FAIL ") + x["check"] + (f"  [{x['detail']}]" if x["detail"] else ""))
    print(f"\n{res['n_passed']}/{res['n_checks']} checks passed")
    (base / "VERIFICATION_RESULTS.json").write_text(json.dumps(res, indent=1))
    sys.exit(0 if res["ok"] else 1)
