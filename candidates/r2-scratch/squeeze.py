import sys,itertools; sys.path[:0]=['lab','candidates/r2-scratch']
import uplc,cost,exact
from pathlib import Path
from v import r
for k in ('s1-foldr','s2-fix','s7-vacuous'):
    out=[]
    for form in ('hash','constr','list'):
        s={'hash':exact.O[k],'constr':exact.O[k+'-exact'],'list':Path(f'candidates/r2-scratch/{k}-exact.src').read_text()}[form]
        for lov in (0,1,2):
            t=s
            if lov:
                t=t.replace('[ada [#unValueData [f1 o]]]','[lov o]')
                i=t.index('[ada [#unValueData [f1 '); a=i+len('[ada [#unValueData [f1 '); d=1; e=a
                while d: d+=(t[e] in '([')-(t[e] in ')]'); e+=1
                t=t[:i]+'[lov '+t[a:e-1]+']'+t[e+2:]
                L=' lov (\\ x [#lookupCoin $ $ [#unValueData [f1 x]]])'; t=t.replace(' ada [#lookupCoin $ $]',L if lov==1 else '')
                if lov==2: t=t.replace(' [#headList (case [#unConstrData x] (\\ _ #tailList))])',' [#headList (case [#unConstrData x] (\\ _ #tailList))])'+L,1)
                if lov==2 and L not in t: t=t.replace('f1 (\\ x [#headList (case [#unConstrData x] (\\ _ #tailList))])','f1 (\\ x [#headList (case [#unConstrData x] (\\ _ #tailList))])'+L,1)
            try: q=cost.score(uplc.parse(t)); out.append((form!='hash',q['award'],q['bits'],round(q['steps']),form,lov,t))
            except Exception as x: print(k,form,lov,type(x).__name__,x)
    for ex in (0,1):
        b=min(o for o in out if o[0]==ex); print(k,'exact' if ex else 'hash-only',b[1:6]); Path(f"candidates/r2-scratch/{k}-{'exact' if ex else 'hash'}-best.src").write_text(b[6]+'\n')
