import re,sys
from terms import terms
def n(t,v): return len(re.findall(r'\b%s\b'%v,t))
def beta(t): return False
def go(scope,k,lo,hi,ok):
    o=[]
    for z in range(lo,hi+1): o+=[(z,t) for t in terms(scope,z,k,0) if ok(t)]
    return o
def unused_lit(t): return False
if sys.argv[1]=='main':
    L=go(('w',),1,24,int(sys.argv[2]),lambda t:n(t,'w')>=2)
    for z,t in L: print(z,t.replace('KEYS','SIGNERS'),sep='\t')
else:
    L=go(('p','b','a'),0,28,int(sys.argv[2]),lambda t:n(t,'p')>=1 and n(t,'b')>=1 and n(t,'a')>=1)
    for z,t in L: print(z,t,sep='\t')
