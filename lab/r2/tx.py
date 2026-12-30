"""Transactions as a Plutus V3 script sees them, built for any contract a config describes."""
from functools import lru_cache
from engine import D
ADA = 1_000_000; HOUR = 3_600_000; DEADLINE = 1_800_000_000_000 + 48 * HOUR
OWN, OTHER = 0x5c, 0x5d                       # script hashes: the contract under test, and somebody else's contract
WHO = dict(poster=1, builder=2, thief=3)      # key hashes: the byte repeated 28 times
@lru_cache(4096)
def I(n): return D("I", n)
@lru_cache(4096)
def B(b): return D("B", b)
def C(i, *f): return D("C", (i, list(f)))
def L(*x): return D("L", list(x))
def M(*x): return D("M", list(x))
@lru_cache(None)
def h28(c): return B(bytes([c]) * 28)
@lru_cache(None)
def key(c): return C(0, h28(c))
@lru_cache(None)
def scr(c): return C(1, h28(c))
NONE = C(1); UNIT0 = C(0)
STAKES = dict(none=NONE, key=C(0, C(0, key(0x33))), script=C(0, C(0, scr(9))), pointer=C(0, C(1, I(5), I(6), I(7))))
@lru_cache(None)
def addr(who):
    """'poster' has a staking half, 'poster*' has none; contract, staked (the contract with a staking half), other (another contract)"""
    if who == "contract": return C(0, scr(OWN), NONE)
    if who == "staked": return C(0, scr(OWN), STAKES["key"])
    if who == "other": return C(0, scr(OTHER), NONE)
    k = WHO[who.rstrip("*")]; return C(0, key(k), NONE if who.endswith("*") else C(0, C(0, key(k + 16))))
def to_addr(w): return addr(w) if isinstance(w, str) else w
@lru_cache(8192)
def value(ada, toks=()):
    """toks: ((policy bytes, name bytes, amount), ..)"""
    g = {}
    for p, n, q in toks: g.setdefault(p, {})[n] = q
    return M((B(b""), M((B(b""), I(ada)))), *[(B(p), M(*[(B(n), I(q)) for n, q in sorted(g[p].items())])) for p in sorted(g)])
@lru_cache(4096)
def ref(b, ix=0): return C(0, B(bytes([b]) * 32), I(ix))
def out(who, ada, toks=(), datum=UNIT0, script=NONE): return C(0, to_addr(who), value(ada, tuple(toks)), datum, script)
HASHED = C(1, B(b"\x07" * 32))
class Inf:                                   # an infinite bound of the wrong sign; no real transaction has one
    def __init__(s, v): s.v = v
def bound(t, inf): return C(inf) if t is None else C(t.v) if t.__class__ is Inf else C(1, I(t))
def rng(lo=None, hi=None): return C(0, C(0, bound(lo, 0), C(1)), C(0, bound(hi, 2), C(1 if hi is None else 0)))
FAKE_ID = B(b"\x09" * 32)
def order(r): return (r.v[1][0].v, r.v[1][1].v)

class Lock:
    """One input held by the contract. act: ('award', winner address) | ('refund',) | ('raw', Data) | ('edit', function of (view, transaction))"""
    def __init__(s, at, ada=100 * ADA, datum=None, act=("refund",), toks=(), stake=NONE, carry="inline", script=NONE):
        s.ref = at if at.__class__ is D else ref(at); s.ada = ada; s.datum = datum; s.act = act; s.toks = tuple(toks); s.stake = stake; s.carry = carry; s.script = script
    def output(s): return C(0, C(0, scr(OWN), s.stake), value(s.ada, s.toks), UNIT0 if s.datum is None else C(2, s.datum) if s.carry == "inline" else HASHED, s.script)
class View:
    """What a config may use to write a redeemer (listed in the README)."""
    __slots__ = ("winner", "index", "n_inputs", "paid", "n_outputs", "own", "ada", "tx")
class Tx:
    def __init__(s, cfg, locks, others=(), outs=(), signers=(1,), lo=None, hi=None, mint=(), certs=(), wd=(), look=(), fee=200_000, legal=True, also=(), hide=None, tail=(), txid=FAKE_ID, script_reds=(), only=None, treasury=NONE, gift=NONE):
        """others: [(ref, output)]; script_reds: redeemers for inputs of other contracts, in order; also: [(purpose for the redeemers map, purpose for the run, redeemer)] runs of our
        contract that aren't spends; tail: more redeemers-map entries; hide: 'inputs' | 'own' | 'redeemers' | 'datum' | 'order' for transactions the chain can't make;
        only: runs written out by hand [(purpose, redeemer)]"""
        s.cfg = cfg; s.locks = list(locks); s.others = list(others); s.outs = list(outs); s.signers = list(signers); s.lo = lo; s.hi = hi; s.mint = mint; s.certs = certs; s.wd = wd; s.look = look; s.fee = fee
        s.also = also; s.hide = hide; s.tail = tail; s.txid = txid; s.script_reds = script_reds; s.only = only; s.treasury = treasury; s.gift = gift; s.edit = None
        s.legal = legal and hide is None and only is None
    def redeemer(s, l, ins):
        v = View(); v.own = l.ref; v.ada = l.ada; v.tx = s; v.n_inputs = len(ins); v.n_outputs = len(s.outs); v.index = next((i for i, (r, _) in enumerate(ins) if r is l.ref or r == l.ref), 0)
        a = l.act; v.winner = a[1] if a[0] == "award" else None; v.paid = 0
        if v.winner is not None:
            for i, o in enumerate(s.outs):
                if o.v[1][0] == v.winner: v.paid = i; break
        if a[0] == "award": return s.cfg.award(v)
        if a[0] == "refund": return s.cfg.refund(v)
        if a[0] == "raw": return a[1]
        v.winner = addr("builder"); return a[1](v, s)
    def runs(s):
        ins = sorted([(l.ref, l.output()) for l in s.locks] + s.others, key=lambda p: order(p[0]))
        if s.hide == "order": ins.reverse()
        reds = [(l, s.redeemer(l, ins)) for l in s.locks]; mp = [(l.ref, r) for l, r in reds]; it = iter(s.script_reds)
        for r, o in s.others:
            if o.v[1][0].v[1][0].v[0] == 1: mp.append((r, next(it, I(0))))     # an input of any contract has a redeemer
        mp.sort(key=lambda p: order(p[0])); mp = [(C(1, r), x) for r, x in mp] + [(p, r) for p, _, r in s.also] + list(s.tail)
        if s.hide == "redeemers": mp = []
        if s.hide == "inputs": ins = []
        if s.hide == "own": own = [l.ref for l in s.locks]; ins = [p for p in ins if p[0] not in own]
        f = [L(*[C(0, r, o) for r, o in ins]), L(*s.look), L(*s.outs), I(s.fee), M(*s.mint), L(*s.certs), M(*s.wd), rng(s.lo, s.hi), L(*[h28(k) for k in s.signers]), M(*mp), M(), s.txid, M(), L(), s.treasury, s.gift]
        tx = D("C", (0, f))
        if s.only is not None: r = [C(0, tx, r, p) for p, r in s.only]
        else: r = [C(0, tx, r, C(1, l.ref, NONE if l.datum is None or s.hide == "datum" else C(0, l.datum))) for l, r in reds] + [C(0, tx, r, p) for _, p, r in s.also]
        return [s.edit(c) for c in r] if s.edit else r

# ---------- printing ----------
NAMES = {h28(1).key: "POSTER", h28(2).key: "BUILDER", h28(3).key: "THIEF", h28(OWN).key: "THIS_CONTRACT", h28(OTHER).key: "OTHER_CONTRACT"}
for w in ("poster", "poster*", "builder", "builder*", "thief", "thief*", "contract", "staked", "other"): NAMES[addr(w).key] = f"<address: {w}>"
def when(t): return "forever" if t is None else "an impossible infinity" if t.__class__ is Inf else "deadline" + (f"{t - DEADLINE:+d}ms" if t != DEADLINE else "") if abs(t - DEADLINE) < 100 * HOUR else str(t)
def show(d, cut=300):
    def go(d):
        n = NAMES.get(d.key)
        if n: return n
        if d.k == "I": return when(d.v)
        if d.k == "B": return "#" + (d.v.hex() if len(d.v) < 9 else f"{d.v[:2].hex()}..({len(d.v)} bytes)")
        if d.k == "C": return f"Constr{d.v[0]}[{', '.join(map(go, d.v[1]))}]"
        if d.k == "L": return f"List[{', '.join(map(go, d.v))}]"
        return "Map{" + ", ".join(f"{go(a)}: {go(b)}" for a, b in d.v) + "}"
    s = go(d); return s if len(s) <= cut else s[:cut] + ".."
def money(v):
    try: return " + ".join([f"{v.v[0][1].v[0][1].v / ADA:.6f}".rstrip("0").rstrip(".") + " ADA"] + [f"{q.v} of token {c.v[:1].hex()}/{t.v.decode() if t.v.isalnum() and t.v.isascii() else '0x' + t.v.hex()}" for c, m in v.v[1:3] for t, q in m.v[:2]])
    except (IndexError, AttributeError, TypeError): return show(v)
def describe(tx, pad="      "):
    runs = tx.runs(); t = runs[0].v[1][0].v[1]; r = []
    for i, c in enumerate(runs):
        p = c.v[1][2]; f = p.v[1]
        if p.v[0] == 1: r.append(f"run {i + 1} spends lock {show(f[0].v[1][0])}/{f[0].v[1][1].v if len(f[0].v[1]) > 1 else '?'}, datum {show(f[1].v[1][0]) if len(f) > 1 and f[1].v[0] == 0 else 'none'}")
        else: r.append(f"run {i + 1} is not a spend: purpose {show(p)}")
        r.append(f"   redeemer {show(c.v[1][1])}")
    for i, x in enumerate(t[0].v): o = x.v[1][1].v[1]; r.append(f"input {i}: {show(x.v[1][0].v[1][0])}/{x.v[1][0].v[1][1].v} from {show(o[0])} {money(o[1])}")
    for i, o in enumerate(t[2].v): r.append(f"output {i}: to {show(o.v[1][0])} {money(o.v[1][1])}")
    if not t[2].v: r.append("no outputs")
    r.append(f"signed by [{', '.join(show(s) for s in t[8].v)}], valid from {when(tx.lo) if tx.lo is not None else "any time"} until {when(tx.hi)}")
    x = [n for n, i in (("reference inputs", 1), ("mint", 4), ("certificates", 5), ("withdrawals", 6)) if t[i].v]
    if x: r.append("also has: " + ", ".join(x))
    if not tx.legal: r.append("(the chain can't produce this one)")
    return "\n".join(pad + l for l in r)
