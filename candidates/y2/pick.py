"""pick.py IN.tok OUT.tok MAX N: the N cheapest distinct files (by kit price) below MAX"""
import sys; from pathlib import Path
R=Path(__file__).resolve().parents[2]; sys.path[:0]=[str(R/"lab/r2")]
import price,gen,engine
cfg=gen.load_config("round2"); aw,_=price.contexts(cfg); T=Path(sys.argv[1]); o=[]
for t,f in zip(T.read_text().splitlines(),T.with_suffix(".names").read_text().splitlines()):
    try: s=engine.score(engine.Program(R/f),aw)
    except Exception: continue
    if s and s["award"]<int(sys.argv[3]): o.append((s["award"],s["bits"],f,t))
o.sort(); seen=set(); k=[]
for a in o:
    if a[:2]+(len(a[3]),) in seen: continue
    seen.add(a[:2]+(len(a[3]),)); k.append(a)
k=k[:int(sys.argv[4])]; Path(sys.argv[2]).write_text("".join(a[3]+"\n" for a in k)); Path(sys.argv[2]).with_suffix(".names").write_text("".join(a[2]+"\n" for a in k))
for a in k: print(*a[:3])
