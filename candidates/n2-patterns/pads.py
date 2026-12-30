import sys; sys.path[:0]=["../../lab"]; import uplc,cost,gen3
b=dict(op="case",f0="d",f1="op",out="op",pur="op",dat="cr",ada=2,miss="unit",order="ofg",fpos=0,lov=0)
def go(t):
    pads=[]; o=uplc.bits
    def f(t,at=24):
        if t[0]=="con" and t[1]=="bytes": pads.append(8-(at+10)%8)
        return o(t,at)
    uplc.bits=f
    try: n=uplc.bits(t)
    finally: uplc.bits=o
    return n,pads
if __name__=="__main__":
    for a in gen3.OPT["ada"]:
        s=gen3.prog({**b,"ada":a}); print(a,*go(uplc.parse(s)))
    s=gen3.prog({**b,"ada":1}); open("c1.src","w").write(s+"\n"); s=gen3.prog({**b,"ada":1,"miss":"n"}); open("c1n.src","w").write(s+"\n")
