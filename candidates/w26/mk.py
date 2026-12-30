"""builds w26's check files from c10, snap5 and e1; every replacement must match exactly once"""
from pathlib import Path
R=Path(__file__).resolve().parents[2]; W=R/"candidates/w26"
def sub(s,*prs):
    for a,b in prs:
        assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
    return s
c10=(R/"candidates/y0/mix/h/c10.src").read_text(); snap=(R/"candidates/x0/base-11038.src").read_text(); e1=(R/"candidates/x8/e1.src").read_text()
RF="(\\ _ [open [open [open (\\ s _ _ _"
def rng(s): return sub(s,(" range] error unit"," ] error unit"))
def close_rf(s,k): # give range to the refund by name
    a={"c10":"tag))]]])","snap":"fields))]]])"}[k]; return sub(s,(a,a[:-1]+" range])"),(RF,RF.replace("(\\ _ [","(\\ _ [[")))
# T: map waits whole, award ends in tailList, extra NOT checked
def tail(s,k):
    s=sub(s,("(case [#unMapData (case g [search [#equalsData poster]])] (\\ _ (case [#unConstrData red]","(case [#unConstrData red]"),("#chooseList","#tailList"))
    s=close_rf(s,k); i=s.index(" range] error unit"); assert s[i-1]==")"
    return s[:i-2]+" [#unMapData (case g [search [#equalsData poster]])]] error unit"+s[i+len(" range] error unit"):]
for k,s in (("c10",c10),("snap",snap)):
    t=tail(s,k); (W/f"UNSAFE-tail-{k}.src").write_text(t)
    # the same with extra checked by name
    w="(\\ w (case [#equalsData "; i=t.index(w); j=t.index("#tailList)",i)+len("#tailList)")
    (W/f"tail-extra-{k}.src").write_text(t[:i]+"(\\ w extra (case extra error "+t[i+5:j]+")"+t[j:])
# final case moved outwards: the same nodes
m=sub(snap,("(case more [open (","(case (case more [open ("),("(case [(case [#unMapData","[(case [#unMapData"),(" range] error unit)"," range]"))
i=m.rindex(")]))))]])"); m=m[:i]+")]) error unit))))]])"+m[i+len(")]))))]])"):]
(W/"moved-final-snap.src").write_text(m)
# e1 with the map whole, extra as NoDatum's fields, tag as the payment's constructor
t=sub(e1,("(case [(case [#unMapData (case g [search [#equalsData poster]])] (\\ _ (case [#unConstrData red]","(case [(case [#unConstrData red]"),("#chooseList","#tailList"),("(\\ w (case","(\\ w extra (case"),("#constrData tag nil","#constrData tag extra"),("dl nil _","dl _ _"),("#constrData kt","#constrData tag"),
 ("(case [#unConstrData (case [#unConstrData w] (\\ _ #headList))] (\\ kt [search","[[search"),("(case txr (\\ _ #headList))]))]","(case txr (\\ _ #headList))] (case [#unConstrData (case [#unConstrData w] (\\ _ #headList))] #dropList)]]"),
 ("(\\ _ [open (\\ s _","(\\ _ [[open (\\ s _"),("tag))])","tag))] bnd])"),("))))) bnd] error unit","))) [#unMapData (case g [search [#equalsData poster]])]] error unit"))
(W/"e1-tail.src").write_text(t)
