"""mismatch.py NAME: where scalus and engine.py answer differently on NAME-fuzz.txt, and what those contexts have in common."""
import sys, json, collections; from pathlib import Path
O = Path(__file__).resolve().parent; sys.path[:0] = [str(O.parents[4] / 'lab/r2'), str(O.parents[4] / 'lab')]; import engine; from engine import uncbor, cbor
n = sys.argv[1]; r = [json.loads(x) for x in open(O / f'{n}-fuzz.sc')]; w = open(O / f'{n}-fuzz.want').read(); K = open(O / f'{n}-fuzz.txt').read().split('\n')[1:]; assert len(r) == len(w) == len(K), (len(r), len(w), len(K))
print(n, len(r), 'on scalus, allowed', sum(x[0][0] for x in r), '| theirs and ours differ', sum(x[0][0] != x[1][0] for x in r), '| engine differs', sum(x[0][0] != int(y) for x, y in zip(r, w)))
c = collections.Counter(); show = 0
for x, y, k in zip(r, w, K):
    if x[0][0] == int(y): continue
    d = uncbor(bytes.fromhex(k)); tx = d.v[1][0].v[1]; own = d.v[1][2].v[1][0]; me = next(i for i in tx[0].v if i.v[1][0] == own); _ = 0
    c[f"scalus {x[0][0]} engine {y}; own datum bits {d.v[1][2].v[1][1].v[1][0].v.bit_length() if d.v[1][2].v[1][1].v[1][0].k == 'I' else '-'}"] += 1
    if show < 2: show += 1; print(repr(d)[:1800])
print({k: v for k, v in c.items() if v})
