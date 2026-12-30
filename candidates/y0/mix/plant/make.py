"""planted tests for Y2's beam: exact programs, each longer than a known version (c10 11,047, smooth 10,925.6; e1 smooth 10,958.6)"""
import sys; from pathlib import Path
R=Path(__file__).resolve().parents[4]; sys.path[:0]=[str(R/"lab/r2"),str(R/"lab")]; sys.setrecursionlimit(100000)
import engine, gen, price
cfg=gen.load_config("round2"); aw,rf=price.contexts(cfg); D=Path(__file__).parent/"src"
s=(R/"candidates/y0/mix/h/c10.src").read_text()
def rep(s,a,b,n=1): assert s.count(a)==n,(s.count(a),a); return s.replace(a,b)
P={}
P["p1-eta"]=rep(s,"[open (\\ _ #headList)","[open (\\ _ b [#headList b])")
P["p2-two"]=rep(P["p1-eta"],"(case txr (\\ _ #headList))","[#headList [#tailList txr]]")
i=s.index("(\\ _ [open [open [open"); 
t=rep(s," range] error unit"," error unit") if " range] error unit" in s else None
if t:
    t=rep(t,"(case [(case [#unMapData","(case (case [#unMapData")
    t=rep(t,"(\\ _ [open [open [open","(\\ _ [[open [open [open"); j=t.index("tag))]]])")+len("tag))]]]"); t=t[:j]+" range]"+t[j:]
    j=t.index("(\\ w (case [#equalsData"); k=t.index("#chooseList))",j)
    P["p3-range"]=t[:j]+"(\\ w extra rest [("+t[j+len("(\\ w ("):k]+"#chooseList) extra rest range])"+t[k+len("#chooseList))"):]
P["p4-value"]=(R/"candidates/y8/v1-c10-inside.src").read_text(); P["p5-nil"]=(R/"candidates/y6/s1.src").read_text()
for n,t in P.items():
    f=D/(n+".src"); f.write_text(t); p=engine.Program(str(f)); r=engine.score(p,aw); print(n,r and (r["award"],r["bits"],round(r["steps"],1)), "smooth", r and round(r["award"]-44*((r["bits"]+7)//8)+5.5*r["bits"],1))
