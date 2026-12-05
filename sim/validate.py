"""Simulation studies for the analysis pipeline. SIMULATED DATA ONLY -- no LLM results.
Q1: how many trials per model to estimate the slow-tail (tau) reliably?
Q2: with N models (units), can factor analysis recover a 2-factor structure?"""
import numpy as np, json
from sklearn.decomposition import FactorAnalysis
from ccb.metrics import exgauss_fit
rng = np.random.default_rng(2026)

# ---- Q1: tau recovery vs trials
res1 = {}
for n in [50, 100, 200, 500, 1000, 2000]:
    est = []
    for _ in range(200):
        x = rng.normal(450, 50, n) + rng.exponential(80, n)
        try: est.append(exgauss_fit(x)["tau"])
        except Exception: pass
    est = np.array(est)
    res1[n] = {"mean_tau": float(est.mean()), "sd_tau": float(est.std()), "rel_err_%": float(100*est.std()/80)}
print("Q1 tau recovery (true tau=80)"); [print(n, {k: round(v,1) for k,v in r.items()}) for n, r in res1.items()]

# ---- Q2: factor recovery vs number of units
def make(N, p=8, load=0.7, corr=0.3):
    L = np.zeros((p, 2)); L[:p//2, 0] = load; L[p//2:, 1] = load
    F = rng.multivariate_normal([0,0], [[1,corr],[corr,1]], N)
    E = rng.normal(0, np.sqrt(1-load**2), (N, p))
    return F @ L.T + E, L
def parallel_k(X, n_sim=50):
    ev = np.sort(np.linalg.eigvalsh(np.corrcoef(X.T)))[::-1]
    sims = np.array([np.sort(np.linalg.eigvalsh(np.corrcoef(rng.normal(size=X.shape).T)))[::-1] for _ in range(n_sim)])
    return int(np.sum(ev > np.quantile(sims, 0.95, axis=0)))
res2 = {}
for N in [12, 20, 30, 50, 100, 200, 500]:
    hit = 0; reps = 200
    for _ in range(reps):
        X, L = make(N)
        hit += parallel_k(X, 30) == 2
    res2[N] = hit / reps
print("Q2 P(parallel analysis finds exactly 2 factors) vs N units"); print(res2)
json.dump({"tau_recovery": res1, "factor_recovery": res2, "note": "simulated"}, open("results/sim_validation.json", "w"), indent=1)

import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
ax[0].plot(list(res1), [r["rel_err_%"] for r in res1.values()], "o-"); ax[0].set_xscale("log")
ax[0].set(xlabel="trials per model", ylabel="error in measuring slow tail (% of true)", title="Q1: trials needed"); ax[0].axhline(15, ls=":", c="gray")
ax[1].plot(list(res2), list(res2.values()), "o-"); ax[1].axhline(0.8, ls=":", c="gray"); ax[1].set_xscale("log")
ax[1].set(xlabel="independent units (e.g. models)", ylabel="P(find the true 2 factors)", title="Q2: units needed")
plt.tight_layout(); plt.savefig("results/sim_validation.png", dpi=150)
