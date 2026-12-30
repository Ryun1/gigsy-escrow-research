"""Third product line, on the clean-room design (candidates/r2-super/found/12903-1750-hand.src; opener `u` is ramosn's): everything inside the own-input hit."""
import sys; sys.path.insert(0,'candidates/n2-product')
import gen, uplc
from gen import firstpad, runtime, comp, named
OPT=dict(
 lov=("fn","part","fnpart","vc"),      # lovelace reader
 hd=(0,1),                             # #headList in a let
 u2=(0,1),                             # [u [u k]] in a let
 acc=("fst","inline","cred"),          # first-field reader in a let / opener used in place / ramosn's tag-keeping reader
 exact=("cons","ld"),                  # self-award: rebuild Constr tag [poster] / tag-keeping head against the bare key
 time=("chain","nest"),                # start of the range: three readers / three nested openers
 z=("cred","eq"),                      # what the own input returns: its credential / the half-applied equalsData on it
 both=("and","mark"),                  # output test: address then amount / amount picks address or marker
 loop=("search","lp"),                 # boolean search plus one hand loop / shared (\\ g l (case l [g g])) for all
 fix=("ws","dup"),
 sig=("outer","last"),                 # signature search after the forced input walk / input walk after it
 miss=("one","unit"),                  # one-lock test
 nil=("error","swap"),                 # empty-leftover test at the hit / inside each branch
)
BAD=[dict(acc="fst",exact="ld"),dict(acc="cred",exact="cons"),dict(acc="inline",time="chain"),dict(loop="lp",fix="dup")]
def valid(o): return not any(all(o[k]==v for k,v in b.items()) for b in BAD)
def parts(o):
    H="hd" if o['hd'] else "#headList"; LE="#lessThanEqualsInteger"
    uu=(lambda k:f"[u2 {k}]") if o['u2'] else (lambda k:f"[u [u {k}]]")
    TH=lambda c:f"(case [#unConstrData {c}] (\\ q (case q {H} #listData)))"
    lets=([("hd","#headList",())] if o['hd'] else [])
    if o['lov']=="fn": lets.append(("lov",f"(\\ r [#lookupCoin $ $ [#unValueData [{H} r]]])",("hd",))); L=lambda x:f"[lov {x}]"
    if o['lov']=="part": lets.append(("lov","[#lookupCoin $ $]",())); L=lambda x:f"[lov [#unValueData [{H} {x}]]]"
    if o['lov']=="fnpart": lets.append(("lov",f"[(\\ p r [p [#unValueData [{H} r]]]) [#lookupCoin $ $]]",("hd",))); L=lambda x:f"[lov {x}]"
    PAID=f"[{LE} {L('or')} {L('r')}]" if o['lov']!="vc" else f"[#valueContains [#unValueData [{H} r]] [#unValueData [#mapData [#mkCons [{H} [#unMapData [{H} or]]] [#mkNilPairData unit]]]]]"
    lets.append(("u","(\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))",()))
    if o['u2']: lets.append(("u2","(\\ k [u [u k]])",("u",)))
    W=lambda ws,lst,st:f"[(\\ w (case {lst} [w w])) {st}]" if o['fix']=="ws" else f"(case {lst} [(\\ x [x x]) {st}])"
    lp=o['loop']=="lp"
    if lp: lets.append(("lp","(\\ g l (case l [g g]))",()))
    else: lets.append(("search",f"(\\ g raw _ {W('w','[#unListData raw]','(\\ s h t (case [g h] (case t [s s]) unit))')})",()))
    if o['acc']=="fst": lets.append(("fst","[u (\\ a _ a)]",("u",)))
    if o['acc']=="cred": lets.append(("fst",f"[u (\\ a _ {TH('a')})]",("u","hd")))
    G="(case [#equalsData a w] false %s)"%PAID if o['both']=="and" else "[#equalsData (case %s creator a) w]"%PAID
    IN="(case [#tailList txr] [search [u (\\ a r %s)]])"%G if not lp else "[lp (\\ s [u (\\ a r (case %s [lp s] (\\ _ unit)))]) [#unListData (case txr (\\ _ %s))]]"%(G,H)
    X=(lambda x:f"(case {IN} {x})")
    if o['exact']=="cons": tst=lambda c:f"[#equalsData [#constrData tag [#mkCons creator rest]] {c}]"
    else: tst=(lambda c:f"[#equalsData creator {c}]") if o['acc']=="cred" else (lambda c:f"[#equalsData creator {TH(c)}]")
    sw=o['nil']=="swap"; ret=lambda v:f"(case {v} error unit)" if sw else v
    aw=X(ret("rest"))
    A=f"(case {tst('[fst w]')} {aw})" if o['acc']!="inline" else f"[u (\\ c _ (case {tst('c')} {aw})) w]"
    D=f"[#unIData [{H} dl]]"; F=ret("fields")
    if o['time']=="nest": R=f"[u [u [u (\\ st _ _ _ (case [{LE} [#unIData st] {D}] {F}))]] range]"
    elif o['acc']=="cred": R=f"(case [{LE} [#unIData (case [#unConstrData [fst range]] (\\ _ {H}))] {D}] {F})"
    else: R=f"(case [{LE} [#unIData [fst [fst [fst range]]]] {D}] {F})"
    RES=f"(case [#unConstrData red] (\\ tag fields (case tag (case fields (\\ w rest {A})) {R})))"
    zz="cred" if o['z']=="cred" else "[#equalsData cred]"
    HIT=f"(case {RES} error {zz})" if not sw else f"(case {RES} {zz})"
    eq="[#equalsData z cred]" if o['z']=="cred" else "[z cred]"
    rec="(case t [s s])" if not lp else "[lp s t]"
    M=f"(\\ z (case {eq} z))" if o['miss']=="one" else f"(\\ z (case (case {eq} unit) z))"
    st="(\\ s [u (\\ ref r (case r %s))])"%uu(f"(\\ cred _ or _ t (case [#equalsData ref own] [{M} {rec}] {HIT}))")
    INP=W('w','[#unListData ins]',st) if not lp else f"[lp {st} [#unListData ins]]"
    SIG="(case sg [search [#equalsData creator]])" if not lp else f"[lp (\\ s h (case [#equalsData creator h] [lp s] (\\ _ unit))) [#unListData [{H} sg]]]"
    b=f"[(\\ _ {SIG}) {INP}]" if o['sig']=="outer" else f"(case {SIG} [(\\ _ unit) {INP}])"
    dd="(case opt %s)"%uu("(\\ creator dl _ _ @)")
    sc=["@",uu("(\\ ins txr rem (case rem (\\ red more @)))"),f"(case more [u (\\ own opt _ @)])",dd,"(case [#dropList 6 txr] (\\ range sg @))"]
    return lets,sc,b
def text(o,place=None):
    lets,sc,b=parts(o); d={n:e for n,e,_ in lets}; place=place or [(n,0) for n,_,_ in lets]; s="@"
    for i,h in enumerate(sc):
        s=s.replace("@",h)
        for n,l in place:
            if l==i: s=s.replace("@",f"(let ({n} {d[n]}) @)")
    return s.replace("@",b)
BASE=dict({k:v[0] for k,v in OPT.items()},time="nest")
def price(o):
    t=uplc.parse(text(o)); rt=runtime(comp(named(t)))
    return None if rt is None else (uplc.bits(t)-firstpad(t)+1, rt)
if __name__=="__main__":
    B0={k:v[0] for k,v in OPT.items()}; b=price(B0); print(b,44*(b[0]//8+3)+b[1])
    for k,vs in OPT.items():
        for v in vs[1:]:
            o=dict(B0,**{k:v})
            if v=="inline": o['time']="nest"
            if v=="cred": o['exact']="ld"
            if v=="ld": o['acc']="inline"; o['time']="nest"
            try: p=price(o)
            except Exception as e: p=repr(e)
            print(k,v,p and (p if type(p)==str else (p[0]-b[0],round(p[1]-b[1],2))),"" if valid(o) else "(invalid alone)")
