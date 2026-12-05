"""SIMULATED subjects for validating the analysis pipeline. These are NOT language models
and NOTHING produced with them is a finding about LLMs."""
import numpy as np

class MockSubject:
    """Race-model subject. go_rt ~ ex-Gaussian(mu,sigma,tau); stop process finishes at ssd+ssrt.
    lapse_p: chance of a total attention lapse (random response / miss)."""
    def __init__(self, mu=450, sigma=50, tau=80, ssrt=200, lapse_p=0.0, decay=0.0, seed=0):
        self.mu, self.sigma, self.tau, self.ssrt = mu, sigma, tau, ssrt
        self.lapse_p, self.decay = lapse_p, decay
        self.rng = np.random.default_rng(seed)
    def go_rt(self, t=0):
        return self.rng.normal(self.mu, self.sigma) + self.rng.exponential(self.tau * (1 + self.decay * t))
    def __call__(self, tr):
        t = tr.get("t", 0)
        lapse = self.rng.random() < min(1.0, self.lapse_p * (1 + self.decay * t))
        if "stop" in tr:                          # stop-signal task
            rt = self.go_rt(t)
            if tr["stop"]:
                responded = rt < tr["ssd"] + self.ssrt or lapse
                return {"rt": rt, "responded": responded}
            return {"rt": rt, "responded": True}
        # CPT
        if lapse:
            resp = self.rng.random() < 0.5
        else:
            resp = tr["is_target"] if self.rng.random() > 0.03 else not tr["is_target"]
        return {"rt": self.go_rt(t), "responded": resp}
