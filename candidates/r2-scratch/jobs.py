"""Standalone price of each job, given its raw inputs for free (free names are counted as variables, 12 bits)."""
import sys; sys.path[:0]=['lab']
import uplc
from ctx import *
own,A=ref(5),100*ADA; d=datum(); pur=C(1,own,C(0,d)); W=addr("builder")
ctxs=AWARDS
f0="(\\ x (case [#unConstrData x] (\\ _ #headList)))"; f1="(\\ x [#headList (case [#unConstrData x] (\\ _ #tailList))])"
loop=lambda E,hit:f"[(\\ w (case [#unListData raw] [w w])) (\\ s h t (case {E} (case t [s s]) {hit}))]"
def pieces(c):
    tx,red,p=c[1][1]; tf=tx[1][1]; rt,rf=red[1]; dt=p[1][1][1][1][1][0]; pk,dl=dt[1][1]
    o=[x for x in tf[0][1] if x[1][1][0]==p[1][1][0]][0][1][1][1]
    dd=lambda x:("data",x); L_=lambda xs:("list",[dd(x) for x in xs])
    lock=o[1][1][1][1][0][1][1][0][1][1]
    return dict(ctx=dd(c),tx=dd(tx),red=dd(red),purpose=dd(p),ins=L_(tf),tag=("int",rt),fields=L_(rf),ref=dd(p[1][1][0]),pk=dd(pk),dl=dd(dl),own=dd(o),
      owncred=dd(o[1][1][0][1][1][0]),ownval=dd(o[1][1][1]),locked=("int",lock),win=dd(rf[0]),winhash=dd(rf[0][1][1][0][1][1][0]),datum=dd(dt))
F="(let (f0 "+f0+" f1 "+f1+") "
J={
 "open context (tx fields, tag, fields, purpose)":"(case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more (case more (\\ purpose nil (case [#unConstrData red] (\\ tag fields (case [#unConstrData tx] (\\ _ ins unit)))))))))))",
 "datum out of the purpose (f0 of f1, inline)":"["+f0+" ["+f1+" purpose]]",
 "find own input by ref (raw list given)":loop("[#equalsData ["+f0+" h] ref]","h").replace("raw","[#headList ins]"),
 "one lock: no input before mine shares my credential":"[(\\ w (case [#unListData [#headList ins]] [w w])) (\\ s h t (case h t))]",
 "signature (list position included)":loop("[#equalsData h pk]","h").replace("raw","[#headList [#dropList 8 ins]]"),
 "payout: address only":loop("[#equalsData ["+f0+" h] win]","h").replace("raw","[#headList [#dropList 2 ins]]"),
 "lovelace of an output (value given)":"[#lookupCoin $ $ [#unValueData ownval]]",
 "self-award (hash given)":"(case [#equalsData winhash pk] unit)",
 "deadline (bound and deadline as Data given)":"(case [#lessThanEqualsInteger [#unIData dl] [#unIData dl]] unit unit)",
 "tag and fields discipline":"(case (case tag unit) (case fields (\\ w n (case n error unit)) unit))",
}
# one-lock standalone: own credential known, compare every input, count
J["one lock: no input before mine shares my credential"]="[(\\ w (case [#unListData [#headList ins]] [w w])) (\\ s h t (case [#equalsData ["+f0+" h] ref] (case [#equalsData ["+f0+" ["+f0+" ["+f1+" h]]] owncred] (case t [s s])) unit))]"
J["same, with f0 and f1 already bound"]=J["one lock: no input before mine shares my credential"].replace(f0,"F0").replace(f1,"F1")
J["payout: address and lovelace, f0/f1 bound"]=loop("(case [#lessThanEqualsInteger locked [#lookupCoin $ $ [#unValueData [F1 h]]]] false [#equalsData [F0 h] win])","h").replace("raw","[#headList [#dropList 2 ins]]")
def measure(src):
    P=[pieces(c) for c in ctxs]; names=sorted(P[0])
    ty={"F0":f0,"F1":f1}; body=src; hs=[n for n in ty if n in src]
    t=uplc.conv(uplc.read(uplc.tokens(body)),names+hs); b=uplc.bits(t,0); S=X=0
    for p in P:
        T=("app",uplc.conv(uplc.read(uplc.tokens("(\\ "+" ".join(names+hs)+" "+body+")")),[]),None)
        u=T[1]
        for n in names: u=("app",u,("con",)+p[n])
        for h in hs: u=("app",u,uplc.parse(ty[h]))
        r=uplc.evaluate(("lam",u,"z"),("I",0)); k=len(names)+len(hs)
        steps=r[3]-3*k-3-1; ex=(r[1]*.0577+r[2]*.0000721)-(3*k+3+1)*(5.77+1.1536)   # wrapper: app+lam+value each; outer lam/app/con; startup
        S+=steps;X+=ex
    return b,S/len(P),X/len(P)
tot=[0,0,0]
if __name__=="__main__":
    for n,s in J.items():
        b,st,ex=measure(s); print(f"{n:52} bits {b:4} = {b*5.5:6.0f}   steps {st:5.1f}  exec {ex:6.0f}   total {b*5.5+ex:6.0f}")
