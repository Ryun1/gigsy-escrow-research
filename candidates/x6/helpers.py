import sys; from pathlib import Path
H=Path(__file__).resolve().parent; sys.path.insert(0,str(H.parent.parent/"lab")); import uplc
def p(t):
    k=t[0]
    if k=="var": return f"V {t[1]}"
    if k=="lam": return "L "+p(t[1])
    if k=="app": return f"A {p(t[1])} {p(t[2])}"
    if k=="case": return f"C {len(t[2])} {p(t[1])} "+" ".join(map(p,t[2]))
    if k=="force": return p(t[1])
    if k=="builtin": return "B "+t[1]
    raise SystemExit(t)
import re
src=(H.parent/"x0/base-11153.src").read_text(); x=uplc.read(uplc.tokens(src))[1]
env=[]; out=[]
for n,e in zip(x[0::2],x[1::2]): out.append(p(uplc.conv(e,env))); env.append(n)
(H/"helpers.txt").write_text("\n".join(out)+"\n"); print(*out,sep="\n")
