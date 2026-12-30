"""per-node cost: size + evaluations. usage: prof.py FILE.src"""
import sys
sys.path[:0]=['lab','lab/r2']
import uplc
from pathlib import Path
src=Path(sys.argv[1]).read_text(); t=uplc.parse(src)
def pads(t,at,out):
    k=t[0]
    if k=="con" and t[1] in("data","bytes"): out.append((8-(at+10)%8, t[2]))
    if k in("lam","force","delay"): return pads(t[1],at+4,out)
    if k=="app": return pads(t[2],pads(t[1],at+4,out),out)
    if k in("case","constr"):
        at=pads(t[1],at+4,out) if k=="case" else uplc.bits(t,at)*0+at+4+uplc.varint(t[1])
        for b in t[2]: at=pads(b,at+1,out)
        return at+1
    return uplc.bits(t,at)
o=[]; e=pads(t,24,o); print("bits",e,"pads (1 is best)",o)
