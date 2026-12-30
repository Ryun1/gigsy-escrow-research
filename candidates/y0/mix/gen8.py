r"""kenerik's named first-field helper, first = open (\ a _ a), in c10, c11 and e1: for the winner's credential, for the refund's start, or both"""
import sys; from pathlib import Path
R=Path(__file__).resolve().parents[3]; sys.path[:0]=[str(R/"lab/r2"),str(R/"lab")]; sys.setrecursionlimit(100000)
import engine, gen, price
cfg=gen.load_config("round2"); aw,rf=price.contexts(cfg); d=Path(__file__).parent/"k"; d.mkdir(exist_ok=True); out=[]
def rep(s,a,b): assert s.count(a)==1,(s.count(a),a); return s.replace(a,b)
for n,f in (("c10","y0/mix/h/c10"),("c11","y0/mix/h/c11"),("e1","x8/e1")):
    s0=" ".join((R/f"candidates/{f}.src").read_text().split())
    for key in (0,1):
        for start in (0,1):
            for inline in (0,1):
                if not (key or start) and inline: continue
                s=s0
                F=(lambda x:"[first %s]"%x) if not inline else (lambda x:"[open (\\ a _ a) %s]"%x)
                if key: s=rep(s,"(case [#unConstrData w] (\\ _ #headList))",F("w"))
                if start:
                    if n=="e1": s=rep(s,"(\\ _ [open (\\ s _ (case [#lessThanEqualsInteger [#unIData s]","(\\ _ b (case [#lessThanEqualsInteger [#unIData %s]"%F("b")); i=s.index("%s]"%F("b")); j=s.index("))]",i); s=s[:j]+")"+s[j+3:]
                    else: s=rep(s,"[open [open [open (\\ s _ _ _ (case [#lessThanEqualsInteger [#unIData s]","(\\ b (case [#lessThanEqualsInteger [#unIData %s]"%F(F(F("b")))); i=s.index(F(F(F("b")))); j=s.index("))]]]",i); s=s[:j]+"))"+s[j+5:]
                if (key or start) and not inline:
                    # bind first inside open's scope: wrap the main term, which starts right after the let list
                    j=s.index("[open [open (\\ ins"); assert s.endswith(")"); s=s[:j]+"(let (first [open (\\ a _ a)]) "+s[j:-1]+"))"
                g=d/f"{n}-key{key}-start{start}-{'inline' if inline else 'named'}.src"; g.write_text(s+"\n")
                try: p=engine.Program(str(g)); r=engine.score(p,aw); q=engine.score(p,rf); out.append((r["award"],r["bits"],round(r["steps"],1),q and q["award"],g.name))
                except Exception as e: print(g.name,type(e).__name__,str(e)[:100])
for o in sorted(out): print(o)
