"""bound.py FILE..  run cost on the scored cases as they are, and with the input after ours taken away (= an early stop for nothing)"""
import sys, math, prof
from prof import uplc
s,G=prof.cases()
def cut(c):
    v=c[1][1][:]; tx=v[0]; f=tx[1][1][:]; f[0]=('L',f[0][1][:1]); v[0]=('C',(0,f)); return ('C',(0,v))
for p in sys.argv[1:]:
    t=uplc.parse('\n'.join(l for l in open(p).read().split('\n') if not l.startswith('#'))); b=uplc.bits(t)
    r=[]
    for h in (lambda c:c,cut):
        x=[uplc.evaluate(t,h(g[0])) for _,g in G[:s]]; r.append(sum(m*.0577+c*.0000721 for _,m,c,_ in x)/s)
    by=uplc.size(t)
    print(f"{p.split('/')[-1]:28}{b:5} bits  run {r[0]:7.1f}  price {44*by+r[0]:8.1f} | free early stop: run {r[1]:7.1f} price {44*by+r[1]:8.1f}; bits it could then have to beat 7720.39: {(int((7720.38-r[1])//44)-2)*8-1}")
