"""f4's idea in every form: which of the five #headList uses get the name, where the name is bound, and which comparisons are written the other way round."""
import sys, itertools
sys.path[:0]=['lab/r2','lab']; import uplc, engine, gen, price
from pathlib import Path
cfg=gen.load_config('round2'); aw,rf=price.contexts(cfg); ref=gen.reference(cfg); 
s=Path('candidates/x0/base-11038.src').read_text()
def steps(t):
    p='candidates/w5/tmp-hd.src'; Path(p).write_text(t); q=engine.Program(p); return engine.score(q,aw)
SW=[("[#equalsData r own]","[#equalsData own r]"),
    ("(case [#equalsData (case [#unConstrData","S"),]
def pieces(t):  # all uses of #headList in textual order
    i=[]; k=t.find('#headList')
    while k>=0: i.append(k); k=t.find('#headList',k+1)
    return i
def name(t,sub):
    i=pieces(t)
    for j in sorted(sub,reverse=True): t=t[:i[j]]+'hd'+t[i[j]+9:]
    return t
def swap(t,which):
    for n,(a,b) in enumerate(SW[:1]):
        if which>>n&1: assert a in t; t=t.replace(a,b)
    if which>>1&1:   # poster first in the winner test
        a="(case [#equalsData (case [#unConstrData (case [#unConstrData w]"; i=t.index(a)+len("(case [#equalsData "); d=0; j=i
        while True:
            d+=t[j] in '(['; d-=t[j] in ')]'; j+=1
            if d==0: break
        assert t[j:j+8]==' poster]'; t=t[:i]+'poster '+t[i:j]+t[j+7:]
    return t
res=[]
for which in range(4):
    b=swap(s,which); n=len(pieces(b)); res.append((uplc.size(uplc.parse(b)),uplc.bits(uplc.parse(b)),'none',which,b))
    for r in range(1,n+1):
        for sub in itertools.combinations(range(n),r):
            t=name(b,sub)
            forms=[('outermost',t.replace('(let (search','(let (hd #headList search',1))]
            if 0 not in sub:
                forms.append(('innermost',t.replace('(case fs k)))))','(case fs k)))) hd #headList)',1) if '(case fs k)))))' in t else None))
            for w,u in forms:
                if u is None: continue
                try: x=uplc.parse(u)
                except Exception as e: continue
                res.append((uplc.size(x),uplc.bits(x),w+str(sub),which,u))
best={}
for sz,b,w,k,u in res:
    r=steps(u)
    if r: best[(r['award'],b,round(r['steps'],1),w,k)]=u
for k in sorted(best)[:14]: print(k)
print('all five named:',[k for k in sorted(best) if '(0, 1, 2, 3, 4)' in k[3]])
print(len(best),'forms priced')
for k in sorted(best):
    if k[3]!='none': Path('candidates/w5/f6-hdbest.src').write_text(best[k]); print('kept',k); break
