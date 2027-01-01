"""build.py  leftovers against places, on e-pairs/d6b and e-tag/two-b; every file is for check.sh"""
import os; H=os.path.dirname(os.path.abspath(__file__))+'/'
D={}
def r(s,*p):
    for x,y in p:
        assert s.count(x)==1,(x,s.count(x)); s=s.replace(x,y)
    return s
INFO=(r"(\ own opt _ (case",r"(\ own opt (case"); N=r"(\ _ #headList)"
OPEN=r"(case opt [O [O (\ cre dl nil _ (case [#dropList 6 tx] [O [O (\ bnd closed _ g"
START="[#unIData (case [#unConstrData bnd] "+N+")]"
for k,f in (("d","e-pairs/d6b"),("a","e-tag/two-b")):
    b=" ".join(open(H+"../"+f+".src").read().split())
    U="] unit))]]))"; assert b.count(U)==1
    P=lambda n,*p: D.__setitem__(n.replace("*",k) ,r(b,*p))
    P("*-ctl")
    P("*-info-later",INFO,("dl nil _ (","dl nil _ _ ("))
    P("*-info-end",INFO,(U,r"] (\ _ unit)))]]))"))
    P("*-all-end",INFO,("dl nil _ (","dl ("),(U,r"] (\ _ _ _ unit)))]]))"))
    P("*-range-first",(OPEN,r"(case [#dropList 6 tx] [O [O (\ bnd closed (case opt [O [O (\ cre dl nil _ _ g"))
    P("*-dl-late",("cre dl nil _ (","cre ("),("bnd closed _ g","bnd closed _ g dl nil _"))
    P("UNSAFE-*-ex-nil",("[#constrData kt ex]","[#constrData kt nil]"))
    P("UNSAFE-*-miss-nil",("own] false","own] nil"))
    P("UNSAFE-*-end-upper",("bnd closed _ g","bnd closed up g"),("ex] closed]","ex] up]"))
    P("*-end-choose",INFO,(U,"] [#chooseList nil unit]))]]))"))
    P("*-end-choosedata",INFO,("cre dl nil _ (","cre ("),(U,"] [#chooseData cre2 unit]))]]))"))if 0 else None
    P("*-start-O",(START,r"[O (\ x _ [#unIData x]) bnd]"))
    P("*-sndpair",(r"(case [#unConstrData x] (\ _ fs (case fs k)))","(case [#sndPair [#unConstrData x]] k)"))
    P("UNSAFE-*-own-from-more",(r"(case [#unConstrData x] (\ _ fs (case fs k)))","(case (case [#unConstrData x] #dropList) k)"),
      (r"[O (\ own opt _ (case opt [O [O (\ cre dl nil _",r"[O [O [O (\ cre dl nil _ _"),("r own]","r (case [#unConstrData [#headList more]] "+N+")]"),("unit))]]))]]))])","unit))]]))]]])"))
    if k=="d":
        S=r"(\ d _ [#unIData d]) cre)"
        P("d-datum-inside",("cre dl nil _ (case [#d","cre dl nil _ (case [#d"))if 0 else None
        # the datum's list left on the stack for the tag's second branch is a name in any case: chooseList form
        P("UNSAFE-d-choose",(r"(case [(case tag #tailList (\ _ dl))",r"[#chooseList [(case tag #tailList (\ x x))"),(S,"cre [#unIData [#headList dl]]]"))
        # datum opened inside the second value, where alone it is used
        i=b.index("(case [(case tag"); j=b.index(S)+len(S); sel=b[i:j]
        t=r(b,(sel,"SEL"),(r"(case opt [O [O (\ cre dl nil _ (case [#dropList",r"(case [#dropList"))
        t=r(t,("unit))]]))]]))])","unit))]]))])")) ; D["d-datum-inside"]=t.replace("SEL",r"(case opt [O [O (\ cre dl nil _ "+sel+")]])")
        D["d-datum-inside-n"]="(let (N "+N+" "+D["d-datum-inside"].replace(N,"N")[len("(let ("):]
for n,s in D.items():
    if s.count("(")!=s.count(")") or s.count("[")!=s.count("]"): print("brackets",n)
    open(H+n+'.src','w').write(s+"\n")

def r2(s,*p): return r(s,*p)
s=D["UNSAFE-d-own-from-more"]; w=lambda n,s: open(H+n+".src","w").write(s.strip()+"\n")
w("UNSAFE-d-own-from-more-n","(let (N "+N+" "+s.replace(N,"N")[len("(let ("):])
# #chooseData gives unit and eats four more: three empties from the stack and one unit
w("d-end-choosedata",r(D["d-ctl"],INFO,("cre dl nil _ (","cre dl ("),("] unit))]]))","] [#chooseData own unit unit]))]]))")))
# one redeemer proven by the payment's end: closed if the map's tail is empty, else the upper bound
w("a-end-pick",r(D["a-ctl"],("closed _ g","closed up g"),("ex] closed]",r"ex] [(case [#unMapData m] (\ _ #chooseList)) closed up]]"),(r"[O (case [#unMapData m] (\ _ #chooseList)) w]",r"(case [#unConstrData w] (\ _ #headList))")))
# the double opener named, three uses
s=D["d-ctl"]; i=s.index("[O [O (\\ ins"); assert s.count("[O [O (\\ ")==3
t=s[:i].rstrip(); assert t.endswith(")"); t=t[:-1]+" D (\\ k [O [O k]])) "
out="";st=[];j=i
while j<len(s):
    if s.startswith("[O [O (",j): out+="[D "; st.append("D"); j+=6; continue
    c=s[j]
    if c in "([": st.append(c)
    if c in ")]":
        if st and st.pop()=="D": j+=1; assert s[j]=="]"
    out+=c; j+=1
w("d-double",t+out)
