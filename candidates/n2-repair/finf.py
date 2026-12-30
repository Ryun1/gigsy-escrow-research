"""Unsafe savings in candidates/orch/final-f.src (12,816): each and each pair, token cuts."""
from lib import *; import itertools
S0=(H.parent/"orch/final-f.src").read_text().strip()
def rep(s,a,b):
    assert s.count(a)==1,(s.count(a),a); return s.replace(a,b)
def span(s,a):
    i=s.index(a); d=0
    for j in range(i,len(s)):
        d+=(s[j] in "([")-(s[j] in ")]")
        if d==0: return i,j+1
CUTV="[#unValueData [#mapData [#mkCons [#headList [#unMapData [#headList money]]] [#mkNilPairData unit]]]]"
def C(s): return rep(rep(s,"[#lookupCoin $ $ [#unValueData v]]","[#unValueData v]"),"[#lessThanEqualsInteger (case money value) (case p value)]","[#valueContains (case p value) (case money value)]")
def cut(s): return rep(s,"(case money value)",CUTV)
def K(s):
    i,j=span(s,"[open [open (\\ lock _ money"); return s[:i]+rep(s[i+6:j-1],"(\\ lock _ money","(\\ lock money")+s[j:]
def Xx(s,a,r):
    i,j=span(s,"(case (case [#unConstrData red]"); b=s[i:j]; assert b.endswith(" error lock)")
    b=b[6:-len(" error lock)")]; b=rep(b,"]]) extra))","]]) "+a+"))"); b=rep(b,"[#headList dl]]] fields)","[#headList dl]]] "+r+")"); return s[:i]+b+s[j:]
def X(s): return Xx(s,"lock","lock")
def O(s): return rep(s,"[(\\ z (case [#equalsData z lock] z)) (case tl [s s])]","(case tl [s s])")
def E(s): return rep(s,"[#equalsData [#constrData tag [#mkCons poster extra]] [first win]]","[#equalsData poster [first [first win]]]")   # hash-only, pricing only
def D(s): return rep(s,"(case [#lessThanEqualsInteger [#unIData [first [first [first range]]]] [#unIData [#headList dl]]] fields)","fields") # no deadline, pricing only
F=dict(C=C,K=K,X=X,O=O,E=E,D=D)
V={"base":S0}; V.update({k:f(S0) for k,f in F.items()})
for a,b in itertools.combinations("CKXO",2):
    if a+b!="KO": V[a+b]=F[b](F[a](S0))
V["CKX"]=X(K(C(S0))); V["CXO"]=O(X(C(S0)))
for n in ("C","CK","CKX"): V[n+"+cut"]=cut(V[n])
if __name__=="__main__":
    for n,s in V.items():
        try: p=price(s)
        except Exception as e: print(n,type(e).__name__,e); continue
        if p[0] is None: print(n,"FAILS a priced award",str(p[1])[:90]); continue
        a=p[0][0]; (H/f"{'UNSAFE-' if p[1] or p[2] else ''}finf-{n}.src").write_text(s+"\n")
        print(f"{n:8} {a} ({a-12769:+d}) {p[0][1]}B {p[0][2]} bits exec {a-44*p[0][1]} | to 12,727: {12727-a} | {','.join(p[1])} diffs {p[2]}",flush=True)
