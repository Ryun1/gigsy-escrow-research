import glue2 as g
g.NAMED=False; g.FIRST=False
S=g.AFTER
def walk(st,seq):
    """follow a plan given as the starts of its moves; returns cost"""
    k=seq.pop(0); c=[m for m in g.mv(st) if m[0].startswith(k)]
    assert c,(k,st,[m[0][:60] for m in g.mv(st)])
    c=[m for m in c if not(k.startswith('(case [#equalsData') and 'T' not in m[3][0][3])] or c; m=min(c,key=lambda m:m[2]); r=m[2]+sum(walk(x,seq) for x in m[3]); print('H TOO BIG' if g.h(st)>r+.01 else 'ok',round(r,1),round(g.h(st),1),m[0][:70],st[1],st[2]); return r
def tot(name,seq): print("==",name); print(name,round(walk(S,list(seq)),1),"h",round(g.h(S),1))
tot("early-w",["(case [#unConstrData v_red]","(\\ v_T","(\\ v_fs","(case [#dropList","[O HOLE]","[O HOLE]","(\\ v_bnd","(\\ v_cl","(\\ _","(\\ v_g","(case HOLE error","[HOLE v_bnd]","(case [#unMap","(\\ ","(case v_fs","(\\ v_w","(case [#equalsData","#chooseList","(\\ ","[O HOLE]","(\\ v_s","(\\ ","(case [#lessThan","v_T"])
tot("m1",["(case [#dropList","[O HOLE]","(\\ v_low","(\\ _","(\\ v_g","(case HOLE error","(case [#unConstrData v_red]","(\\ v_T","(case [#unMap","(\\ ","[O HOLE (case v_T v_red v_low)]","(\\ v_w","[O HOLE v_w","(\\ v_c","(\\ ","(case (case v_T","#chooseList"])
