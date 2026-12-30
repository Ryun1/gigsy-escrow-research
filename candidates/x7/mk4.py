"""ways to the start time, on the new base (11,153)"""
b=open("../x0/base-11153.src").read()
def rep(s,*prs):
    for a,c in prs: assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,c)
    return s
NOF=(" first [open (\\ a _ a)]","")
W=("[first w]","[open (\\ a _ a) w]")
REF="(case [#lessThanEqualsInteger [#unIData [first [first [first range]]]] [#unIData [#headList dl]]] fields)"
LE=lambda t,r:f"(case [#lessThanEqualsInteger [#unIData {t}] [#unIData [#headList dl]]] {r})"
o={}
o["g-chain"]=rep(b,NOF,W,(REF,"[open [open [open (\\ t _ _ _ "+LE("t","fields")+")]] range]"))
# the bound is opened twice for everybody: every range and every bound is a record with two fields
s=rep(b,NOF,W,(REF,"[open (\\ t _ "+LE("t","fields")+") ext]"))
i=s.index("(\\ range g "); d=0
for j in range(i,len(s)):
    d+=(s[j] in "([")-(s[j] in ")]")
    if d==0: break
o["g-eager2"]=s[:i]+"[open [open (\\ ext _ _ g "+s[i+len("(\\ range g "):j+1]+"]]"+s[j+1:]
# the winner is opened by the branch itself
o["g-wopen"]=rep(b,NOF,("(\\ w extra ","[open (\\ cred _ extra "),("[first w]","cred"),("[#mkCons w ","[#mkCons [#headList fields] "),("(case rest error extra))))","(case rest error extra)))])"),(REF,"[open [open [open (\\ t _ _ _ "+LE("t","fields")+")]] range]"))
for k,v in o.items(): open(k+".src","w").write(v)
