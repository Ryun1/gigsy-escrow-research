from var import *
G=open('../n2-cleanroom/g1.pm.src').read()
# h-shape: sig loop outermost, input loop evaluated first
a="(case opt [open [open (\\ poster dl nil x2 (case [#dropList 6 txr] (\\ range sg (case sg [start (\\ q h t (case [#equalsData poster h] (case t [q q]) (\\ y "
assert a in G
# c first, extra by nil; DONE via r
e=rep(G,("(\\ win extra (case","(\\ win (case"),("[#mkCons poster extra]","[#mkCons poster nil]"),("(\\ y extra)","(\\ y r r)"))
sc("n1",e)
# list-equality for extra+tag: positive compare of red
e=rep(G,("[#equalsData a win]","[#equalsData red [#constrData tag [#mkCons a nil]]]"))
sc("n2",e)
