from var import *
K=open('hand/k1.src').read()
sig="(\\ _ (case sg [search [#equalsData creator]]))"
# A: walk helper shared, search keeps trailing arg
A=rep(K,("search (\\ g raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [g h] (case t [s s]) unit))])",
 "walk (\\ f raw _ (case [#unListData raw] [f f])) search (\\ g [walk (\\ s h t (case [g h] (case t [s s]) unit))])"),
 ("[(\\ w (case [#unListData ins] [w w])) (\\ s [u (\\ ref r (case r","[walk (\\ s [u (\\ ref r (case r"),
 ("error cred)))]]))])]","error cred)))]]))]) ins range]"))
sc("w1",A)
# order: letc needed since walk used in search
B=A.replace("walk (\\ f raw _ (case","walk (\\ f raw (case").replace("(case sg [search [#equalsData creator]])","[search [#equalsData creator] [#headList sg]]").replace("(case (case [#tailList txr] [search","(case (case [#tailList txr] (\\ q _ [search").replace("(case r lov)]))]])","(case r lov)]))] q]))").replace("ins range]","ins]")
sc("w2",B)
C=rep(A,("walk (\\ f raw _ (case","walk (\\ f raw (case"),("(case t [s s]) unit)","(case t [s s]) (\\ _ unit))"),(" ins range]"," ins]"))
sc("w3",C)
D=rep(C,("(let (lov (\\ v _ [#lookupCoin $ $ [#unValueData v]])) (let (","(let (lov (\\ v _ [#lookupCoin $ $ [#unValueData v]]) "))
D=D[:-1] if D.count("(")<D.count(")") else D
sc("w4",D)
