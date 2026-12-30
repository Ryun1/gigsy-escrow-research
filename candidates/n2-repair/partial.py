"""partial.py SEED BITCAP SECONDS: one-place edits that close SOME of the seed's holes and break nothing else (quick suite's other answers unchanged)."""
import sys; ARGV0=sys.argv[:]; sys.argv=[ARGV0[0],ARGV0[1],"13400","0"]
import io, contextlib
exec(open(__file__.replace("partial","repair")).read().split("import random")[0])
sys.argv=ARGV0; cap=int(ARGV0[2]); T0=time.time(); TM=float(ARGV0[3]); import random
L=list(edits(t0,(),lambda y:y)); random.Random(2).shuffle(L); print(len(L),"edits, cap",cap,flush=True)
S_=None; n=k=0; found={}
for t in L:
    if time.time()-T0>TM: print("time limit"); break
    n+=1; b=core.bitsof(t)
    if b>cap: continue
    k+=1; f=core.comp(t)
    try:
        fx=[i for i,(r,w) in enumerate(bad) if core.allowed(f,r)==w]
        if not fx or any(core.allowed(f,r)!=w for r,w in AW[:1]+AW[-1:]+good+AW[1:-1]): continue
        d=check.quick(core.db(t))
    except (RecursionError,TypeError): continue
    key=(tuple(fx),len(d)); s=core.show(t); rt=core.runtime(f)
    if key not in found or (b,rt)<found[key][:2]: found[key]=(b,rt,s); print("PART",key,b,round(core.award(b,rt)),flush=True)
print("bad probes",len(bad),"tried",k,"of",n,f"{time.time()-T0:.0f}s")
for (fx,d),(b,rt,s) in sorted(found.items(),key=lambda x:x[0][1])[:12]: print(fx,d,b,round(core.award(b,rt)),s)
