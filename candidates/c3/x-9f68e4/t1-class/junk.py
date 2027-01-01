"""junk.py: core/open1.txt and open2.txt: the openings of open.txt with 1 or 2 names that are never read left out. What they'd have named then waits on the stack, and the core has to take it."""
import sys; from pathlib import Path
H=Path(__file__).resolve().parent; sys.path.insert(0,str(H.parents[4]/'lab')); import uplc
wr=lambda x: x if isinstance(x,str) else ('['+' '.join(map(wr,x[1:]))+']' if x[0]=='APP' else '('+' '.join(map(wr,x))+')')
def has(x,n): return x==n if isinstance(x,str) else any(has(z,n) for z in x)
def core(x): return x=='unit' if isinstance(x,str) else any(core(z) for z in x)   # is the core's place in here?
out={1:[],2:[]}
for l in open(H/'core/open.txt'):
    k,v,b,m,c,p,t=l.split(None,6); t=uplc.read(uplc.tokens(t)); n=0
    def drop(x,left):
        global n
        if isinstance(x,str): return x
        if x[0]=='\\' and len(x)==3 and not isinstance(x[2],str) and x[2][0]=='\\' and len(x[2])==3 and core(x[2]) and not has(x[2][2],x[2][1]) and n<left: n+=1; return ['\\',x[1],drop(x[2][2],left)]
        return [drop(z,left) for z in x]
    for j in (1,2):
        n=0; y=drop(t,j)
        if n==j: out[j].append(f'{k} {v} {int(b)-4*j} {int(m)-100*j} {int(c)-16000*j} {float(p)-j*(22+6.9236):.2f} {wr(y)}')
for j in out: (H/f'core/open{j}.txt').write_text('\n'.join(out[j])+'\n'); print(j,len(out[j]),out[j][0][:300])
