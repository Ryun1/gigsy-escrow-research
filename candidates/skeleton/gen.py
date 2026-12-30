"""Toggle generator: builds variants of the record from pieces and scores them for every let order."""
import itertools, sys
from pathlib import Path
H=Path(__file__).resolve().parent; sys.path.insert(0,str(H.parent.parent/'lab'))
import uplc,cost
BASE=dict(
 f0=r"(\ x (case [#unConstrData x] (\ _ #headList)))",
 f1=r"(\ x [#headList (case [#unConstrData x] (\ _ #tailList))])",
 ada="[#lookupCoin $ $]",
 find=r"""(\ cmp k v raw _ [(\ w (case [#unListData raw] [w w])) (\ s h t (case [#equalsData [k h] v]
        [(\ z (case [#equalsData [cmp h] [cmp z]] z)) (case t [s s])] h))])""")
P=dict(
 CRED=r"(\ i [f0 [f0 [f1 i]]])", DATUM="[f0 [f1 purpose]]", CREATOR="[f0 datum]", DEADLINE="[f1 datum]", MARK="datum",
 OWNV="[ada [#unValueData [f1 [f1 OWN]]]]", OUTV="[ada [#unValueData [f1 o]]]",
 OWN="(case ins [find CRED f0 [f0 purpose]])",
 SIGN=r"(case signers [find (\ x x) (\ x x) CREATOR])",
 ELIG=r"(\ o (case [funded OUTV] MARK [f0 o]))",
 PAIDK=r"[(\ _ [f0 [f0 addr]]) FOUT]",
 FOUT=r"(case (case ins (\ _ #tailList)) [find (\ x x) ELIG addr])",
 LATE="[#lessThanEqualsInteger [#unIData [f0 [f0 [f0 range]]]] [#unIData DEADLINE]]",
 DISP=r"(case tag (case fields (\ addr end (case end error [#equalsData PAIDK]))) (\ _ (case fields error LATE)))",
 INNER="(case [DISP SIGN] unit)",
 LETS="(let (datum DATUM funded [#lessThanEqualsInteger OWNV]) INNER)",
 BODY=r"""(case (case [#unConstrData ctx] #dropList) (\ tx rem (case rem (\ red more (case more (\ purpose _
 (case [#unConstrData red] (\ tag fields (case [#unConstrData tx] (\ _ ins (case [#dropList 7 ins] (\ range signers LETS))))))))))))""")
def build(over={}, binds=None, order=None, letc=0):
    import re
    p={**P,**{k:v for k,v in over.items() if k.isupper()}}; b=dict(BASE if binds is None else binds); b.update({k:v for k,v in over.items() if not k.isupper()})
    def exp(s):
        while True:
            m=re.search(r"(?<![A-Za-z#])[A-Z][A-Z]+[0-9]*(?![A-Za-z])",s)
            if not m: return s
            s=s[:m.start()]+p[m.group()]+s[m.end():]
    order=list(order or b)
    body=exp(p["BODY"])
    a,c=order[:len(order)-letc],order[len(order)-letc:]
    if c: body="(letc ("+" ".join(f"{n} {exp(b[n])}" for n in c)+")\n "+body+")"
    if a: body="(let ("+"\n ".join(f"{n} {exp(b[n])}" for n in a)+")\n "+body+")"
    return r"(\ ctx "+body+")"
def best(name,over={},binds=None,save=True):
    b=dict(BASE if binds is None else binds); b.update({k:v for k,v in over.items() if not k.isupper()})
    res=[]; run={}
    for o in itertools.permutations(b):
        for lc in (0,*range(3,len(b)+1)):
            src=build(over,binds,o,lc)
            try: t=uplc.parse(src)
            except NameError: continue
            try:
                key=lc
                if key not in run: s=cost.score(t); run[key]=s
                s=run[key]; n=uplc.size(t); import math
                res.append((math.ceil(n*44+s['mem']*.0577+s['cpu']*.0000721),uplc.bits(t),n,s['steps'],lc,o,src))
            except uplc.Fail: print(name,'FAILS'); return None
    if not res: print(name,'no valid order'); return None
    r=min(res,key=lambda r:(r[0],r[1])); mb=min(res,key=lambda r:r[1])
    rt=min(v['mem']*.0577+v['cpu']*.0000721 for v in run.values())
    print(f"{name:28} award {r[0]} {r[2]}B {r[1]} bits {r[3]:.1f} steps letc{r[4]} {'.'.join(r[5])} | min bits {mb[1]} | runtime {rt:.0f} linear {mb[1]*5.5+rt:.0f}",flush=True)
    if save: (H/f"{name}.src").write_text(r[6]+"\n")
    return r
