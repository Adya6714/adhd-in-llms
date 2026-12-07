"""Analysis for T1/T4 on pilot output. Usage: python -m pilot.analyze_pilot results/raw/mock"""
import sys, json, numpy as np, pandas as pd
from scipy import stats
from ccb.checkpoint import read_jsonl
df = pd.DataFrame(read_jsonl(sys.argv[1] + "/trials.jsonl"))
df["fail"] = ~df["correct"]
print("model:", df.model.iloc[0], "| trials:", len(df))
pm = df["parse_mode"].fillna("none").value_counts(normalize=True).round(3).to_dict() if "parse_mode" in df else {}
print("how answers were read:", pm, "| mean tokens:", round(df.n_tokens.mean(), 1))
base = df[df.wrapper == "neutral"].correct.mean()
print(f"COMPETENCE CHECK (neutral accuracy {base:.1%}):", "OK" if 0.6 <= base <= 0.97 else "!! outside 60-97%: lapse/framing numbers below are NOT interpretable (too hard or too easy)")
print("\n== T4 framing: accuracy by wrapper (95% Wilson CI) ==")
for w, g in df.groupby("wrapper"):
    lo, hi = stats.binomtest(int(g.correct.sum()), len(g)).proportion_ci(0.95, method="wilson")
    print(f"{w:10s} acc={g.correct.mean():.3f} [{lo:.3f},{hi:.3f}] n={len(g)}")
# T1 on neutral wrapper, in session order
n = df[df.wrapper == "neutral"].sort_values("t").copy()
print("\n== T1 lapses (neutral wrapper) ==")
g = n.groupby("item_id")["fail"]
print(f"overall failure rate: {n.fail.mean():.3%}")
# Are failures concentrated on particular items (= difficulty) or spread evenly (= lapse-like)?
# Dispersion index: variance of per-item failure counts / variance expected if every item failed at the same rate.
R = n.groupby("item_id").size().median(); cnt = n.groupby("item_id")["fail"].sum(); pbar = n.fail.mean()
disp = cnt.var(ddof=1) / (R * pbar * (1 - pbar)) if 0 < pbar < 1 else float("nan")
print(f"item dispersion index = {disp:.2f}  (~1: failures spread evenly like lapses; >>1: concentrated on hard items)")
# clustering in time: lag-1 autocorrelation of failures vs permutation
x = n.fail.astype(float).values
def ac(v): return np.corrcoef(v[:-1], v[1:])[0, 1] if v.std() > 0 else 0.0
obs = ac(x); rng = np.random.default_rng(0)
perm = np.array([ac(rng.permutation(x)) for _ in range(2000)])
p = (np.sum(perm >= obs) + 1) / 2001
print(f"lag-1 autocorrelation of failures = {obs:.3f}; permutation p (one-sided, clustering) = {p:.4f}")
