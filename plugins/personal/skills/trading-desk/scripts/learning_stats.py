#!/usr/bin/env python3
"""Setup scorecard, evidence-ladder status and drift checks from closed trades.

Input CSV columns: date (YYYY-MM-DD), setup_tag, r_multiple, plan_followed (1/0), regime (optional)
Usage:
  learning_stats.py trades.csv                 # per-setup scorecard + ladder level + drift flags
  learning_stats.py trades.csv --window 30     # rolling window for drift (default 30)
Thresholds mirror references/learning-and-drift-control.md §3/§5 (frozen core; ADR to change).
Educational analytics only; decisions stay with the user.
"""
import argparse, csv, random, statistics as st
from collections import defaultdict

L2_N, L3_N, L4_N, PF_MIN, MAX_SHARE = 20, 30, 60, 1.3, 0.40

def boot_lb(rs, q=0.05, n=4000, seed=11):
    random.seed(seed); k = len(rs)
    means = sorted(sum(random.choice(rs) for _ in range(k)) / k for _ in range(n))
    return means[int(q * n)], means[int((1 - q) * n) - 1]

def stats(rs):
    wins = [r for r in rs if r > 0]; losses = [r for r in rs if r <= 0]
    gw, gl = sum(wins), -sum(losses)
    return dict(n=len(rs), win=len(wins) / len(rs), avg_w=(st.mean(wins) if wins else 0),
                avg_l=(st.mean(losses) if losses else 0), exp=st.mean(rs),
                pf=(gw / gl if gl > 0 else float("inf")),
                top_share=(max(wins) / gw if gw > 0 else 0))

def level(s, lb, followed, regimes):
    if s["n"] >= L4_N and lb > 0 and s["pf"] >= PF_MIN and s["top_share"] <= MAX_SHARE and regimes >= 2: return "L4"
    if s["n"] >= L3_N and lb > 0 and s["pf"] >= PF_MIN and s["top_share"] <= MAX_SHARE: return "L3"
    if s["n"] >= L2_N and s["exp"] > 0 and followed >= 0.8: return "L2"
    return "below L2 (unproven or negative live evidence)"

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file"); ap.add_argument("--window", type=int, default=30)
    a = ap.parse_args()
    rows = sorted(csv.DictReader(open(a.file)), key=lambda r: r["date"])
    by = defaultdict(list)
    for r in rows: by[r["setup_tag"]].append(r)
    by["ALL"] = rows
    for tag, trs in by.items():
        rs = [float(t["r_multiple"]) for t in trs]
        if len(rs) < 10:
            print(f"{tag}: n={len(rs)} — insufficient sample (need ≥10 for stats)"); continue
        s = stats(rs); lo, hi = boot_lb(rs)
        followed = sum(int(t.get("plan_followed", 1)) for t in trs) / len(trs)
        regimes = len({t.get("regime", "") for t in trs if t.get("regime")})
        lv = level(s, lo, followed, regimes)
        print(f"{tag}: n={s['n']} win={s['win']*100:.0f}% avgW={s['avg_w']:+.2f}R avgL={s['avg_l']:+.2f}R "
              f"exp={s['exp']:+.3f}R (90% CI {lo:+.3f}..{hi:+.3f}) PF={s['pf']:.2f} "
              f"top-trade share={s['top_share']*100:.0f}% plan-followed={followed*100:.0f}% → {lv}")
        w = a.window
        if len(rs) >= w + 10:
            base = rs[:-w]; recent = rs[-w:]
            mu, sd = st.mean(base), st.pstdev(base)
            lcl = mu - 2 * sd / (w ** 0.5)
            rmean = st.mean(recent)
            flag = "DRIFT ALERT (below lower control limit)" if rmean < lcl else "within control limits"
            print(f"   drift: rolling{w} exp={rmean:+.3f}R vs baseline {mu:+.3f}R, LCL {lcl:+.3f}R → {flag}")
        if s["n"] >= L3_N and s["exp"] <= 0:
            print("   PROPOSAL: retire/demote setup (≥30 trades, expectancy ≤0) — needs the user's approval")

if __name__ == "__main__":
    main()
