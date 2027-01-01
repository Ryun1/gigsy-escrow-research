"""gen5.py: the escrow. a: the search of the outputs runs inside the test that finds our own input (the return of one walk is the start of the other). -o: the found output is opened by O with the rest as its continuation"""
from gen import w
from pathlib import Path
s=Path('../../escrow/best-10289.src').read_text()
def rep(s,a,b): assert s.count(a)==1,(a,s.count(a)); return s.replace(a,b)
w('escrow__k',s)
FIND='[W [O (\\ r res (case [#equalsData r own] false (constr 1 res)))] ins]'
def outer(value): return f'[W [#equalsData [#constrData kt [#mkCons w [#mkCons {value} [#unListData (data 82d87980d87a80)]]]]] (case tx (\\ _ #headList))]'
OLD=outer(f'[O (\\ _ #headList) {FIND}]')
w('escrow__nest', rep(s,OLD,f'[W [O (\\ r res (case [#equalsData r own] false [(\\ _ true) {outer("[O (\\ _ #headList) [#headList res]]")}]))] ins]'))
# the found output is opened by O with everything that follows as its continuation
w('escrow__nest-o', rep(s,OLD,f'[W [O (\\ r res (case [#equalsData r own] false (case res [O (\\ _ f _ [(\\ _ true) {outer("[#headList f]")}])])))] ins]'))
