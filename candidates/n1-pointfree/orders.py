"""All 120 parameter orders of find x 6 of its step, call sites adjusted and eta-reduced, on the two exact bases."""
import sys, itertools
sys.path.insert(0,'lab'); import uplc, cost
def site(fn,args,order,stack):
    """(\\ stack.. [fn args in order]) eta-reduced; stack names are fresh"""
    a=[args.get(p,p) for p in order]; st=list(stack)
    while st and a and a[-1]==st[-1] and st[-1] not in a[:-1]: st.pop(); a.pop()
    body=f"[{fn} {' '.join(a)}]" if a else fn
    return f"(\\ {' '.join(st)} {body})" if st else body
NM="(case t [s s])"
def variant(src,fo,so):
    src=src.replace('(\\ k v c raw _ [',"(\\ %s ["%' '.join(fo))
    a=dict(k='f0',v='[f0 purpose]',c='false'); src=src.replace('[find f0 [f0 purpose] false]',site('find',a,fo,('raw','_')))
    i=src.index('(case fields [find ')+len('(case fields '); j=src.index('] purpose)',i)+1; K=src[i+len('[find '):j-1]
    src=src[:i]+site('find',dict(k=K),fo,('v','c','raw','_'))+src[j:]
    src=src.replace('[find (\\ x x) [f0 datum] true]',site('find',dict(k='(\\ x x)',v='[f0 datum]',c='true'),fo,('raw','_')))
    # step
    src=src.replace('(\\ s h t (case',"(\\ %s (case"%' '.join(so)).replace('(case t [s s])','(case t %s)'%site('s',dict(s='s',h='h2',t='t2'),so,('h2','t2')))
    if so!=('s','h','t'): src=src.replace('[w w]',site('w',dict(s='w',h='h2',t='t2'),so,('h2','t2')))
    return src
for f in sys.argv[1:]:
    s=open(f).read(); rows=[]
    for fo in itertools.permutations(('k','v','c','raw','_')):
        for so in itertools.permutations('sht'):
            v=variant(s,fo,so)
            try: r=cost.score(uplc.parse(v)); rows.append((r['award'],r['bits'],round(r['steps'],1),fo,so))
            except uplc.Fail: rows.append((99999,'fails',0,fo,so))
    rows.sort(key=lambda r:r[0]); print(f,len(rows),sum(r[0]==99999 for r in rows),'fail'); [print('  ',*r) for r in rows[:6]]
