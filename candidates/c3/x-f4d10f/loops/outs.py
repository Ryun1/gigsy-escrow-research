# outs.py FILE.hex: counter's cost for each extra foreign output and input (put first), ours against the organiser's
import sys,json,tempfile; from pathlib import Path
R=Path(__file__).resolve().parents[4]; sys.path[:0]=[str(R/"lab/r2"),str(R/"lab")]
import engine; from engine import D,uncbor,C_,MEM
d=json.loads((R/"lab/c3/work/counter.json").read_text()); ref=Path(tempfile.mkdtemp())/"r.hex"; ref.write_text(d["ours"])
c=uncbor(bytes.fromhex(next(r for r in d["rows"] if r["scored"])["runs"][0]))
def ctx(i,n):
    tx,red,info=c.v[1]; g=list(tx.v[1]); x=g[i].v; g[i]=D("L",[x[-1]]*n+x); return D("C",(0,[D("C",(0,g)),red,info]))
for who,f in (("theirs",ref),("ours",Path(sys.argv[1]))):
    p=engine.Program(f); o=[]
    for i,w in ((0,"input"),(2,"output")):
        v=[]
        for n in (0,100): C_[0]=0; r=engine.run(p.f,ctx(i,n)); assert r is not None; v.append(divmod(C_[0],MEM))
        o.append(f"{w} {(v[1][0]-v[0][0])/100:.0f} mem {(v[1][1]-v[0][1])/100:.0f} cpu")
    print(who,"fixed",v[0],"each extra",*o)
