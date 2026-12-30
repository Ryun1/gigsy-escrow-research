from build import *
import itertools
FP="(\\ cmp p raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [p h] [(\\ z (case [#equalsData [cmp h] [cmp z]] z)) (case t [s s])] h))])"
A="(\\ o [#lookupCoin $ $ [#unValueData [f1 o]]])"
res=[]
def go(name,s):
    t=uplc.parse(s)
    try:r=cost.score(t)
    except uplc.Fail: print(name,'FAIL');return
    res.append((r['award'],r['bytes'],r['bits'],round(r['steps'],1),name,s))
for lov in (0,1):
  L=(lambda e:f"[ada {e}]") if lov else (lambda e:f"[ada [#unValueData [f1 {e}]]]")
  for pred in (0,1):
    for cr in (0,1):
      names=['f0','f1','ada','find']+(['cred'] if cr else [])
      for order in itertools.permutations(names):
        ix=order.index
        if lov and ix('ada')<ix('f1'): continue
        if cr and (ix('cred')<ix('f1') or ix('cred')<ix('f0')): continue
        c="cred" if cr else CRED
        creator="[cred purpose]" if cr else "[f0 datum]"
        mk="purpose" if cr else "datum"
        if pred:
          own=f"(case ins [find {c} (\\ i [#equalsData [f0 purpose] [f0 i]])])"; sign=f"(case signers [find {ID} [#equalsData {creator}]])"
          out=f"[find {ID} (\\ o (case [funded {L('o')}] false [#equalsData addr [f0 o]]))]"
        else:
          own=f"(case ins [find {c} f0 [f0 purpose]])"; sign=f"(case signers [find {ID} {ID} {creator}])"
          out=f"[find {ID} (\\ o (case [funded {L('o')}] {mk} [f0 o])) addr]"
        for let in (['let','letc'] if not lov and not cr else ['let']):
          s=skel(find=FP if pred else FIND,own=own,sign=sign,outf=out,lov=bool(lov),order=" ".join(order),let=let)
          if cr: s=s.replace("datum [f0 [f1 purpose]] ","").replace("[f1 datum]","[f1 [f0 [f1 purpose]]]")
          go(f"lov{lov} pred{pred} cred{cr} {let} {' '.join(order)}",s)
res.sort(key=lambda r:r[0])
seen=set()
for r in res[:12]: print(r[:5])
for key in ("lov0 pred0 cred0 let ","lov0 pred0 cred1","lov0 pred1 cred0 let ","lov1 pred0 cred0","lov1 pred0 cred1","lov1 pred1"):
    print(key,min((r[:5] for r in res if r[4].startswith(key)),default=None))
open(D+'/v2-best.src','w').write(res[0][5])
