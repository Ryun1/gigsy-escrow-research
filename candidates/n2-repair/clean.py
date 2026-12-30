"""Unsafe savings in the clean-room design (candidates/r2-super/found/12938-1757-rf.src, 12,938): each, each pair, token cuts, small repairs."""
from lib import *; import itertools, re
S0=(H.parent/"r2-super/found/12938-1757-rf.src").read_text().strip()
N=dict(v1="open",v2="lov",v3="loop",v4="f0",v5="ins",v6="txr",v8="red",v10="ref",v13="cre",v14="dl",v17="range",v23="s2",v24="r2",v25="o2",v26="own",v28="lockv",v30="t2",v31="z",v32="tag",v33="fs",v34="w",v35="e",v36="s3",v37="a3",v38="outv")
S0=re.sub(r"\bv\d+\b",lambda m:N.get(m[0],m[0]),S0)
def rep(s,a,b):
    assert s.count(a)==1,(s.count(a),a); return s.replace(a,b)
CUTV="[#unValueData [#mapData [#mkCons [#headList [#unMapData [#headList lockv]]] [#mkNilPairData unit]]]]"
def C(s): return rep(rep(s,"[#lookupCoin $ $ [#unValueData [#headList v45]]]","[#unValueData [#headList v45]]"),"[#lessThanEqualsInteger [lov lockv] [lov outv]]","[#valueContains [lov outv] [lov lockv]]")
def cut(s): return rep(s,"[lov lockv]",CUTV)
def K(s): return rep(s,"[open [open (\\ own v27 lockv v29 t2 ","[open (\\ own lockv v29 t2 ").replace("] error own)))]]))]) [#unListData ins]","@") if False else Kf(s)
def Kf(s):
    a="[open [open (\\ own v27 lockv v29 t2 "; i=s.index(a); d=0
    for j in range(i,len(s)):
        d+=(s[j] in "([")-(s[j] in ")]")
        if d==0: break
    inner=s[i+len("[open "):j]; return s[:i]+rep(inner,"(\\ own v27 lockv","(\\ own lockv")+s[j+1:]
def X(s):   # both field checks off
    i=s.index("(case (case [#unConstrData red]"); d=0
    for j in range(i+1,len(s)):
        d+=(s[j] in "([")-(s[j] in ")]")
        if s[j]==")" and d==0: break
    j=s.index(" error own)",i); body=s[i+len("(case "):j]
    body=rep(body,"(\\ i39 e)","(\\ i39 own)"); body=rep(body,"[#unIData [#headList dl]]] fs)","[#unIData [#headList dl]]] own)")
    return s[:i]+body+s[j+len(" error own)"):]
def Xa(s): return X(s).replace("[#unIData [#headList dl]]] own)","[#unIData [#headList dl]]] (case fs error own))")   # award extra field only
def Xr(s): return X(s).replace("(\\ i39 own)","(\\ i39 (case e error own))")   # refund with fields only
def O(s): return rep(s,"[(\\ z (case [#equalsData z own] z)) [loop s2 t2]]","[loop s2 t2]")
F=dict(C=C,K=Kf,X=X,Xa=Xa,Xr=Xr,O=O)
V={"base":S0}; V.update({k:f(S0) for k,f in F.items()})
for a,b in itertools.combinations(("C","K","X","O"),2):
    if (a,b)!=("K","O"): V[a+b]=F[b](F[a](S0))
V["CKX"]=X(Kf(C(S0))); V["CXO"]=O(X(C(S0)))
for n in ("C","CK","CX","CKX"): V[n+"+cut"]=cut(V[n])
if __name__=="__main__":
    for n,s in V.items():
        try: p=price(s)
        except Exception as e: print(n,type(e).__name__,e); continue
        if p[0] is None: print(n,"FAILS a priced award",str(p[1])[:90]); continue
        a=p[0][0]; (H/f"{'UNSAFE-' if p[1] or p[2] else ''}cl-{n}.src").write_text(s+"\n")
        print(f"{n:8} {a} ({a-12938:+d}) {p[0][1]}B {p[0][2]} bits exec {a-44*p[0][1]} | to 12,894: {12894-a} to 12,727: {12727-a} | {','.join(p[1])} diffs {p[2]}",flush=True)
