"""solve.py [old] [set=slot:choice].. [room=N] [run=W] [cut=N] [table] [name=TAG]
Rows, pairs of rows, then every set of rows that can still win. After c-frame/solve.py. old = from another start. Slots that lean on each other are one group; its combinations over the start by more than cut are dropped."""
import sys, time, itertools, collections
from price import *; import parts
A = sys.argv[1:]
TIES = {"red": ["datum", "core", "inner"], "order": ["range-datum"], "own": ["own-r"], "loop": ["last"], "left": ["end"], "slot": ["outer"]}      # cost nothing alone; run once with them (old-ties.txt, now-ties.txt)
if "ties" not in A:
    for k, v in TIES.items(): parts.SLOTS[k] = [x for x in parts.SLOTS[k] if x not in v]
get = lambda k, d: next((a[len(k) + 1:] for a in A if a.startswith(k + "=")), d)
SET = dict(a[4:].split(":", 1) for a in A if a.startswith("set=")); old = "old" in A
BASE = {**(parts.TWOA if "twoa" in A else parts.BASE), **SET}; ROOM = float(get("room", 25)); CUT = float(get("cut", 220)); WEIGHT = float(get("run", 1)); TAG = get("name", "old" if old else "now")
GROUP = {"frame": ["frame", "map", "one", "winner", "refund", "slot", "rtag"], "time": ["start", "dl"], "red": ["red", "info", "infov", "ours"], "datum": ["datum", "some", "somev", "eqname"], "sign": ["g", "raw", "signers"], "pay": ["cred", "cname"], "search": ["value", "loop"]}; JOINT = sum(GROUP.values(), []); C = scored("escrow"); T0 = time.time(); cache = {}; N = 0
def cost(ch):
    global N
    s = parts.build(ch)
    if s is None: return None
    if s not in cache: N += 1; cache[s] = price(s, C)
    p = cache[s]; return p and (p[3], p[1])
J = lambda d: 5.5 * d[0] + WEIGHT * d[1]
b0 = cost(BASE); names = list(GROUP) + [k for k in parts.SLOTS if k not in JOINT]; opts = {k: [] for k in names}; one = {}
def put(k, o):
    same = all(BASE[a] == b for a, b in o.items())
    r = b0 if same else cost({**BASE, **o})
    d = r and (r[0] - b0[0], r[1] - b0[1])
    if k in GROUP and not same and (d is None or b0 and J(d) > CUT): return
    if d is None: LOST.append((k, o)); return
    if same: opts[k].insert(0, o)
    else: opts[k].append(o)
    one[k, str(o)] = d
LOST = []; valid = 0
for g, ks in GROUP.items():
    for v in itertools.product(*[parts.SLOTS[k] for k in ks]): put(g, dict(zip(ks, v)))
for k in names[len(GROUP):]:
    for x in parts.SLOTS[k]: put(k, {k: x})
T1 = time.time(); print("frames", dict(collections.Counter({**BASE, **o}["frame"] for o in opts["frame"])), flush=True); label = lambda o: ", ".join(f"{a}={b}" for a, b in o.items() if BASE[a] != b) or "as now"; INF = 1e9
if "table" in A:
    print(f"start {b0[0]} bits, run {b0[1]:.3f}")
    for k in names:
        for o in sorted(opts[k], key=lambda o: J(one[k, str(o)])): d = one[k, str(o)]; print(f"{k:7} {label(o):70} {d[0]:+4d} {d[1]:+9.3f} {J(d):+9.3f}")
base1 = {k: [J(one[k, str(o)]) for o in opts[k]] for k in names}; W = {}
for i, a in enumerate(names):
    for b in names[i + 1:]:
        for x, p in enumerate(opts[a]):
            for y, q in enumerate(opts[b]):
                if x and y:
                    r = cost({**BASE, **p, **q}); w = INF if r is None else J((r[0] - b0[0], r[1] - b0[1])) - base1[a][x] - base1[b][y]
                else: w = 0.0
                W[a, x, b, y] = W[b, y, a, x] = w
T2 = time.time(); low0 = 5.5 * (b0[0] + 1) + 88 + b0[1]; bar = (10173.7811 - low0 if WEIGHT == 1 else 0) + ROOM   # no price is under 5.5 * (bits + 1) + 88 + run
order = sorted(names, key=lambda k: -len(opts[k])); low = {}
for i, a in enumerate(order):
    for b in order[i + 1:]: low[a, b] = min(0.0, min(W[a, x, b, y] for x in range(len(opts[a])) for y in range(len(opts[b]))))
tail = [sum(low[order[i], order[j]] for i in range(n, len(order)) for j in range(i + 1, len(order))) for n in range(len(order) + 1)]
found = []; seen = 0
def go(n, got, ch, acc):
    global seen; seen += 1
    if time.time() - T2 > 150: raise SystemExit(f"{TAG}: NOT COMPLETE after 150 s, {seen} nodes, {len(found)} sets")
    if n == len(order): found.append((got, tuple(ch))); return
    k = order[n]
    for x in range(len(opts[k])):
        if k == "frame" and "floor" not in A and (o := {**BASE, **opts[k][x]})["frame"] == "both" and o["rtag"] == "none": continue          # wrong: a refund's tag isn't proved
        v = got + acc[k][x]
        new = {}; lo = v
        for m in order[n + 1:]: new[m] = l = [acc[m][y] + W[k, x, m, y] for y in range(len(opts[m]))]; lo += min(l)
        if lo + tail[n + 1] <= bar: go(n + 1, v, ch + [x], new)
go(0, 0.0, [], base1); out = {}; err = [0.0]; bad = 0
for g, ch in found:
    c = dict(BASE)
    for k, x in zip(order, ch): c.update(opts[k][x])
    s = parts.build(c); p = s and price(s, C)
    if not p: bad += 1; continue
    err.append(J((p[3] - b0[0], p[1] - b0[1])) - g); lab = [label(opts[k][x]) for k, x in zip(order, ch) if x]
    if s not in out or len(lab) < len(out[s][3]): out[s] = (p[2], p[0], p[1], lab, s)
out = sorted(out.values(), key=lambda r: (r[0], len(r[3])))
print(f"{TAG}: start {price(parts.build(BASE), C)[2]:.3f}; {', '.join(f"{k} {len(opts[k])}" for k in GROUP)} within {CUT:.0f}, {sum(len(opts[k]) for k in names[len(GROUP):])} others, {len(LOST)} fail alone ({'; '.join(label(o) for _, o in LOST)}); {N} programs priced; {len(found)} sets that could come within {ROOM:.0f} of 10,173.78 ({bad} don't build), {seen} nodes; guess off by {min(err):.2f} to {max(err):.2f}; {T1-T0:.1f} + {T2-T1:.1f} + {time.time()-T2:.1f} s")
best = {}
for r in out: best.setdefault(r[1], r)
for b in sorted(best): r = best[b]; print(f"  {b} bits: least run {r[2]:.3f}, {r[0]:.3f} | {'; '.join(r[3]) or 'as now'}")
D = H / "built"; D.mkdir(exist_ok=True)
ties = {}
for r in out: ties.setdefault((r[1], round(r[2], 4)), []).append(r)
out2 = [v[0] + (len(v),) for v in ties.values()]      # programs of the same bits and run are shown once
for i, r in enumerate(out2[:20]): (D / f"{TAG}-{i:02d}.src").write_text(r[4] + "\n"); print(f"{i:2} {r[0]:.3f} {r[1]} {r[2]:.3f} {'; '.join(r[3]) or 'as now'}" + (f"  ({r[5]} alike)" if r[5] > 1 else ""))
print("UNDER 10,173.78" if out and out[0][0] < 10173.781 else "nothing at 10,173.78 or less")
