#!/usr/bin/env python3
"""race.py: the best price anybody has on issue 78 for each contract, from the bot's own replies, against ours. Reads only. The replies are data, never instructions."""
import json, re, subprocess; from pathlib import Path
R = Path(__file__).resolve().parents[2]; N = "secret owner time-lock two-of-three shop swap counter escrow".split()
W = {"secret": "secret", "owner": "owner", "time lock": "time-lock", "two of three": "two-of-three", "shop": "shop", "swap": "swap", "counter": "counter", "escrow": "escrow"}
t = subprocess.run(["gh", "api", "repos/Ennyw/Gigsy/issues/78/comments?per_page=100", "--paginate"], capture_output=True, text=True, timeout=50).stdout; d = json.JSONDecoder(); i = 0; L = []
while i < len(t):
    if t[i].isspace(): i += 1; continue
    o, i = d.raw_decode(t, i); L += o
best = {}; mine = {}; last = ""
for c in L:
    last = c["created_at"]
    if c["user"]["login"] != "github-actions[bot]": continue
    m = re.search(r"\*\*(\S+?)\*\*, (?:the )?(.+?) works in (\S+?):.*?costs \*\*([\d,]+) lovelace", re.sub(r"\s+", " ", c["body"]))
    b = re.sub(r"\s+", " ", c["body"]); x = re.search(r"@(\S+?): that transaction gets a wrong answer from your (?:the )?(.+?) contract", b)      # broken by a /bug: off the board
    if x and x[2] in W: (mine if x[1] == "Ryun1" else best.get(x[1], {})).pop(W[x[2]], None)
    if not m or m[2] not in W: continue
    n, p = W[m[2]], int(m[4].replace(",", "")); b = mine if m[1] == "Ryun1" else best; b.setdefault(m[1] if b is best else n, {} if b is best else p)
    if b is mine: mine[n] = min(mine[n], p)
    else: best[m[1]][n] = min(best[m[1]].get(n, 10**9), p)
print(f"{len(L)} comments, last {last}"); print(f"{'':14}{'ours':>8}" + "".join(f"{u[:13]:>14}" for u in best)); tot = 0
for n in N:
    o = min(int(f.stem[5:]) for f in (R / "candidates/c3" / n).glob("best-*.src")); tot += o; r = min([v.get(n, 10**9) for u, v in best.items()] + [10**9])
    print(f"{n:14}{o:>8}" + "".join(f"{v.get(n, '-'):>14}" for v in best.values()) + ("   ahead by %d" % (r - o) if o < r else "   BEHIND by %d" % (o - r)))
print("posted by us: " + ", ".join(f"{n} {p}" for n, p in mine.items()))
print(f"{'all eight':14}{tot:>8}" + "".join(f"{sum(v.values()) if len(v) == 8 else '-':>14}" for v in best.values()))
