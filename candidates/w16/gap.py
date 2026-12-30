"""gap.py FILE..: for the kit's stored transactions that FILE lets out and the reference refuses: is the lock the first input, what are the redeemer's and winner's tags, is there an extra field?"""
import sys,pickle,collections; sys.path[:0]=["lab/r2","lab"]
import engine,gen
cfg=gen.load_config("round2"); REF=gen.reference(cfg); K=pickle.load(open("candidates/x0/fast/kitcases.pkl","rb"))
for f in sys.argv[1:]:
    p=engine.Program(f); c=collections.Counter()
    for a,ctxs in K:
        if p.answer(ctxs)==1 and REF.answer(ctxs)!=1:
            for x in ctxs:
                tx,red,pur=x.v[1]
                try:
                    own=pur.v[1][0]; first=tx.v[1][0].v[0].v[1][0]==own; w=red.v[1][0].v[1][0].v[0]
                    c[("lock first" if first else "LOCK LATER","red tag",red.v[0],"fields",len(red.v[1]),"kt",w)]+=1
                except Exception as e: c[type(e).__name__]+=1
    print(f,len(K)); [print("  ",n,k) for k,n in c.most_common(12)]
