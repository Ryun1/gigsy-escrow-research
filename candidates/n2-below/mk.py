import re,sys
s=open(sys.argv[1]).read(); out=sys.argv[2]
s=re.sub(r'\brem\b','rr',s); s=s.replace('(\\ r res (case res','(\\ ref r (case r').replace('[#equalsData r own]','[#equalsData ref own]')
for a,b in dict(txr="rem",open="op",first="fst",value="lov",poster="cre",sg="signers",lock="cred",money="or",tl="t",win="w",extra="rest",p="r").items(): s=re.sub(rf'(?<!#)\b{a}\b',b,s)
open(out+'.src','w').write(s)
def r(s,*ab):
    for a,b in ab: assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
    return s
Z='[(\\ z (case [#equalsData z cred] z)) (case t [s s])]'; LE='(case [#equalsData a w] false [#lessThanEqualsInteger (case or lov) (case r lov)])'
V={'staked':[('[op [op (\\ cred _ or _ t','[op (\\ cred or _ t'),('error cred)))]]))','error cred)))]))')],'onelock':[(Z,'(case t [s s])')],'sign':[('(case signers [search [#equalsData cre]])','unit')],
 'amount':[(LE,'[#equalsData a w]')],'deadline':[('(case [#lessThanEqualsInteger [#unIData [fst [fst [fst range]]]] [#unIData [#headList dl]]] fields)','fields')],
 'contains':[('[#lookupCoin $ $ [#unValueData v]]','[#unValueData v]'),('[#lessThanEqualsInteger (case or lov) (case r lov)]','[#valueContains (case r lov) (case or lov)]')]}
for k,v in V.items():
    try: open(f'UNSAFE-{out}-{k}.src','w').write(f"; UNSAFE: {sys.argv[1]} with the {k} check weakened\n"+r(s,*v))
    except AssertionError as e: print(k,e)
