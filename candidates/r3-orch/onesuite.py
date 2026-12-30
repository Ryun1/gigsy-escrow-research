"""onesuite.py 'suite name' FILE..: run every case of one suite; count differences from the reference."""
import sys; sys.path[:0]=["lab/r2","lab"]
import engine, gen
cfg=gen.load_config("round2"); S=[s for s in gen.suites(cfg) if s.name==sys.argv[1]][0]; print([a for a in dir(S) if a[0]!="_"], S.full, S.quick)
ps=[gen.reference(cfg)]+[engine.Program(f) for f in sys.argv[2:]]; ok=0; bad=[0]*len(ps); step=max(1,S.full//4000) ; n=0
for i in range(0,S.full,step):
    r=S.make(i).runs() if hasattr(S,"make") else S.fn(i).runs(); a=[p.answer(r) for p in ps]; n+=1; ok+=a[0]==1
    for k,x in enumerate(a): bad[k]+=x!=a[0]
print(n,"cases,",ok,"allowed by the reference"); [print(b,"differences",f) for b,f in zip(bad[1:],sys.argv[2:])]
