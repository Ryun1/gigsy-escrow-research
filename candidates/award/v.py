import sys, itertools; sys.path.insert(0,'lab')
import uplc, cost
F0="(\\ x (case [#unConstrData x] (\\ _ #headList)))"; F1="(\\ x [#headList (case [#unConstrData x] (\\ _ #tailList))])"
DEF=dict(
 find="""(\\ cmp k v raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [#equalsData [k h] v] [(\\ z (case [#equalsData [cmp h] [cmp z]] z)) (case t [s s])] h))])""",
 sig="(case signers [find (\\ x x) (\\ x x) [f0 datum]])", own="(case ins [find (\\ i [f0 [f0 [f1 i]]]) f0 [f0 purpose]])",
 outs="(case ins (\\ _ #tailList))", payout="(case OUTS [find (\\ x x) (\\ o (case [funded VAL(o)] datum [f0 o])) addr])",
 A="(case fields (\\ addr end (case end error [#equalsData [(\\ _ [f0 [f0 addr]]) PAYOUT]])))",
 R="(\\ _ (case fields error [#lessThanEqualsInteger [#unIData [f0 [f0 [f0 range]]]] [#unIData [f1 datum]]]))",
 lets="datum [f0 [f1 purpose]] funded [#lessThanEqualsInteger VAL([f1 OWN])]", fin="(case [(case tag A R) SIG] unit)", helpers=[("f0",F0),("f1",F1),("ada","[#lookupCoin $ $]"),("find",None)])
import re
def val(s,lov):
    while "VAL(" in s:
        i=s.index("VAL("); d=0; j=i+3
        while True:
            d+=s[j]=="("; d-=s[j]==")"; j+=1
            if d==0: break
        a=s[i+4:j-1]; s=s[:i]+(f"[lov {a}]" if lov else f"[ada [#unValueData [f1 {a}]]]")+s[j:]
    return s
def build(order=None,cut=0,lov=0,**kw):
    d={**DEF,**kw}; h=dict(d["helpers"]); h["find"]=d["find"]
    if lov: h.pop("ada",0); h["lov"]="(\\ o [#lookupCoin $ $ [#unValueData [f1 o]]])"
    order=order or list(h)
    s=d["fin"].replace(" A "," "+d["A"]+" ").replace(" R)"," "+d["R"]+")").replace("SIG",d["sig"]).replace("PAYOUT",d["payout"]).replace("OUTS",d["outs"])
    L=d["lets"].replace("OWN",d["own"])
    b=f"(case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more (case more (\\ purpose nil (case [#unConstrData red] (\\ tag fields (case [#unConstrData tx] (\\ _ ins (case [#dropList 7 ins] (\\ range signers (let ({L}) {s})"; b+=")"*(b.count("(")-b.count(")"))
    b="(let (%s) %s)"%(" ".join(f"{n} {h[n]}" for n in order[cut:]),b)
    if cut: b="(letc (%s) %s)"%(" ".join(f"{n} {h[n]}" for n in order[:cut]),b)
    return val(f"(\\ ctx {b})",lov)
def best(name,save=None,**kw):
    d={**DEF,**kw}; out=None
    for lov in (0,1):
        names=[n for n,_ in d["helpers"]]
        if lov: names=["lov" if n=="ada" else n for n in names]
        cand=[]
        for p in itertools.permutations(names):
            for cut in (0,3,4):
                if cut>len(p): continue
                s=build(list(p),cut,lov,**kw)
                try: t=uplc.parse(s)
                except NameError: continue
                cand.append((uplc.size(t)*44+14*(0 if cut else 1)*(cut or 4>0),uplc.bits(t),s,p,cut))
        if not cand: continue
        cand.sort(key=lambda c:c[:2])
        try: r=cost.score(uplc.parse(cand[0][2]))
        except uplc.Fail: print(f"{name} lov{lov}: FAILS"); continue
        x=(r["award"],cand[0][2]); out=min(out or x,x)
        print(f"{name:28} lov{lov}: award {r['award']} {r['bytes']}B {r['bits']}b {r['steps']:.1f} steps {cand[0][3]} cut{cand[0][4]}")
    if save and out: open(f"candidates/award/{save}.src","w").write(out[1]+"\n")
    return out
