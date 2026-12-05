"""Scoring metrics. Pure functions, no model calls."""
import numpy as np
from scipy import stats, optimize

def dprime(hits, misses, fas, crs):
    """Signal-detection sensitivity d'. Log-linear correction (+0.5/+1) avoids infinities."""
    hr = (hits + 0.5) / (hits + misses + 1)
    far = (fas + 0.5) / (fas + crs + 1)
    return stats.norm.ppf(hr) - stats.norm.ppf(far)

def ssrt_integration(go_rts, p_respond_given_stop, mean_ssd):
    """Stop-signal reaction time, integration method (Verbruggen et al. 2019 consensus).
    SSRT = the go-RT quantile at p(respond|stop) minus mean stop-signal delay."""
    go = np.sort(np.asarray(go_rts, float))
    q = np.quantile(go, min(max(p_respond_given_stop, 0.0), 1.0))
    return q - mean_ssd

def exgauss_fit(x):
    """Fit ex-Gaussian (Gaussian + exponential tail) by max likelihood.
    Returns dict mu, sigma, tau. tau = size of the slow tail (the 'lapse' part)."""
    x = np.asarray(x, float)
    K0, loc0, sc0 = stats.exponnorm.fit(x)  # scipy param: K=tau/sigma
    K, loc, sc = K0, loc0, sc0
    return {"mu": loc, "sigma": sc, "tau": K * sc, "K": K}

def lapse_rate(x, k=3.0):
    """Share of trials beyond median + k*MAD-scaled sigma (robust 'catastrophic lapse' count)."""
    x = np.asarray(x, float)
    med = np.median(x)
    mad = 1.4826 * np.median(np.abs(x - med))
    return float(np.mean(x > med + k * mad))

def vigilance_decrement(correct, n_bins=4):
    """Accuracy per time bin and linear slope across bins (negative slope = decrement)."""
    c = np.asarray(correct, float)
    bins = np.array_split(c, n_bins)
    acc = np.array([b.mean() for b in bins])
    slope = stats.linregress(np.arange(n_bins), acc).slope
    return acc, slope
