import glue4 as g, subprocess
# the wrappers must be right programs: fill each with a plan of its own at a tiny size only as text
import sys; sys.path.insert(0,"../../../../lab"); import uplc
for k,(st,o,w) in g.WRAP.items():
    g.WHERE=k; p=g.program("unit"); print(k,round(o(),1),uplc.bits(uplc.parse(p)),st[1])
