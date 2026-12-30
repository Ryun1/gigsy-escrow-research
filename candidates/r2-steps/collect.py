"""collect.py MAX SMOOTH OUT.tok DIR..: .src files at MAX or less (or smooth at SMOOTH or less) under the folders, one per structure (names and the order of
equalsData's two arguments ignored), cheapest first by smooth price; writes tokens to OUT.tok and prints the list"""
import glob,sys; from pathlib import Path; sys.path[:0]=["lab/r2","lab"]; import engine,gen,price,uplc,export
cfg=gen.load_config("round2"); aw,rf=price.contexts(cfg); seen={}; err=0
C0=engine.constant; dt=lambda y,v: engine.D("C",(1,[])) if y=="data" and str(v)==str(KD) else C0(y,v)
KD=None
def tree(it,env):
    k=next(it)
    if k=="v": return ("v",len(env)-1-max(i for i,x in enumerate(env) if x==(n:=NM(next(it))))) if False else var(it,env)
    if k=="l": x=next(it); return ("l",tree(it,env+[x]))
    if k=="a":
        f=tree(it,env); x=tree(it,env)
        if f[0]=="a" and f[1]==("b","equalsData"): p,q=sorted((f[2],x),key=repr); return ("a",("a",f[1],p),q)
        return ("a",f,x)
    if k=="c": n=int(next(it)); return ("c",)+tuple(tree(it,env) for _ in range(n+1))
    if k=="s": i=next(it); n=int(next(it)); return ("s",i)+tuple(tree(it,env) for _ in range(n))
    if k in("f","z"): return (k,tree(it,env))
    if k in("b","ki","ky"): return (k,next(it))
    return (k,)
def var(it,env): x=next(it); return ("v",env[::-1].index(x))
def main():
    global KD,err
    mx,sm,out,*dirs=sys.argv[1:]; engine.constant=lambda y,v: engine.D("C",(1,[])) if y=="data" else C0(y,v)
    for d in dirs:
        for f in glob.glob(d+"/**/*.src",recursive=True):
            if "PRICE-ONLY" in f: continue
            try:
                txt=Path(f).read_text(); engine.constant=C0; s=engine.score(engine.Program(f),aw)
                if not s: continue
                smooth=s["award"]-44*s["bytes"]+5.5*s["bits"]
                if s["award"]>float(mx) and smooth>float(sm): continue
                if "(data " in txt.replace("(data 82d87980d87a80)",""): err+=1; continue
                engine.constant=lambda y,v: engine.D("C",(1,[])) if y=="data" else C0(y,v); tk=export.tokens(uplc.parse(txt)); k=repr(tree(iter(tk.split()),[]))
            except Exception as e: err+=1; continue
            if k not in seen or len(f)<len(seen[k][4]): seen[k]=(round(smooth,1),s["award"],s["bits"],round(s["steps"]),f,tk)
    o=sorted(seen.values()); Path(out).write_text("".join(x[5]+"\n" for x in o))
    for i,x in enumerate(o): print(i,*x[:5])
    print("skipped",err,file=sys.stderr)
main()
