"""rewrites the 'extra' set without the transactions no chain can produce (a redeemers map without our own entry)"""
import sys; from pathlib import Path
H=Path(__file__).resolve().parent; sys.path.insert(0,str(H.parents[2]/"lab/r2")); import check,export,gen
check.JOBS=1; cfg=gen.load_config("round2"); ref=gen.reference(cfg); S,ans,_=check.compare(cfg,ref,[],True); s=[x for x in S if x.name in ("tokens","amounts","outputs","not a spend")]
print(export.write(H/"work/cases","extra",(x.case(i).runs() for x in s for i in range(x.full)),(w for x in s for w in ans[x.name][:x.full])))
