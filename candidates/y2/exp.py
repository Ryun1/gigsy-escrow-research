"""exports the cases with the new suite (set 'slip') and without the transactions no chain can produce; the reference's answers come from the kit's cache where it has them"""
import sys,pickle; from pathlib import Path
H=Path(__file__).resolve().parent; sys.path.insert(0,str(H.parents[1]/"lab/r2")); import check,export,gen
from multiprocessing import get_context
SETS=dict(export.SETS); SETS["slip"]=["output parts in the redeemer"]; SETS["stored"]=["a script stored on the lock"]; SETS["extra"]=["tokens","amounts","outputs","not a spend"]
cfg=gen.load_config("round2"); d=H/"work/cases"; ref=gen.reference(cfg); S=gen.suites(cfg); known=pickle.loads(check.cache_file(cfg).read_bytes())
def one(n):
    s=[x for x in S if x.name in SETS[n]]; assert len(s)==len(SETS[n]),n
    def w():
        for x in s:
            k=known.get(x.name,b"")
            for i in range(x.full): yield k[i] if i<len(k) and k[i]<2 else ref.answer(x.case(i).runs())==1
    return export.write(d,n,(x.case(i).runs() for x in s for i in range(x.full)),w())
if __name__=="__main__":
    for n,spec in (("awards",cfg.PRICED),("refunds",cfg.REFUNDS)): g=[t.runs() for t in gen.priced_all(cfg,spec)]; print(*export.write(d,n,g,[ref.answer(r)==1 for r in g]))
    (d/"real.tok").write_text("e\n")
    for n in sys.argv[1:]: print(one(n),flush=True)
