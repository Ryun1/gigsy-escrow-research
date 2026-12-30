"""seeds.py OUT F.src..: tokens for the optimiser; [NoDatum, None] is written as kd. Skips files the optimiser can't hold."""
import sys; from pathlib import Path
R=Path(__file__).resolve().parents[2]; sys.path[:0]=[str(R/"lab/r2"),str(R/"lab")]
import export,engine,uplc
C=engine.constant
def con(y,v):
    if y!="data": return C(y,v)
    if (v if isinstance(v,str) else v.hex()).lower()=="d87980": Q.append("kd0"); return engine.D("C",(1,[]))
    if (v if isinstance(v,str) else v.hex()).lower() not in ("82d87980d87a80","9fd87980d87a80ff"): raise ValueError(f"data {v}")
    Q.append("kd"); return engine.D("C",(1,[]))
engine.constant=con
import re
Q=[]
BN=set(re.findall(r'"(\w+)"',(Path(__file__).parent/"opt/src/term.rs").read_text().split("pub const BN")[1].split("];")[0]))
o=[];names=[]
for f in sys.argv[2:]:
    try:
        Q.clear(); s=export.tokens(uplc.parse(Path(f).read_text())); w=s.split(); it=iter(list(Q)); w=[next(it) if x=='kd' else x for x in w]; s=' '.join(w)
        bad=[w[i+1] for i in range(len(w)-1) if w[i]=="b" and w[i+1] not in BN]
        if bad: raise ValueError(f"builtins {bad}")
        o.append(s+"\n"); names.append(f)
    except Exception as e: print("skip",f,type(e).__name__,str(e)[:80])
Path(sys.argv[1]).write_text("".join(o)); Path(sys.argv[1]).with_suffix(".names").write_text("\n".join(names)+"\n"); print(len(o),"written")
