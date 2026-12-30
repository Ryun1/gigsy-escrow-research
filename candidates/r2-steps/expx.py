import sys; from pathlib import Path
H=Path(__file__).resolve().parent; sys.path.insert(0,str(H.parents[1]/"lab/r2")); import check,export,gen
if __name__=="__main__":
    check.JOBS=2; cfg=gen.load_config("round2"); ref=gen.reference(cfg); S0=gen.suites(cfg); print([(s.name,s.full) for s in S0])
    want=("tokens","amounts","outputs","not a spend","output parts in the redeemer","a script stored on the lock")
    s=[x for x in S0 if x.name in want]; print([x.name for x in s])
    S,ans,_=check.compare(cfg,ref,[],True)
    print(export.write(H/"opt2/cases","extra",(x.case(i).runs() for x in s for i in range(x.full) if x.case(i).legal),(ans[x.name][i] for x in s for i in range(x.full) if x.case(i).legal)))
