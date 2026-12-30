import sys; from pathlib import Path
R=Path("/Users/xxxx/auto-research/gigsy-escrow-research"); sys.path.insert(0,str(R/"lab"))
import uplc,cost; from ctx import *; from fuzz import ok
scr=C(0,C(1,h28(1)),C(1))
def runs(a,sig=("poster",)):
    ins=[(ref(1),out("poster",77*ADA)),(ref(5),out("contract",100*ADA,datum()))]
    outs=[C(0,a,value(100*ADA),C(0),C(1)),out("poster",76*ADA)]
    return context(ins,outs,list(sig),C(0,a),ref(5),datum())
for p in sorted((R/"data/intel").glob("*.hex"))+[R/"candidates/record-224.src",R/"candidates/gigsy-221.src",R/"candidates/gigsy-217.src"]+[Path(x) for x in sys.argv[1:]]:
    try: t=cost.load(p); print(f"{p.name:38} script-winner==poster hash: {ok(t,runs(scr))}   key winner==poster: {ok(t,runs(addr('poster')))}   normal: {ok(t,runs(addr('builder')))}")
    except Exception as e: print(p.name,"not loadable by lab:",type(e).__name__,str(e)[:60])
