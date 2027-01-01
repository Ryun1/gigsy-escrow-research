"""profile.py: machine steps of each part of best-4996.src on the scored transactions, from a small evaluator of its own. Parts are marked as {name| ...}."""
import sys, json, re, collections
from pathlib import Path
R=Path(__file__).resolve().parents[4]; sys.path[:0]=[str(R/"lab/r2"),str(R/"lab")]
import uplc, engine
from engine import uncbor
CMP="{comparison|(case [#lessThanInteger {start time|[#unIData (case [g [g [#unConstrData range]]] (\\ _ #headList))]} {opens|[#unIData [#headList r9]]}] {signers out|#headList})}"
SIG="{signers out|[#unListData (case {tx fields|(case [#unConstrData tx] (\\ _ [#dropList 7]))} (\\ range "+CMP+"))]}"
ST="{start of search|[(\\ s [(case "+SIG+" s) s]) {search|(\\ x r s (case [#equalsData x owner] [(case r s) s] unit))}]}"
DAT="{datum|(case (case [g (case [g r4] (\\ _ g))] #dropList) (\\ owner r9 "+ST+"))}"
S="{outer|(\\ c [(\\ g {context|(case (case [#unConstrData c] #dropList) (\\ tx r4 "+DAT+"))}) {helper g|(\\ p [#unConstrData (case p (\\ _ #headList))])}])}"
def conv(s):
    s=s.replace("{"," { ").replace("}"," } "); out=[]; 
    ts=re.findall(r"\{ *[^|{}]*\||\}|[()\[\]]|[^\s()\[\]{}]+",s); return ts
ts=conv(S); marks=[]
def read(ps):
    t=ts.pop(0)
    if t[0]=="{": r=read(t[1:-1].strip()); assert ts.pop(0)=="}"; return r
    if t in "([":
        o=[] if t=="(" else ["APP"]
        while ts[0] not in ")]": o.append(read(ps))
        ts.pop(0); return (ps,o)
    return (ps,t)
T=read(""); n=collections.Counter()
plain=lambda x: x[1] if isinstance(x[1],str) else [y if isinstance(y,str) else plain(y) for y in x[1]]
def app(f,a):
    if f[0]=="L": return f[1](a)
    if f[0]=="B":
        xs=f[2]+[a]; return ("B",f[1],xs) if len(xs)<uplc.ARITY[f[1]] else prim(f[1],xs)
    raise Exception(f)
def prim(b,x):
    if b=="unConstrData": return ("P",x[0].v[0],x[0].v[1])
    if b=="unListData": return ("l",x[0].v)
    if b=="unIData": return x[0].v
    if b=="headList": return x[0][1][0]
    if b=="dropList": return ("l",x[1][1][x[0]:])
    if b=="equalsData": return x[0]==x[1]
    if b=="lessThanInteger": return x[0]<x[1]
assert uplc.conv([*plain(T)],[])==uplc.parse((Path(__file__).parent/"best-4996.src").read_text())
def ev(t,e):
    p,h=t
    if isinstance(h,str):
        if h[0]=="#": n[p]+=1+uplc.FORCES.get(h[1:],0); return ("B",h[1:],[])
        n[p]+=1; return e[h] if h in e else ("unit" if h=="unit" else int(h))
    k=h[0] if isinstance(h[0],str) else h[0][1]
    if k=="APP":
        f=ev(h[1],(e)); n[p]+=0
        for a in h[2:]: n[p]+=1; f=app(f,ev(a,e))
        return f
    if k=="\\":
        names=[y[1] for y in h[1:-1]]
        def mk(i,e): n[p]+=1; return ("L",lambda a: (mk(i+1,{**e,names[i]:a}) if i+1<len(names) else ev(h[-1],{**e,names[i]:a})))
        return mk(0,e)
    if k=="case":
        n[p]+=1; s=ev(h[1],e)
        if isinstance(s,bool): return ev(h[2+s],e)
        a=[s[1],("l",s[2])] if s[0]=="P" else [s[1][0],("l",s[1][1:])]
        f=ev(h[2],e)
        for x in a: f=app(f,x)
        return f
d=json.loads((R/"lab/c3/work/time-lock.json").read_text())
for row in [r for r in d["rows"] if r["scored"]]:
    n.clear(); r=ev(T,{}); r=app(r,uncbor(bytes.fromhex(row["runs"][0]))); print(r,sum(n.values()),dict(n))
