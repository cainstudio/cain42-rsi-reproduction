#!/usr/bin/env python3
"""KSR-84R verifier: integrity + internal consistency of the KSR-81R engine replay record."""
import hashlib, json, sys
from pathlib import Path
SKIP = {"MANIFEST.sha256", "MERKLE_ROOT.txt", "VERIFICATION_RESULTS.json"}
STATUS = "AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED"

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def merkle(hs):
    lv = list(hs)
    if not lv: return hashlib.sha256(b"").hexdigest()
    while len(lv) > 1:
        if len(lv) % 2: lv.append(lv[-1])
        lv = [hashlib.sha256((lv[i]+lv[i+1]).encode()).hexdigest() for i in range(0,len(lv),2)]
    return lv[0]

def verify(base):
    c = []
    def check(n, ok, d=""): c.append({"check": n, "ok": bool(ok), "detail": str(d)})
    lines = (base/"MANIFEST.sha256").read_text().strip().splitlines()
    listed, ds, bad = set(), [], []
    for line in lines:
        d, rel = line.split("  ", 1); listed.add(rel); ds.append(d)
        if not (base/rel).is_file() or sha(base/rel) != d: bad.append(rel)
    present = {str(p.relative_to(base)) for p in base.rglob("*") if p.is_file()} - SKIP
    check("manifest_hashes", not bad, bad[:3])
    check("no_unlisted_files", not sorted(present - listed), sorted(present - listed)[:3])
    check("merkle_root", merkle(ds) == (base/"MERKLE_ROOT.txt").read_text().strip())
    r = json.loads((base/"KSR84_KSR81R_ENGINE_REPLAY.json").read_text())
    check("scope_is_8_of_40", len(r["scope"]["seeds"]) == 8 == len(r["per_seed"]) and
          r["scope"]["total_seeds_in_sealed_record"] == 40, r["scope"]["seeds"])
    check("all_16_arms_10_gens", r["scope"]["arms"] == 16 and r["scope"]["generations"] == 10)
    check("mismatch_accounting", r["total_mismatches"] == r["non_shuffled_mismatches"] + r["shuffled_arm_mismatches"])
    check("verdict_follows", (r["verdict"] == "PASS") == (r["non_shuffled_mismatches"] == 0), r["verdict"])
    d = r["hash_seed_demo"]
    inv = {v["inventions_admitted"] for v in d["runs"].values()}
    sol = {v["final_all_solve_rate"] for v in d["runs"].values()}
    check("hash_seed_invariance_of_science", len(inv) == 1 and len(sol) == 1,
          f"inventions={inv}, solve={sol}")
    check("hash_seed_cost_varies", len({v["eval_ops_total"] for v in d["runs"].values()}) > 1)
    check("status_line", r["status_line"] == STATUS)
    ok = all(x["ok"] for x in c)
    return {"ok": ok, "n_checks": len(c), "n_passed": sum(x["ok"] for x in c), "checks": c}

if __name__ == "__main__":
    base = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent
    res = verify(base)
    for x in res["checks"]: print(("PASS " if x["ok"] else "FAIL ") + x["check"] + (f" [{x['detail']}]" if x["detail"] else ""))
    print(f"\n{res['n_passed']}/{res['n_checks']} checks passed")
    (base/"VERIFICATION_RESULTS.json").write_text(json.dumps(res, indent=1))
    sys.exit(0 if res["ok"] else 1)
