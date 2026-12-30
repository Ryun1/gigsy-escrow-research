"""ctlrun.py PLANT PREFIX: raises one common limit for every convention and caller until a convention is complete and no other can still beat it"""
import sys,os,re,json,subprocess,shutil; import control as C, controlo as M
plant,pre=sys.argv[1:3]; x,h,d=M.load(plant); subprocess.run([sys.executable,"tok.py",plant],stdout=open(pre+".tok","w"))
ds,info=M.jobs(plant,pre+".0",0,0); nc=len(info); best=C.size(d)+sum(i["around"] for i in info); print("plant: helper + callers' glue",best)
found={}; low={(n,c):0 for n in ds for c in range(nc)}; sols={}; L=8; rnd=0; sharp=pre+".fresh"
def lb(n): return C.size(C.uplc.read(C.uplc.tokens(ds[n])))+sum(found.get((n,c),low[(n,c)]+1) for c in range(nc))
while True:
    todo={k for k in low if k not in found and lb(k[0])<best}
    if not todo: break
    j=f"{pre}.{rnd}"; M.jobs(plant,j,L,L,todo); env=dict(os.environ,PROG=pre+".tok",SHARP=sharp); subprocess.run([sys.executable,"run.py",j,j+".log","30"],env=env); sharp=j+".sharp"; bad=0
    for l in open(j+".log"):
        p=l.rstrip("\n").split("|",6)
        if p[0]=="JOB":
            n,c=p[1].split("@c"); k=(n,int(c)); m=re.match(r"least (-?\d+)",p[4]); cut="CUT" in p[3]
            if m: found[k]=int(m[1])
            elif not cut: low[k]=L
            else: bad+=1; low[k]=low[k]
        if p[0]=="SOL": sols.setdefault(p[1],[]).append(p[2:])
    full=[n for n in ds if all((n,c) in found for c in range(nc))]
    if full: best=min(best,min(lb(n) for n in full))
    print(f"limit {L}: {len(todo)} searches, {bad} cut short, found {len(found)} callers, complete {[(ds[n][-30:],lb(n)) for n in full]}, best {best}, {len({n for n in ds if lb(n)<best})} conventions could still be better",flush=True); rnd+=1; L+=6
    if L>80: break
w=[n for n in ds if all((n,c) in found for c in range(nc)) and lb(n)==best]; print("winner",[(n,ds[n]) for n in w]); json.dump(dict(winner=w,defs=ds,info=info,sols={k:v for k,v in sols.items() if k.split("@")[0] in w}),open(pre+".result","w"),indent=1)
for n in w:
    for c in range(nc): print(" caller",c,sols[f"{n}@c{c}"][0])
