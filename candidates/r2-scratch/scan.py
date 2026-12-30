import sys,glob,itertools; sys.path[:0]=['lab']
import cost,uplc,fuzz
from ctx import *
own,A,d=ref(5),100*ADA,datum()
def sk(t):
    a=C(0,C(1,h28(1)),C(1)); c=context([(own,out("contract",A,d))],[C(0,a,value(A),C(0),C(1))],["poster"],C(0,a),own,d); return fuzz.ok(t,c)
R=[]
for p in glob.glob('candidates/*/*.src')+glob.glob('candidates/*.src'):
    if 'UNSAFE' in p or 'PRICE' in p: continue
    try: t=cost.load(p); r=cost.score(t); R.append((r['award'],r['bits'],round(r['steps']),sk(t),p))
    except Exception: pass
R.sort()
print(*[x for x in R if x[3]][:14],sep='\n'); print(); print(*[x for x in R if not x[3]][:14],sep='\n')
