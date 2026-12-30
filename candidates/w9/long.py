"""long.py FILE..: awards with long lists, the lock and the payment last. Share of the chain's budget used, and the biggest list each program survives."""
import sys; from pathlib import Path
R=Path(__file__).resolve().parents[2]; sys.path[:0]=[str(R/"lab/r2")]; sys.setrecursionlimit(1000000)
import engine,gen; from tx import *
cfg=gen.load_config("round2"); ref=gen.reference(cfg)
def tx(ni,no,ns=1):
    oth=[(ref_(i),out("thief",5*ADA)) for i in range(ni-1)]
    return Tx(cfg,[Lock(D_ref(ni),datum=cfg.datum(h28(1),DEADLINE),act=("award",addr("builder")))],others=oth,outs=[out("thief",2*ADA)]*(no-1)+[out("builder",100*ADA)],signers=list(range(100,99+ns))+[1])
import tx as T
ref_=lambda i:T.ref(1,i); D_ref=lambda n:T.ref(200)
progs=[("reference",ref)]+[(Path(f).name,engine.Program(f)) for f in sys.argv[1:]]
for ni,no,ns in [(20,60,1),(20,60,20),(100,100,10),(200,150,1)]:
    r=tx(ni,no,ns).runs()
    for n,p in progs:
        c=engine.run(p.f,r[0]) if hasattr(p,'f') else None
        print(ni,no,ns,n, 'FAILS' if c is None else 'mem %.1f%% cpu %.1f%%'%(engine.units(c)[0]/165000,engine.units(c)[1]/1e8), 'answer',p.answer(r))
