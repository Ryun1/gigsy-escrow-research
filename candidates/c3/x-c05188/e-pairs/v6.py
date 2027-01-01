from v2 import *
print('---')
s = prog(frame(f"(case {L} {I} cre)"))
show("UNSAFE-d6b-n3", s.replace("[#constrData kt ex]", "bnd"))
show("UNSAFE-d6b-n4", s.replace("[#constrData kt ex]", "bnd").replace("(\\ w ex [#equalsData ", "(\\ w ex (case ex error [#equalsData ").replace("(case tx (\\ _ #headList))]))]) [#lessThanE", "(case tx (\\ _ #headList))]))])) [#lessThanE"))
