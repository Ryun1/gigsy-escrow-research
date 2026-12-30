"""angerman's `hd = #headList`, named once, on every gen7 program with the shared test loop, on s1 and s2"""
import sys, itertools; from pathlib import Path
R=Path(__file__).resolve().parents[3]; sys.path[:0]=[str(R/"lab/r2"),str(R/"lab"),str(Path(__file__).parent)]; sys.setrecursionlimit(100000)
import engine, gen, price, gen7
cfg=gen.load_config("round2"); aw,rf=price.contexts(cfg); d=Path(__file__).parent/"hd"; d.mkdir(exist_ok=True); out=[]
S={"w"+"".join(map(str,c)):gen7.prog(*c) for c in itertools.product((0,),(0,1),(0,1),(0,1),(0,1),(0,1))}
for n in ("s1","s2"): S[n]=" ".join((R/f"candidates/y6/{n}.src").read_text().split())
for n,s in S.items():
    for h in (0,1):
        t="(let (hd #headList) %s)"%s.replace("#headList","hd") if h else s
        f=d/f"{n}-{'hd' if h else 'plain'}.src"; f.write_text(t+"\n"); r=engine.score(engine.Program(str(f)),aw)
        if r: out.append((r["award"],r["bits"],round(r["steps"],1),f.name))
out.sort(); [print(o) for o in out[:14]]; print([o for o in out if o[3][:2] in("s1","s2")])
