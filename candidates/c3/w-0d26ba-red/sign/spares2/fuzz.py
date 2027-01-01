"""fuzz.py NAME [N] [SEED]: my own attack on the spares, apart from the two harnesses. Takes transactions the organiser's contract allows and changes one to three things in each, only in ways that keep the ledger's shape
(outputs, inputs, redeemers, signers, values, datums, own redeemer, times). NAME: skelA g-maker X1 best-6118 best-7905. Then every one-node change of the program against the same transactions, as a test of the test. Leaves NAME-fuzz.txt for ../sc.mjs."""
import sys, json, random, collections, re, time
from pathlib import Path
O = Path(__file__).resolve().parent; T = O.parents[2]; R = T.parents[1]; sys.path[:0] = [str(R / 'lab/r2'), str(R / 'lab')]
import engine, tohex, uplc; from engine import D, cbor, uncbor, Program, units
n = sys.argv[1]; N = int(sys.argv[2]) if len(sys.argv) > 2 else 30000; rnd = random.Random(f'{n} {sys.argv[3] if len(sys.argv) > 3 else "a"}')
kind, cases = {'skelA': ('escrow', None), 'g-maker': ('swap', 'swap'), 'X1': ('counter', 'counter'), 'best-6118': ('shop', 'shop'), 'best-7905': ('counter', 'counter')}[n]
C = lambda t, *f: D('C', (t, list(f))); I = lambda x: D('I', x); B = lambda b: D('B', b); L = lambda l: D('L', list(l)); M = lambda l: D('M', list(l)); NO = C(1)
H = T / kind / 'ours.hex'; src = (O / f'{n}.src').read_text(); hx = tohex.tohex(src); th, us = Program(H), None; (O / f'{n}.hex').write_text(hx); us = Program(O / f'{n}.hex')
def ans(p, c):
    try: r = engine.run(p.f, c)
    except engine.Over: return -1
    return r
if cases: S = [l.split(' ')[2] for l in (O / cases / 'cases.txt').read_text().split('\n') if l.split(' ')[1:2] == ['1']]
else:
    S = [l for l in (O / 'escrow/ctx.txt').read_text().split('\n')[1:]]; rnd.shuffle(S); S = [l for l in S[:30000] if ans(th, uncbor(bytes.fromhex(l))) is not None]
def legal(c):
    """a spend, with a closed start time and ordinary addresses: the escrow corpus also holds contexts no ledger makes"""
    tx = c.v[1][0].v[1]; good = lambda a: a.k == 'C' and a.v[0] == 0 and len(a.v[1]) == 2 and a.v[1][0].k == 'C' and a.v[1][0].v[0] < 2 and len(a.v[1][0].v[1]) == 1 and a.v[1][0].v[1][0].k == 'B' and len(a.v[1][0].v[1][0].v) == 28
    return c.v[1][2].v[0] == 1 and tx[7].v[1][0].v[1][1] == C(1) and tx[7].v[1][0].v[1][0].v[0] < 2 and all(o.v[0] == 0 and len(o.v[1]) == 4 and good(o.v[1][0]) for o in tx[2].v) and all(good(i.v[1][1].v[1][0]) for i in tx[0].v)
if not cases: S = [x for x in S if legal(uncbor(bytes.fromhex(x)))]
S = [x for x in S if len(x) < 12000]; print(n, 'starts from', len(S), 'allowed transactions'); rnd.shuffle(S)
big = [0, 1, -1, 23, 24, 255, 256, 2**31, 2**32, 2**63 - 1, 2**63, 2**64, -2**64, 2**70]; cl = lambda d: uncbor(cbor(d)); h = lambda k: bytes([k]) * 28; X = lambda k, i=0: C(0, B(bytes([k]) * 32), I(i))
def addrs(tx): return [o.v[1][0] for o in tx[2].v] + [i.v[1][1].v[1][0] for i in tx[0].v] or [C(0, C(0, B(h(1))), NO)]
def tweak_addr(a, tx):
    k = rnd.randrange(6); a = cl(a); c = a.v[1][0]
    if k == 0: return C(0, C(1 - c.v[0], *c.v[1]), a.v[1][1])
    if k == 1: return C(0, c, NO)
    if k == 2: return C(0, c, C(0, C(0, C(rnd.randrange(2), B(rnd.choice((h(9), c.v[1][0].v)))))))
    if k == 3: b = bytearray(c.v[1][0].v); b[rnd.randrange(28)] ^= 1; return C(0, C(c.v[0], B(bytes(b))), a.v[1][1])
    if k == 4: return C(0, c, C(0, C(1, I(5), I(1), I(rnd.randrange(2)))))
    return rnd.choice(addrs(tx))
def tweak_val(v):
    v = cl(v); k = rnd.randrange(5); m = v.v; i = rnd.randrange(len(m)); pol, t = m[i]; e = t.v
    if k < 2: j = rnd.randrange(len(e)); e[j] = (e[j][0], I(max(1, e[j][1].v + rnd.choice((-1, 1, 1000, -1000, 2**32)))))
    elif k == 2 and len(m) > 1: del m[rnd.randrange(1, len(m))]
    elif k == 3: m[1:] = sorted([x for x in m[1:] if x[0].v != h(0x44)] + [(B(h(0x44)), M([(B(b''), I(rnd.choice((1, 7, 2**62))))]))], key=lambda x: x[0].v)
    elif len(e) > 1: del e[rnd.randrange(len(e))]
    return M(m)
def rdatum(d): return rnd.choice([C(0), C(1, B(h(1) + b'1234')), C(2, d), C(2, NO), C(2, C(0)), C(2, I(rnd.choice(big)))] + ([C(2, I(d.v + rnd.choice((-2, -1, 0, 1, 1, 1, 2))))] * 4 if d.k == 'I' else []))
def purposes(): return rnd.choice([(C(1, X(rnd.choice((1, 250)), rnd.randrange(3))), rnd.choice((C(1), I(0), C(0)))), (C(0, B(h(rnd.randrange(256)))), I(0)), (C(2, C(1, B(h(3)))), C(1)), (C(3, I(0), C(1, C(1, B(h(3))), NO)), L([])), (C(4, C(1, C(1, B(h(3))))), I(1)), (C(5, I(0), C(0, I(1), C(0, C(0, B(h(1))), NO), C(6))), I(1))])
def change(c):
    c = cl(c); tx = c.v[1][0].v[1]; info = c.v[1][2].v[1]; own = info[0]; d = info[1].v[1][0]; outs, ins, reds, sig = tx[2].v, tx[0].v, tx[9].v, tx[8].v; mine = next(i for i in ins if i.v[1][0] == own).v[1][1].v[1]; red = c.v[1][1]; w = []
    for _ in range(rnd.choice((1, 1, 1, 2, 2, 3))):
        k = rnd.choice('oooooooooovvvvaaaddsrrrriigggtttpp'); w.append(k)
        if k == 'o':
            j = rnd.randrange(6)
            if j == 0 and outs: del outs[rnd.randrange(len(outs))]
            elif j == 1 and outs: outs.insert(rnd.randrange(len(outs) + 1), cl(rnd.choice(outs)))
            elif j == 2: rnd.shuffle(outs)
            elif j == 3: outs.insert(rnd.randrange(len(outs) + 1), C(0, rnd.choice(addrs(tx)), rnd.choice((cl(mine[1]), tweak_val(mine[1]))), rdatum(d), rnd.choice((NO, NO, C(0, B(h(5)))))))
            elif outs: o = rnd.choice(outs).v[1]; f = rnd.randrange(4); o[f] = [lambda: tweak_addr(o[0], tx), lambda: tweak_val(o[1]), lambda: rdatum(d), lambda: rnd.choice((NO, C(0, B(h(5)))))][f]()
        elif k == 'v' and outs: a, b = rnd.choice(outs).v[1], rnd.choice([o.v[1] for o in outs] + [mine]); a[1] = cl(b[1])
        elif k == 'a' and outs: a, b = rnd.choice(outs).v[1], rnd.choice([o.v[1] for o in outs] + [mine]); a[0] = cl(b[0])
        elif k == 'd' and outs: rnd.choice(outs).v[1][2] = rdatum(d)
        elif k == 's': j = rnd.randrange(3); mine[1] = tweak_val(mine[1]) if j == 0 else mine[1]; mine[3] = C(0, B(h(5))) if j == 1 else mine[3]; mine[0] = C(0, mine[0].v[1][0], rnd.choice((NO, C(0, C(0, C(0, B(h(9)))))))) if j == 2 else mine[0]
        elif k == 'r':
            if rnd.random() < .7: e = purposes(); reds[:] = [x for x in reds if x[0] != e[0]]; reds.insert(rnd.randrange(len(reds) + 1), e)
            else: reds[:] = [x for x in reds if x[0] == C(1, own)]
        elif k == 'i':
            if rnd.random() < .5: e = X(rnd.choice((0, 2, 251)), rnd.randrange(3)); ins[:] = sorted([x for x in ins if x.v[1][0] != e] + [C(0, e, C(0, tweak_addr(mine[0], tx), rnd.choice((tweak_val(mine[1]), mine[1])), rdatum(d), NO))], key=lambda x: (x.v[1][0].v[1][0].v, x.v[1][0].v[1][1].v))
            else: ins[:] = [x for x in ins if x.v[1][0] == own or rnd.random() < .5]
        elif k == 'g': b = sorted({x.v for x in sig if rnd.random() < .7} | ({h(rnd.randrange(256))} if rnd.random() < .5 else set()) | ({a.v[1][0].v[1][0].v for a in addrs(tx)[:1]} if rnd.random() < .3 else set())); sig[:] = [B(x) for x in b]
        elif k == 't':
            x = rnd.choice([d.v[1][1].v + rnd.choice((-1, 0, 1)) if kind == 'escrow' else 5, None, 10**12]); tx[7] = C(0, C(0, C(0) if x is None or x < 0 else C(1, I(x)), C(1)), rnd.choice((C(0, C(2), C(1)), C(0, C(1, I(10**15)), C(0)))))
        elif k == 'p':
            j = rnd.randrange(4 if kind == 'escrow' else 5); f = red.v[1] if red.k == 'C' else []
            if j == 0: red = rnd.choice((C(0), C(1), C(2), I(0), I(1), C(0, rnd.choice(addrs(tx))), C(1, rnd.choice(addrs(tx))), C(2, rnd.choice(addrs(tx))), C(0, rnd.choice(addrs(tx)), C(0)), L([]), d, own))
            elif j == 1 and f: red = C(red.v[0], *f, rnd.choice((C(0), NO, I(0), d)))
            elif j == 2 and f and kind == 'escrow': red = C(red.v[0], tweak_addr(f[0], tx) if f[0].k == 'C' and len(f[0].v[1]) == 2 else f[0])
            elif d.k == 'C':
                for i, x in enumerate(d.v[1]):
                    if rnd.random() < .6: d.v[1][i] = I(rnd.choice((x.v - 1, x.v + 1, rnd.choice(big)))) if x.k == 'I' else tweak_addr(x, tx) if x.k == 'C' else B(rnd.choice((x.v, h(0x44)) if len(x.v) == 28 else (b'', x.v + b'\0', b'tok')))
            else: d = I(rnd.choice((d.v - 1, d.v + 1, rnd.choice(big))))
    info[1] = C(0, d)
    if mine[2].v[0] == 2: mine[2] = C(2, d)
    reds[:] = [(x, red if x == C(1, own) else y) for x, y in reds]; return C(0, C(0, *tx), red, c.v[1][2]), ''.join(sorted(set(w)))
t0 = time.time(); seen = set(); K = []; diff = collections.Counter(); opens = dear = 0; worst = [0, 0]; crash = 0
for i in range(N):
    try: c, w = change(uncbor(bytes.fromhex(S[i % len(S)])))
    except (IndexError, StopIteration, AttributeError, ValueError): crash += 1; continue
    k = cbor(c); c = uncbor(k)      # rebuilt: a Data value keeps its comparison key from when it was made, and change() edits in place
    if k in seen: continue
    seen.add(k); a, b = ans(th, c), ans(us, c); y = a not in (None, -1); opens += y
    if y != (b not in (None, -1)):
        diff[w, y] += 1
        if sum(diff.values()) < 6: print('DIFFERENT', w, 'theirs', a, 'ours', b, k.hex()[:3000])
    elif y: q = [units(b)[j] / units(a)[j] for j in (0, 1)]; dear += max(q) > 1; worst = [max(*z) for z in zip(worst, q)]
    K.append((c, y, k))
print(f'{len(K)} different transactions, {opens} allowed by theirs, differences {dict(diff)}, {crash} changes not made; dearer than theirs in {dear}, worst ratio mem {worst[0]:.2f} cpu {worst[1]:.2f}; {time.time() - t0:.0f}s', flush=True)
F = K if len(K) <= 12000 else rnd.sample(K, 12000); (O / f'{n}-fuzz.txt').write_text('\n'.join([json.dumps([H.read_text().strip(), hx])] + [k.hex() for _, _, k in F])); (O / f'{n}-fuzz.want').write_text(''.join('01'[y] for _, y, _ in F))
# ---------- one-node changes, made by the escrow harness's own vary()
E = (T / 'w-0d26ba-red/escrow/mutants.py').read_text(); i = E.index('term = uplc'); exec(E[i:E.index('t0 = time')].replace('TARGET.read_text()', 'src'))
def program(m): p = Program.__new__(Program); p.term = m; p.f = engine.comp(m); return p
good = [c for c, y, _ in K if y][:40]; K2 = [(c, y) for c, y, _ in K[:9000]]; done = set(); tot = triv = 0; left = []; front = []
for name, m in vary(term, 0):
    if repr(m) in done: continue
    done.add(repr(m))
    try: p = program(m); ok = any(ans(p, g) not in (None, -1) for g in good)
    except Exception: triv += 1; continue
    tot += 1
    if not ok: triv += 1; continue
    def bad(c, y):
        try: return (ans(p, c) not in (None, -1)) != y
        except Exception: return y
    hit = next((j for j in front if bad(*K2[j])), None)
    if hit is None: hit = next((j for j in range(len(K2)) if bad(*K2[j])), None)
    if hit is None: left.append((name, m)); continue
    if hit in front: front.remove(hit)
    front.insert(0, hit); front = front[:50]
print(f'{tot} one-node changes: {triv} open none of 40 allowed transactions, {tot - triv - len(left)} caught, {len(left)} not told apart; {time.time() - t0:.0f}s')
import difflib; a = uplc.text(term).split()
for name, m in left:
    b = uplc.text(m).split(); print('  same?', name, *[' '.join(a[max(0, p - 2):q + 2]) + '  =>  ' + ' '.join(b[max(0, r - 2):s + 2]) for o, p, q, r, s in difflib.SequenceMatcher(None, a, b, False).get_opcodes() if o != 'equal'][:3])
