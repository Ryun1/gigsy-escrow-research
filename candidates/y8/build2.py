# whole programs on c3 (and c2) for the runner-up prefixes and winner fragments
C3=open('../y0/mix/h/c3.src').read().strip(); C2=open('../y0/mix/h/c2.src').read().strip()
def rep(s,*prs):
    for a,b in prs: assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
    return s
def w(n,s): open(n+".src","w").write(s+"\n")
RG="(case [#dropList 6 txr] (\\ range g "; END="range] error unit))"
LB=rep(C3,(RG,"(case [#dropList 6 txr] [open (\\ lb _ g "),(END,"lb] error unit))]"),("[open [open [open (\\ s _ _ _ ","[open [open (\\ s _ _ "),("fields))]]]","fields))]]"))
w("q1-lb",LB)
FT=rep(C3,(RG,"(case [#dropList 6 txr] [open [open (\\ ft _ _ g "),(END,"ft] error unit))]]"),("[open [open [open (\\ s _ _ _ ","[open (\\ s _ "),("fields))]]]","fields))]"))
FT=FT.replace("ft] error unit))]])","ft] error unit)]])") if False else FT
w("q2-ft",FT)
NN="[#unListData (data 82d87980d87a80)]"
NC=rep(FT,("(\\ ft _ _ g ","(\\ ft closed _ g "),("(\\ own opt _ ","(\\ own opt nil "),(NN,"[#mkCons [#constrData kt nil] closed]"))
w("q3-ft-none",NC)
O2="open2 (\\ k [open [open k]]) "
def two(s): return s.replace("(let (open (\\ k x (case [#unConstrData x] (\\ _ fs (case fs k)))) ","(let (open (\\ k x (case [#unConstrData x] (\\ _ fs (case fs k)))) "+O2,1)
import re
def fold(s):  # [open [open K]] -> [open2 K]
    out="";i=0
    while True:
        j=s.find("[open [open (",i)
        if j<0: return out+s[i:]
        d=0;k=j
        while True:
            d+=s[k] in "[("; d-=s[k] in "])"; k+=1
            if d==0: break
        inner=s[j+len("[open [open "):k-2]
        out+=s[i:j]+"[open2 "+fold(inner)+"]"; i=k
head,body=C3.split(") [open [open ",1)
w("q4-open2",two(head)+") "+fold("[open [open "+body))
head,body=NC.split(") [open [open ",1); w("q5-open2-none",two(head)+") "+fold("[open [open "+body))
KEY="(case [#unConstrData (case [#unConstrData w] (\\ _ #headList))]"
for n,s in (("q6-wopen-c3",C3),("q7-wopen-c2",C2)):
    i=s.index("(case fields (\\ w "); j=s.index("#chooseList))",i)+len("#chooseList))")
    a=s[i:j]; b=rep(a,("(case fields (\\ w ","(case fields [open (\\ c _ "),(KEY,"(case [#unConstrData c]"),("[#mkCons w ","[#mkCons [#headList fields] ")); b=b[:-len("#chooseList))")]+"#chooseList))]"
    w(n,s[:i]+b+s[j:])
