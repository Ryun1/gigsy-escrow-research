import json,sys
sys.path.insert(0,'/Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3/w-0d26ba-mine/pay')
from raw import *
import tempfile,os
S=load('swap'); d=json.load(open(R/'candidates/c3/swap/w2-0d26ba/gen.json')); o=[]
t=tempfile.mktemp(suffix='.src')
for r in d:
    open(t,'w').write(r[-1]); q=raw(engine.Program(t),S); o.append((q[0],q[1],q[4],' '.join(r[:7])))
o.sort()
for x in o[:14]: print(x)
print(len({round(x[0],3) for x in o}))
