"""Bigger rearrangements, then all combinations x let orders, to rule out byte-boundary wins."""
import sys; sys.path.insert(0,'candidates/q13-steps')
from v import *
import itertools
def openq(s):   # purpose's fields feed the input search directly: (case pl [find f0]) gives ref and [Some datum] as c
    s=s.replace("(case more (\\ purpose nil","(case [#unConstrData [#headList more]] (\\ _ pl").replace("(case ins [find f0 [f0 purpose] false])","(case ins (case pl [find f0]))")
    s=s.replace("[f1 purpose]","[#headList [#tailList pl]]").replace("[f0 o]))] purpose)","[f0 o]))] range)")
    return s.replace("(case c (case [#equalsData [f0 [f0 [f1 h]]] [f0 [f0 z]]] z) z)","(case c (\\ _ _ (case [#equalsData [f0 [f0 [f1 h]]] [f0 [f0 z]]] z)) z)").replace("(case c [f1 h] v)","(case c (\\ _ _ [f1 h]) v)")
def openo(s):   # open each output once
    return rep(s,"(case [funded [ada [#unValueData [f1 o]]]] datum [f0 o])","(case [#unConstrData o] (\\ _ l (case l (\\ a r (case [funded [ada [#unValueData [#headList r]]]] datum a)))))")
def eqpart(s):  # share the half-applied comparison across the loop
    return s.replace("[(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [#equalsData [k h] v]","[(\\ e w (case [#unListData raw] [w w])) [#equalsData v] (\\ s h t (case [e [k h]]")
def show_(n,s,S,a0,b0,r0,s0):
    try: m=meas(s)
    except Exception as e: print(n,"BUILD",repr(e)[:100]); return
    if m is None: print(n,"FAILS an award"); return
    print(f"{n:22} award {m[0]:.1f} bits {m[1]-b0:+4} run {m[2]-r0:+7.1f} smooth {m[3]-s0:+7.1f} diffs {sum(allowed(m[4],c)!=w for c,w in S)}")
S=suite(300,4); a0,b0,r0,s0,_=meas(BASE)
show_("openq",openq(BASE),S,a0,b0,r0,s0); show_("openo",openo(BASE),S,a0,b0,r0,s0)
show_("openq+openo",openo(openq(BASE)),S,a0,b0,r0,s0); show_("openq+openo+hd",hd(openo(openq(BASE))),S,a0,b0,r0,s0)
# combinations x orders of the lets
import re
LET=re.compile(r"\(let \((.*?)\)\n \(case \(case \[#unConstrData ctx\]",re.S)
def split(s):
    a=s.index("(let (")+6; ts=[]; i=a; d=0; cur=""
    while True:
        ch=s[i]
        if ch in "([": d+=1
        if ch in ")]":
            if d==0: break
            d-=1
        cur+=ch; i+=1
        if ch==" " and d==0:
            if cur.strip(): ts.append(cur.strip())
            cur=""
    if cur.strip(): ts.append(cur.strip())
    return s[:a],list(zip(ts[::2],ts[1::2])),s[i:]
G=dict(miss=miss,hd=hd,f1drop=f1drop,f1case=f1case,lov=lov,nodatum=nodatum,ff2=ff2,openq=openq,openo=openo,drop8=drop8,f0in=f0in)
R=[]; n=0
for k in range(0,5):
    for c in itertools.combinations(G,k):
        if {"f1drop","f1case"}<=set(c) or {"openo","f0in"}<=set(c) or {"openq","nodatum"}<=set(c): continue
        try:
            s=BASE
            for g in c: s=G[g](s)
            m=meas(s)
        except Exception: continue
        if m is None: continue
        pre,ls,post=split(s); best=None; names=[x for x,_ in ls]
        for p in itertools.permutations(ls):
            seen=set(); ok=True
            for x,e in p:
                if any(re.search(rf"(?<![\w#]){y}(?!\w)",e) and y not in seen for y in names if y!=x): ok=False; break
                seen.add(x)
            if not ok: continue
            t=named(uplc.parse(pre+" ".join(f"{x} {e}" for x,e in p)+post)); b=bitsof(t); n+=1
            if best is None or b<best[0]: best=(b,t,[x for x,_ in p])
        r=m[2]; R.append((award(best[0],r),best[0]-b0,r-r0,c,best[2],best[1]))
R.sort(key=lambda x:x[0]); print(len(R),"combinations,",n,"orderings")
for x in R[:8]: print(f"award {x[0]:.1f} bits {x[1]:+} run {x[2]:+.1f} {x[3]} {' '.join(x[4])} diffs {sum(allowed(comp(x[5]),c)!=w for c,w in S)}")
print("fastest:"); 
for x in sorted(R,key=lambda x:x[2])[:4]: print(f"award {x[0]:.1f} bits {x[1]:+} run {x[2]:+.1f} {x[3]}")
open("candidates/q13-steps/best.src","w").write(show(R[0][5])+"\n")
