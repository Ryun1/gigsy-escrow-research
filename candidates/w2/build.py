# refund variants on base-11038; each edit must match exactly once
from pathlib import Path
R=Path(__file__).resolve().parents[2]; O=R/"candidates/w2"; B=(R/"candidates/x0/base-11038.src").read_text()
def ed(s,*p):
    for a,b in p: assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
    return s
REF="(\\ _ [open [open [open (\\ s _ _ _ (case [#lessThanEqualsInteger [#unIData s] [#unIData [#headList dl]]] fields))]]])"
CMP=lambda s:"(case [#lessThanEqualsInteger [#unIData %s] [#unIData [#headList dl]]] fields)"%s
W="(case [#unConstrData w] (\\ _ #headList))"; HEAD="(case [#dropList 6 txr] (\\ range g (case [(case [#unMapData (case g [search [#equalsData poster]])]"
DEF="open (\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))"
v={}
v["a1-first"]=ed(B,(DEF,DEF+" first [open (\\ a _ a)]"),(W,"[first w]"),(REF,"(\\ _ rg "+CMP("[first [first [first rg]]]")+")"))
v["a2-first-direct"]=ed(B,(DEF,DEF+" first (\\ x (case [#unConstrData x] (\\ _ #headList)))"),(W,"[first w]"),(REF,"(\\ _ rg "+CMP("[first [first [first rg]]]")+")"))
# the refund fetches the range; the award's dead argument is the tail of the tx fields (never empty, so the ending refuses it)
lazy=ed(B,(HEAD,"(case [(case [#unMapData (case [#dropList 7 txr] [search [#equalsData poster]])]"),(" range] error unit"," txr] error unit"))
i=lazy.index("txr] error unit")+len("txr] error unit"); assert lazy[i:i+3]==")))"; lazy=lazy[:i]+lazy[i+2:]
v["b1-lazy-named"]=ed(lazy,(REF,"(\\ _ _ (case [#dropList 6 txr] [open [open [open (\\ s _ _ _ _ "+CMP("s")+")]]]))"))
v["b2-lazy-head"]=ed(lazy,(REF,"(\\ _ _ [open [open [open (\\ s _ _ _ "+CMP("s")+")]] [#headList [#dropList 6 txr]]])"))
# a loop that goes down first fields while the tag is 0
WALK="[(\\ w [w w]) (\\ w x (case [#unConstrData x] (\\ t fs (case fs (\\ h _ (case t [w w h] h))))))]"
v["c1-walk"]=ed(B,(REF,"(\\ _ rg "+CMP("["+WALK+" rg]")+")"))
v["d1-open2"]=ed(B,(DEF,DEF+" two (\\ k [open [open k]])"),("[open [open (\\ ins","[two (\\ ins"),("[open [open (\\ poster","[two (\\ poster"),("[open [open [open (\\ s","[two [open (\\ s"))
for n in ("d1-open2",):
    s=v[n]
    # each `two` closes one bracket fewer
    def drop(s,start):
        i=s.index(start); d=0
        for j in range(i,len(s)):
            if s[j] in "([": d+=1
            if s[j] in ")]":
                if d==0: raise SystemExit("bad")
                d-=1
                if d==0: break
        assert s[j+1]=="]",s[j-5:j+9]; return s[:j+1]+s[j+2:]
    for st in ("[two [open (\\ s","[two (\\ poster","[two (\\ ins"): s=drop(s,st)
    v[n]=s
for n,s in v.items(): (O/(n+".src")).write_text(s)
