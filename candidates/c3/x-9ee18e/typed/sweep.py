"""sweep.py NAME UNDER [pairs] -- ARGS: cuts every subterm (and every pair of separate subterms) out of the full program t/NAME.t; each must be found again under UNDER."""
import re,subprocess,sys,itertools
from concurrent.futures import ThreadPoolExecutor
i=sys.argv.index('--'); name,under=sys.argv[1:3]; pairs='pairs' in sys.argv[3:i]; args=sys.argv[i+1:]
src=open(f't/{name}.t').read().strip(); tok=[(m.group(),m.start(),m.end()) for m in re.finditer(r'[()\[\]]|[^\s()\[\]]+',src)]
sp=[]; st=[]
for j,(t,a,b) in enumerate(tok):
    if t in '([': st.append((a,j))
    elif t in ')]':
        a0,j0=st.pop(); h=tok[j0+1][0]; sp.append((a0,b,h))
    else:
        if tok[j-1][0]=='(' : continue
        k=j-1
        while tok[k][0] not in '()[]': k-=1
        if tok[k][0]=='(' and tok[k+1][0]=='\\' : # names of a lambda, except a body that is a name
            if j+1<len(tok) and tok[j+1][0]!=')': continue
        sp.append((a,b,t))
sp=[s for s in sp if not(s[0]==0) and s[2] not in ('UL','HL','KO')]
def cut(c):
    s=src
    for a,b,_ in sorted(c,reverse=True): s=s[:a]+'?'+s[b:]
    return s
jobs=[(x,) for x in sp]+([(x,y) for x,y in itertools.combinations(sp,2) if x[1]<=y[0] or y[1]<=x[0]] if pairs else [])
def run(c):
    t=cut(c); o=subprocess.run(['target/release/typed',t,'--under',under,'--secs','1','--par','1','--show','1',*args],capture_output=True,text=True); l=(o.stdout.strip().splitlines() or ['?'+o.stderr[-200:]])[-1]
    return t,('found' if ' best ' in l else 'CUT' if 'CUT OFF' in l else 'MISSED' if 'FINISHED' in l else 'HEAD' if 'head of something' in o.stderr else 'ERR '+l)
from collections import Counter
with ThreadPoolExecutor(4) as ex: R=list(ex.map(run,jobs))
print(name,under,' '.join(args),dict(Counter(r[1][:6] for r in R)))
for t,r in R:
    if r not in('found','CUT','HEAD'): print('  ',r[:150],t)
