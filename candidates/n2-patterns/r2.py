from r import *
import r
# lov q = lovelace of the value heading q (the fields after an output's address); replaces the ada let
def lov(pos=3,**o):
    n={**N,**o}; L="(\\ q [#lookupCoin $ $ [#unValueData [#headList q]]])"
    f=n["find"].replace("MISS",n["miss"]).replace("HIT",n["hit"])
    d=[f"op {n['op']}",f"cred {n['cred']}",f"find {f}"]; 
    if pos<=3: d.insert(pos,"lov "+L)
    k=dict(funded="(let (funded [#lessThanEqualsInteger [op (\\ _ lov) [find op ref false inputs]]]) BODY)",lov="[lov q]"); k.update(o)
    s=src(defs="X",**k).replace("(let (X ada [#lookupCoin $ $]) ",f"(let ({' '.join(d)}) ")
    if pos>3: s=s.replace("(case more ","(let (lov "+L+") (case more ",1)+")"
    return s
def show1(name,s):
    try: t=uniq(named(uplc.parse(s))); b=bitsof(t); rt=runtime(comp(t))
    except Exception as e: print(name,"FAIL",type(e).__name__,e); return
    print(f"{name:14}","FAIL priced award" if rt is None else f"award {award(b,rt):.1f} bits {b} rt {rt:.1f}",flush=True); open(f"r-{name}.src","w").write(show(t)+"\n")
if __name__=="__main__":
    for p in (0,1,2,3): show1(f"lov{p}",lov(p))
