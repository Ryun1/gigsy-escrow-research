from var import *
W=open('hand/w3.src').read()
S=rep(W,("(case tag\n            (case fields (\\ w rest","(case fields (\\ w rest"),("]]) rest))))\n            (case [#less","]]) (case tag rest))))\n            (case [#less"),("[#headList dl]]] fields))))","[#headList dl]]] tag))))"))
sc("s1",S)
P=rep(W,("[(\\ z (case [#equalsData z cred] z)) (case t [s s])]","[(\\ z (case [z cred] z)) (case t [s s])]"),("error cred)","error [#equalsData cred])"))
sc("p5",P)
SP=rep(S,("[(\\ z (case [#equalsData z cred] z)) (case t [s s])]","[(\\ z (case [z cred] z)) (case t [s s])]"),("error cred)","error [#equalsData cred])"))
sc("sp",SP)
