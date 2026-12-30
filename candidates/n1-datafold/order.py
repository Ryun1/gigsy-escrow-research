"""Alignment sweep of the two 'ada takes an output' designs: place ada everywhere, two spellings of the double-lock test."""
import itertools,sys
from pathlib import Path
D=Path(__file__).resolve().parent; R=D.parents[1]; sys.path[:0]=[str(R/"lab"),str(D)]
import uplc,cost,gen
best={}
for ex,lov,acc,miss,late,refl in itertools.product((0,1),(0,1),("plain","g"),(0,1),(0,1,2,3,4),(0,1)):
    o=dict(ex=ex,ri="f1h",ro="v",acc=acc,lov=lov,hl=0); names,_=gen.build(o); core=[n for n in names if n!="ada"]
    for order in itertools.permutations(core):
        for i in range(len(core)+1) if late==0 else [0]:
            od=list(order); od.insert(i,"ada"); s=gen.build(o,od)[1]
            ada="ada "+("(\\ o [#lookupCoin $ $ [#unValueData [f1 o]]])" if lov else "[#lookupCoin $ $]")
            if late:
                s=s.replace(ada+" ","",1).replace(ada,"",1)
                at=["(let (datum ","(case [#unConstrData red]","(case [#unConstrData tx]","(case [#dropList 7 ins]"][late-1]
                s=s.replace(at,"(let ("+ada+" datum " if late==1 else at)
                if late>1: s=s.replace(at,"(let ("+ada+") "+at,1)+")"
            if miss: s=s.replace("(case c (case [#equalsData","(case (case c [#equalsData").replace("[f0 [f0 z]]] z) z)","[f0 [f0 z]]] false) z)").replace("[g z]] z) z)","[g z]] false) z)")
            if refl: s=s.replace("(\\ x x)","(\\ x x)").replace("(case signers [find","(case signers [find") if 0 else s.replace("] true])","] tag])") 
            try: r=cost.score(uplc.parse(s))
            except Exception: continue
            k=(ex,lov,acc)
            if k not in best or r["award"]<best[k][0]: best[k]=(r["award"],r["bits"],round(r["steps"]),r["bytes"],od,late,miss,refl,s)
for k,v in sorted(best.items()):
    print("EXACT" if k[0] else "HASH",k[1:],*v[:-1]); (D/f"order-{'exact' if k[0] else 'hash'}-{k[2]}-lov{k[1]}.src").write_text(v[-1]+"\n")
