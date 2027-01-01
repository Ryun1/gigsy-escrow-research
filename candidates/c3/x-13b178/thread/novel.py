"""novel.py: which entries' texts exist nowhere in candidates/c3 (alpha-equal, comparison operands sorted). Lists the ones that don't."""
import sys,re
from pathlib import Path
R=Path('/Users/xxxx/auto-research/gigsy-escrow-research'); sys.path.insert(0,str(R/'lab')); import uplc
class Any(dict):
    def __contains__(s,k): return True
uplc.ARITY=Any(uplc.ARITY)
C=R/'candidates/c3'; T=C/'x-13b178/thread'
SYM={'equalsData','equalsByteString','equalsInteger','addInteger'}
def key(t):
    k=t[0]
    if k=='var': return ('v',t[1])
    if k=='lam': return ('l',key(t[1]))
    if k=='app':
        if t[1][0]=='app' and t[1][1][0]=='builtin' and t[1][1][1] in SYM: return ('s',t[1][1][1])+tuple(sorted((key(t[1][2]),key(t[2])),key=str))
        return ('a',key(t[1]),key(t[2]))
    if k in('force','delay'): return (k,key(t[1]))
    if k=='case': return ('c',key(t[1]),tuple(map(key,t[2])))
    if k=='constr': return ('k',t[1],tuple(map(key,t[2])))
    return tuple(map(str,t))
def K(f): return key(uplc.parse('\n'.join(l for l in f.read_text().splitlines() if l[:1]!='#')))
sys.setrecursionlimit(9999); have={}
n=bad=0
for f in C.rglob('*.src'):
    if 'x-13b178' in str(f) : continue
    try: have.setdefault(K(f),str(f.relative_to(C))); n+=1
    except Exception: bad+=1
print(n,'texts',len(have),'distinct',bad,'unreadable')
seen={}
for l in (T/'prices.tsv').read_text().splitlines():
    c,p,f,b,by,st,_=l.split('\t'); k=K(T/f'subs/{c}/{f}.src') if (T/f'subs/{c}/{f}.src').exists() else None
    w=have.get(k) or ('= '+seen[k] if k in seen else 'NEW'); seen.setdefault(k,f); print(c,p[:9],b,st,f,w,sep='\t')
