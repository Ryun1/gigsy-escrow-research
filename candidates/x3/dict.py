"""dict.py: exact optimum of a hand-listed navigation model. Every site of the 11,153 shape has all its spellings; every subset of helpers
(with every definition) is priced: 5.5 a bit + 6.92 a machine step x how often the site runs in an average award + unConstrData/head/tail/sndPair costs.
B is the consumer's body (unit here, so it adds the same to every spelling)."""
import sys, itertools, re
from pathlib import Path
R=Path(__file__).resolve().parents[2]; sys.path[:0]=[str(R/"lab/r2"),str(R/"lab")]
import engine, uplc
W=engine.W; ST=5.77+1.1536
def bc(i): return W[i]*engine.PRICE_CPU+W[i+1]*engine.PRICE_MEM
BC={"headList":bc(80),"tailList":bc(171),"unConstrData":bc(177),"unIData":bc(179),"sndPair":bc(165)}
H={ # name: (definitions)
 "O":["(\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))","(\\ k x (case [#sndPair [#unConstrData x]] k))","(\\ k x (case [FS x] k))"],
 "FS":["(\\ x (case [#unConstrData x] (\\ _ f f)))","(\\ x [#sndPair [#unConstrData x]])","[O #mkCons]"],
 "F1":["[O (\\ a _ a)]","[O K1]","(\\ x [#headList [FS x]])","(\\ x (case [FS x] (\\ a _ a)))","(\\ x [#headList (case [#unConstrData x] (\\ _ f f))])"],
 "F2":["(\\ x [F1 [F1 x]])","[O [O (\\ a _ _ a)]]","[O2 (\\ a _ _ a)]"],
 "F3":["(\\ x [F1 [F1 [F1 x]]])","(\\ x [F1 [F2 x]])"],
 "K1":["(\\ a _ a)"],
 "O2":["(\\ k [O [O k]])"],
 "OT":["(\\ k x _ [O k x])","(\\ k x _ (case [#unConstrData x] (\\ _ fs (case fs k))))"],
 "OH":["(\\ k [O (\\ h _ [k h])])","(\\ k x [k [F1 x]])"],
 "OD":["(\\ k x _ [k [F1 x]])"],
}
RS=[a.replace("O ","O ") for a in ()]
def rng(): # ways to reach the start time from range g
    f=["[F1 {}]","[#headList [FS {}]]","[O K1 {}]","[O (\\ a _ a) {}]"]; s=set()
    for c in itertools.product(f,repeat=3):
        x="g"
        for p in c: x=p.format(x)
        s.add(f"[#unIData {x}]")
    for p in f: s|={f"[#unIData {p.format('[F2 g]')}]",f"[#unIData [F2 {p.format('g')}]]"}
    s|={"[#unIData [F3 g]]","[#unIData [[O [O [O (\\ a _ _ _ a)]]] g]]","[[O [O [O (\\ a _ _ _ [#unIData a])]]] g]","[#unIData [[O2 [O (\\ a _ _ _ a)]] g]]","[[OH [OH [OH #unIData]]] g]","[[OH #unIData] [F2 g]]","[[OT [OT [O (\\ a _ [#unIData a])]]] g unit unit]"}
    return sorted(s)
S={ # site: (runs in an average award, spellings)
 "ctx":(1,["[O [O (\\ i t r unit)]]","[O2 (\\ i t r unit)]","(\\ c (case [FS c] (\\ x r (case [FS x] (\\ i t unit)))))","(\\ c (case [FS c] [O (\\ i t r unit)]))"]),
 "info":(1,["(case m [O (\\ w o _ unit)])","(case m [OT (\\ w o unit)])","(case m (\\ i _ (case [FS i] (\\ w o unit))))","(case [FS [#headList m]] (\\ w o unit))","[O (\\ w o unit) [#headList m]]"]),
 "datum":(1,["(case o [O [O (\\ p d _ _ unit)]])","(case o [O2 (\\ p d _ _ unit)])","(case o [OT [O (\\ p d _ unit)]])","(case o [OT [OT (\\ p d unit)]])","(case o [OD [O (\\ p d unit)]])","(case o [O [OT (\\ p d _ unit)]])","(case [FS [F1 [#headList o]]] (\\ p d unit))","[O (\\ p d unit) [F1 [#headList o]]]","[O [O (\\ p d _ unit)] [#headList o]]","[OH [O (\\ p d unit)] [#headList o]]"]),
 "input":(1.5,["[O (\\ r s unit)]","(\\ i (case [FS i] (\\ r s unit)))"]),
 "value":(1,["[O (\\ _ #headList) x]","[#headList [#tailList [FS x]]]","(case [FS x] (\\ _ #headList))"]),
 "winner":(1,["[#unConstrData [F1 w]]","[O (\\ c _ [#unConstrData c]) w]","[OH #unConstrData w]","[#unConstrData [#headList [FS w]]]","[#unConstrData [O K1 w]]","[#unConstrData [O (\\ a _ a) w]]"]),
 "start":(0,rng())}
names=set(H)
def used(s): return set(re.findall(r"\b(O2|OT|OH|OD|O|FS|F1|F2|F3|K1)\b",s))
def term(s):
    env=sorted(set(re.findall(r"[A-Za-z_]\w*",re.sub(r"#\w+","",s)))-{"case","unit"})
    return uplc.conv(uplc.read(uplc.tokens(s)),env)
def meas(t):
    k=t[0]; n=1; c=BC.get(t[1],0) if k=="builtin" else 0
    for x in ([t[1]] if k in("lam","force","delay") else [t[1],t[2]] if k=="app" else [t[1],*t[2]] if k=="case" else []):
        a,b=meas(x); n+=a; c+=b
    return n,c
def calls(s):
    return [x for x in re.findall(r"\b(O2|OT|OH|OD|O|FS|F1|F2|F3|K1)\b",s)]
import functools
def solve(defs):
    """defs: chosen definition of each helper in the set -> (value, spellings) or None"""
    if any(not used(d)<=set(defs) for d in defs.values()): return None
    o=[]; left=dict(defs)
    while left:
        r=[n for n,d in left.items() if used(d)<=set(o)]
        if not r: return None
        o+=r
        for n in r: left.pop(n)
    run={}; v=0
    for n in o:
        d=defs[n]; m,c=M(d); body=m*ST+c+sum(run[x] for x in calls(d))
        v+=(BT(d)+8)*5.5+3*ST; run[n]=body-ST      # its first lambda is made once; let = app + lam
    pick={}
    for s,(k,alts) in S.items():
        b=None
        for a in alts:
            if used(a)<=set(defs):
                m,c=M(a); x=BT(a)*5.5+k*(m*ST+c+sum(run[y] for y in calls(a)))
                if b is None or x<b[0]: b=(x,a)
        if b is None: return None
        v+=b[0]; pick[s]=b[1]
    return v,pick
M=functools.lru_cache(None)(lambda s: meas(term(s))); BT=functools.lru_cache(None)(lambda s: uplc.bits(term(s),0))
res=[]; tried=0
for n in range(1,7):
    for hs in itertools.combinations(H,n):
        for ds in itertools.product(*[H[h] for h in hs]):
            d=dict(zip(hs,ds)); tried+=1; r=solve(d)
            if r: res.append((r[0],d,r[1]))
res.sort(key=lambda x:x[0]); seen=set()
base=solve({"O":H["O"][0],"F1":H["F1"][0]}); print("dictionaries tried",tried,"feasible",len(res)); print("base (opener + first):",round(base[0]))
for v,d,p in res[:14]:
    print(round(v),{k:x for k,x in d.items()}); 
print("best spellings:",res[0][2]); print("second:",res[1][2])
import collections
b=collections.OrderedDict()
for v,d,p in res: b.setdefault(tuple(d),v)
print("best per helper set:",[(round(v)," ".join(k)) for k,v in list(b.items())[:14]])
