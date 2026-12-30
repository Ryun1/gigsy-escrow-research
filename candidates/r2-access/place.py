"""Try every scope for the lets of a genx variant: shifts the empty bytestrings' byte padding. place.py key=val .."""
import sys, itertools; sys.path.insert(0,"candidates/r2-access"); from genx import *
import re
def shells(o):
    B_=B
    r=[f"({B_} ctx @0)"]
    if o["ctxo"]: r+=[f"(case (case [#unConstrData ctx] ({B_} _ #tailList)) ({B_} red more @1))",f"(case more ({B_} purpose nil @2))"]
    else: r+=[f"(case (case [#unConstrData ctx] #dropList) ({B_} tx rem @1))",f"(case rem ({B_} red more @2))",f"(case more ({B_} purpose nil @3))"]
    r+=[f"(case [#unConstrData red] ({B_} tag fields @))",f"(case [#unConstrData {'[f0 ctx]' if o['ctxo'] else 'tx'}] ({B_} zero ins @))",f"(case [#dropList 7 ins] ({B_} range signers @))"]
    return r
def go(o,swap=(0,1)):
    s=build(o,next(iter(orders(o))))
    ls=re.match(r"\(\\ ctx \(let \((.*?)\) \(case \(case \[#unConstrData ctx\]",s,re.S).group(1)
    # split definitions by names in order
    names=list(next(iter(orders(o)))); d={}; rest=ls
    idx=[]; pos=0
    for n in names: i=rest.index(n+" ",pos) if n not in("f0","f1") or True else 0; idx.append(i); pos=i+len(n)+1; 
    toks=uplc.tokens(ls); out_=[]; 
    # reparse: name expr name expr
    ts=list(toks)
    while ts:
        n=ts.pop(0); depth=0; e=[]
        while True:
            t=ts.pop(0); e.append(t); depth+=t in"(["; depth-=t in")]"
            if depth==0: break
        d[n]=" ".join(e)
    inner=s[s.index("(let (datum") if o["dl"] else s.index("(let (funded" if o["fund"] else "(let (lk"):]
    ts=uplc.tokens(inner); depth=0; e=[]
    for t in ts:
        e.append(t); depth+=t in"(["; depth-=t in")]"
        if depth==0: break
    core=" ".join(e); sh=shells(o); L=len(sh); best=[]
    pp=[n for n in names]
    dep={"f0":[],"f1":[],"ada":["f1"] if o["lov"]==1 else [],"find":["f0","f1"],"hd":[],"ff":["f0"]}
    for p in orders(o):
        for lv in itertools.combinations_with_replacement(range(L),len(p)):
            if o["ctxo"] and lv[p.index("f0")]>4: continue
            b=core
            for i in range(L-1,-1,-1):
                for n,l in reversed(list(zip(p,lv))):
                    if l==i: b=f"(let ({n} {d[n]}) {b})"
                b=re.sub("@\\d?",lambda m:b,sh[i],count=1)
            t=uplc.parse(b); best.append((uplc.bits(t),p,lv,b))
    best.sort(key=lambda r:r[0]); return best
if __name__=="__main__":
    o={k:v[0] for k,v in OPT.items()}; o.update(dl=1,fund=1)
    for a in sys.argv[2:]: k,v=a.split("="); o[k]=int(v) if v.isdigit() else v
    b=go(o); r=cost.score(uplc.parse(b[0][3])); print(b[0][:3],r); open(sys.argv[1],"w").write(b[0][3]+"\n")
