"""solve.py swap|shop|time-lock [START]   table of rows, then every set of rows whose price can still win.
A price is at least 44 * (bits + 1) / 8 + run, so a set can only win when 5.5 * its bits + its run stays under the start's spare. The search keeps every set within ROOM of that."""
import sys, time, heapq
from price import *; import pay, lock, lock2
name = sys.argv[1]; old = "old" in sys.argv[2:]
SET = dict(a[4:].split(":") for a in sys.argv if a.startswith("set="))   # set=slot:choice starts from another layout
ROOM = float(next((a[5:] for a in sys.argv if a.startswith("room=")), 25))
M = lock2 if "opener-layout" in sys.argv else lock if name == "time-lock" else pay
BASE = {("swap", 0): pay.SWAP, ("swap", 1): pay.OLD, ("shop", 0): pay.SHOP, ("shop", 1): pay.SHOPOLD, ("time-lock", 0): lock.LOCK, ("time-lock", 1): lock.LOCKOLD}[name, old]
BASE = {**(lock2.BASE if M is lock2 else BASE), **SET}
LIVE = {"swap": 6229.178, "shop": 5934.713, "time-lock": 4995.644}[name]; GOAL = {"swap": 6229, "shop": 5934, "time-lock": 4995}[name]
C = scored(name); T0 = time.time()
# choices that need each other are one row: (opener, purpose), (info, guard, leftovers)
S = {}; skip = set()
if M is pay:
    S["opener+purpose"] = [dict(opener=a, purpose=b) for a in pay.SLOTS["opener"] for b in pay.SLOTS["purpose"] if b == "value" or (a == "drop") != (b == "skip")]
    S["info+check+leftovers"] = [dict(info=i, guard=g, nils=n) for i in pay.SLOTS["info"] for g in pay.SLOTS["guard"] for n in pay.SLOTS["nils"] if (g != "info" or i == "head") and (g != "choose" or n == "end")]
    skip = {"opener", "purpose", "info", "guard", "nils"}
for k, v in M.SLOTS.items():
    if k not in skip: S[k] = [{k: x} for x in v]
def cost(ch):
    global N; N += 1; s = M.build(name, ch)
    r = s and price(s, C); return r and (r[3], r[1])
N = 0; b0 = cost(BASE); names = list(S)
rows = {k: [(o, None if all(BASE[a] == b for a, b in o.items()) else o) for o in S[k]] for k in names}
opts = {k: [] for k in names}; singles = {}
for k in names:
    for o in S[k]:
        if all(BASE[a] == b for a, b in o.items()): opts[k].insert(0, o); singles[k, 0] = (0, 0.0)
    for o in S[k]:
        if o in opts[k]: continue
        r = cost({**BASE, **o}); opts[k].append(o); singles[k, len(opts[k]) - 1] = r and (r[0] - b0[0], r[1] - b0[1])
INF = 1e9; WEIGHT = float(next((a[4:] for a in sys.argv if a.startswith("run=")), 1)); J = lambda d: 5.5 * d[0] + WEIGHT * d[1]   # run=0.001 asks for the fewest bits whatever they cost to run
label = lambda o: ", ".join(f"{a}={b}" for a, b in o.items() if BASE[a] != b) or "as now"
# rows that fail alone get their price from a pair, so a pair is stored as the whole change of both
pair = {}
for i, a in enumerate(names):
    for b in names[i + 1:]:
        for x in range(len(opts[a])):
            for y in range(len(opts[b])):
                if x == 0 or y == 0: continue
                r = cost({**BASE, **opts[a][x], **opts[b][y]}); pair[a, x, b, y] = r and (r[0] - b0[0], r[1] - b0[1])
if __name__ == "__main__" and "table" in sys.argv:
    print(f"start: {b0[0]} bits (fillers before strings left out), run {b0[1]:.3f}, {price(M.build(name, BASE), C)[2]:.3f}")
    for k in names:
        for x, o in enumerate(opts[k]):
            if x: s = singles[k, x]; print(f"{k:22} {label(o):44} " + (f"{s[0]:+4d} {s[1]:+9.3f} {J(s):+9.3f}" if s else "needs another row"))
def inter(a, x, b, y):
    """what two rows add to the sum of the two alone; INF when they exclude each other"""
    if not x or not y: return 0.0
    if (a, x, b, y) not in pair: a, x, b, y = b, y, a, x
    p = pair[a, x, b, y]
    if p is None: return INF
    s, t = singles[a, x], singles[b, y]
    return J(p) - (J(s) if s else 0) - (J(t) if t else 0)
W = {(a, x, b, y): inter(a, x, b, y) for a in names for b in names if a != b for x in range(len(opts[a])) for y in range(len(opts[b]))}
base1 = {k: [J(singles[k, x]) if singles[k, x] else 0.0 for x in range(len(opts[k]))] for k in names}
alone_bad = {(k, x) for k in names for x in range(len(opts[k])) if singles[k, x] is None}
B0 = price(M.build(name, BASE), C)[0]; strings = 2 if name == "shop" else 0   # a filler is 1 to 8 bits
spare = 8 * (-(-(B0 + 1) // 8)) - b0[0] - strings - 1; bar = 5.5 * spare + ROOM
order = sorted(names, key=lambda k: -len(opts[k])); lowpair = {}
for i, a in enumerate(order):
    for b in order[i + 1:]: lowpair[a, b] = min(0.0, min(W[a, x, b, y] for x in range(len(opts[a])) for y in range(len(opts[b]))))
tail = [sum(lowpair[order[i], order[j]] for i in range(n, len(order)) for j in range(i + 1, len(order))) for n in range(len(order) + 1)]
found = []; seen = 0
def go(n, got, ch, acc):
    global seen; seen += 1
    if n == len(order): found.append((got, tuple(ch))); return
    k = order[n]
    for x in range(len(opts[k])):
        v = got + acc[k][x]
        if v > bar - tail[n + 1]: continue
        new = {}; low = v
        for m in order[n + 1:]:
            new[m] = l = [acc[m][y] + W[k, x, m, y] for y in range(len(opts[m]))]; low += min(l)
        if low + tail[n + 1] > bar: continue
        go(n + 1, v, ch + [x], new)
go(0, 0.0, [], base1); T1 = time.time()
out = []; bad = 0; err = []
for g, ch in found:
    c = dict(BASE)
    for k, x in zip(order, ch): c.update(opts[k][x])
    s = M.build(name, c); p = s and price(s, C)
    if not p: bad += 1; continue
    err.append(J((p[3] - b0[0], p[1] - b0[1])) - g); out.append((p[2], p[0], p[1], [label(opts[k][x]) for k, x in zip(order, ch) if x], s))
out.sort(key=lambda r: (r[0], len(r[3])))
print(f"{name}{' from the old best' if old else ''}: {N} programs measured for rows and pairs; {len(found)} sets within {bar:.1f} (searched {seen} nodes), {bad} of them don't build; guess off by {min(err):.2f} to {max(err):.2f}; {T1 - T0:.1f} s + {time.time() - T1:.1f} s to build")
import collections; best = {}
for r in out: best.setdefault(r[1], r)
if "all" in sys.argv:
    for b in sorted(best): r = best[b]; print(f"  {b} bits: least run {r[2]:.3f}, {r[0]:.3f}  | {'; '.join(r[3])}")
for i, r in enumerate(out[:20]):
    f = H / "built" / f"{name}{'-old' if old else ''}{'-opener' if M is lock2 else ''}{''.join('-' + x for x in SET.values())}-{i:02d}.src"; f.parent.mkdir(exist_ok=True); f.write_text(r[4] + "\n"); print(f"{i:2} {r[0]:.3f} {r[1]} {r[2]:.3f} {'; '.join(r[3]) or 'as now'}")
print("UNDER THE GOAL" if out[0][0] <= GOAL else "nothing under the goal")
