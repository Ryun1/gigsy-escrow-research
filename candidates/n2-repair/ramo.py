"""Unsafe savings in ramosn's skeleton (candidates/public/ramosn-221.src, 13,002): each, each pair, and token cuts. Based on ramosn's entry."""
from lib import *; import itertools, re
S0=(H.parent/"public/ramosn-221.src").read_text().strip()
N=dict(i1="open",i2="cred",i3="find",i5="ins",i7="ada",i8="red",i9="m1",i12="cre",i13="dl",i17="tag",i18="fields",i19="range",i20="more",i21="funded",i28="k",i29="v",i30="c",i31="raw",i33="s",i34="key",i35="rest",i36="h2",i39="z")
S0=re.sub(r"\bi\d+\b",lambda m:N.get(m[0],m[0]),S0)
def rep(s,a,b):
    assert s.count(a)==1,(s.count(a),a); return s.replace(a,b)
LOCKV="[#unValueData [open (\\ i27 #headList) [find open i10 false i4]]]"
OUTV="[#unValueData [#headList i25]]"
CUT="[#unValueData [#mapData [#mkCons [#headList [#unMapData [open (\\ i27 #headList) [find open i10 false i4]]]] [#mkNilPairData unit]]]]"
def dropada(s):
    # remove the let of ada: [(\ ada BODY) [#lookupCoin $ $]] -> BODY
    i=s.index("[(\\ ada "); j=s.index(") [#lookupCoin $ $]]"); return s[:i]+s[i+len("[(\\ ada "):j]+s[j+len(") [#lookupCoin $ $]]"):]
def Cc(s,lock=LOCKV):
    s=rep(s,"[#lessThanEqualsInteger [ada "+LOCKV+"]]",lock); s=rep(s,"[funded [ada "+OUTV+"]]","[#valueContains "+OUTV+" funded]"); return dropada(s)
def A(s): return rep(s,"[#equalsData [cred h2] [cred z]]","[#equalsData [open i1st h2] [open i1st z]]".replace("i1st","(\\ a _ a)"))
def Aw(s): return rep(s,"[#equalsData [cred h2] [cred z]]","[#equalsData h2 z]")
T="[#equalsData [cred (case (case tag [#tailList ins] [#lessThanEqualsInteger [#unIData (case [#unConstrData [cred range]] (\\ i22 #headList))] [#unIData [#headList dl]]]) (case fields [find "
def Fz(s,fb="range"):
    i=s.index(T); j=s.index("] range))] (case more",i); K=s[i+len(T):j]
    k=s.index("] unit)",j); sig=s[j+len("] range))] "):k]
    return s[:i]+"[(case tag #equalsData (\\ x _ [#lessThanEqualsInteger [#unIData (case [#unConstrData x] (\\ i22 #headList))] [#unIData [#headList dl]]])) [cred (case [#tailList ins] (case fields [find "+K+"] (\\ _ _ "+fb+")))] "+sig+s[k:]
def O(s):
    i=s.index("(\\ h2 i37 i38 "); j=s.index(") [s s]) [s s]))",i) if ") [s s]) [s s]))" in s else None
    a=s.index("(case c (\\ h2"); d=0
    for e in range(a,len(s)):
        d+=(s[e] in "([")-(s[e] in ")]")
        if d==0: break
    x=s[a:e+1]; return s[:a]+"(case c (\\ _ _ t (case t [s s])) [s s])"+s[e+1:]
E_="(case tag error range)"
V={"base":S0,"C":Cc(S0),"A":A(S0),"W":Aw(S0),"F":Fz(S0),"O":O(S0)}
for a,b in (("C","A"),("C","W"),("A","F"),("W","F"),("C","F"),("C","O"),("F","O")):
    f=dict(C=Cc,A=A,W=Aw,F=Fz,O=O); V[a+b]=f[b](f[a](S0))
V["CWF"]=Fz(Aw(Cc(S0))); V["COF"]=Fz(O(Cc(S0)))
V["F-err"]=Fz(S0,E_); V["cutC"]=Cc(S0,CUT); V["cutCF"]=Fz(Cc(S0,CUT)); V["cutCF-err"]=Fz(Cc(S0,CUT),E_)
if __name__=="__main__":
    for n,s in V.items():
        try: p=price(s)
        except Exception as e: print(n,type(e).__name__,e); continue
        if p[0] is None: print(n,"FAILS a priced award"); continue
        (H/f"{'UNSAFE-' if p[1] or p[2] else ''}ram-{n}.src").write_text(s+"\n"); a=p[0][0]
        print(f"{n:9} {a} ({a-13002:+d}) {p[0][1]}B {p[0][2]} bits exec {a-44*p[0][1]} | to 12,871: {12871-a} to 12,727: {12727-a} | {','.join(p[1])} diffs {p[2]}",flush=True)
