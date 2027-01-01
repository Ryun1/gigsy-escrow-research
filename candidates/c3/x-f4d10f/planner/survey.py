"""survey.py: the cheapest programs in every folder of candidates/c3 (UNSAFE ones apart), by our own price. Not checked for exactness."""
import re, meas
from pathlib import Path
C = meas.R / "candidates/c3"; al = {'own': 'owner', 'owner': 'owner', 'tl': 'time-lock', 'two': 'two-of-three', 'cnt': 'counter', 'counter': 'counter', 'shop': 'shop', 'swap': 'swap', 'secret': 'secret', 'esc': 'escrow', 'e': 'escrow'}
seen = {n: {} for n in meas.NAMES}
for f in C.rglob("*.src"):
    if "UNSAFE" in f.name or f.name == "ours.src": continue
    rel = f.relative_to(C).parts
    if rel[0] in seen: ns = [rel[0]]
    elif rel[0] == "x-f4d10f": ns = [n for k, n in al.items() if re.match(k + r"(?![a-z]{3})", f.stem)] or meas.NAMES
    else: continue
    for n in ns:
        try: s = meas.score(n, f.read_text())
        except Exception: continue
        if s: seen[n].setdefault(s['award'], []).append((s['bits'], round(s['steps'], 1), "/".join(rel)))
for n, d in seen.items():
    print(n)
    for a in sorted(d)[:4]: print("  ", a, d[a][:3])
