"""part2.py SEED BITCAP SECONDS NODE: one-place edits inside one subtree (NODE = redeemer | loop) that close some or all holes and break nothing else."""
import sys; ARG=sys.argv[:]; sys.argv=[ARG[0],ARG[1],"13400","0"]
exec(open(__file__.replace("part2","repair")).read().split("import random")[0].split("def loc")[0])
import random
cap=int(ARG[2]); TM=float(ARG[3])
def isnode(x,env):
    if ARG[4]=="redeemer": return x[0]=="c" and x[1][0]=="a" and x[1][1]==("b","unConstrData") and x[1][2][0]=="v" and x[1][2][1].startswith("red")
    return x[0]=="l" and x[1][0]=="s" and x[2][0]=="a" and x[2][2][0]=="l" and x[2][2][1].startswith("r")
def find(x,env,put):
    if isnode(x,env): yield x,env,put; return
    k=x[0]
    if k=="l": yield from find(x[2],(*env,x[1]),lambda y:put(("l",x[1],y)))
    elif k=="a": yield from find(x[1],env,lambda y:put(("a",y,x[2]))); yield from find(x[2],env,lambda y:put(("a",x[1],y)))
    elif k=="c":
        yield from find(x[1],env,lambda y:put(("c",y,x[2])))
        for i,b in enumerate(x[2]): yield from find(b,env,lambda y,i=i:put(("c",x[1],(*x[2][:i],y,*x[2][i+1:]))))
locs=list(find(t0,(),lambda y:y)); print("subtrees",len(locs),flush=True)
L=list(edits(*locs[0])); random.Random(3).shuffle(L); print(len(L),"edits, cap",cap,"seed",core.bitsof(t0),flush=True)
T0=time.time(); n=k=0; found={}
for t in L:
    if time.time()-T0>TM: print("time limit"); break
    n+=1; b=core.bitsof(t)
    if b>cap: continue
    k+=1; f=core.comp(t)
    try:
        fx=tuple(i for i,(r,w) in enumerate(bad) if core.allowed(f,r)==w)
        if not fx or any(core.allowed(f,r)!=w for r,w in AW[:1]+AW[-1:]+good+AW[1:-1]): continue
        d=len(check.quick(core.db(t)))
    except (RecursionError,TypeError): continue
    rt=core.runtime(f); a=round(core.award(b,rt)); key=(fx,d)
    if key not in found or a<found[key][0]: found[key]=(a,b,core.show(t)); print("PART fixes",fx,"of",len(bad),"diffs",d,"bits",b,"award",a,flush=True); (H/f"UNSAFE-part-{Path(ARG[1]).stem[-6:]}-{'_'.join(map(str,fx))}-{d}.src").write_text(core.show(t)+"\n")
print("tried",k,"of",n,"in",f"{time.time()-T0:.0f}s, kinds",len(found))
