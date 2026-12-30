"""gen4.py: writes the layout variants of the G/E architecture and prints the smallest. Nothing here changes an answer, only where checks sit (the padding of the Data constant)."""
import sys, itertools; sys.path[:0]=["lab"]
import uplc
def build(kind, gord, afirst, awhere, uwhere, xwhere, snd, swhere, twhere=0):
    g=lambda l,p: f"[G {l} {p}]" if gord else f"[G {p} {l}]"
    G=f"G (\\ {'l p' if gord else 'p l'} (case [#unListData l] [(\\ s [s s]) (\\ s h t (case [p h] (case t [s s]) unit))]))"
    pay="[#equalsData [#constrData tag [#mkCons w [#mkCons [H [#tailList [E q]]] [#unListData (data 82d87980d87a80)]]]]]"
    T2="[#tailList [#unMapData [H z]]]"
    end=(f"(case {T2} error u)" if uwhere else T2) if not twhere else "u"
    X=lambda b: f"(case [#equalsData [H k] cr] {b})"
    A=lambda b: f"(case a {b})"
    if kind=="h":
        if twhere: return None
        end=T2
    if xwhere: end=X(end)
    if not afirst and awhere: end=A(end)
    S=lambda b: f"(case {g('sigs','[#equalsData cr]')} {b})"
    if swhere and kind=="c": end=S(end)
    if twhere and not uwhere: return None
    out=f"(case {g('[H [#tailList x]]',pay)} {end})"
    if twhere: out=f"(case {T2} error {out})"
    le="[#lessThanEqualsInteger [#unIData [H [E [E [E [#dropList 6 x]]]]]] [#unIData [H dl]]]"
    def IN(b):
        d=f"[#sndPair [#unConstrData i]] (\\ ref q (case [#equalsData ref own] false {b}))" if snd else f"[#unConstrData i] (\\ _ j (case j (\\ ref q (case [#equalsData ref own] false {b}))))"
        return g("ins", f"(\\ i (case {d}))")
    def AW(b):
        if not xwhere: b=X(b)
        b=f"(case [#unConstrData [H [E f]]] (\\ tag k {b}))"
        if kind=="h" and not uwhere: b=f"(case {b} u)"
        elif not uwhere: b=f"(case u error {b})"
        if not afirst and not awhere: b=A(b)
        return b
    aw=AW(out if kind=="c" else f"(case {IN(out)} u)" if kind=="h" and uwhere else IN(out))
    re_=(f"(case {le} {'f' if afirst else 'a'})" if kind=="c" else f"(case {'f error' if afirst else 'a error'} (case {le} unit))")
    if kind=="g": re_=f"(case {'f' if afirst else 'a'} error {le})"      # the bare comparison: false is enough for (case BODY SIG), true has no branch
    if kind=="h": re_=f"(case {le} {'f' if afirst else 'a'})"          # BODY says yes with an empty list or 1, then the signature check answers unit
    if afirst: d=f"(case a (case f (\\ w u {aw})) {re_})"
    else: d=f"(case f (\\ w u {aw}) {re_})"
    b=f"(case [#unConstrData red] (\\ a f {d}))"
    if kind=="g": b=f"(case {b} {g('sigs','[#equalsData cr]')})"
    elif kind=="h": b=f"(case {b} error {g('sigs','[#equalsData cr]')})"
    elif not (swhere and kind=="c"): b=S(b)
    b=f"(case [E [E o]] (\\ cr dl (case [#dropList 7 x] (\\ sigs z {b}))))"
    if kind=="c": b=IN(b)
    return f"""(\\ ctx (let (
  H #headList
  E (\\ l (case [#unConstrData [H l]] (\\ _ f f)))
  {G})
 (case [#unConstrData ctx] (\\ _ c
 (case [#tailList c] (\\ red r2
 (case [E r2] (\\ own o
 (case [E c] (\\ ins x
 {b}))))))))))
"""
if __name__=="__main__":
    for kind in "cegh":
        r=[]
        for o in itertools.product((0,1),repeat=8):
            if kind=="c" and o[6]: continue     # signature check after the payment would let a refund skip it
            s=build(kind,*o)
            if s: r.append((uplc.bits(uplc.parse(s)),o,s))
        r.sort(key=lambda x:x[0]); print(kind,[(a,b) for a,b,_ in r[:6]])
        open(f"candidates/r2-blind-a4/{kind}_best.src","w").write(r[0][2])
