"""Second product line, on ramosn's public design (candidates/public/ramosn-221.src): the core parts are ramosn's (open with a continuation, the
tag-keeping cred reader, find's per-element continuation, the cre marker); every other known trick is an option."""
import sys; sys.path.insert(0,'candidates/n2-product')
import gen, uplc
from gen import firstpad, runtime, comp, named
OPT=dict(
 lov=("part","fn","fnpart","fnv","vc"),   # partial lookupCoin / reader of [value ..] / same over the partial / reader of a value / valueContains on the ADA cut
 hold=("funded","open","let"),            # half-applied comparison in a let / own output opened once around the rest, compared per output / own output in a let
 start=("unc","fst","cont"),              # lower bound: unConstrData / open with (\ a _ a) / the comparison inside the opener
 fin=("std","fusedu"),                    # two cases / tag picks the operator, unit scrutinee
 hd=(0,1),                                # #headList in a let
 fst=(0,1),                               # (\ _ #headList) in a let
 mark=("cre","red"),
 fix=("ws","dup"),
 eqp=(0,1),                               # half-applied equalsData over the loop
 skip=("push","head"),                    # skipped input: rest pushed by case / read with headList
 ord=("c-in","c-out"),                    # flag tested inside the hit test or around it
 dl=("list","open"),                      # deadline read from the list / bound
 exact=("poly","cons"),                   # ramosn's tag-keeping reader / first field plus rebuilt Constr 0 [poster]
 fall=("range",),                          # refund dummy (the own reference was tried: cred cannot open it, so good refunds fail)
 miss=("one","unit"),                     # one-lock test: single branch / via unit scrutinee
)
BAD=[dict(fin="fusedu",start="unc"),dict(fin="fusedu",start="fst"),dict(lov="vc",hold="open"),dict(lov="vc",hold="let"),
     dict(exact="cons",mark="cre")]
def valid(o): return not any(all(o[k]==v for k,v in b.items()) for b in BAD)
def parts(o):
    H="hd" if o['hd'] else "#headList"; F="snd" if o['fst'] else f"(\\ _ {H})"; P=o['exact']=="poly"
    TH=f"(case [#unConstrData c] (\\ t (case t {H} #listData)))"
    cred=f"[open (\\ c _ {TH if P else 'c'})]"
    two=(lambda e:f"[cred {e}]") if P else (lambda e:f"[cred [cred {e}]]")
    def M(ox):
        q=f"[#equalsData {two(ox)} {two('z')}]"
        return f"[(\\ z {'(case '+q+' z)' if o['miss']=='one' else '(case (case '+q+' unit) z)'}) (case t [s s])]"
    tst="[e key]" if o['eqp'] else "[#equalsData key v]"
    if o['skip']=="push": sk=f"(case rest (case c (\\ o _ t {M('o')}) [s s]))"
    else: sk=f"(case c (\\ t {M(f'[{H} rest]')}) (case rest [s s]))"
    if o['ord']=="c-in": J=f"(case {tst} {sk} (\\ _ (case c [{H} rest] v)))"
    elif o['skip']=="push": J=f"(case c (case rest (\\ o _ t (case {tst} {M('o')} o))) (case {tst} (case rest [s s]) (\\ _ v)))"
    else: J=f"(case c (\\ t (case {tst} {M(f'[{H} rest]')} [{H} rest])) (case {tst} (case rest [s s]) (\\ _ v)))"
    st=f"(\\ s [k (\\ key rest {J})])"; U="[#unListData raw]"
    f=f"[(\\ w (case {U} [w w])) {st}]" if o['fix']=="ws" else f"(case {U} [(\\ x [x x]) {st}])"
    if o['eqp']: f=f"[(\\ e {f}) [#equalsData v]]"
    lets=([("hd","#headList",())] if o['hd'] else [])+([("snd",f"(\\ _ {H})",("hd",))] if o['fst'] else [])
    lets+=[("open","(\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))",()),("cred",cred,("open","hd")),("find",f"(\\ k v c raw {f})",("cred","hd"))]
    LV={"part":"[#lookupCoin $ $]","fn":f"(\\ l [#lookupCoin $ $ [#unValueData [{H} l]]])","fnpart":f"[(\\ p l [p [#unValueData [{H} l]]]) [#lookupCoin $ $]]","fnv":"(\\ l [#lookupCoin $ $ [#unValueData l]])","vc":None}[o['lov']]
    if LV: lets.append(("ada",LV,("hd",)))
    lst=o['lov'] in("fn","fnpart")
    val=(lambda l:f"[ada {l}]") if lst else (lambda l:f"[ada [{H} {l}]]") if o['lov']=="fnv" else (lambda l:f"[ada [#unValueData [{H} {l}]]]")
    X="[find open ref false ins]"
    own=f"[open (\\ _ ada) {X}]" if lst else (f"[ada [open {F} {X}]]" if o['lov']=="fnv" else f"[ada [#unValueData [open {F} {X}]]]")
    LE="#lessThanEqualsInteger"
    if o['lov']=="vc":
        T=f"[#valueContains [#unValueData [{H} more]] funded]"; wrap=lambda b:f"[(\\ funded {b}) [#unValueData [#mapData [#mkCons [{H} [#unMapData [open {F} {X}]]] [#mkNilPairData unit]]]]]"
    elif o['hold']=="funded": T=f"[funded {val('more')}]"; wrap=lambda b:f"[(\\ funded {b}) [{LE} {own}]]"
    elif o['hold']=="let": T=f"[{LE} own {val('more')}]"; wrap=lambda b:f"[(\\ own {b}) {own}]"
    else: T=f"[{LE} {val('lk')} {val('more')}]"; wrap=lambda b:f"[open (\\ _ lk {b}) {X}]"
    K=f"(\\ j [open (\\ a more [j (case {T} {o['mark']} a)])])"
    D="[#unIData d]" if o['dl']=="open" else f"[#unIData [{H} dl]]"
    fin="[cred range]" if P else "[cred [cred range]]"
    if o['start']=="cont": TIME=f"[open (\\ st _ [{LE} [#unIData st] {D}]) {fin}]"
    else: TIME=f"[{LE} [#unIData "+(f"(case [#unConstrData {fin}] {F})" if o['start']=="unc" else f"[open (\\ a _ a) {fin}]")+f"] {D}]"
    S="(case sg [find (\\ x x) cre true])"
    if not P: S=f"[#constrData 0 [#mkCons {S} nil]]"
    if o['fin']=="std": E=f"[#equalsData [cred (case (case tag [#tailList txr] {TIME}) (case fields [find {K}] {o['fall']}))] {S}]"
    else:
        op=f"[open (\\ st _ _ [{LE} [#unIData st] {D}])]" if P else f"(\\ x _ [open (\\ st _ [{LE} [#unIData st] {D}]) [cred x]])"
        E=f"[(case tag #equalsData {op}) [cred (case (case tag [#tailList txr] unit) (case fields [find {K}] range))] {S}]"
    b=wrap(f"(case {E} unit)")
    sc=["@","[open [open (\\ ins txr crest (case crest (\\ red more @)))]]","(case more [open (\\ ref dopt @)])"]
    sc.append("(case dopt [open [open (\\ cre dl nil _ _ @)]])" if o['dl']=="list" else "(case dopt [open [open (\\ cre dl nil _ _ (case dl (\\ d _ @)))]])")
    sc+=["(case [#unConstrData red] (\\ tag fields @))","(case [#dropList 6 txr] (\\ range sg @))"]
    return lets,sc,b
def text(o,place=None):
    lets,sc,b=parts(o); d={n:e for n,e,_ in lets}; place=place or [(n,0) for n,_,_ in lets]; s="@"
    for i,h in enumerate(sc):
        s=s.replace("@",h)
        for n,l in place:
            if l==i: s=s.replace("@",f"[(\\ {n} @) {d[n]}]")
    return s.replace("@",b)
BASE=dict({k:v[0] for k,v in OPT.items()},start="cont",mark="red")
def price(o):
    t=uplc.parse(text(o)); rt=runtime(comp(named(t)))
    return None if rt is None else (uplc.bits(t)-firstpad(t)+1, rt)
if __name__=="__main__":
    b=price(BASE); print(b,44*(b[0]//8+3)+b[1])
    for k,vs in OPT.items():
        for v in vs[1:]:
            o=dict(BASE,**{k:v})
            if k=="fin": o['start']="cont"
            if k=="exact": o['mark']="red"
            try: p=price(o)
            except Exception as e: p=repr(e)
            print(k,v,p and (p if type(p)==str else (p[0]-b[0],round(p[1]-b[1],2))),"" if valid(o) else "(invalid alone)")
