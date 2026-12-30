from pathlib import Path
s=Path('candidates/y6/s1.src').read_text(); O=Path('candidates/x0/try')
W="(case [#unConstrData w] (\\ _ #headList))"
def rep(t,*ab):
    for a,b in ab:
        assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
    return t
# a: opener hands over the credential; winner re-read
a=rep(s,("(case fields (\\ w extra (case","(case fields [open (\\ cred _ extra (case"),(W,"cred"),("[#mkCons w ","[#mkCons [#headList fields] "),("#dropList)]] #tailList))","#dropList)]] #tailList))]"))
# b: same on s2 shape (credential tag kept in the payment)
s2=Path('candidates/y6/s2.src').read_text()
b=rep(s2,("(case fields (\\ w extra (case","(case fields [open (\\ cred _ extra (case"),(W,"cred"),("[#mkCons w ","[#mkCons [#headList fields] "),("#tailList)))","#tailList))])"))
# c: value taken by the input test's own result: open the output inside the search's list
c=rep(s,("(constr 1 res)","(case res [open (\\ _ m (constr 1 m))])"),("[open (\\ _ #headList) [search [open (\\ r res","[search [open (\\ r res"),("ins]] [#mkCons [#constrData","ins] [#mkCons [#constrData"))
for n,t in dict(a=a,b=b,c=c).items(): (O/f"{n}.src").write_text(t)
