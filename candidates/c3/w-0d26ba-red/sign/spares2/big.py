"""big.py: does scalus's own decoder cope with integers past 64 bits? Splits NAME-fuzz.txt by the sizes of the integers in each context."""
import sys, json, re, collections; from pathlib import Path
O = Path(__file__).resolve().parent; sys.path[:0] = [str(O.parents[4] / 'lab/r2'), str(O.parents[4] / 'lab')]; from engine import uncbor
def ints(d):
    if d.k == 'I': yield d.v
    elif d.k == 'M':
        for a, b in d.v: yield from ints(a); yield from ints(b)
    elif d.k != 'B':
        for x in d.v[1] if d.k == 'C' else d.v: yield from ints(x)
n = sys.argv[1]; r = [json.loads(x) for x in open(O / f'{n}-fuzz.sc')]; w = open(O / f'{n}-fuzz.want').read(); K = open(O / f'{n}-fuzz.txt').read().split('\n')[1:]; c = collections.Counter()
for x, y, k in zip(r, w, K):
    s = {v for v in ints(uncbor(bytes.fromhex(k))) if not -2**64 <= v < 2**64}; c['past 64 bits' if s else 'all within 64 bits', 'positive' if s and min(s) > 0 else 'negative' if s and max(s) < 0 else '', 'engine', y, 'scalus', x[0][0]] += 1
for k, v in sorted(c.items()): print(*k, v)
