"""comboz.py PART OF: exact mixes on lead-b/zero-best's forms. Covers what q10-nil/exsweep.py does not (Constr z [signer], unit guard, ada bound anywhere, op-by-tag bases)."""
import itertools,sys,json; sys.path.insert(0,'lab')
import uplc,cost
LE="#lessThanEqualsInteger"
OPT=dict(base=("sel","op","opx","opopen"),chk=("cons","list"),guard=("unit","false","flag"),knot=("w","flip","tie"),args=("kvc","kr","vkc"),
 hd=(0,1),f1=("tail","case"),lov=(0,1),ff=("","w","c","cw"),dat=("let","inline"),ada=(0,1,2,3,4,5),swap=(0,1),held=("funded","own"))
def build(o):
    H="hd" if o['hd'] else "#headList"; a=o['args']
    two=lambda u:(lambda e:f"[ff {e}]") if u in o['ff'] else (lambda e:f"[f0 [f0 {e}]]")
    F1=f"f1 (\\ x [{H} (case [#unConstrData x] (\\ _ #tailList))])" if o['f1']=="tail" else f"f1 (\\ x (case [#unConstrData x] (\\ _ f (case f (\\ _ {H})))))"
    E=f"[#equalsData {two('c')('[f1 h]')} {two('c')('z')}]"
    M={"unit":f"(case (case c {E} unit) z)","false":f"(case (case c {E} false) z)","flag":f"(case c (case {E} z) z)"}[o['guard']]
    LAM="(\\ s h t (case [#equalsData [k h] v] [(\\ z %s) (case t [s s])] (case c [f1 h] v)))"%M
    LAMT="(\\ s l (case l (\\ h t (case [#equalsData [k h] v] [(\\ z %s) [s s t]] (case c [f1 h] v)))))"%M
    K={"w":f"[(\\ w (case [#unListData raw] [w w])) {LAM}]","flip":f"(case [#unListData raw] [(\\ w [w w]) {LAM}])","tie":f"[(\\ s [s s [#unListData raw]]) {LAMT}]"}[o['knot']]
    FI=f"find (\\ {dict(kvc='k v c raw _',kr='k raw _ v c',vkc='v k c raw _')[a]} {K})"
    call=lambda l,k,v,c:{"kvc":f"(case {l} [find {k} {v} {c}])","kr":f"[(case {l} [find {k}]) {v} {c}]","vkc":f"(case {l} [find {v} {k} {c}])"}[a]
    L=(lambda e:f"[ada {e}]") if o['lov'] else (lambda e:f"[ada [#unValueData [f1 {e}]]]")
    AD="ada (\\ o [#lookupCoin $ $ [#unValueData [f1 o]]])" if o['lov'] else "ada [#lookupCoin $ $]"
    D="datum" if o['dat']=="let" else "[f0 [f1 purpose]]"
    own=call("ins","f0","[f0 purpose]","false"); sg=call("signers","(\\ x x)",f"[f0 {D}]","true"); mk="datum" if o['chk']=="list" and o['dat']=="let" else "red"
    if o['held']=="funded": hold=f"funded [{LE} {L(own)}]"; t=f"[funded {L('o')}]"
    else: hold=f"own {own}"; t=f"[{LE} {L('own')} {L('o')}]"
    key=f"(\\ o (case {t} {mk} [f0 o]))"; O="(case ins (\\ _ #tailList))"
    if a=="vkc": FK=f"(\\ v c (case OO [find v {key} c]))"
    PAY=f"(case fields (case {O} [find {key}]) %s)"
    if o['base']!="sel" and a!="kr": return None
    if o['base']=="sel":
        if a=="kr": return None
        TM=f"[{LE} [#unIData {two('w')('[f0 range]')}] [#unIData [f1 {D}]]]"
        fk=f"[find {key}]" if a=="kvc" else f"(\\ w [find w {key}])"
        X=f"(case (case tag {O} {TM}) (case fields {fk} purpose))"
        X=f"[f0 {X}]" if o['chk']=="cons" else f"(case [#unConstrData [f0 {X}]] (\\ q (case q {H} #listData)))"
        S=sg if o['chk']=="list" else f"[#constrData z [#mkCons {sg} nil]]"
        fin=f"(case [#equalsData {S if o['swap'] else X} {X if o['swap'] else S}] unit)"
    else:
        B=lambda x:f"[{LE} [#unIData {x}] [#unIData [f1 {D}]]]"
        if o['chk']=="list":
            if o['base']!="opopen": return None
            pre=f"(case tag (\\ x [#equalsData (case [#unConstrData x] (\\ q (case q {H} #listData)))]) (\\ x _ {B('x')}))"; r=two('w')('range'); S=sg; X=f"[f0 {PAY%r}]"
        else:
            S=f"[#constrData z [#mkCons {sg} nil]]"; r=two('w')('range')
            if o['base']=="op": pre=f"(case tag #equalsData (\\ x _ {B('x')}))"; X=f"[f0 {PAY%f'(case tag error {r})'}]"
            elif o['base']=="opx": pre=f"(case tag (\\ s [#equalsData [#constrData z [#mkCons s [#tailList fields]]]]) (\\ _ x {B('x')}))"; X=f"[f0 {PAY%r}]"; S=sg
            else: return None
            if o['base']=="opx": return None if o['swap'] else wrap(o,F1,FI,AD,hold,H,f"(case [{pre} {S} {X}] unit)")
        fin=f"(case [{pre} {X} {S}] unit)"
        if o['swap']: 
            if o['base']!="op": return None
            fin=f"(case [{pre.replace('(\\ x _','(\\ _ x')} {S} {X}] unit)"
    return wrap(o,F1,FI,AD,hold,H,fin)
def wrap(o,F1,FI,AD,hold,H,b):
    A=[""]*6; A[o['ada']]=AD
    if o['lov'] and o['ada']==0: F0i=1
    b=f"(let ({'datum [f0 [f1 purpose]] ' if o['dat']=='let' else ''}{A[5]} {hold}) {b})"
    b=f"(case [#unConstrData tx] (\\ z ins (case [#dropList 7 ins] (\\ range signers {b}))))"
    b=f"(case [#unConstrData red] (\\ tag fields (let ({A[4]}) {b})))"
    b=f"(case more (\\ purpose nil (let ({A[3]}) {b})))"
    b=f"(case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more (let ({A[2]}) {b})))))"
    f0=f"f0 (\\ x (case [#unConstrData x] (\\ _ {H})))"; FF="ff (\\ x [f0 [f0 x]])" if o['ff'] else ""
    return f"(\\ ctx (let ({'hd #headList' if o['hd'] else ''} {f0} {A[0] if not o['lov'] else ''} {F1} {A[0] if o['lov'] else ''} {FF} {FI} {A[1]}) {b}))"
if __name__=="__main__":
    part,of=int(sys.argv[1]),int(sys.argv[2]); R=[]; n=bad=0
    rt={}
    for i,v in enumerate(itertools.product(*OPT.values())):
        o=dict(zip(OPT,v)); key=tuple(x for k,x in o.items() if k not in("ada","swap"))
        if hash(repr(key).__len__()*0+sum(map(ord,repr(key))))%of!=part: continue
        s=build(o)
        if s is None: continue
        s=s+")"*(s.count("(")-s.count(")")); t=uplc.parse(s); n+=1; b=uplc.bits(t)
        if 5.5*b+2900>13400: continue
        if key not in rt:
            try: rt[key]=cost.score(t)
            except (uplc.Fail,AssertionError): rt[key]=None
        r=rt[key]
        if r is None: bad+=1; continue
        sz=uplc.size(t); aw=__import__('math').ceil(sz*44+r['mem']*.0577+r['cpu']*.0000721); R.append((aw,b,round(r['steps'],1),o,s))
    R.sort(key=lambda x:x[:3]); json.dump(R[:200],open(f"comboz-{part}.json","w")); print(n,"built",len(R),"priced",bad,"fail"); seen={}
    for r in R:
        k=(r[3]['base'],r[3]['chk'])
        if seen.get(k,0)<2: seen[k]=seen.get(k,0)+1; print(r[0],r[1],r[2],' '.join(f"{a}={b}" for a,b in r[3].items() if b not in(0,"")))
    print("smallest",[(r[0],r[1],r[2]) for r in sorted(R,key=lambda r:r[1:3])[:3]])
