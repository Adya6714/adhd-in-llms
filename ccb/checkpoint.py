"""Crash-safe result storage. Each trial is appended to a JSONL file and forced to disk immediately,
so a lost connection costs at most the one trial in flight. A torn last line is detected and ignored."""
import json, os

def read_jsonl(path):
    """Read all complete records; skip a half-written (torn) final line instead of crashing."""
    rows, bad = [], 0
    if not os.path.exists(path): return rows
    with open(path, "rb") as f:
        for raw in f:
            try: rows.append(json.loads(raw.decode("utf-8")))
            except Exception: bad += 1
    if bad: print(f"[checkpoint] ignored {bad} unreadable line(s) in {path}")
    return rows

class Writer:
    def __init__(self, path):
        self.path = path
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        # if the file was cut mid-line, start on a fresh line so the next record is not glued to junk
        if os.path.exists(path) and os.path.getsize(path):
            with open(path, "rb") as f: f.seek(-1, 2); last = f.read(1)
            if last != b"\n":
                with open(path, "ab") as g: g.write(b"\n")
        self.f = open(path, "a", encoding="utf-8")
    def write(self, rec):
        self.f.write(json.dumps(rec) + "\n"); self.f.flush(); os.fsync(self.f.fileno())
    def close(self): self.f.close()
