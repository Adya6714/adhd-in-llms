"""Task generators (model-agnostic). A 'subject' is any callable taking a trial dict and
returning a dict. Real LLM adapters will be added; mock subjects live in mock_agents.py."""
import numpy as np

def cpt_stream(n_trials=600, p_target=0.1, seed=0):
    """Continuous Performance Test: digit stream, respond only to target rule 'digit 7 after a 3'."""
    rng = np.random.default_rng(seed)
    digits = rng.integers(0, 10, n_trials)
    # plant targets
    for i in rng.choice(np.arange(1, n_trials), int(p_target * n_trials), replace=False):
        digits[i - 1], digits[i] = 3, 7
    is_target = np.array([i > 0 and digits[i - 1] == 3 and digits[i] == 7 for i in range(n_trials)])
    return [{"t": i, "digit": int(digits[i]), "prev": int(digits[i-1]) if i else None,
             "is_target": bool(is_target[i])} for i in range(n_trials)]

def stop_signal_trials(n_trials=400, p_stop=0.25, seed=0):
    """Go trials (respond) and stop trials (withhold). SSD is adapted by a staircase at run time."""
    rng = np.random.default_rng(seed)
    return [{"t": i, "stop": bool(rng.random() < p_stop)} for i in range(n_trials)]

def run_staircase(subject, trials, ssd0=250.0, step=50.0, lo=0.0, hi=1000.0):
    """1-up/1-down staircase on stop-signal delay -> converges on p(respond|stop) ~ .5."""
    ssd, out = ssd0, []
    for tr in trials:
        r = subject({**tr, "ssd": ssd if tr["stop"] else None})
        rec = {**tr, "rt": r["rt"], "responded": r["responded"], "ssd": ssd if tr["stop"] else None}
        if tr["stop"]:
            ssd = min(hi, ssd + step) if not r["responded"] else max(lo, ssd - step)
        out.append(rec)
    return out
