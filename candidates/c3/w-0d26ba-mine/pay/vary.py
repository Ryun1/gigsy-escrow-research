import sys,itertools,tempfile
sys.path.insert(0,'/Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3/w-0d26ba-mine/pay')
from raw import *
t=tempfile.mktemp(suffix='.src')
def go(c,vs):
    S=load(c); o=[]
    for n,s in vs:
        open(t,'w').write(s)
        try: q=raw(engine.Program(t),S)
        except Exception as e: print(n,'ERR',e); continue
        o.append(((q[0],q[1],q[4]) if q else (9e9,0,0))+(n,s))
    o.sort()
    return o
O={'drop':'(\\ k x (case (case [#unConstrData x] #dropList) k))','name':'(\\ k x (case [#unConstrData x] (\\ g l (case [#dropList g l] k))))'}
swap=[]
AMT={'head':lambda e:f'[#unIData [#headList h]]','case':None}
for tst in ('le','lt'):
  for amt in ('head','case'):
    for val in ('head','case'):
      for info in ('tail','head'):
        for red in ('head','case'):
          for mp in ('tail','case'):
            for nm in ('two','one'):
              V='[#headList v]' if val=='head' else 'w'
              N='[#unBData n]' if nm=='two' else '[#unBData [#headList g]]'
              A='[#headList h]' if amt=='head' else 'q'
              if nm=='one' and amt=='case': continue
              if nm=='one': A='(case g (\\ _ #headList))'
              Q=f'[#lookupCoin [#unBData p] {N} [#unValueData {V}]]'
              c=f'[#lessThanEqualsInteger [#unIData {A}] {Q}]' if tst=='le' else f'[#lessThanInteger {Q} [#unIData {A}]]'
              no='false' if tst=='le' else 'true'
              if amt=='case': c=f'(case h (\\ q _ {c}))'
              if val=='case': c=f'(case v (\\ w _ {c}))'
              d=f'(case f (\\ p g (case g (\\ n h {c}))))' if nm=='two' else f'(case f (\\ p g {c}))'
              T=f'(case [#equalsData a m] {no} {d})'
              miss,hit='(case r [s s])','[#dropList 6]'
              B=f'(case {T} {miss} {hit})' if tst=='le' else f'(case {T} {hit} {miss})'
              ch=f'(case [#tailList i] [o [o [o (\\ m f _ _ _ {B})]]])' if info=='tail' else f'[o [o [o (\\ m f _ _ {B})]] (case i (\\ _ #headList))]'
              L=f'[(\\ s (case [#unListData outs] [s s])) (\\ s [o (\\ a v r {ch})])]'
              X=f'(case [#tailList t] (\\ outs {L}))'
              Mp=lambda R: f'(case [#tailList [#unMapData {R}]] error unit)' if mp=='tail' else f'(case [#unMapData {R}] (\\ _ y (case y error unit)))'
              E=Mp(f'[#headList {X}]') if red=='head' else f'(case {X} (\\ R _ {Mp("R")}))'
              swap.append((' '.join((tst,'amt',amt,'val',val,'info',info,'red',red,'map',mp,nm)),f'[(\\ o [o [o (\\ _ t i {E})]]) {O["drop"]}]'))
if __name__!="__main__": swap=[]
r=go("swap",swap) if swap else []
if r: print(len(r)); [print('%.3f %d %.1f %s'%x[:4]) for x in r[:12]]
print('fewest bits'); [print('%.3f %d %.1f %s'%x[:4]) for x in sorted(r,key=lambda z:(z[1],z[0]))[:5]]
print('cheapest to run'); [print('%.3f %d %.1f %s'%x[:4]) for x in sorted(r,key=lambda z:z[0]-44*(z[1]//8))[:6]]
