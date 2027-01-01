"""purposes.py: every use of the script that isn't a spend, on the judge's own machine (sc.mjs) and on engine.py. Each certificate kind, each voter, a proposal with every governance action, mint, withdrawal,
laid over the judge's own two scored transactions (their inputs, outputs, signers, times) and over a hostile one: a start time above every number in the certificate or proposal, and every
key hash that appears anywhere in it signing. CONTROLS are programs that read a wrong field; the contexts must open each of them."""
import sys
sys.argv = sys.argv[:1]
from attack import *
d = json.loads((R / "lab/c3/work/escrow.json").read_text()); SC = [engine.uncbor(bytes.fromhex(c)) for r in d["rows"] if r["scored"] for c in r["runs"]]
own_ = lambda c: c.v[1][2].v[1][0]
def owninput(c): return next(i for i in c.v[1][0].v[1][0].v if i.v[1][0] == own_(c))
H = {repr(owninput(c).v[1][1].v[1][0].v[1][0].v[1][0].v) for c in SC}; assert len(H) == 1; SELF = owninput(SC[0]).v[1][1].v[1][0].v[1][0].v[1][0].v; self_ = scr(SELF)
POOL, DREP, COLD, RET = h(0x41), h(0x42), h(0x43), h(0x44); gid = C(0, B(h(1) + b"1234"), I(0)); hash32 = B(h(5) + b"abcd")
dreps = [C(0, key(DREP)), C(0, self_), C(0, key(P)), C(1), C(2)]; delegs = [C(0, B(POOL)), C(0, B(P))] + [C(1, x) for x in dreps] + [C(2, B(POOL), x) for x in dreps]
certs = [("0 register", C(0, self_, x)) for x in (NONE, some(I(2_000_000)))] + [("1 unregister", C(1, self_, x)) for x in (NONE, some(I(2_000_000)))] + [("2 delegate", C(2, self_, x)) for x in delegs] + [("3 register and delegate", C(3, self_, x, I(2_000_000))) for x in delegs] \
 + [("4 register a DRep", C(4, self_, I(500_000_000))), ("5 update a DRep", C(5, self_)), ("6 retire a DRep", C(6, self_, I(500_000_000)))] + [("9 committee hot key", C(9, self_, x)) for x in (key(DREP), key(P), self_, scr(S))] + [("10 committee resigns", C(10, self_))]
# the ledger never runs a script for these two, a pool is always a key; run anyway
poolc = [("7 register a pool", C(7, B(x), hash32)) for x in (POOL, P, SELF)] + [("8 retire a pool", C(8, B(x), I(500))) for x in (POOL, P, SELF)]
q = C(0, I(2), I(3)); acts = [("0 parameters", C(0, x, M((I(0), I(44))), y)) for x in (NONE, some(gid)) for y in (some(B(SELF)), NONE)] + [("1 hard fork", C(1, NONE, C(0, I(12), I(0))))] + [("2 treasury", C(2, M((x, I(5))), y)) for x in (key(P), self_, key(RET)) for y in (some(B(SELF)), NONE)] \
 + [("3 no confidence", C(3, x)) for x in (NONE, some(gid))] + [("4 committee", C(4, NONE, L(key(COLD), self_), M((key(P), I(600))), q)), ("4 committee", C(4, some(gid), L(), M(), q))] + [("5 constitution", C(5, NONE, C(0, x))) for x in (some(B(SELF)), NONE)] + [("6 info", C(6))]
props = [(n, C(0, I(dep), cr, a)) for n, a in acts for dep in (100_000_000_000, 0) for cr in (key(P), key(RET), self_, scr(S))]
votes = [(f"voter {v.v[0]}", v) for v in (C(0, self_), C(1, self_))]; votesno = [("voter 2", C(2, B(x))) for x in (POOL, P, SELF)]
def uses():
    """(kind, what, info, transaction fields it needs, ledger runs our script for it)"""
    for n, c in certs + poolc:
        for ix, cs in ((0, [c]), (1, [C(0, key(P), NONE), c])): yield "certificate", n, C(3, I(ix), c), {5: L(*cs)}, int((n, c) in certs)
    for n, p in props:
        g = p.v[1][2]; ours = g.v[0] in (0, 2) and g.v[1][-1] == some(B(SELF))
        for ix, ps in ((0, [p]), (1, [C(0, I(100_000_000_000), key(P), C(6)), p])): yield "proposal", n, C(5, I(ix), p), {13: L(*ps)}, int(ours)
    for n, v in votes + votesno:
        for k in (0, 1, 2): yield "vote", n, C(4, v), {12: M((v, M((gid, C(k)))))}, int(v.v[0] < 2)
    for nm, a in ((b"", 1), (b"tok", -1), (b"tok", 2**62)): yield "mint", "", C(0, B(SELF)), {4: M((B(SELF), M((B(nm), I(a)))))}, 1
    for a in (0, 5_000_000): yield "withdrawal", "", C(2, self_), {6: M((self_, I(a)))}, 1
def hashes(x):
    if x.k == "B": return {x.v} if len(x.v) == 28 else set()
    if x.k == "C": return set().union(*map(hashes, x.v[1])) if x.v[1] else set()
    if x.k == "L": return set().union(*map(hashes, x.v)) if x.v else set()
    if x.k == "M": return set().union(*[hashes(a) | hashes(b) for a, b in x.v]) if x.v else set()
    return set()
def ctxs():
    for si, c in enumerate(SC):
        t0 = c.v[1][0].v[1]; op = own_(c); lock = owninput(c).v[1][1].v[1]; poster = lock[2].v[1][0].v[1][0].v; red0 = c.v[1][1]
        w = next((r.v[1][1].v[1][0] for r in SC if r.v[1][1].v[0] == 0), None); extra = [out(w, lock[1]), out(addr(key(Q)), lock[1]), out(addr(key(P)), lock[1]), out(addr(key(DREP)), lock[1])]
        for kind, n, info, fields_, runs in uses():
            purpose = C(3, *info.v[1]) if kind == "certificate" else info; named = hashes(info)
            reds = [red0, C(1), C(0, w), C(0, addr(key(Q))), C(0, addr(key(DREP)))] + [C(t, *f) for t in (0, 1, 2) for f in ([], [w], [w, C(1)], [lock[2].v[1][0]], [I(0)], [addr(self_)], [info], [info.v[1][-1]])]
            for mode in ("scored", "hostile", "impossible signer"):
                for spend in (0, 1):                 # alone, or next to the lock's own spend
                    for rd in {repr(x): x for x in reds}.values():
                        t = list(t0); [t.__setitem__(k, v) for k, v in fields_.items()]
                        me = [(purpose, rd)]; t[9] = M(*([(C(1, op), red0)] if spend else []), *me)
                        if not spend: t[0] = L(*[i for i in t[0].v if i.v[1][0] != op] or [inp(ref(1), out(addr(key(P)), lock[1]))])
                        if mode != "scored":
                            sg = named | {poster, P, Q}; sg = sg - {SELF} if mode == "hostile" else sg | {SELF}
                            t[8] = L(*map(B, sorted(sg))); t[2] = L(*t[2].v, *extra); t[7] = rng(2**62, None)
                        yield kind, n, C(0, C(0, *t), rd, info), int(runs and mode != "impossible signer")
src = TARGET.read_text()
def alt(*ch):
    s = src
    for a, b in ch: assert s.count(a) == 1, (a, s.count(a)); s = s.replace(a, b)
    return s
HD = "(\\ x (case [#unConstrData x] (\\ _ #headList)))"          # first field
CTX = "(\\ c (case [#unConstrData c] (\\ _ f (case f (\\ txd r (case r (\\ red r2 (case r2 (\\ info _ (case [#unConstrData info] (\\ kind g (case [#unConstrData txd] (\\ _ tx (let (F %s) (let (SG [#unListData [#headList [#dropList 8 tx]]] START [#unIData [F [F [F [#headList [#dropList 7 tx]]]]]] TAG (\\ x (case [#unConstrData x] (\\ t _ t))) HAS (\\ k (let (go (\\ go l (case l (\\ y m (case [#equalsData y k] [go go m] true))))) [go go SG])) OK (\\ b (case b error unit))) %s"
def reads(body):
    s = CTX % (HD, body); st = []
    for c in s:
        if c in "([": st.append(c)
        elif c in ")]": assert st.pop() == {")": "(", "]": "["}[c], s
    return s + "".join({"(": ")", "[": "]"}[c] for c in reversed(st))
CONTROLS = {
 "certificate: the deposit is the deadline, nobody checked for signing (refund)": reads("(case [TAG red] error [OK [#lessThanInteger [#unIData [#headList [#tailList (case [#unConstrData [#headList [#tailList g]]] (\\ _ q q))]]] START]])"),
 "certificate: the delegatee's key signs (any redeemer)": reads("[OK [HAS [F [#headList [#tailList (case [#unConstrData [#headList [#tailList g]]] (\\ _ q q))]]]]]"),
 "proposal: the return address's key signs and the deposit is the deadline (refund)": reads("(case [TAG red] error (case [#unConstrData [#headList [#tailList g]]] (\\ _ q (case [HAS [F [#headList [#tailList q]]]] error [OK [#lessThanInteger [#unIData [#headList q]] START]]))))"),
 "any purpose: only the start time is needed (refund)": reads("(case [TAG red] error [OK [#lessThanInteger 0 START]])"),
 "any purpose: an award is a payment to the winner (award, first winner's key not looked at)": reads("(case [TAG red] (let (go (\\ go l (case l (\\ o m (case [#equalsData [F o] [F red]] [go go m] unit))))) [go go [#unListData [#headList [#dropList 2 tx]]]]))"),
}
def main():
    t0 = time.time(); K = []; seen = set()
    for x in ctxs():
        k = cbor(x[2])
        if k not in seen: seen.add(k); K.append((*x, k.hex()))
    names = ["theirs", "target", *CONTROLS]; f = TMP / "purposes.txt"; hx = [REF.read_text().strip(), (Path(__file__).parent / "f.hex").read_text().strip()] + [tohex.tohex(s) for s in CONTROLS.values()]
    f.write_text("\n".join([json.dumps(hx)] + [k[4] for k in K])); r = subprocess.run(["node", str(Path(__file__).parent / "sc.mjs"), str(f)], capture_output=True, text=True); rows = r.stdout.split("\n")[:-1]; assert len(rows) == len(K), r.stderr[-500:]
    fam = collections.defaultdict(lambda: [0, 0, 0, 0] + [0] * len(CONTROLS)); ps = [engine.Program(REF), program(src)]; eng = 0; opens = collections.Counter(); diff = []
    for (kind, n, c, runs, _), row in zip(K, rows):
        g = [x[0] == "1" for x in row.split(" ")]; v = fam[kind, n]; v[0] += 1; v[1] += runs; v[2] += g[0]; v[3] += g[1]
        if runs:
            for i in range(len(CONTROLS)): v[4 + i] += g[2 + i]
            if g[0] or g[1]: opens[kind, n, g[0], g[1]] += 1
        if g[0] != g[1]: diff.append((kind, n, runs, c))
        eng += sum((ans(p, c) not in (None, -1)) != y for p, y in zip(ps, g))
    print(len(K), "contexts,", sum(k[3] for k in K), "where the ledger could run our script; threw:", sum("threw" in r for r in rows), "| engine against the judge's machine:", eng, "differences")
    print("use: contexts, possible, accepted by theirs, accepted by target (these two may count the impossible signer), then possible ones each control opens for")
    for k, v in fam.items(): print("  ", *k, "|", *v)
    print("accepted on a possible context by either:", dict(opens)); print("target against theirs, all contexts:", len(diff), "differences", [x[:3] for x in diff[:5]]); [print("control", i, nm) for i, nm in enumerate(CONTROLS)]; print(f"{time.time() - t0:.0f}s")
if __name__ == "__main__": main()
