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
    "neutral":   "{q}\nWork it out step by step, briefly, then finish with a final line exactly like 'Answer: 123' (use your own number).",
    "important": "This result matters a lot: it will be used for an important decision, so accuracy is critical.\n{q}\nWork it out step by step, briefly, then finish with a final line exactly like 'Answer: 123' (use your own number).",
    "novel":     "Here's a fun, unusual little puzzle that most people have never seen before!\n{q}\nWork it out step by step, briefly, then finish with a final line exactly like 'Answer: 123' (use your own number).",
    "urgent":    "URGENT: this is needed in the next few seconds, answer immediately.\n{q}\nWork it out step by step, briefly, then finish with a final line exactly like 'Answer: 123' (use your own number).",
    "filler":    "Note: the sky today is clear, and the weather forecast is unremarkable for the season.\n{q}\nWork it out step by step, briefly, then finish with a final line exactly like 'Answer: 123' (use your own number).",
}
import re
_NUM = r"-?\d[\d,]*"
def parse(text, return_mode=False):
    """Extract the model's final integer. Tolerant of markdown (**), $, commas, 'is', colon variants.
    Mode 'answer' = number after the last 'Answer'; 'fallback' = last number anywhere; None = nothing found."""
    t = (text or "").replace("*", "").replace("$", "").replace("\\", "")
    m = re.findall(r"answer\s*(?:is)?\s*[:=]?\s*(" + _NUM + ")", t, flags=re.I)
    if m: out, mode = int(m[-1].replace(",", "")), "answer"
    else:
        n = re.findall(_NUM, t)
        out, mode = (int(n[-1].replace(",", "")), "fallback") if n else (None, None)
    return (out, mode) if return_mode else out
