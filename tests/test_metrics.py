import numpy as np
from ccb.metrics import dprime, exgauss_fit, ssrt_integration, lapse_rate, vigilance_decrement
from ccb.mock_agents import MockSubject
from ccb.tasks import stop_signal_trials, run_staircase

def test_dprime_perfect_vs_chance():
    assert dprime(50, 0, 0, 450) > 3
    assert abs(dprime(25, 25, 225, 225)) < 0.1

def test_exgauss_recovery():
    rng = np.random.default_rng(1)
    x = rng.normal(450, 50, 5000) + rng.exponential(100, 5000)
    f = exgauss_fit(x)
    assert abs(f["tau"] - 100) < 15 and abs(f["mu"] - 450) < 15

def test_ssrt_recovery():
    s = MockSubject(ssrt=200, seed=3)
    out = run_staircase(s, stop_signal_trials(4000, seed=3))
    go = [o["rt"] for o in out if not o["stop"]]
    st = [o for o in out if o["stop"]]
    p = np.mean([o["responded"] for o in st]); m = np.mean([o["ssd"] for o in st])
    assert abs(ssrt_integration(go, p, m) - 200) < 40   # known true value 200

def test_vigilance_decrement_detected():
    c = np.r_[np.ones(100), np.ones(100), np.r_[np.ones(60), np.zeros(40)], np.r_[np.ones(40), np.zeros(60)]]
    acc, slope = vigilance_decrement(c); assert slope < 0

def test_lapse_rate_zero_for_gaussian():
    rng = np.random.default_rng(0); assert lapse_rate(rng.normal(0,1,5000)) < 0.01

def test_checkpoint_survives_torn_line(tmp_path):
    from ccb.checkpoint import Writer, read_jsonl
    p = str(tmp_path / "t.jsonl"); w = Writer(p); w.write({"a": 1}); w.write({"a": 2}); w.close()
    open(p, "a").write('{"a": 3')                    # simulate connection lost mid-write
    w = Writer(p); w.write({"a": 4}); w.close()
    assert [r["a"] for r in read_jsonl(p)] == [1, 2, 4]
