"""Product line of exact contracts: every known trick is an option of build(). See price.py for the additive pricing."""
import sys, functools
for p in ('lab','candidates/auto'): sys.path.insert(0,p)
import uplc, core
from core import named, comp, runtime, D, P, V, C_, Bad, _need, _d
# three builtins the shared lab lacks (costs from candidates/r2-value/lab/uplc.py)
uplc.ARITY.update(mapData=1,mkNilPairData=1); uplc.FLAT.update(mapData=(68246,32),mkNilPairData=(7391,32))
for n in ("mapData","mkNilPairData"): core.FL[n]=32*.0577+uplc.FLAT[n][0]*.0000721
def _md(l):
    if l.__class__ is not list or any(x.__class__ is not P for x in l): raise Bad
    return D("M",[(x.a,x.b) for x in l])
def _vc(a):
    def g(b):
        if a.__class__ is not V or b.__class__ is not V or any(q<0 for q in (*a.values(),*b.values())): raise Bad
        cs={}
        for c,_ in a: cs[c]=cs.get(c,0)+1
        dep=len(cs).bit_length()+max(cs.values()).bit_length() if a else 0
        C_[0]+=.0577+(213283 if dep<len(b) else 618401+1998*dep+28258*len(b))*.0000721
        return all(a.get(k,0)>=q for k,q in b.items())
    return g
core.BI.update(mapData=core.one("mapData",_md),mkNilPairData=core.one("mkNilPairData",lambda x:[]),valueContains=_vc)

OPT=dict(
 ctx=("std","f0ctx","openq"),          # context opening; openq pushes the purpose's own fields into find
 miss=("n","false","unit"),            # one-lock check: shape of the skip branch
 res=("v","h","hw","hc","hcw"),        # what a hit returns: v / the element (field check by trapping); w: last two f0 shared, c: helper [f0 [f0 [f1 x]]]
 fix=("ws","dup","wlist","caseself"),  # fixpoint skeleton
 eqp=(0,1),                            # half-applied equalsData shared over the loop
 f1=("head","case","caseh"),           # accessor for field 1
 hd=(0,1), tl=(0,1), kt=(0,1),         # #headList, #tailList, (\\ _ #tailList) in a let
 ff=(0,1), fh=(0,1), fz=(0,1), fr=(0,1), fc=(0,1), # shared [f0 [f0 x]] and its sites
 lov=("part","fn","fnv","fnpart","vc"),      # lovelace: partial lookupCoin / reader of an output / of a value / same, closed over the partial / valueContains on the ADA cut
 hold=("funded","own"),                # keep the half-applied comparison or the lock's own output
 dl=("let","inline","open"),           # datum
 ko=(0,1),                             # open each output once
 fall=("purpose","range","own"),             # refund's dummy data
 fin=("std","fused","fusedu"),                  # last comparison: two cases, or tag picks the operator, hole closed by error, or by a unit scrutinee
 chk=("cons","ld","drop"),             # exactness: rebuild Constr 0 [poster] / tag picks headList or listData / dropList tag, script gives red
 zero=("z","0"),                       # the 0 of the rebuilt credential
 outs=("tail","drop"),                 # reach the outputs by two tails or dropList 2
 mark=("red","datum"),                 # what an underpaid output shows the search (datum: only against the bare key)
 swap=(0,1))
SITES=("fh","fz","fr","fc")
# pairs that are invalid, unsafe or meaningless
def bad1(o):
    g=o.get
    r=[]
    def x(**k):  # forbidden partial assignment
        r.append(k)
    for s in SITES: x(ff=0,**{s:1})
    x(ff=0,res="hw"); x(ff=0,res="hcw")
    for h in("hc","hcw"): x(res=h,fh=1); x(res=h,fz=1)
    x(ctx="openq",chk="cons"); x(ctx="openq",fin="fused"); x(tl=1,kt=1); x(ctx="openq",fall="purpose")
    for h in("h","hw","hc","hcw"):
        x(ctx="openq",res=h)
        for k in("ld","drop"): x(fin="fused",chk=k,res=h); x(fin="fusedu",chk=k,res=h); x(chk=k,res=h,fall="purpose")
    x(hold="funded",fall="own"); x(lov="vc",fall="own")
    x(fin="fused",fall="purpose"); x(fin="fused",fall="own"); x(fin="fused",swap=1)
    x(fin="fusedu",fall="purpose"); x(fin="fusedu",fall="own"); x(fin="fusedu",swap=1)
    for k in("ld","drop"): x(chk=k,zero="0")
    x(lov="vc",hold="own"); x(ko=1,lov="fn"); x(ko=1,lov="fnpart"); x(fc=1,dl="let"); x(fc=1,dl="open")
    x(mark="datum",chk="cons"); x(mark="datum",dl="inline"); x(mark="datum",dl="open")
    for h in("h","hw","hc","hcw"): x(mark="datum",res=h)
    return r
BAD=bad1({})
def valid(o): return not any(all(o[k]==v for k,v in b.items()) for b in BAD)
KTG=lambda o:"kt" if o["kt"] else "(\\ _ tl)" if o["tl"] else "(\\ _ #tailList)"
def parts(o):
    """(helper lets in dependency order [(name, def, deps)], body with holes for scopes)"""
    o=dict(o,crd="c" in o['res'],fw="w" in o['res'],order="kraw" if o['fin']=="fused" else "kvc")
    KT="kt" if o['kt'] else "(\\ _ tl)" if o['tl'] else "(\\ _ #tailList)"
    H="hd" if o['hd'] else "#headList"
    two=lambda site,e: f"[ff {e}]" if o[site] else f"[f0 [f0 {e}]]"
    F1={"head":f"(\\ x [{H} (case [#unConstrData x] {KT})])","case":f"(\\ x (case [#unConstrData x] (\\ _ l (case l (\\ _ {H})))))","caseh":f"(\\ x (case (case [#unConstrData x] {KT}) (\\ h _ h)))"}[o['f1']]
    h=o['res']!="v"; q=o['ctx']=="openq"
    ec="[crd h]" if o['crd'] else two('fh','[f1 h]')
    zc=("[crd z]" if o['crd'] else two('fz','[f1 z]')) if h else two('fz','z')
    EQ=f"[#equalsData {ec} {zc}]"; Q=(lambda e:f"(\\ _ _ {e})") if q else (lambda e:e)
    M={"n":f"(case c {Q(f'(case {EQ} z)')} z)","false":f"(case (case c {Q(EQ)} false) z)","unit":f"(case (case c {Q(EQ)} unit) z)"}[o['miss']]
    R="(case c h h)" if h else f"(case c {Q('[f1 h]')} v)"
    tst="[e [k h]]" if o['eqp'] else "[#equalsData [k h] v]"
    B=lambda rest:f"(case {tst} [(\\ z {M}) {rest}] {R})"
    U="[#unListData raw]"
    F={"ws":f"[(\\ w (case {U} [w w])) (\\ s h t {B('(case t [s s])')})]","dup":f"(case {U} [(\\ x [x x]) (\\ s h t {B('(case t [s s])')})])",
       "wlist":f"[(\\ w [w w {U}]) (\\ s l (case l (\\ h t {B('[s s t]')})))]","caseself":f"[(\\ w [w {U} w]) (\\ l s (case l (\\ h t {B('[s t s]')})))]"}[o['fix']]
    if o['eqp']: F=f"[(\\ e {F}) [#equalsData v]]"
    ps="k v c raw _" if o['order']=="kvc" else "k raw _ v c"
    L={"part":[("ada","[#lookupCoin $ $]",())],"fn":[("ada","(\\ o [#lookupCoin $ $ [#unValueData [f1 o]]])",("f1",))],
       "fnv":[("ada","(\\ o [#lookupCoin $ $ [#unValueData o]])",())],
       "fnpart":[("ada","[(\\ p o [p [#unValueData [f1 o]]]) [#lookupCoin $ $]]",("f1",))],"vc":[]}[o['lov']]
    lets=([("hd","#headList",())] if o['hd'] else [])+([("tl","#tailList",())] if o['tl'] else [])+([("kt","(\\ _ #tailList)",())] if o['kt'] else [])+[("f0",f"(\\ x (case [#unConstrData x] (\\ _ {H})))",("hd",)),("f1",F1,("hd","tl","kt"))]
    if o['ff']: lets.append(("ff","(\\ x [f0 [f0 x]])",("f0",)))
    if o['crd']: lets.append(("crd","(\\ x [f0 [f0 [f1 x]]])",("f0","f1")))
    lets+=L+[("find",f"(\\ {ps} {F})",("f0","f1","ff","crd"))]
    LV=lambda e:f"[ada {e}]" if o['lov'] in("fn","fnpart") else f"[ada [f1 {e}]]" if o['lov']=="fnv" else f"[ada [#unValueData [f1 {e}]]]"
    X="(case ins (case pl [find f0]))" if q else "(case ins [find f0 [f0 purpose] false])" if o['order']=="kvc" else "[(case ins [find f0]) [f0 purpose] false]"
    if h: X=f"[f1 {X}]"
    val=lambda o_: o_ if o['lov']=="fnv" else "[#unValueData "+o_+"]"
    if o['lov']=="vc":
        val=lambda o_:"[#unValueData "+o_+"]"
        hold=("locked",f"[#unValueData [#mapData [#mkCons [{H} [#unMapData [f1 {X}]]] [#mkNilPairData unit]]]]"); T=lambda v:f"[#valueContains {val(v)} locked]"
    elif o['hold']=="funded": hold=("funded",f"[#lessThanEqualsInteger {LV(X)}]"); T=lambda v:f"[funded [ada {val(v)}]]"
    else: hold=("own",X); T=lambda v:f"[#lessThanEqualsInteger {LV('own')} [ada {val(v)}]]"
    mk=o['mark']
    if o['ko']: K=f"(\\ o (case [#unConstrData o] (\\ _ l (case l (\\ a r (case {T(f'[{H} r]')} {mk} a))))))"
    else:
        t=T("[f1 o]")
        if o['lov'] in("fn","fnpart"): t=t.replace("[ada [#unValueData [f1 o]]]","[ada o]")
        K=f"(\\ o (case {t} {mk} [f0 o]))"
    dsrc=f"[f0 [{H} [#tailList pl]]]" if q else "[f0 [f1 purpose]]"
    if o['dl']=="let": cre,dead="[f0 datum]","[f1 datum]"
    elif o['dl']=="open": cre,dead="creator",f"[{H} dr]"
    else: cre=two('fc',dsrc[4:-1]); dead=f"[f1 {dsrc}]"
    idk="(\\ x x)"
    S=f"(case signers [find {idk} {cre} true])" if o['order']=="kvc" else f"[(case signers [find {idk}]) {cre} true]"
    OUTS=f"(case ins {KT})" if o['outs']=="tail" else "[#dropList 2 ins]"
    TH=(lambda e:f"(case [#unConstrData {e}] (\\ q (case q {H} #listData)))") if o['chk']!="drop" else (lambda e:f"(case (case [#unConstrData {e}] #dropList) (\\ a _ a) red)")
    N=f"[#constrData {'zero' if o['zero']=='z' else '0'} [#mkCons {S} nil]]"
    if o['fin']=="std":
        TIME=f"[#lessThanEqualsInteger [#unIData {two('fr','[f0 range]')}] [#unIData {dead}]]"
        W=f"(case (case tag {OUTS} {TIME}) (case fields [find {K}] {o['fall']}))"
        if o['chk']=="cons": A=two('fw',W) if h else f"[f0 {W}]"; Bx=N
        else: A=TH(two('fw',W) if h else f"[f0 {W}]"); Bx=S
        E=f"[#equalsData {Bx} {A}]" if o['swap'] else f"[#equalsData {A} {Bx}]"
    else:
        if o['fin']=="fusedu": d=f"(case (case tag {OUTS} unit) (case fields [find {K}] range))"
        else: d=f"(case fields (case {OUTS} [find {K}]) (case tag error range))"
        d=two('fw',d) if h else f"[f0 {d}]"
        deep=2-(h or o['chk']!="cons")
        st=two('fr','x') if deep==2 else "[f0 x]"
        op=f"(case tag #equalsData (\\ x _ [#lessThanEqualsInteger [#unIData {st}] [#unIData {dead}]]))"
        E=f"[{op} {d if o['chk']=='cons' else TH(d)} {N if o['chk']=='cons' else S}]"
    inner=[hold]+([("datum",dsrc)] if o['dl']=="let" else [])
    b=f"(let ({' '.join(n+' '+e for n,e in reversed(inner))}) (case {E} unit))"
    if o['dl']=="open": b=f"(case [#unConstrData {dsrc}] (\\ _ dd (case dd (\\ creator dr {b}))))"
    tx="[f0 ctx]" if o['ctx']=="f0ctx" else "tx"
    sc=["(\\ ctx @)"]
    if o['ctx']=="f0ctx": sc+=["(case (case [#unConstrData ctx] "+KTG(o)+") (\\ red more @))"]
    else: sc+=["(case (case [#unConstrData ctx] #dropList) (\\ tx rem @))","(case rem (\\ red more @))"]
    sc+=[f"(case [#unConstrData [{H} more]] (\\ _ pl @))" if q else "(case more (\\ purpose nil @))","(case [#unConstrData red] (\\ tag fields @))",
         f"(case [#unConstrData {tx}] (\\ zero ins @))","(case [#dropList 7 ins] (\\ range signers @))"]
    return lets,sc,b
def text(o,place=None):
    """place: list of (let name, scope index) outer to inner; default all at the top, find before ada when free"""
    lets,sc,b=parts(o); d={n:e for n,e,_ in lets}
    place=place or [(n,0) for n,_,_ in lets]
    s="@"
    for i,h in enumerate(sc):
        s=s.replace("@",h)
        for n,l in place:
            if l==i: s=s.replace("@",f"(let ({n} {d[n]}) @)")
    return s.replace("@",b)
def pad0(t,at=24):
    """bits with every `$ $` counted at its minimum first pad of 1"""
    n=uplc.bits(t); return n
def firstpad(t):
    r=[]
    def f(t,at):
        k=t[0]
        if k=="con" and t[1]=="bytes": r.append(8-(at+10)%8)
        if k in("lam","force","delay"): return f(t[1],at+4)
        if k=="app": return f(t[2],f(t[1],at+4))
        if k in("case","constr"):
            at=f(t[1],at+4) if k=="case" else at+4+uplc.varint(t[1])
            for x in t[2]: at=f(x,at+1)
            return at+1
        return uplc.bits(t,at)
    f(t,24); return r[0] if r else 1
BASE=dict({k:v[0] for k,v in OPT.items()},miss="unit",hold="own",fall="range",chk="ld",ff=1)   # anchor: every single change from it can be evaluated
def price(o):
    """(bits with best padding, run time)"""
    t=uplc.parse(text(o)); rt=runtime(comp(named(t)))
    return None if rt is None else (uplc.bits(t)-firstpad(t)+1, rt)
if __name__=="__main__":
    import time
    print(price(BASE),valid(BASE)); t=time.time(); [price(BASE) for _ in range(50)]; print((time.time()-t)/50)
    for k,vs in OPT.items():
        for v in vs:
            if v!=BASE[k]:
                o=dict(BASE,**{k:v})
                try: p=price(o)
                except Exception as e: p=repr(e)
                b=price(BASE); print(k,v,p and (type(p)==str and p or (p[0]-b[0],round(p[1]-b[1],2))),"" if valid(o) else "(invalid alone)")
