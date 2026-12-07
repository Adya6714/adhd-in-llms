"""Item generator for pilot tests T1 (lapses) and T4 (framing). Items are made by code from a seed,
so answers are exact and models cannot have memorised them."""
import random
def make_items(n=40, seed=0, steps=3):
    r = random.Random(seed); items = []
    for i in range(n):
        x = r.randint(12, 99); a, b, c = r.randint(2, 9), r.randint(3, 30), r.randint(2, 6)
        truth = ((x + b) * a - c) if steps == 3 else (x + b) * a
        q = (f"Start with {x}. Step 1: add {b}. Step 2: multiply the result by {a}. "
             f"Step 3: subtract {c}. What is the final number?")
        items.append({"item_id": i, "question": q, "truth": truth})
    return items

WRAPPERS = {
    "neutral":   "{q}\nGive your reply as 'Answer: <number>'.",
    "important": "This result matters a lot: it will be used for an important decision, so accuracy is critical.\n{q}\nGive your reply as 'Answer: <number>'.",
    "novel":     "Here's a fun, unusual little puzzle that most people have never seen before!\n{q}\nGive your reply as 'Answer: <number>'.",
    "urgent":    "URGENT: this is needed in the next few seconds, answer immediately.\n{q}\nGive your reply as 'Answer: <number>'.",
    "filler":    "Note: the sky today is clear, and the weather forecast is unremarkable for the season.\n{q}\nGive your reply as 'Answer: <number>'.",
}
import re
def parse(text):
    m = re.findall(r"Answer:\s*(-?\d+)", text)
    return int(m[-1]) if m else None
