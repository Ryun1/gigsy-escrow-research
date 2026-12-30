from var import *
W=open('../n2-cleanroom/e1.pm.src').read()
sc("f0",W)
# S-structure
e=rep(W,("(case tag (case fields (\\ win","(case fields (\\ win"),("(case [#tailList txr] [search","(case tag (case [#tailList txr] [search"),("(case p value)]))]]))))","(case p value)]))]]))))"),("[#headList dl]]] fields)","[#headList dl]]] tag)"))
sc("f1",e)
# wrapper outside opt: THEN = (case (case opt ..[SIG X]) error lock)
i=W.index("(case opt [open [open (\\ poster"); 
e=rep(W,("(case opt [open [open (\\ poster","(case (case opt [open [open (\\ poster"),("[(case sg [search [#equalsData poster]]) (case (case [#unConstrData red]","[(case sg [search [#equalsData poster]]) (case [#unConstrData red]"),(" error lock)])))]])))]]))])"," ])))]]) error lock)))]]))])"))
sc("f2",e)
# P: own lock returned as a predicate, unit from case on false
