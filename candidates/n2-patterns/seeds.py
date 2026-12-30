import sys; sys.path[:0]=["../../lab"]
import gen3,gen2
b=dict(op="case",f0="d",f1="op",out="op",pur="op",dat="let",ada=2,miss="unit",order="ofg",fpos=0,lov=0)
w=lambda n,p,**k:open(n,"w").write(p({**b,**k})+"\n")
w("s-d.src",gen3.prog); w("s-f0op.src",gen3.prog,f0="op",ada=3); w("s-pf.src",gen3.prog,pur="f",out="f"); w("s-op1.src",gen3.prog,dat="op")
