from vary import go
import itertools
# two-of-three: k5's loops, every opening
G='(\\ x m z [(\\ h [(case [#unListData s] h) h]) (\\ y n h (case [#equalsByteString [#unBData x] [#unBData y]] [(case n h (case m z)) h] m))])'
v=[]
ctx={'drop':lambda b:f'(case (case [#unConstrData c] #dropList) (\\ tx r {b}))','rr':lambda b:f'(case (case [#unConstrData c] (\\ _ e e)) (\\ tx r {b}))','pair':lambda b:f'(case [#unConstrData c] (\\ _ e (case e (\\ tx r {b}))))',
 'tail1':lambda b:f'(case [#unConstrData c] (\\ _ e (case e (\\ tx r {b}))))'}
sig={'drop8':lambda b:f'(case (case [#unConstrData tx] (\\ _ [#dropList 8])) (\\ s _ {b}))','fst':lambda b:f'(case (case (case [#unConstrData tx] #dropList) (\\ _ [#dropList 7])) (\\ s _ {b}))','named':lambda b:f'(case [#unConstrData tx] (\\ _ e (case [#dropList 8 e] (\\ s _ {b}))))'}
inf={'case':'(case r (\\ _ #headList))','ht':'[#headList [#tailList r]]'}
some={'head':lambda i:f'(case [#unConstrData [#headList (case [#unConstrData {i}] #dropList)]] (\\ _ #headList))','case':lambda i:f'(case (case [#unConstrData {i}] #dropList) (\\ q _ (case [#unConstrData q] (\\ _ #headList))))',
 'drop':lambda i:f'[#headList (case [#unConstrData [#headList (case [#unConstrData {i}] #dropList)]] #dropList)]'}
for a,b,i,s,f in itertools.product(('drop','rr','pair'),sig,inf,some,('head','case')):
    K=some[s](inf[i]); 
    if f=='case':
        if s=='drop': K=f'(case (case [#unConstrData [#headList (case [#unConstrData {inf[i]}] #dropList)]] #dropList) (\\ d _ [#unListData d]))'
        else: continue
    else: K=f'[#unListData {K}]'
    v.append((' '.join((a,b,i,s,f)),'(\\ c '+ctx[a](sig[b](f'[(\\ g [(\\ _ unit) [(case [(case {K} g) g] g) g]]) {G}]'))+')'))
r=go('two-of-three',v); print('two-of-three',len(r)); [print('%.3f %d %.1f %s'%x[:4]) for x in r[:10]]
print('686 to 687 bits or fewer, cheapest'); [print('%.3f %d %.1f %s'%x[:4]) for x in [z for z in r if z[1]<=687][:8]]
# shop: hit hands back dropList 6; self last
v=[]
o='(\\ k x (case (case [#unConstrData x] #dropList) k))'
for tst,pr,val,info,lp,ord_,st in itertools.product(('le','lt'),('head','case'),('head','case'),('tail','head'),('last','first'),('hit6','now8'),('two','one')):
    V='[#headList val]' if val=='head' else 'w'; A='[#headList rest]' if pr=='head' else 'q'
    Q=f'[#lookupCoin $ $ [#unValueData {V}]]' if st=='two' else f'[(\\ e [#lookupCoin e e [#unValueData {V}]]) $]'
    c=f'[#lessThanEqualsInteger [#unIData {A}] {Q}]' if tst=='le' else f'[#lessThanInteger {Q} [#unIData {A}]]'
    if val=='case': c=f'(case val (\\ w _ {c}))'
    T=f'(case [#equalsData addr m] {"false" if tst=="le" else "true"} {c})'
    miss='[(case r s) s]' if lp=='last' else '(case r [s s])'
    n=2 if info=='head' else 3
    if pr=='case': pass
    end='[#dropList 6]' if ord_=='hit6' else 'unit'
    hit='(\\ '+'_ '*n+end+')'
    B=f'(case {T} {miss} {hit})' if tst=='le' else f'(case {T} {hit} {miss})'
    outs='[#unListData outs]' if ord_=='hit6' else '[#unListData (case t (\\ _ #headList))]'
    L=f'[(\\ s [(case {outs} s) s]) [o (\\ addr val r s {B})]]' if lp=='last' else f'[(\\ s (case {outs} [s s])) (\\ s [o (\\ addr val r {B})])]'
    D=f'(\\ m rest {L})' if pr=='head' else f'(\\ m rest (case rest (\\ q _ {L})))'
    X=f'(case [#tailList ri] [o [o [o {D}]]])' if info=='tail' else f'[o [o [o {D}]] (case ri (\\ _ #headList))]'
    if ord_=='hit6': E=f'(case [#tailList [#unMapData [#headList (case [#tailList t] (\\ outs {X}))]]] error unit)'
    else:
        if info=='tail': E=f'(case (case [#tailList [#unMapData [#headList [#dropList 8 t]]]] error [#tailList ri]) [o [o [o {D}]]])'
        else: E=f'(case [#tailList [#unMapData [#headList [#dropList 8 t]]]] error {X})'
    v.append((' '.join((tst,'price',pr,'val',val,'info',info,lp,ord_,st)),f'[(\\ o [o [o (\\ _ t ri {E})]]) {o}]'))
r=go('shop',v); print('shop',len(r)); [print('%.3f %d %.1f %s'%x[:4]) for x in r[:10]]
print('cheapest to run'); [print('%.3f %d %.1f %s'%x[:4]) for x in sorted(r,key=lambda z:z[0]-44*(z[1]//8))[:4]]
