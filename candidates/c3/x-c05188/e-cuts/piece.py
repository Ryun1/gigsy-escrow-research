"""piece.py CUT: tokens of the check that was cut out (first place where the live program and the cut one differ)"""
import sys
R='/Users/xxxx/auto-research/gigsy-escrow-research/'; sys.path[:0]=[R+'lab/c3',R+'lab']; import os; os.chdir(R)
import cases, uplc
def toks(f): return cases.tok(uplc.parse(''.join(l for l in open(R+'candidates/c3/'+f) if not l.startswith('#')))).split()
def term(t,i):
    x=t[i]
    if x=='a': return term(t,term(t,i+1))
    if x in('l','f','d'): return term(t,i+1)
    if x in('v','b','ki','ky','kd'): return i+2
    if x in('c','s'):
        n=int(t[i+1] if x=='c' else t[i+2]); j=term(t,i+2) if x=='c' else i+3
        for _ in range(n): j=term(t,j)
        return j
    return i+1
L=toks('escrow/best-10174.src'); c=sys.argv[1]
def find(pat,skip=0):
    for i in range(len(L)):
        if L[i:i+len(pat)]==pat: return i
    raise SystemExit('no '+' '.join(pat))
if c=='sign': i=max(k for k in range(len(L)) if L[k:k+3]==['a','b','equalsData'] and L[k-1] in('0',)); 
elif c=='poster': i=next(k for k in range(len(L)) if L[k:k+4]==['a','a','b','equalsData'] and L[k+4]=='v')+1
elif c=='deadline': i=find('a b unIData a b headList'.split())
elif c=='pay':
    a=toks('escrow/best-10174.src'); b=toks('x-c05188/e-cuts/UNSAFE-no-pay.src'); i=next(k for k in range(len(b)) if a[k]!=b[k])
print(' '.join(L[i:term(L,i)]))
