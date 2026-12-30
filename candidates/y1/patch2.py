"""makes route2.py (the constant-free designs) from route.py"""
p="candidates/y1/route2.py"; s=open("candidates/y1/route.py").read(); B="\\\\"
def r(a,b):
    global s
    assert s.count(a),a; s=s.replace(a,b)
W="(case [#unConstrData w] ("+B+" _ #headList))"
r("[first w]",W); r('[first [first [first range]]]','(case [#unConstrData bnd] ('+B+' _ #headList))')
r('CONST="[#unListData (data 82d87980d87a80)]"','CONSTS=dict(old="[#unListData (data 82d87980d87a80)]",extra="[#mkCons [#constrData %i e] closed]",nil="[#mkCons [#constrData %i nil] closed]")')
r('ty=dict(tag="Z"','''inner="tag" if ob["tag"]!="fin" else "0"
    CONST=CONSTS[c["dat"]].replace("%i",inner)
    if (c["extra"]=="datum")!=(c["dat"]=="extra"): raise No
    if c["fin"]=="tail" and not(c["rt"]=="fin" and end=="E1" and hs=="head" and c["sig"]=="F" and c["rtb"]=="early"): raise No
    ty=dict(tag="Z"''')
r('            if k=="choose": end_="#chooseList"; continue\n','            if k=="choose": end_="#chooseList"; continue\n            if k=="rt" and name=="fin" and c["fin"]=="tail": end_="#tailList"; continue\n')
r('if choose else (lambda v:v); aw=','if choose else (lambda v:["'+B+'","_",v]) if c["fin"]=="tail" else (lambda v:v); aw=')
r('            if hs=="head": m=sub(rd("(case [#unM','            if c["fin"]=="tail": m=["APP",br,sub(rd("[#unMapData (case g %s)]"),{"%s":s})]\n            elif hs=="head": m=sub(rd("(case [#unM')
r('"(case [#dropList 6 txr] ('+B+' range g %m))"','"(case [#dropList 6 txr] [open [open ('+B+' bnd closed _ g %m)]])"')
r('(case [#dropList 6 txr] ('+B+' range g (case g ('+B+' sg z %m))))','(case [#dropList 6 txr] [open [open ('+B+' bnd closed _ g (case g ('+B+' sg z %m)))]])')
r('[('+B+' first [('+B+' search [open','[('+B+' search [open'); r(' %s]) [open ('+B+' a _ a)]])',' %s])'); r(B+' poster dl _ _ %m',B+' poster dl nil _ %m')
a=s.index("def space():"); b=s.index('if __name__=="__main__"')
s=s[:a]+'''def space():
    H3=[("head",)*3,("id",)*3,("unit",)*3,("head","drop","head"),("head","head","id")]
    KK=[(kt,key,"K0") for kt in("ctor","guard","hit","wexpr") for key in("pay-wait","fin-wait")]+[("expr",key,"K1") for key in("guard","fin")]
    for dat,nest,end,sig,hits,rtb in itertools.product(("extra","nil","old"),"IO",("E1","E0","EU"),"FL",H3,("lam","early")):
        if rtb=="early" and (sig=="L" or hits[0]=="unit"): continue
        for tag,(kt,key,kexp),extra,rt,fin in itertools.product(("ctor","guard","fin","branch"),KK,("datum",) if dat=="extra" else("guard","pay","fin"),("guard","pay","fin"),("var","null","choose","tail")):
            if end!="E1" and (extra=="fin" or rt=="fin" or fin!="var") or end!="E0" and (tag=="fin" or key=="fin"): continue
            if nest=="O" and "pay" in(extra,rt,key[:3]): continue
            if extra==rt!="guard" and fin!="choose" or fin=="choose" and not(extra==rt=="fin" and rtb=="early" and sig=="F") or fin=="null" and extra!="fin": continue
            yield dict(nest=nest,sel="tag" if tag=="branch" else "fields",end=end,sig=sig,hits=hits,rtb=rtb,tag=tag,kt=kt,key=key,extra=extra,rt=rt,kexp=kexp,fin=fin,dat=dat)
'''+s[b:]
r('c["kexp"],c["fin"])','c["kexp"],c["fin"],"datum="+c["dat"])'); r("out/table.json","out/table2.json"); r("out/all.json","out/all2.json"); r('out/r{i:02}','out/s{i:02}')
open(p,"w").write(s)
