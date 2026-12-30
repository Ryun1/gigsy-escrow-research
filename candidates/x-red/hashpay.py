"""hashpay.py N SEED FILE.src..: payments that store only a datum's hash (or the datum), with redeemers that name it. Aimed at the hole the organiser found on 29 December.
Mixes: 8 winners, 9 datum slots, tags 0 to 3, 16 ways to name the attachment, a clean payment beside it or not, stored scripts, coins carrying hashes, hash-datum locks, signer missing."""
import sys, random, time
from pathlib import Path
R0 = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(R0 / "lab/r2"), str(R0 / "lab")]
import engine, gen
from tx import *
cfg = gen.load_config("round2"); A = 100 * ADA; good = cfg.datum(h28(1), DEADLINE); H = B(b"\x07" * 32); H2 = B(b"\x09" * 32); HASHED = C(1, H); K = [B(h28(1).v + b"\0" * 4), h28(1)]
WIN = [addr("builder"), addr("builder*"), addr("poster"), addr("other"), addr("contract"), C(0, scr(1), NONE), C(0, scr(OWN), STAKES["key"]), C(0, key(1), STAKES["script"])]
SLOT = [UNIT0, HASHED, HASHED, HASHED, C(1, H2), C(1, K[0]), C(2, H), C(2, good), C(2, NONE)]; SCR = [NONE, NONE, C(0, h28(9))]
def tx(R):
    w, slot, sc, tag = R.choice(WIN), R.choice(SLOT), R.choice(SCR), R.choice([0, 0, 0, 1, 1, 2, 2, 3]); inner = slot.v[1][0] if slot.v[1] else UNIT0; amt = R.choice([A, A, A, A, 5 * ADA]); o = out(w, amt, (), slot, sc); v = o.v[1][1]
    f = R.choice([(w,), (w, inner), (w, inner), (w, slot), (inner, w), (slot, w), (w, inner, inner), (w, L(slot, sc)), (w, slot, sc), (w, NONE), (w, H2), (w, v, slot, sc), (C(w.v[0], *w.v[1], inner),), (C(0, inner, NONE),), (o,), (inner,)])
    act = ("raw", C(tag, *f)) if R.random() < .93 else R.choice([("refund",), ("award", w)]); clean = out(w, A)
    outs = R.choice([[o], [o], [o], [o, clean], [clean, o], [o, out("thief", A)], [out("builder", A, (), HASHED), o], []])
    coin = R.choice([[], [(ref(1), out("poster", 77 * ADA))], [(ref(9), out("builder", A, (), HASHED))], [(ref(1), out("poster", A, (), C(1, K[0])))], [(ref(1), out(w if w.v[1][0].v[0] == 0 else "poster", A, (), slot))]])
    return Tx(cfg, [Lock(5, A, R.choice([good, good, good, good, C(tag, h28(1), I(DEADLINE)), C(0, h28(1), I(-5)), C(0, h28(1), I(DEADLINE), H)]), act, (), R.choice([NONE, NONE, STAKES["key"]]), R.choice(["inline", "inline", "hash"]), R.choice(SCR))], coin, outs, R.choice([(1,), (1,), (1,), (1,), (2, 1), (2,)]), R.choice([DEADLINE + 1, DEADLINE + 1, None, DEADLINE]), None)
if __name__ == "__main__":
    n, seed = int(sys.argv[1]), int(sys.argv[2]); R = random.Random(seed); ref_ = gen.reference(cfg); ps = [(f, engine.Program(f), [0, 0]) for f in sys.argv[3:]]; yes = 0; t0 = time.time(); shown = {}
    for i in range(n):
        t = tx(R); runs = t.runs(); want = ref_.answer(runs) == 1; yes += want
        for f, p, d in ps:
            y = p.answer(runs) == 1
            if y != want:
                d[y] += 1
                if f not in shown: shown[f] = f"   first: want {int(want)}, redeemer {runs[0].v[1][1]!r}"[:400]
    print(f"{n} transactions (seed {seed}), {yes} allowed, {time.time() - t0:.0f}s")
    for f, p, d in ps: print(f"  {'0 WRONG' if not sum(d) else 'WRONG  '} {f}: lets out {d[1]}, refuses {d[0]}"); print(shown[f]) if f in shown else None
