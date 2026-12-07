"""Pilot: T1 (lapses; neutral wrapper, repeated) and T4 (framing; 5 wrappers).
Usage: python -m pilot.run_pilot --model mock --out results/raw/mock --items 40 --repeats 10
Writes one JSON line per trial to <out>/trials.jsonl (resumable)."""
import argparse, json, os, random, time
from ccb.adapters import make_backend
from ccb.checkpoint import read_jsonl, Writer
from pilot.items import make_items, WRAPPERS, parse

ap = argparse.ArgumentParser()
ap.add_argument("--model", required=True); ap.add_argument("--out", required=True)
ap.add_argument("--items", type=int, default=40); ap.add_argument("--repeats", type=int, default=10)
ap.add_argument("--temperature", type=float, default=0.7); ap.add_argument("--seed", type=int, default=0)
ap.add_argument("--max_tokens", type=int, default=400)
ap.add_argument("--wrappers", default="neutral,important,novel,urgent,filler")
a = ap.parse_args()
os.makedirs(a.out, exist_ok=True); path = os.path.join(a.out, "trials.jsonl")
if os.path.exists(os.path.join(a.out, "DONE")):
    print("already complete:", a.out); raise SystemExit(0)
done = {(d["wrapper"], d["item_id"], d["rep"]) for d in read_jsonl(path)}
json.dump(vars(a), open(os.path.join(a.out, "config.json"), "w"), indent=1)
print(f"resuming: {len(done)} trials already saved")
be = make_backend(a.model); items = make_items(a.items, a.seed)
plan = [(w, it, rep) for w in a.wrappers.split(",") for it in items for rep in range(a.repeats)]
random.Random(a.seed + 1).shuffle(plan)               # session order randomised -> can test clustering in time
w_ = Writer(path); todo = [x for x in plan if (x[0], x[1]["item_id"], x[2]) not in done]
for n_, (w, it, rep) in enumerate(todo):
    k = plan.index((w, it, rep))                       # fixed position in session order, same on every resume
    prompt = WRAPPERS[w].format(q=it["question"]) + (f" [truth={it['truth']}]" if a.model.startswith("mock") else "")
    t0 = time.time(); r = be.generate(prompt, a.temperature, a.max_tokens, seed=a.seed * 100000 + k)
    got, pmode = parse(r["text"], return_mode=True)
    w_.write({"model": be.name, "t": k, "wrapper": w, "item_id": it["item_id"], "rep": rep,
              "correct": got == it["truth"], "parsed": got, "parse_mode": pmode, "truth": it["truth"], "n_tokens": r["n_tokens"],
              "logprob": r["logprob"], "secs": round(time.time() - t0, 3),
              "temperature": a.temperature, "text": r["text"]})
    if n_ % 25 == 0: print(f"{len(done) + n_ + 1}/{len(plan)}", flush=True)
w_.close(); open(os.path.join(a.out, "DONE"), "w").write("ok")
print("done ->", path)
