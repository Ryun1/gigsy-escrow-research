"""whole.py 'CORE' VK VS OUT.src: puts a core printed by core2 inside the cheapest openings of core/open.txt (whole bytes counted) and writes the program."""
import sys,math,re; from pathlib import Path
H=Path(__file__).resolve().parent; sys.path.insert(0,str(H.parents[4]/'lab')); import uplc
core,vk,vs,out=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4]
def rd(t): return uplc.read(uplc.tokens(t))
def wr(x): return x if isinstance(x,str) else ('['+' '.join(map(wr,x[1:]))+']' if x[0]=='APP' else '('+' '.join(map(wr,x))+')')
def sub(x,f): y=f(x); return y if y is not None else x if isinstance(x,str) else [sub(z,f) for z in x]
best=None
for l in open(H/'core/open.txt'):
    a=l.split(None,6)
    if a[0]!=vk or a[1]!=vs: continue
    t=rd(a[6]); got={}
    def take(x):
        if not isinstance(x,str) and x[0]=='APP' and not isinstance(x[1],str) and x[1][0]=='\\' and x[1][1] in ('x9000','x9001'): got[x[1][1]]=sub(x[2],take); return sub(x[1][-1],take)
    t=sub(t,take); c=sub(rd(core),lambda x: got['x9000'] if x=='KEYS' else got['x9001'] if x=='SIGNERS' else None)
    p=sub(t,lambda x: c if x=='unit' else None); bits=uplc.size(uplc.conv(p,[])) if hasattr(uplc,'size') else 0
    Path(f'{out}.{a[2]}').write_text(wr(p)+'\n'); print(a[2],f'{out}.{a[2]}')
