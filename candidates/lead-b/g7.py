"""Exact forms of the g6 shape (n2-cleanroom): the self-award check written every exact way, with every definition layout."""
import sys,itertools; sys.path[:0]=['candidates/auto','lab','candidates/lead-b']
from core import *
import subprocess
s=open('candidates/lead-b/g6.src').read().strip()
CHK="(case [open [open (\\ h u st [#equalsData poster h])] win]"; assert s.count(CHK)==1
ld=lambda x:f"(case [#unConstrData {x}] (\\ ct (case ct #headList #listData)))"
V={"hash":CHK,
"ld":f"(case [open (\\ c st [#equalsData poster {ld('c')}]) win]",
"ld-case-lt":f"(case [open (\\ c st (case [#unConstrData c] (\\ ct cf [#equalsData poster (case ct [#headList cf] red)]))) win]",
"build-tag":"(case [open (\\ c st [#equalsData [#constrData tag [#mkCons poster nil]] c]) win]",
"build-extra":"(case [open (\\ c st [#equalsData [#constrData tag [#mkCons poster extra]] c]) win]",
"cps-build":"(case [open (\\ c st [#equalsData c [#constrData tag [#mkCons poster nil]]]) win]"}
names=["value","open","start"]
import re
m=re.match(r"\(let \((value .*?) (open \(\\ k x .*?) (start \(\\ p raw .*?)\) (\[open \[open \(\\ ins.*)\)$",s); assert m,"parse"
D={"value":m[1][6:],"open":m[2][5:],"start":m[3][6:]}; body=m[4]
def run():
    R=[]
    for n,c in V.items():
        b0=body.replace(CHK,c)
        for p in itertools.permutations(names):
            for gs in (((p[0],),(p[1],),(p[2],)),((p[0],p[1]),(p[2],)),((p[0],),(p[1],p[2])),(p,)):
                b=b0
                for g in reversed(gs): b="["+f"(\\ {' '.join(g)} {b}) "+" ".join(D[x] for x in g)+"]"
                t=named(uplc.parse(b)); R.append((bitsof(t),n,gs,b))
    out={}
    for b,n,g,q in sorted(R,key=lambda r:r[0]):
        if n in out: continue
        rt=runtime(comp(named(uplc.parse(q)))); out[n]=(9e9 if rt is None else round(award(b,rt),1),b,rt and round(rt,1),g,q)
    return out
if __name__=="__main__":
    o=run()
    for n,r in sorted(o.items(),key=lambda x:x[1][0]): print(n,*r[:4]); open(f'candidates/lead-b/g7-{n}.src','w').write(r[4]+"\n")
