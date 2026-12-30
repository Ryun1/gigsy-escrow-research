"""Z1's padding move on the c family: leave k ignored []s waiting and drop them in the last branch, (\ _ .. unit)"""
import sys; from pathlib import Path
R=Path(__file__).resolve().parents[3]; sys.path[:0]=[str(R/"lab/r2"),str(R/"lab")]; sys.setrecursionlimit(100000)
import engine, gen, price
cfg=gen.load_config("round2"); aw,rf=price.contexts(cfg); d=Path(__file__).parent/"p"; d.mkdir(exist_ok=True)
src=sorted((R/"candidates/y0/mix/h").glob("c*.src"),key=lambda f:int(f.stem[1:]))+[R/"candidates/x8/e1.src"]; out=[]
for f in src:
    s=f.read_text()
    for a in (0,1):
        for b in (0,1,2):
            t=s
            if a: assert t.count("(\\ own opt _ ")==1; t=t.replace("(\\ own opt _ ","(\\ own opt ")
            for _ in range(b):
                o="(\\ poster dl nil _ " if "dl nil _" in t else "(\\ poster dl _ _ " if "dl _ _ " in t else "(\\ poster dl _ "
                if o not in t: break
                t=t.replace(o,o[:-2])
            k=a+b
            if k: assert t.count(" error unit")==1; t=t.replace(" error unit"," error (\\ "+"_ "*k+"unit)")
            g=d/f"{f.stem}-{a}{b}.src"; g.write_text(t); p=engine.Program(str(g)); r=engine.score(p,aw); q=engine.score(p,rf)
            if r and q: out.append((r["award"],r["bits"],round(r["steps"],1),q["award"],g.name))
out.sort(); print(len(out)); [print(o) for o in out[:14]]
