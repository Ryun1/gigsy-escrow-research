"""pure.py FILE: does the valueContains near-miss differ only when the lock holds something besides ADA? (extended lab model of n1-exotic)"""
import sys; from pathlib import Path
R=Path(__file__).resolve().parents[2]; sys.path[:0]=[str(R/"candidates/n1-exotic"),str(R/"candidates/n1-tools"),str(R/"lab"),str(R/"candidates/auto")]
import run, check, uplc
t=uplc.parse(open(sys.argv[1]).read()); print("judge machine:",run.real(t)[:3]); bad=check.quick(t); tok=oth=acc=0
for want,got,runs in bad:
    hit=False
    for r in runs:
        tx,red,pur=r.v[1]; own=pur.v[1][0].key
        for i in tx.v[1][0].v:
            if i.v[1][0].key==own and len(i.v[1][1].v[1][1].v)>1: hit=True
    tok+=hit; oth+=not hit; acc+=got and not want
print(len(bad),"differences of",len(check.S),"; lock holds tokens:",tok,"; other:",oth,"; wrongly accepted:",acc)
