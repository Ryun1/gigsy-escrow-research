# W21: writes one priced sketch per form of the opener, site by site. python gen.py -> candidates/w21/*.src
import pathlib
D=pathlib.Path(__file__).parent
G=r'(\ k x (case [#unConstrData x] (\ _ fs (case fs k))))'
o=lambda k:f'[open {k}]'                                             # today's form, 16 bits
b=lambda k:rf'(\ x (case [#unConstrData x] (\ _ fs (case fs {k}))))'   # the same, by hand
C=lambda x:rf'(case [#unConstrData {x}] (\ _ #headList))'             # first field by hand
def build(defn=G,ctx=o,tx=o,some=o,datum=o,rng=o,low=o,inp=o,purpose='o',opt='o',fin='o',val='o',cred=None,helpers=''):
    S='(\\ _ [open [open [open (\\ s _ _ _ END)]]])'
    end=lambda s:f'(case [#lessThanEqualsInteger [#unIData {s}] [#unIData [#headList dl]]] fields)'
    if fin=='o': ref=rng(low(o(r'(\ s _ _ _ '+end('s')+')')))
    elif fin=='bare1': ref=rng(low(r'(\ bd _ _ '+end(C('bd'))+')'))
    elif fin=='first': ref=r'(\ rg '+end('[first [first [first rg]]]')+')'
    else: ref=r'(\ rg '+end(C(C(C('rg'))))+')'
    hit='[search '+inp(r'(\ r res (case [#equalsData r own] false (constr 1 res)))')+' ins]'
    v={'o':rf'[open (\ _ #headList) {hit}]','bare':rf'[#headList (case [#unConstrData {hit}] (\ _ #tailList))]'}.get(val) or val(hit)
    cr=cred or C('w')
    body=rf'''(case [#dropList 6 txr] (\ range g (case [(case [#unMapData (case g [search [#equalsData poster]])] (\ _ (case [#unConstrData red] (\ tag fields (case tag (case fields (\ w (case [#equalsData (case [#unConstrData {cr}] (\ kt [search [#equalsData [#constrData kt [#mkCons w [#mkCons {v} [#unListData (data 82d87980d87a80)]]]]] (case txr (\ _ #headList))])) poster] #chooseList))) (\ _ {ref})))))) range] error unit)))'''
    if opt=='o': O=rf'(case opt {some(datum(r"(\ poster dl _ _ "+body+")"))})'
    elif opt=='first': O=rf'(case [#unConstrData [first [#headList opt]]] (\ _ ps (case ps (\ poster dl {body}))))'
    elif opt=='somebare': O=rf'(case [#unConstrData [#headList opt]] (\ _ ds (case ds {datum(r"(\ poster dl _ "+body+")")})))'
    elif opt=='datbare': O=rf'(case opt [open (\ d _ _ (case [#unConstrData d] (\ _ ps (case ps (\ poster dl {body})))))])'
    else: O=rf'(case [#unConstrData [#headList opt]] (\ _ ds (case [#unConstrData [#headList ds]] (\ _ ps (case ps (\ poster dl {body}))))))'
    if purpose=='o': Pp=rf'(case more [open (\ own opt _ {O})])'
    else: Pp=rf'(case [#unConstrData [#headList more]] (\ _ us (case us (\ own opt {O}))))'
    main=ctx(tx(rf'(\ ins txr cr (case cr (\ red more {Pp})))'))
    lets=r'search (\ test raw (case [#unListData raw] [(\ p [p p]) (\ s h t (case [test h] (case t [s s]) #headList))]))'+(f' open {defn}' if defn else '')+helpers
    return f'(let ({lets}) {main})'
O2=lambda k:f'[two {k}]'; I=lambda k:k
T0=r'(\ k x (case [#unConstrData x] (\ t fs (case t (case fs k)))))'
V={
'base':build(),
'd-allbare':build(None,b,b,b,b,b,b,b,'b','b','b','bare'),
'a-sndpair':build(r'(\ k x (case [#sndPair [#unConstrData x]] k))'),
'a-double':build(ctx=O2,tx=I,some=O2,datum=I,rng=O2,low=I,helpers=r' two (\ k [open [open k]])'),
'd-nestedonly':build(inp=b,purpose='b',val='bare'),
'd-valbare':build(val='bare'),
'd-inpbare':build(inp=b),
'd-purpbare':build(purpose='b'),
'd-rangebare':build(fin='b'),
'd-ctxbare':build(ctx=b),
'd-datbare':build(opt='datbare'),
'd-somebare':build(opt='somebare'),
'c-tag0':build(T0,purpose='b',opt='datbare',fin='bare1'),
'f-first':build(None,b,b,b,b,b,b,b,'b','first','first','bare',cred='[first w]',helpers=r' first (\ x (case [#unConstrData x] (\ _ #headList)))'),
'f-firstplus':build(opt='o',fin='first',cred='[first w]',helpers=r' first (\ x (case [#unConstrData x] (\ _ #headList)))'),
}

# openers that return the fields: the whole program written out, <VAL> <REF> etc. filled in
SE=r'search (\ test raw (case [#unListData raw] [(\ p [p p]) (\ s h t (case [test h] (case t [s s]) #headList))]))'
def award(kt,val): return rf'(\ w (case [#equalsData (case {kt} (\ kt [search [#equalsData [#constrData kt [#mkCons w [#mkCons {val} [#unListData (data 82d87980d87a80)]]]]] (case txr (\ _ #headList))])) poster] #chooseList))'
def body(sig,kt,val,start,tail): return rf"(case [(case [#unMapData {sig}] (\ _ (case [#unConstrData red] (\ tag fields (case tag (case fields {award(kt,val)}) (\ _ {start})))))) {tail}] error unit)"
def close(t):                                                       # adds the closers that are still missing
    st=[]
    for c in t:
        if c in '([': st.append(')' if c=='(' else ']')
        elif c in ')]': assert c==st.pop(),t
    return t+''.join(reversed(st))
le=lambda s:rf'(case [#lessThanEqualsInteger [#unIData {s}] [#unIData [#headList dl]]] fields)'
test=lambda opn:rf'(\ i (case {opn} (\ r res (case [#equalsData r own] false (constr 1 res)))))'
# F: \x. fields of x
f=lambda x:f'[fl {x}]'; hd=lambda x:f'[#headList {x}]'
Fb=body(r'(case g [search [#equalsData poster]])',f"[#unConstrData {hd(f('w'))}]",f"[#headList [#tailList {f('[search '+test(f('i'))+' ins]')}]]",r'(\ rg '+le(hd(f(hd(f(hd(f('rg')))))))+')','range')
V['f-fields']=rf"""(let ({SE} fl (\ x [#sndPair [#unConstrData x]])) (\ c (case [fl c] (\ tx cr (case [fl tx] (\ ins txr (case cr (\ red more (case [fl {hd('more')}] (\ own opt (case {f(hd(f(hd('opt'))))} (\ poster dl (case [#dropList 6 txr] (\ range g {Fb}"""
# H: \l. fields of the first item of l
Hv="[#headList (case [#unConstrData [search "+test('[#sndPair [#unConstrData i]]')+r" ins]] (\ _ #tailList))]"
Hb=body(r'(case [#tailList rl] [search [#equalsData poster]])',f"[#unConstrData {hd('[fh fields]')}]",Hv,r'(\ rg '+le(hd('[fh [fh [fh rg]]]'))+')','rl')
V['f-headfields']=rf"""(let ({SE} fh (\ l [#sndPair [#unConstrData [#headList l]]])) (\ c (case [#unConstrData c] (\ _ cf (case [fh cf] (\ ins txr (case [#tailList cf] (\ red more (case [fh more] (\ own opt (case [fh [fh opt]] (\ poster dl [(\ rl {Hb}) [#dropList 6 txr]]"""
OF=r' first [open (\ h _ h)]'
V['a-openfirst']=build(fin='first',cred='[first w]',helpers=OF)
V['a-openfirst-range']=build(fin='first',helpers=OF)
V['f-fields-case']=V['f-fields'].replace('[#sndPair [#unConstrData x]]',r'(case [#unConstrData x] (\ _ fs fs))')
V['f-headfields-case']=V['f-headfields'].replace(r'(\ l [#sndPair [#unConstrData [#headList l]]])',r'(\ l (case [#unConstrData [#headList l]] (\ _ fs fs)))').replace('(case [#sndPair [#unConstrData i]] (\\ r res','(case [#unConstrData i] (\\ _ fs (case fs (\\ r res').replace('(constr 1 res)))','(constr 1 res)))))',1)
V['d-txbare']=build(tx=b)
V['d-somedatbare']=build(opt='b')
V['d-finbare']=build(fin='bare1')
V['d-keep5cheap']=build(ctx=b,tx=b,inp=b,purpose='b',opt='b')
if __name__=='__main__':
    for n,s in V.items(): (D/f'{n}.src').write_text(close(s)+'\n')
