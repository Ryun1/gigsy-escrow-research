"""Exact self-award variants x let orders x small choices, priced. Writes the best few to candidates/orch/exact-N.src"""
import sys, itertools; sys.path.insert(0,'lab')
import uplc, cost
D=dict(f0="(\\ x (case [#unConstrData x] (\\ _ #headList)))", f1="(\\ x [#headList (case [#unConstrData x] (\\ _ #tailList))])", ff="(\\ x [f0 [f0 x]])", ada="[#lookupCoin $ $]", lov="(\\ x [#lookupCoin $ $ [#unValueData [f1 x]]])")
def build(order, win, lk, mark, own):
    two=(lambda e:f"[ff {e}]") if 'ff' in order else (lambda e:f"[f0 [f0 {e}]]")
    L=(lambda e:f"[lov {e}]") if 'lov' in order else (lambda e:f"[ada [#unValueData [f1 {e}]]]")
    EQ=f"[#equalsData {two('[f1 h]')} {two('z')}]"
    M=[f"(case c (case {EQ} z) z)",f"(case (case c {EQ} unit) z)",f"(case (case c {EQ} false) z)"][lk]
    find=f"(\\ k v c raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [#equalsData [k h] v] [(\\ z {M}) (case t [s s])] (case c [f1 h] v)))])"
    d={**D,'find':find}
    sel=f"(case (case tag (case ins (\\ _ #tailList)) [#lessThanEqualsInteger [#unIData {two('[f0 range]')}] [#unIData [f1 datum]]]) (case fields [find (\\ o (case [funded {L('o')}] {mark} [f0 o]))] purpose))"
    S="(case signers [find (\\ x x) [f0 datum] true])"
    C=f"[f0 {sel}]"
    test={'cons':f"[#equalsData {C} [#constrData zero [#mkCons {S} nil]]]",'ld':f"[#equalsData (case [#unConstrData {C}] (\\ t (case t #headList #listData))) {S}]",
          'drop':f"[#equalsData [#listData (case [#unConstrData {C}] #dropList)] [#listData [#mkCons {S} nil]]]"}[win]
    return f"""(\\ ctx (let ({' '.join(f'{n} {d[n]}' for n in order)}) (case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more (case more (\\ purpose nil (case [#unConstrData red] (\\ tag fields (case [#unConstrData tx] (\\ zero ins (case [#dropList 7 ins] (\\ range signers (let (datum [f0 [f1 purpose]] funded [#lessThanEqualsInteger {L(f'(case ins [find f0 [f0 purpose] false])')}]) (case {test} unit))))))))))))))))"""
R=[]
for names in (('f0','f1','find','ada'),('f0','f1','find','lov'),('f0','f1','ff','find','ada'),('f0','f1','ff','find','lov')):
  for o in itertools.permutations(names):
    ix=o.index
    if ix('find')<max(ix('f0'),ix('f1')) or ('ff' in o and not ix('f0')<ix('ff')<ix('find')) or ('lov' in o and ix('lov')<ix('f1')): continue
    for win,lk,mark in itertools.product(('cons','ld','drop'),(0,1,2),('datum','red')):
      s=build(o,win,lk,mark,0)
      try: r=cost.score(uplc.parse(s))
      except Exception as e: R.append((99999,repr(e),o,win)); continue
      R.append((r['bytes']*44+r['mem']*.0577+r['cpu']*.0000721,r['bits'],round(r['steps'],1),r['bytes'],' '.join(o),win,lk,mark,s))
R.sort(key=lambda r:r[0]); print(len(R), sum(r[0]==99999 for r in R))
for i,r in enumerate(R[:10]):
    print(round(r[0],1),*r[1:8])
    if i<3: open(f'candidates/orch/exact-{i}.src','w').write(r[8]+'\n')
