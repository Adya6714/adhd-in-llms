"""Pilot: T1 (lapses; neutral wrapper, repeated) and T4 (framing; 5 wrappers).
Usage: python -m pilot.run_pilot --model mock --out results/raw/mock --items 40 --repeats 10
Writes one JSON line per trial to <out>/trials.jsonl (resumable)."""
import argparse, json, os, random, time
from ccb.adapters import make_backend
from pilot.items import make_items, WRAPPERS, parse

ap = argparse.ArgumentParser()
ap.add_argument("--model", required=True); ap.add_argument("--out", required=True)
ap.add_argument("--items", type=int, default=40); ap.add_argument("--repeats", type=int, default=10)
ap.add_argument("--temperature", type=float, default=0.7); ap.add_argument("--seed", type=int, default=0)
ap.add_argument("--wrappers", default="neutral,important,novel,urgent,filler")
a = ap.parse_args()
os.makedirs(a.out, exist_ok=True); path = os.path.join(a.out, "trials.jsonl")
done = set()
if os.path.exists(path):
    for l in open(path): d = json.loads(l); done.add((d["wrapper"], d["item_id"], d["rep"]))
be = make_backend(a.model); items = make_items(a.items, a.seed)
plan = [(w, it, rep) for w in a.wrappers.split(",") for it in items for rep in range(a.repeats)]
random.Random(a.seed + 1).shuffle(plan)               # session order randomised -> can test clustering in time
with open(path, "a") as f:
    for k, (w, it, rep) in enumerate(plan):
        if (w, it["item_id"], rep) in done: continue
        prompt = WRAPPERS[w].format(q=it["question"]) + (f" [truth={it['truth']}]" if a.model.startswith("mock") else "")
        t0 = time.time(); r = be.generate(prompt, a.temperature, 256, seed=a.seed * 100000 + k)
        got = parse(r["text"])
        f.write(json.dumps({"model": be.name, "t": k, "wrapper": w, "item_id": it["item_id"], "rep": rep,
                            "correct": got == it["truth"], "parsed": got, "n_tokens": r["n_tokens"],
                            "logprob": r["logprob"], "secs": round(time.time() - t0, 3),
                            "temperature": a.temperature, "text": r["text"][:300]}) + "\n")
        if k % 50 == 0: f.flush(); print(k, "/", len(plan), flush=True)
print("done ->", path)
