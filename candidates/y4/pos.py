"""pos.py FILE..: bit position of each byte-aligned constant, its padding, bits before (B) and after (A), final spare"""
import sys; from pathlib import Path
sys.path.insert(0,'lab'); import uplc
sys.setrecursionlimit(100000)
def raw(t):
    k=t[0]
    if k in("lam","force","delay"): return 4+raw(t[1])
    if k=="app": return 4+raw(t[1])+raw(t[2])
    if k in("case","constr"): return (4+raw(t[1]) if k=="case" else 4+uplc.varint(t[1]))+sum(1+raw(b) for b in t[2])+1
    if k=="con" and t[1] in("data","bytes"): return 18+8*(len(t[2])//2 if t[1]=="data" else len(t[2]))+(8 if t[2] else 0)
    return uplc.bits(t,0)
def walk(t,at,out):
    k=t[0]
    if k in("lam","force","delay"): return walk(t[1],at+4,out)
    if k=="app": return walk(t[2],walk(t[1],at+4,out),out)
    if k in("case","constr"):
        at=walk(t[1],at+4,out) if k=="case" else at+4+uplc.varint(t[1])
        for b in t[2]: at=walk(b,at+1,out)
        return at+1
    e=uplc.bits(t,at)
    if k=="con" and t[1] in("data","bytes"): p=8-(at+10)%8; out.append((at+10,p,e))
    return e
for f in sys.argv[1:]:
    t=uplc.parse(Path(f).read_text()); o=[]; e=walk(t,24,o)
    print(f, "total",e,"spare",7-e%8,"consts (at,pad,end)",o,"raw",raw(t)+24)
