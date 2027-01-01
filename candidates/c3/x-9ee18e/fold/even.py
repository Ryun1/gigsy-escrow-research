"""even.py: n independent searches (key i in list i) as calls, as demands on the stack, as a Data list. Bits exact, run from lab/uplc.py's machine; every hit is the first item (miss=0) or the second (miss=1)."""
import sys; sys.path.insert(0,"/Users/xxxx/auto-research/gigsy-escrow-research/lab"); import uplc
def L(hit,t="test"): return f"(\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) {hit}))]))"
Z1="[(\\ w [w w]) (\\ s test raw (case [#unListData raw] (\\ h t (case [test h] [s s test [#listData t]] [s s]))))]"
Z2="[(\\ w [w w]) (\\ w test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) [w w]))]))]"
ZE=Z2.replace("[test h]","[#equalsData test h]")   # the comparison inside
LE=L("unit").replace("[test h]","[#equalsData test h]")
INL=lambda k,r,K:f"(case [(\\ g (case [#unListData {r}] [g g])) (\\ s h t (case [#equalsData {k} h] (case t [s s]) unit))] {K})"
def prog(n,body):
    b=body
    for i in reversed(range(n)): b=f"(\\ k{i} t{i} (case t{i} (\\ r{i} t{i}b {b})))" if i==n-1 else f"(\\ k{i} t{i} (case t{i} (\\ r{i} t{i}b (case t{i}b {b}))))"
    return f"(\\ d (case [#unListData d] {b}))"
def forms(n):
    R=range(n)
    def seq(f):
        b="unit"
        for i in reversed(R): b=f(i,b)
        return b
    yield "written out",INL and seq(lambda i,K:INL(f"k{i}",f"r{i}",K))
    yield "calls, test handed over",f"[(\\ w {seq(lambda i,K:f'(case [w [#equalsData k{i}] r{i}] {K})')}) {L('unit')}]"
    yield "calls, key handed over",f"[(\\ w {seq(lambda i,K:f'(case [w k{i} r{i}] {K})')}) {LE}]"
    yield "stack, tests",f"[(\\ _ unit) [{Z2} "+" ".join(f"[#equalsData k{i}] r{i}" for i in R)+"]]"
    yield "stack, keys",f"[(\\ _ unit) [{ZE} "+" ".join(f"k{i} r{i}" for i in R)+"]]"
    d=f"t{n-1}b"
    for i in reversed(R): d=f"[#mkCons k{i} [#mkCons r{i} {d}]]"
    B=f"[(\\ s [s s {d}]) (\\ s d (case d (\\ key r (case r (\\ raw r (case {INL('key','raw','[s s r]')} unit)))) unit))]".replace("(case (case","(case (case")
    B=f"[(\\ s [s s {d}]) (\\ s d (case d (\\ key r (case r (\\ raw r {INL('key','raw','[s s r]')}))) unit))]"
    yield "Data list of demands",B
for miss in (0,1):
    print("miss",miss); 
    for n in range(1,9):
        key=lambda i:("B",bytes([i])*28); ls=[]
        for i in range(n): ls+=[key(i),("L",[key(99)]*miss+[key(i)])]
        row=[]
        base=None
        for name,b in forms(n):
            t=uplc.parse(prog(n,b)); r=uplc.evaluate(t,("L",ls)); assert r[0][0]=="unit",(name,r[0])
            bt=uplc.bits(t); run=r[1]*.0577+r[2]*.0000721; row.append((name,bt,5.5*bt+run))
        print(n," | ".join(f"{a}: {b} {c:.0f}" for a,b,c in row))
