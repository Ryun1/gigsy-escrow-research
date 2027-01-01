"""d6b with the opener by #dropList, and ways back to our own reference. Prints price, bits and run by path against d6b; writes the .src files.
Every name with UNSAFE opens the datum by its tag (refuses a datum whose tag isn't 0); 'x-' files take the datum's fields whatever its tag."""
import sys; sys.path.insert(0, "/Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3/x-c05188/fractions")
import price as P
from pathlib import Path
H = Path(__file__).resolve().parent; ctx = P.scored("escrow"); B = chr(92)
N0 = r"(\ _ #headList)"; OLD = r"(\ k x (case [#unConstrData x] (\ _ fs (case fs k))))"; DROP = r"(\ k x (case (case [#unConstrData x] #dropList) k))"
W = r"(\ test raw (case [#unListData raw] [(\ p [p p]) (\ s h t (case [test h] (case t [s s]) #headList))]))"
SEL = lambda m: rf"(case [(case tag #tailList (\ _ dl)) [#unMapData {m}]] (\ d _ [#unIData d]) cre)"
MAP = "(case g [W [#equalsData cre]])"
def prog(own="own", N=N0, first=None, O=DROP, lets="", post="", more=None, start=None, award=None, arg=None, test=None, wrap=lambda b: b, D=False):
    f = first or (lambda x: f"(case [#unConstrData {x}] {N})")
    test = test or rf"[O (\ r res (case [#equalsData r {own}] false (constr 1 res)))]"
    pay = rf"[#equalsData [#constrData kt [#mkCons w [#mkCons [O {N} [W {test} ins]] [#mkCons [#constrData kt ex] closed]]]]]"
    outs = f"(case tx {N})"
    aw = award(pay, outs) if award else rf"(\ w ex [#equalsData (case [#unConstrData {f('w')}] (\ kt [W {pay} {outs}]))])"
    body = wrap(rf"(case [(case fs {aw} [#lessThanEqualsInteger [#unIData {start or f('bnd')}]]) {arg or SEL(MAP)}] unit)")
    two = (lambda K: f"[D {K}]") if D else (lambda K: f"[O [O {K}]]")
    rng = "(case [#dropList 6 tx] " + two(f"({B} bnd closed _ g {body})") + ")"
    mid = (more or z3)(rng)
    return f"(let ({lets} W {W} O {O} {post}) " + two(f"({B} ins tx cr (case cr ({B} red (case [#unConstrData red] ({B} tag fs more {mid})))))") + ")"
z3 = lambda K: rf"(case more [O [O [O (\ cre dl nil _ _ {K})]]])"
anytag = lambda K: rf"(case more [O [O (\ dat _ _ _ (case [#sndPair [#unConstrData dat]] (\ cre dl {K})))]])"
anytag2 = lambda K: rf"(case more [O [O (\ dat _ _ _ (case [#unConstrData dat] (\ _ df (case df (\ cre dl {K})))))]])"
old_info = lambda K: rf"(case more [O (\ own opt _ (case opt [O [O (\ cre dl nil _ {K})]]))])"
hand = lambda K: rf"(case more (\ i (case [#unConstrData i] (\ _ ofs (case ofs (\ own opt (case opt [O [O (\ cre dl nil _ _ {K})]])))))))"
hands = lambda K: rf"(case more (\ i (case [#sndPair [#unConstrData i]] (\ own opt (case opt [O [O (\ cre dl nil _ _ {K})]])))))"
ofsn = lambda K: rf"(case more (\ i (case [#unConstrData i] (\ _ ofs [O [O (\ cre dl nil _ {K})] (case ofs N)]))))"
bound = lambda K: rf"(case more (\ i [O [O [O (\ cre dl nil _ _ {K})]] i]))"
whole = lambda K: rf"(case more (\ i [O (\ so no [O [O (\ cre dl nil _ {K})] so]) i]))"
F = r"(\ x (case [#unConstrData x] (\ _ #headList)))"; FL = r"(\ l (case [#unConstrData [#headList l]] (\ _ #headList)))"
f1 = lambda x: f"[F {x}]"; inl = lambda x: f"(case [#unConstrData {x}] {N0})"; n1 = lambda x: f"(case [#unConstrData {x}] N)"
LN = f"N {N0}"; HM = "[#headList more]"; CN = "(case cr N)"; Dd = r"D (\ k [O [O k]])"
yb = lambda f, i: (lambda b: rf"[(\ y {b}) {f(f'(case tag {i} bnd)')}]")
KM = rf"(case [#unMapData m] (\ e _ (case e (\ ky _ {n1('ky')}))))"
nn = dict(N="N", lets=LN)
tagpay = lambda p: p.replace("kt", "tag")
out = {
 "ctl-d6b": prog(O=OLD, more=old_info),
 "UNSAFE-hand-two": prog(more=hand), "UNSAFE-hand-snd": prog(more=hands),
 "UNSAFE-i-bound": prog(own=inl("i"), more=bound), "UNSAFE-i-more": prog(own=inl(HM)),
 "UNSAFE-n-more": prog(own=n1(HM), **nn), "UNSAFE-n-cr": prog(own=n1(CN), **nn),
 "UNSAFE-n-ofs": prog(own="[#headList ofs]", more=ofsn, **nn),
 "UNSAFE-f-more": prog(own=f1(HM), first=f1, lets=f"F {F}"),
 "UNSAFE-fl": prog(own="[L more]", first=lambda x: "[L fs]" if x == "w" else inl(x), lets=f"L {FL}"),
 "UNSAFE-y-more": prog(own="y", start="y", wrap=yb(inl, HM)), "UNSAFE-y-cr": prog(own="y", start="y", wrap=yb(n1, CN), **nn),
 "UNSAFE-whole-info": prog(more=whole, test=r"[O (\ r res (case [#equalsData i [#constrData 1 [#mkCons r [#mkCons so no]]]] false (constr 1 res)))]"),
 "UNSAFE-map-key": prog(own=KM, arg=SEL("m"), wrap=lambda b: rf"[(\ m {b}) {MAP}]", **nn),
 "UNSAFE-d3": prog(own=n1(CN), post=Dd, D=True, **nn),
 "UNSAFE-d4-tx": prog(own=n1(CN), post=Dd, D=True, award=lambda p, o: rf"(\ w ex [D (\ key _ _ [(\ _ [#equalsData key]) [W {tagpay(p)} {o} tx]]) w])", **nn),
 "UNSAFE-d4-mk": prog(own=n1(CN), post=Dd, D=True, award=lambda p, o: rf"(\ w ex [D (\ key _ _ [#equalsData [W {tagpay(p)} {o} [#mkCons key ex]]]) w])", **nn),
 "x-n-cr": prog(own=n1(CN), more=anytag, **nn), "x-i-more": prog(own=inl(HM), more=anytag), "x-n-cr-two": prog(own=n1(CN), more=anytag2, **nn),
 "UNSAFE-hole-first-input": prog(test=r"[O (\ r res (constr 1 res))]"),
}
NOTE = {"UNSAFE-hole-first-input": "; wrong: takes the first input as ours, and opens the datum by its tag. A test that finds our input may cost 87 bits and 118.7 of run (1,455 bits in all), or 95 and 74.7, if the datum tag is let be\n"}
run2 = lambda s: [round(P.price(s, [c])[1], 1) for c in ctx]
if __name__ == "__main__":
    base = None
    for k, s in out.items():
        (H / f"{k}.src").write_text(NOTE.get(k, "; wrong: opens the datum by its tag, so it refuses a datum whose tag isn't 0 (3 cases). Taking the fields whatever the tag costs 44 bits and saves about 10 of run\n" if "UNSAFE" in k else "") + s + "\n"); p = P.price(s, ctx)
        if not p: print(k, "refuses a scored one"); continue
        a = run2(s); base = base or (p[0], *a)
        print(f"{k:24} {p[2]:10.2f} {p[0]} ({p[0]-base[0]:+d}) run {p[1]:.1f}  award {a[0]} ({a[0]-base[1]:+.1f}) refund {a[1]} ({a[1]-base[2]:+.1f})")
