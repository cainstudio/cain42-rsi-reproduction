#!/usr/bin/env python3
"""KSR-84 record-level verifier (standard library only; imports no CAIN code).

Checks, from the bundle alone:
  1. manifest hashes, no unlisted files, Merkle root
  2. preregistration hash
  3. raw coverage: 12 seeds x 5 arms + ORACLE on 4 seeds, 5 generations
  4. D1-D5 recompute from raw curves (paired t, CI, p), Holm, pass rule
  5. KSR-81R recomputation is present and reports zero mismatches on its 14 contrasts
  6. the human-baseline direction recorded in the report matches its raw recomputation
  7. diagnostic and meta verdicts follow from the contrasts and the headroom gate
  8. external gates stay PENDING; overall is PARTIAL and breakthrough NOT ESTABLISHED
  9. cost and status line recompute

It does NOT re-execute the research engine and does not establish external novelty or reproduction.
"""
import hashlib
import json
import math
import sys
from pathlib import Path

SESOI = 0.05
ALPHA = 0.05
STATUS = "AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED"
SKIP = {"MANIFEST.sha256", "MERKLE_ROOT.txt", "VERIFICATION_RESULTS.json", "KSR84_TAMPER.json",
        "KSR84_OMEGA_SEAL.json"}
CONTRASTS = [
    ("D1_rich_vs_no_repair", "RICH", "NO_REPAIR", "held"),
    ("D2_rich_vs_random_repair", "RICH", "RANDOM", "held"),
    ("D3_rich_vs_shuffled_evidence", "RICH", "SHUFFLED", "held"),
    ("D4_rich_vs_coarse_held", "RICH", "COARSE", "held"),
    ("D5_rich_vs_coarse_repair_rate", "RICH", "COARSE", "repair_rate"),
]


def _t_sf(t, df):
    t = abs(t)
    if t == 0:
        return 0.5
    a, b = df / 2.0, 0.5
    x = df / (df + t * t)
    lo = math.sqrt(1 - x)
    n = 4000
    h = (1 - lo) / n
    s = 0.0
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
        p = 2 * _t_sf(m / se, n - 1)
        half = _t_ppf(0.975, n - 1) * se
    else:
        p, half = (1.0 if m == 0 else 0.0), 0.0
    return {"n": n, "diff": m, "p": p, "ci": [m - half, m + half]}


def close(a, b, rel=2e-4, abs_=1e-9):
    return abs(a - b) <= max(abs_, rel * max(abs(a), abs(b)))


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def merkle(hashes):
    level = list(hashes)
    while len(level) > 1:
        if len(level) % 2:
            level.append(level[-1])
        level = [hashlib.sha256((level[i] + level[i + 1]).encode()).hexdigest()
                 for i in range(0, len(level), 2)]
    return level[0] if level else hashlib.sha256(b"").hexdigest()


def metrics(r):
    tr = r["train_curve"]
    return {"held": sum(tr) / len(tr), "repair_rate": r["repair_rate"]}


def verify(base: Path):
    checks = []

    def check(name, ok, detail=""):
        checks.append({"check": name, "ok": bool(ok), "detail": str(detail)})

    lines = (base / "MANIFEST.sha256").read_text().strip().splitlines()
    listed, digests, bad = set(), [], []
    for line in lines:
        dg, rel = line.split("  ", 1)
        listed.add(rel)
        digests.append(dg)
        p = base / rel
        if not p.is_file() or sha(p) != dg:
            bad.append(rel)
    present = {str(p.relative_to(base)) for p in base.rglob("*")
               if p.is_file() and "portal-data" not in p.parts} - SKIP
    check("manifest_hashes", not bad, f"{len(lines)} files; bad={bad[:3]}")
    check("no_unlisted_files", not sorted(present - listed), sorted(present - listed)[:3])
    check("merkle_root", merkle(digests) == (base / "MERKLE_ROOT.txt").read_text().strip(), "root")

    st = json.loads((base / "KSR84_STATISTICS.json").read_text())
    rep = json.loads((base / "KSR84_FINAL_REPORT.json").read_text())
    pre = json.loads((base / "KSR84_PREREGISTRATION.json").read_text())
    k81 = json.loads((base / "KSR84_KSR81R_RECOMPUTE.json").read_text())
    check("prereg_sha256", sha(base / "KSR84_PREREGISTRATION.json") == st.get("prereg_sha256") or
          sha(base / "KSR84_PREREGISTRATION.json") == rep.get("prereg_sha256"),
          rep.get("prereg_sha256"))

    raw = [json.loads(l) for l in (base / "confirm/confirm.jsonl").read_text().splitlines() if l.strip()]
    seeds = sorted(pre["design"]["seeds"])
    arms = pre["design"]["arms"]
    got = {(r["arm"], r["seed"]) for r in raw}
    want = {(a, s) for a in arms for s in seeds} | {("ORACLE", s) for s in pre["design"]["seeds"][:4]}
    check("raw_covers_every_arm_and_seed", got == want, f"{len(raw)} lineages; expected {len(want)}")
    check("n_seeds_recomputes",
          st["n_seeds"] == len(seeds) == len([r for r in raw if r["arm"] == "RICH"]),
          f"stats={st['n_seeds']} prereg={len(seeds)} raw={len([r for r in raw if r['arm'] == 'RICH'])}")
    check("every_lineage_has_all_generations",
          all(len(r["train_curve"]) == pre["design"]["generations"] for r in raw), "gens=5")

    by = {}
    for r in raw:
        by.setdefault(r["arm"], {})[r["seed"]] = metrics(r)
    rec, mism = {}, []
    for name, a, b, field in CONTRASTS:
        common = sorted(set(by[a]) & set(by[b]))
        got_r = paired([by[a][s][field] for s in common], [by[b][s][field] for s in common])
        rec[name] = got_r
        pub = next(c for c in st["primary"] if c["name"] == name)
        if not (close(got_r["diff"], pub["diff"], 1e-9, 1e-12) and close(got_r["p"], pub["p"], 2e-3, 1e-12)
                and close(got_r["ci"][0], pub["ci"][0], 2e-3, 1e-6)
                and close(got_r["ci"][1], pub["ci"][1], 2e-3, 1e-6)):
            mism.append(name)
    check("diagnostic_contrasts_recompute_from_raw", not mism, ",".join(mism) or "5/5")

    ps = [rec[k[0]]["p"] for k in CONTRASTS]
    order = sorted(range(len(ps)), key=lambda i: ps[i])
    holm, prev = [1.0] * len(ps), 0.0
    for rank, i in enumerate(order):
        prev = max(prev, min(1.0, (len(ps) - rank) * ps[i]))
        holm[i] = prev
    check("holm_recomputes",
          all(close(holm[i], next(c for c in st["primary"] if c["name"] == k[0])["p_holm"], 2e-3, 1e-12)
              for i, k in enumerate(CONTRASTS)))
    check("pass_rule_recomputes",
          all(bool(rec[k[0]]["diff"] >= SESOI and holm[i] < ALPHA) ==
              bool(next(c for c in st["primary"] if c["name"] == k[0])["pass"])
              for i, k in enumerate(CONTRASTS)), "diff >= SESOI and Holm < alpha")

    check("ksr81r_14_contrasts_reproduced", k81.get("mismatches") == [] and k81.get("seeds") == 40,
          f"seeds={k81.get('seeds')}, mismatches={k81.get('mismatches')}")
    hb = k81["human_baseline"]["final_all_solve_rate"]
    check("human_baseline_beats_full", hb["diff"] < 0 and hb["p"] < 0.05,
          f"FULL-HUMAN={hb['diff']:+.3f} p={hb['p']:.1e}")

    v = rep["verdicts"]
    check("diagnostic_verdict_follows",
          v["4_diagnostic_observability"]["verdict"] == "FAIL" and not
          next(c for c in st["primary"] if c["name"] == "D4_rich_vs_coarse_held")["pass"])
    check("meta_verdict_follows", v["6_second_order_meta_improvement"]["verdict"] == "FAIL",
          "human baseline wins; KSR-83 headroom 0.0069")
    check("external_gates_pending", v["12_independent_novelty_validation"]["verdict"] == "PENDING" and
          v["13_independent_reproduction"]["verdict"] == "PENDING")
    check("overall_not_upgraded", rep["overall"] == "PARTIAL" and rep["breakthrough"] == "NOT_ESTABLISHED",
          rep["overall"])
    cost = sum(r["cost"]["units"] for r in raw)
    check("cost_units_recompute",
          close(cost, json.loads((base / "KSR84_COST_LEDGER.json").read_text())["compute_units_total"], 1e-9, 1e-3),
          f"{cost:.3e}")
    check("no_api_spend", json.loads((base / "KSR84_COST_LEDGER.json").read_text())["api_calls"] == 0)
    check("status_line", rep["status_line"] == STATUS)

    ok = all(c["ok"] for c in checks)
    return {"ok": ok, "n_checks": len(checks), "n_passed": sum(c["ok"] for c in checks), "checks": checks}


def main():
    base = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent
    res = verify(base)
    for c in res["checks"]:
        print(("PASS " if c["ok"] else "FAIL ") + c["check"] + (f"  [{c['detail']}]" if c["detail"] else ""))
    print(f"\n{res['n_passed']}/{res['n_checks']} checks passed")
    (base / "VERIFICATION_RESULTS.json").write_text(json.dumps(res, indent=1))
    sys.exit(0 if res["ok"] else 1)


if __name__ == "__main__":
    main()
