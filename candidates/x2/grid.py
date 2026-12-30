"""grid.py FILE..: every combination of odd tags, extra redeemer fields, extra redeemers, short datums, winners and start times. Aimed at the programs that
turn tags and leftover lists into numbers. Compares each transaction with the reference. One process, a few thousand transactions."""
import sys, itertools, time; sys.path[:0] = ["lab/r2", "lab"]
import engine, gen
from tx import *
cfg = gen.load_config("round2"); ref_ = gen.reference(cfg); H = B(b"\x07" * 32); A = 100 * ADA
P = [(f, engine.Program(f)) for f in sys.argv[1:]]; bad = {f: [] for f, _ in P}; n = ok = 0; t0 = time.time()
dat = {"ok": C(0, h28(1), I(DEADLINE)), "short": C(0, h28(1)), "extra": C(0, h28(1), I(DEADLINE), I(0)), "extra[]": C(0, h28(1), I(DEADLINE), L()), "tag5": C(5, h28(1), I(DEADLINE)),
       "neg": C(0, h28(1), I(-(1 << 80))), "huge": C(0, h28(1), I(1 << 80)), "bytes": C(0, h28(1), H), "other": C(0, h28(2), I(DEADLINE)), "empty": C(0)}
w = addr("builder"); s = addr("other"); me = addr("poster"); me2 = addr("poster*")
fields = {"": (), "w": (w,), "s": (s,), "me": (me,), "me2": (me2,), "own": (addr("contract"),), "w+None": (w, NONE), "w+Unit": (w, UNIT0), "w+hash": (w, H), "s+hash": (s, H), "w+w": (w, w), "w+L": (w, L()), "key": (key(2),), "hash": (h28(2),), "int": (I(1),), "None": (NONE,), "Unit": (UNIT0,)}
tails = {"alone": (), "+1": ((C(2, scr(9)), I(0)),), "+2": ((C(2, scr(8)), I(0)), (C(2, scr(9)), I(0)))}
times = {"any": None, "at": DEADLINE, "+1": DEADLINE + 1, "-1": DEADLINE - 1}
far = [(ref(1), out("thief", 5 * ADA)), (ref(9), out("thief", 5 * ADA))]
def outs(f):
    d = f[0] if f and f[0].k == "C" and len(f[0].v[1]) == 2 else w
    return {"paid": [out("thief", 3 * ADA), out(d, A)], "hashed": [out(d, A, datum=C(1, H))], "none": []}
for tag, (fn, f), (dn, d), (tn, tl), (ln, lo), sg, pos in itertools.product((0, 1, 2, 3), fields.items(), dat.items(), tails.items(), times.items(), ((1,), (2, 1), (2,)), (0, 1)):
    if (dn != "ok") + (tn != "alone") + (sg != (1,)) + (pos == 0) + (tag > 1) > 2: continue
    for on, o in outs(f).items():
        if on != "paid" and (dn != "ok" or tn != "alone"): continue
        t = Tx(cfg, [Lock(5, datum=d, act=("raw", C(tag, *f)))], others=far[:pos], outs=o, signers=sg, lo=lo, tail=tl); r = t.runs(); e = ref_.answer(r); n += 1; ok += e == 1
        for name, p in P:
            if p.answer(r) != e: bad[name].append((e, tag, fn, dn, tn, ln, sg, pos, on))
print(n, "transactions,", ok, "allowed by the reference,", round(time.time() - t0), "s")
for f, b in bad.items(): print(f.split("/")[-1], "differs on", len(b), b[:4])
