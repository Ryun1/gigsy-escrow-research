import os
B=os.path.dirname(os.path.abspath(__file__))
def w(n,s):
    s+=")"*(s.count("(")-s.count(")"))
    open(f"{B}/{n}.src","w").write(s+"\n")

hd='(\\ z #headList)'
I='(case r (\\ red #headList))'
opt=lambda i:f'[#headList (case [#unConstrData {i}] #dropList)]'
D=f'(case [#unConstrData {opt(I)}] {hd})'
S='[#unListData [#headList (case [#unConstrData tx] (\\ z [#dropList 8]))]]'
w('owner-6-casehead',f'(\\ ctx (case (case [#unConstrData ctx] #dropList) (\\ tx r (let (s (\\ s h t (case [#equalsData h {D}] (case t [s s]) unit))) (case {S} [s s])))))')
H='(\\ x (case [#unConstrData x] (\\ z #headList)))'
loop='(let (s (\\ s h t (case [#equalsData h o] (case t [s s]) unit))) (case [#unListData [#headList q]] [s s]))'
inner=lambda tx:f'(case (case [#unConstrData {tx}] (\\ z [#dropList 7])) (\\ v q (case [#lessThanInteger [#unIData [H [H [H v]]]] [#unIData [#headList w]]] {loop})))'
w('time-lock-3-casehead',f'(\\ ctx (case (case [#unConstrData ctx] #dropList) (\\ tx r (let (H {H}) (case (case [#unConstrData [H {opt(I)}]] #dropList) (\\ o w {inner("tx")}))))))')
I2='(case (case [#unConstrData ctx] (\\ z #tailList)) (\\ red #headList))'
w('time-lock-4-ctxtwice',f'(\\ ctx (let (H {H}) (case (case [#unConstrData [H {opt(I2)}]] #dropList) (\\ o w {inner("[H ctx]")}))))')
K='(\\ x (case [#unConstrData x] #dropList))'
J='(\\ x [#headList [K x]])'
ki=lambda i:f'(case [#unConstrData {i}] #dropList)'
kk=lambda i:f'[K {i}]'
def tl(kctx,kd,ktx,pre,ext,opt_,Hs,I=I):
    return (f'(\\ ctx (let ({pre}) (case {kctx("ctx")} (\\ tx r (case {kd(opt_(I))} (\\ o w '
     f'(case {ktx} (\\ v q (case [#lessThanInteger [#unIData {ext(Hs("v"))}] [#unIData [#headList w]]] {loop}))))))))')
ext=lambda x:f'(case [#unConstrData {x}] {hd})'
tx7k='[#dropList 7 [K tx]]'; tx7i='(case [#unConstrData tx] (\\ z [#dropList 7]))'
JJ=lambda x:f'[J [J {x}]]'
w('time-lock-5-KJ',tl(kk,kk,tx7k,f'K {K} J {J}',ext,JJ,JJ))
w('time-lock-6-KJi',tl(kk,kk,tx7i,f'K {K} J {J}',ext,JJ,JJ))
w('time-lock-7-J',tl(ki,ki,tx7i,f'J (\\ x [#headList (case [#unConstrData x] #dropList)])',ext,JJ,JJ))
w('time-lock-8-KJctx',tl(ki,kk,tx7k,f'K {K} J {J}',ext,JJ,JJ))

R='(case [#unConstrData ctx] (\\ z #tailList))'
EQ=lambda x:f'[#equalsByteString [#sha2_256 [#unBData r]] [#unBData {x}]]'
last=lambda x:f'(case [#unConstrData {x}] (\\ z #headList))'
dr=lambda x:f'(case [#unConstrData {x}] #dropList)'
sec=lambda n,e:w(n,f'(\\ ctx (case (case {R} (\\ r rest {e})) error unit))')
sec('secret-5-onecase',EQ(f'(case {dr("[#headList rest]")} (\\ opt n {last("opt")}))'))
sec('secret-6-twocase',f'(case rest (\\ info n {EQ(f"""(case {dr("info")} (\\ opt n {last("opt")}))""")}))')
sec('secret-7-inner',EQ(f'(case rest (\\ info n (case {dr("info")} (\\ opt n {last("opt")}))))'))
Q='(\\ l (case [#unConstrData [#headList l]] #dropList))'
F=lambda o:f'(\\ s h t (case [#equalsData h {o}] (case t [s s]) unit))'
start=lambda x:f'(case [#unConstrData [#headList {x}]] {hd})'
w('time-lock-9-Q',f'''(\\ ctx (let (Q {Q}) (case [#unConstrData ctx] (\\ z f
 (case [Q [Q [Q (case f (\\ tx #tailList))]]] (\\ o w
 (let (l [#dropList 7 [Q f]])
 (case [#lessThanInteger [#unIData {start("[Q [Q l]]")}] [#unIData [#headList w]]]
 (let (s {F("o")}) (case [#unListData (case l (\\ v #headList))] [s s]))))))))''')
w('time-lock-10-Qtx',f'''(\\ ctx (let (Q {Q}) (case (case [#unConstrData ctx] #dropList) (\\ tx r
 (case [Q [Q [Q [#tailList r]]]] (\\ o w
 (let (l (case [#unConstrData tx] (\\ z [#dropList 7])))
 (case [#lessThanInteger [#unIData {start("[Q [Q l]]")}] [#unIData [#headList w]]]
 (let (s {F("o")}) (case [#unListData (case l (\\ v #headList))] [s s]))))))))''')
w('owner-7-Q',f'''(\\ ctx (let (Q {Q}) (case [#unConstrData ctx] (\\ z f
 (let (s {F("[#headList [Q [Q (case f (\\ tx #tailList))]]]")}) (case [#unListData [#headList [#dropList 8 [Q f]]]] [s s]))))))''')
QC='(\\ h t (case [#unConstrData h] #dropList))'
c=lambda l:f'(case {l} Q)'
INF='(case f (\\ tx #tailList))'
w('time-lock-11-caseQ',f'''(\\ ctx (let (Q {QC}) (case [#unConstrData ctx] (\\ z f
 (case {c(c(c(INF)))} (\\ o w
 (let (l [#dropList 7 {c("f")}])
 (case [#lessThanInteger [#unIData {start(c(c("l")))}] [#unIData [#headList w]]]
 (let (s {F("o")}) (case [#unListData (case l (\\ v #headList))] [s s]))))))))''')
w('owner-8-caseQ',f'''(\\ ctx (let (Q {QC}) (case [#unConstrData ctx] (\\ z f
 (let (s {F(f"[#headList {c(c(INF))}]")}) (case [#unListData [#headList [#dropList 8 {c("f")}]]] [s s]))))))''')
