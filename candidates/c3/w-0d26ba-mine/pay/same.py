"""which rival programs are, name for name removed, a file we already have"""
from raw import *
def strip(t):
    k=t[0]
    if k=='var': return ('var',t[1])
    if k=='lam': return ('lam',strip(t[1]))
    if k in('con','builtin','error'): return t[:3]
    if k=='case': return (k,strip(t[1]),tuple(map(strip,t[2])))
    if k=='constr': return (k,t[1],tuple(map(strip,t[2])))
    return (k,*[strip(x) for x in t[1:]])
C=R/'candidates/c3'
for c in ('two-of-three','shop','swap'):
    mine={}
    for f in [*C.glob(f'{c}/*.src'),*C.glob(f'{c}/w*/*.src'),*C.glob('x-f4d10f/*/*.src')]:
        try: mine.setdefault(repr(strip(engine.uplc.parse(f.read_text()))),[]).append(str(f.relative_to(C)))
        except Exception: pass
    for f in sorted((C/'w-0d26ba-mine/subs'/c).glob('*.src')): print(c,f.stem,'=',mine.get(repr(strip(engine.uplc.parse(f.read_text()))),['nothing of ours'])[:3])
    ss={}
    for f in sorted((C/'w-0d26ba-mine/subs'/c).glob('*.src')): ss.setdefault(repr(strip(engine.uplc.parse(f.read_text()))),[]).append(f.stem)
    print('  identical to each other:',[v for v in ss.values() if len(v)>1])
