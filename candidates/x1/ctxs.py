"""accepted, chain-possible transactions of the kit, as contexts (one per run), split into awards and refunds"""
import sys, random, pickle
from pathlib import Path
R=Path(__file__).resolve().parents[2]; sys.path.insert(0,str(R/"lab/r2"))
import engine, gen, check
def load(n_each=60, seed=1):
    cfg=gen.load_config("round2"); ref=gen.reference(cfg); S=gen.suites(cfg); rnd=random.Random(seed); aw=[]; rf=[]
    known=pickle.loads(check.cache_file(cfg).read_bytes()) if check.cache_file(cfg).exists() else {}
    for s in S:
        k=known.get(s.name,b""); idx=[i for i in range(min(s.full,len(k))) if k[i]==1] or list(range(min(300,s.full))); rnd.shuffle(idx); a=b=0
        for i in idx[:n_each*3]:
            t=s.case(i)
            if not t.legal: continue
            for c in t.runs():
                if ref.answer([c])!=1: continue
                if c.v[1][1].v[0]==0:
                    if a<n_each: aw.append(c); a+=1
                elif b<n_each: rf.append(c); b+=1
    return aw,rf
if __name__=="__main__":
    a,r=load(); print(len(a),len(r)); pickle.dump([[engine.cbor(c) for c in x] for x in (a,r)],open(Path(__file__).parent/"ctxs.pkl","wb"))
