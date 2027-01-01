"""model.py: bits and steps of a program from ten counts, and every small change of the counts that would win.
weights (each leaf carries the 4 bits of the application that brings it in):
 bits = 16V 15B 15b 14U 22I 8E 4F 4L +2C1 -1C2 -4C3 + (17-3n) a constr of n - 4 (+ filling before strings)"""
import sys, itertools
sys.path.insert(0,'/Users/xxxx/auto-research/gigsy-escrow-research/lab'); import uplc as u
from collections import Counter
def count(t,c):
    k=t[0]
    if k=='var': c['V']+=1
    elif k=='lam': c['L']+=1; count(t[1],c)
    elif k=='force': c['F']+=1; count(t[1],c)
    elif k=='app': c['A']+=1; count(t[1],c); count(t[2],c)
    elif k=='builtin': c['B']+=1; c['#'+t[1]]+=1
    elif k=='error': c['E']+=1
    elif k=='case': c['C%d'%len(t[2])]+=1; count(t[1],c); [count(b,c) for b in t[2]]
    elif k=='con': c[{'int':'I','unit':'U','bool':'b','bytes':'S'}[t[1]]]+=1
    return c
W=dict(V=16,B=15,b=15,U=14,I=22,E=8,F=4,L=4,C1=2,C2=-1,S=14)
if __name__=='__main__':
    for f in sys.argv[1:]:
        t=u.parse(open(f).read()); c=count(t,Counter())
        b=sum(W[k]*c[k] for k in W)-4; N=sum(c[k] for k in 'VBbUIES')
        assert c['A']==N-1-c['C1']-2*c['C2']
        print(f.split('/')[-1], 'model',b,'real',u.bits(t)-24, {k:c[k] for k in W if c[k]}, 'heads',c['#headList'],'tails',c['#tailList'],'drops',c['#dropList'])
