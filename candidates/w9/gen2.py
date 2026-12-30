# Q90: a tree-shaped pattern walked in lock-step with the context. Pattern = nested lists: [] captures the item, [..] goes inside it; the end captures what is left.
from pathlib import Path
D=Path(__file__).parent
B=(D.parent/'x0/base-11038.src').read_text()
core=B[B.index('(case [(case [#unMapData'):]; core=core[:core.index('range] error unit)')+len('range] error unit)')]
def s1(a,b,s): assert s.count(a)==1,a; return s.replace(a,b)
core=s1('(case g [search [#equalsData poster]])','[search [#equalsData poster] sigs rest]',core)
core=s1('(case txr (\\ _ #headList))','outs',core)
SEARCH=B[B.index('search (\\ test'):B.index(' open (\\ k x')]
OPEN='open (\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))'
CAP='(\\ ins _ outs _ _ _ _ range sigs rest red own poster dl _ _ _ '+core+')'
PAT='838a'+'80'*9+'80'
def prog(m,pat): return f'(let ({SEARCH} {OPEN}) (\\ cx [{m} {CAP} [#unListData (data {pat})] (case [#unConstrData cx] (\\ _ f f))]))'
# tx: 9 fields captured, then the rest; redeemer; purpose [own [[poster]]]
pat='83'+'89'+'80'*9+'80'+'82'+'80'+'81'+'81'+'80'
M1='''[(\\ p [p p]) (\\ s k ps xs (case ps (\\ p pt (case xs (\\ x xt [s s
  (case [#unListData p] (\\ _ _ [s s k [#unListData p] (case [#unConstrData x] (\\ _ f f))]) [k x]) pt xt]))) [k xs]))]'''
D.joinpath('m1-collector.src').write_text(prog(M1,pat))
D.joinpath('m0-matcher-alone.src').write_text(M1)
# M1b: go inside with a waiting call instead of (\_ f f)
M1b='''[(\\ p [p p]) (\\ s k ps xs (case ps (\\ p pt (case xs (\\ x xt [s s
  (case [#unListData p] (\\ _ _ (case [#unConstrData x] (\\ _ [s s k [#unListData p]]))) [k x]) pt xt]))) [k xs]))]'''
def prog2(m,cap,pat): return f'(let ({SEARCH} {OPEN}) (\\ cx (case [#unConstrData cx] (\\ _ [{m} {cap} [#unListData (data {pat})]]))))'
D.joinpath('m1b-collector.src').write_text(prog2(M1b,CAP,pat))
D.joinpath('m0b-matcher-alone.src').write_text(M1b)
# M2: every pattern node is Constr GAP inside: skip GAP items, then capture (nothing inside) or go inside
M2='''[(\\ p [p p]) (\\ s k ps xs (case ps (\\ p pt (case [#unConstrData p] (\\ n qs (case [#dropList n xs] (\\ x xt [s s
  (case qs (\\ _ _ (case [#unConstrData x] (\\ _ [s s k qs]))) [k x]) pt xt]))))) [k xs]))]'''
def c(gap,*f): return bytes([0xd8,0x79+gap,0x80+len(f)]).hex()+''.join(f)
pat2='82'+c(0,c(0),c(1),c(4),c(0))+c(1,c(0),c(0,c(0,c(0))))
CAP2='(\\ ins outs range sigs rest own poster dl _ _ _ '+core+')'
# the redeemer is between the two captures: capture it, so the second node has gap 0
pat3='83'+c(0,c(0),c(1),c(4),c(0))+c(0)+c(0,c(0),c(0,c(0,c(0))))
CAP3='(\\ ins outs range sigs rest red own poster dl _ _ _ '+core+')'
D.joinpath('m2-gaps.src').write_text(prog2(M2,CAP3,pat3))
D.joinpath('m0c-matcher-alone.src').write_text(M2)
# the same captures with the ordinary openers, to price what the matcher replaces
pass
# M3, size only: a matcher that also compares repeated captures and searches lists. Result = captures so far, [] = no match.
M3='''(\\ nil [(\\ p [p p]) (\\ s e ps xs (case ps (\\ p pt (case xs (\\ x xt [(\\ r (case r (\\ _ _ [s s r pt xt]) r))
  (case [#unConstrData p] (\\ t qs (case t
    [#mkCons x e]
    (case [#unConstrData x] (\\ u fs [s s e qs [#dropList u fs]]))
    (case [#unListData x] [(\\ p [p p]) (\\ z y yt [(\\ r (case r (\\ _ _ r) (case yt [z z] r))) [s s e qs [#mkCons y nil]]])])
    (case [#equalsData x [#headList (case qs (\\ n _ [#dropList [#unIData n] e]))]] nil e))))]))) e))])'''
D.joinpath('UNSAFE-m3-fullmatcher-sizeonly.src').write_text(M3)
N,S,EX=lambda *q:'d87a'+f'{0x80+len(q):02x}'+''.join(q),'d87980',lambda q:'d87b81'+q
same=lambda n:'d87c81'+f'{n:02x}'
# walk order: purpose, redeemer, transaction. capture = d87980 also serves as "don't care"
pp=N(S,N(N(S,S)))                                   # own, datum(poster, deadline)
rr=N(N(N(S),S))                                     # winner = [credential [hash], stake]
tx=N(EX(N(same(5),N(S,S))),S,EX(same(0)),S,S,S,S,S,EX(same(4)),S)
D.joinpath('m3-pattern-bytes.txt').write_text(f'{(len(pp+rr+tx))//2+1} bytes as three patterns in one list\n')
print('pattern bytes',(len(pp+rr+tx))//2+1)
