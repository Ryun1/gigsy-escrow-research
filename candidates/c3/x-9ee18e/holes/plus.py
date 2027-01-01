"""counter-plus.cases: the counter's cases and new refused ones in which another input's address and value are what comes back with the number one higher (nothing in the ordinary cases tests that the input is ours)"""
from facts import *
D=Ds("counter"); new=[]; N=D.N; key={" ".join(w):i for i,w in enumerate(N)}
def node(*w):
    s=" ".join(map(str,w))
    if s not in key: key[s]=len(N); N.append(s.split(" "))
    return key[s]
seen=0
for g in D.G:
    if not g[0]: continue
    c=g[1]; _,(tx,red,info)=D.con(c); t=D.con(tx)[1]; own=D.con(info)[1][0]; outs=D.lst(t[2]); ins=[D.con(i)[1] for i in D.lst(t[0])]
    mine=[D.con(o)[1] for r,o in ins if r==own][0]; j=[k for k,o in enumerate(outs) if D.con(o)[1][0]==mine[0]][0]; good=D.con(outs[j])[1]
    for r,o in ins:
        if r==own: continue
        a,v=D.con(o)[1][:2]
        for q in (node("C",0,a,v,good[2],good[3]),):
            for os in ([q if k==j else x for k,x in enumerate(outs)], [q]):
                t2=list(t); t2[2]=node("L",*os); new.append([node("C",0,node("C",0,*t2),red,info)])
    seen+=1
    if len(new)>400: break
wants=[int(ok("counter",D,c[0])) for c in new]; print(len(new),"new, wanted",sum(wants),"own-only:",sum(ok("counter",D,c[0],"own") for c in new))
raw=[" ".join(w) for w in N]
(H/"cases/counter-plus.cases").write_text("\n".join([f"{len(N)} {len(D.G)+len(new)} {D.k}"]+raw+D.raw[D.n+1:D.n+1+len(D.G)]+[f"{w} {c[0]}" for w,c in zip(wants,new)])+"\n")
