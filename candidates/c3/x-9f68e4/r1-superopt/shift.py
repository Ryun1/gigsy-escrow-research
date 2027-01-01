"""shift.py START.src LOG..: how each escrow find in the logs lies around its Data constant: bits before it, padding wasted, bits after it. Lists the ones that waste less than the start or that split the bits otherwise."""
import re, sys
from pathlib import Path
D = Path(__file__).resolve(); sys.path[:0] = [str(D.parents[4] / 'lab'), str(D.parents[2] / 'x-f4d10f/law')]
import uplc, waste
def lie(src):
    t = uplc.parse(src); o = []; n = waste.walk(t, 24, o); at = [None]
    def go(t, a):
        if t[0] == 'con' and t[1] in ('data', 'bytes') and at[0] is None: at[0] = a + 10
        if t[0] in ('lam', 'force', 'delay'): return go(t[1], a + 4)
        if t[0] == 'app': return go(t[2], go(t[1], a + 4))
        if t[0] in ('case', 'constr'):
            a = go(t[1], a + 4) if t[0] == 'case' else a + 4 + uplc.varint(t[1])
            for b in t[2]: a = go(b, a + 1)
            return a + 1
        return uplc.bits(t, a)
    go(t, 24); return n, at[0] and at[0] % 8, sum(o), at[0] and n - at[0]
s0 = lie(Path(sys.argv[1]).read_text()); print('start: bits', s0[0], '| before the constant, mod 8:', s0[1], '| padding', s0[2], '| from the constant on', s0[3])
seen = {}
for f in sys.argv[2:]:
    for l in open(f):
        m = re.match(r'  (?:BEST|find) ([\d.]+) (\d+) bits.*? s: (.*)', l)
        if m: seen.setdefault(m[3], float(m[1]))
r = sorted({(p, *lie(t)) for t, p in seen.items()})
print(len(seen), 'programs,', len(r), 'kinds'); [print(' ', *x, '<- lies otherwise' if x[2:] != s0[1:] else '') for x in r[:40]]
