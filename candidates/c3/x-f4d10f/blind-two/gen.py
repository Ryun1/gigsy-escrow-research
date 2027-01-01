# common header; BODY sees: kd (datum as Data), SS (inline expression for the signer list)
SS="(case [#unConstrData [#headList a]] (\\ t3 h [#unListData [#headList [#dropList 8 h]]]))"
SS2="[#unListData [#headList [#dropList 8 [#sndPair [#unConstrData [#headList a]]]]]]"
KS="[#unListData kd]"
H="""(\\ ctx (let (v (\\ x f [#unConstrData [#headList [#tailList f]]]))
 (case [#unConstrData ctx] (\\ t a
  (case (case (case a v) v) (\\ t2 d (case d (\\ kd e
   BODY))))))))"""
EQ="[#equalsData s k]"; EB="[#equalsByteString [#unBData s] [#unBData k]]"
L={}
# any: one generic walker used for both lists
L['any']="""(let (any (\\ p c [(\\ f [f f]) (\\ f l (case l (\\ x (case [p x] [f f] c)) false))])
     R [any (\\ s [any [#equalsData s] (\\ z true) KS])])
   [R [R (\\ z unit)] SS])"""
# F with explicit c
L['fc']="""(let (f (\\ f c ss (case ss (\\ s [(\\ g (case KS [g g])) (\\ g k kt (case EQ (case kt [g g] [f f c]) c))]))))
   [f f [f f (\\ z unit)] SS])"""
L['fun']="""(let (r (\\ c [(\\ f [f f]) (\\ f ss (case ss (\\ s [(\\ g (case KS [g g])) (\\ g k kt (case EQ (case kt [g g] [f f]) c))])))]))
   [r [r (\\ z unit)] SS])"""
# number: misses counted 'keys outside', state is a bool that breaks (case true X) on the 2nd miss; walks all keys
L['miss']="""(let (ss SS f (\\ f m ks (case ks (\\ k [(\\ g [f f (case ss [g g])]) (\\ g s st (case EQ (case st [g g] (case m true)) m))]) unit)))
   [f f false KS])"""
# keys outside, count as function
L['swap']="""(let (ss SS r (\\ c [(\\ f [f f]) (\\ f ks (case ks (\\ k [(\\ g (case ss [g g])) (\\ g s st (case EQ (case st [g g] [f f]) c))])))]))
   [r [r (\\ z unit)] KS])"""
# strict bool count, signers outside, tail in scope
L['bool']="""(let (f (\\ f c s t [(\\ g (case KS [g g])) (\\ g k kt (case EQ (case kt [g g] (case t [f f c])) (case c (case t [f f true]) unit)))]))
   (case SS [f f false]))"""
# integer total, non tail recursion; hits added up, then tested
L['sum']="""(case [(\\ f [f f SS]) (\\ f ss (case ss (\\ s t [#addInteger [f f t] [(\\ g (case KS [g g])) (\\ g k kt (case EQ (case kt [g g] 0) 1))]]) 0))] error error unit unit)"""
# unrolled keys
L['unroll']="""(case KS (\\ k1 u (case u (\\ k2 w
   (let (r (\\ c [(\\ f [f f]) (\\ f ss (case ss (\\ s (case [#equalsData s k1] (case [#equalsData s k2] (case [#equalsData s [#headList w]] [f f] c) c) c))))]))
   [r [r (\\ z unit)] SS])))))"""
# budget list used up: args tail is a list of exactly two; each miss of a key takes one: tail of nothing fails
L['budget']="""(let (ss SS f (\\ f m ks (case ks (\\ k [(\\ g [f f (case ss [g g])]) (\\ g s st (case EQ (case st [g g] [#tailList m]) m))]) unit)))
   [f f d KS])"""
# flat: one loop over (signer list, key list)
L['flat']="""(let (f (\\ f c ss k kt (case EQ (case kt [f f c ss] (case KS [f f c [#tailList ss]])) [c [#tailList ss]])))
   [(\\ q (case KS [f f q SS])) (\\ t (case KS [f f (\\ z unit) t]))])""" 
# bits: a hit sets its number: sum of 1,2,4 style replaced by multiplying: product
for n,b in L.items():
  for tag,eq in (('',EQ),('-bs',EB)):
    if n in('any','unroll') and tag: continue
    if n=='flat': eq=eq.replace(' s]',' [#headList ss]]').replace('[#equalsData s','[#equalsData [#headList ss]')
    open(n+tag+'.src','w').write(H.replace('BODY',b).replace('EQ',eq).replace('KS',KS).replace('SS',SS)+'\n')
# thunk: a hit gives back a thunk that says "the rest also has a hit"; it's forced once. nothing holds the count.
L={}
L['thunk']="""(! [(\\ f [f f SS]) (\\ f ss (case ss (\\ s [(\\ g (case KS [g g])) (\\ g k kt (case EQ (case kt [g g] [f f]) (\\ t (~ [(\\ z unit) [f f t]]))))])))])"""
# same, the count popped off the argument stack
L['stack']="""[(\\ f [f f SS [f f] (\\ z unit)]) (\\ f ss (case ss (\\ s [(\\ g (case KS [g g])) (\\ g k kt (case EQ (case kt [g g] [f f]) (\\ t n [n t])))])))]"""
for n,b in L.items():
  for tag,eq in (('',EQ),('-bs',EB)):
   for t2,s in (('',SS),('-snd',SS2)):
    for t3,k,h in (('',KS,H),('-hd','[#unListData [#headList d]]',H.replace('(case d (\\ kd e\n   BODY))','BODY'))):
     open(n+tag+t2+t3+'.src','w').write(h.replace('BODY',b).replace('EQ',eq).replace('KS',k).replace('SS',s)+'\n')
import re
HD=('[#unListData [#headList d]]',H.replace('(case d (\\ kd e\n   BODY))','BODY'))
src={n:re.search(r"L\['%s'\]=\"\"\"(.*?)\"\"\""%n,open(__file__).read(),re.S).group(1).replace('\\\\','\\') for n in ('fun','fc')}
# fun without the r binding twice: thunk kept in the tail; 'thunk-un': unrolled keys + thunk
for n,b in src.items():
  for tag,eq in (('',EQ),('-bs',EB)):
    for t2,s in (('',SS),('-snd',SS2)):
      for t3,(k,h) in (('',(KS,H)),('-hd',HD)):
        if t2 or t3: open(n+tag+t2+t3+'.src','w').write(h.replace('BODY',b).replace('EQ',eq).replace('KS',k).replace('SS',s)+'\n')
# inline header (no v), tx bound by the case on the arguments
HI="""(\\ ctx (case [#unConstrData ctx] (\\ t a (case a (\\ tx r
  (case [#unConstrData [#headList [#tailList r]]] (\\ x f (case [#unConstrData [#headList [#tailList f]]] (\\ t2 d (case d (\\ kd e
   BODY)))))))))))"""
for n,b in list(src.items())+[('thunk',L['thunk'])]:
  open(n+'-inl-bs.src','w').write(HI.replace('BODY',b).replace('EQ',EB).replace('KS',KS).replace('SS',SS.replace('[#headList a]','tx'))+'\n')
# '2': the inner walker takes the whole list, its tail arrives from case (no kt), so a hit swallows one more argument
M2={
'fun2':"""(let (r (\\ c [(\\ f [f f]) (\\ f ss (case ss (\\ s [(\\ g [g g KS]) (\\ g l (case l (\\ k (case EQ [g g] (\\ q c))) [f f]))])))]))
   [r [r (\\ z unit)] SS])""",
'thunk2':"""(! [(\\ f [f f SS]) (\\ f ss (case ss (\\ s [(\\ g [g g KS]) (\\ g l (case l (\\ k (case EQ [g g] (\\ q t (~ [(\\ z unit) [f f t]])))) [f f]))])))])""",
}
for n,b in M2.items():
  for tag,eq in (('',EQ),('-bs',EB)):
    for t2,s in (('',SS),('-snd',SS2)):
      for t3,(k,h) in (('',(KS,H)),('-hd',HD)):
        open(n+tag+t2+t3+'.src','w').write(h.replace('BODY',b).replace('EQ',eq).replace('KS',k).replace('SS',s)+'\n')
