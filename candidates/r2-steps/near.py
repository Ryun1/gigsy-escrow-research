"""near.py MAX: price every .src in the working folders that is not marked unsafe; list those under MAX"""
import glob,sys; sys.path[:0]=["lab/r2","lab"]; import engine,gen,price
cfg=gen.load_config("round2"); aw,rf=price.contexts(cfg); o=[]
for f in glob.glob("candidates/**/*.src",recursive=True):
    if "UNSAFE" in f or "blind-b" in f or "HASHONLY" in f or not any(k in f for k in("/y","/x","r2-","r3-")): continue
    try: s=engine.score(engine.Program(f),aw)
    except Exception: continue
    if s and s["award"]<int(sys.argv[1]): o.append((s["award"],s["bytes"],s["bits"],round(s["steps"]),f))
for x in sorted(o)[:40]: print(*x)
