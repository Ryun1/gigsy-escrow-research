"""gen.py: writes the refund variants of best-10174 (run with .venv/bin/python -I is not possible: it imports lab/). Each variant is a list of exact replacements."""
import sys; from pathlib import Path
H=Path(__file__).resolve().parent; sys.path.insert(0,str(H.parent/'fractions'))
import price
B=(H.parents[1]/'escrow/best-10174.src').read_text(); ctx=price.scored('escrow')
REF='[#lessThanInteger [#unIData [#headList dl]]]'; ST='(\\ _ [#unIData (case [#unConstrData bnd] (\\ _ #headList))])'
def mk(name,*subs,src=B):
    for a,b in subs:
        assert src.count(a)==1,(name,a,src.count(a)); src=src.replace(a,b)
    (H/(name+'.src')).write_text(('; '+WHY[name]+chr(10) if name in WHY else '')+src); r=price.price(src,ctx); q=[price.price(src,[c]) for c in ctx]
    print(f'{name:22}', 'refuses a scored one' if r is None else f'{r[0]} bits  run {r[1]:.2f}  price {r[2]:.2f}  each path '+' '.join(f'{x[1]:.1f}' for x in q)); return src
WHY={'UNSAFE-ser':'wrong: byte order puts every negative deadline above every start, so a right refund is refused; it also takes an infinite start, which the ledger never makes',
 'UNSAFE-start-open':'wrong: opens the start on both paths, so an award without a start is refused, one of the scored two among them',
 'UNSAFE-drop':'wrong: the drop costs 1,957 cpu for each millisecond past the deadline, so a refund an hour and a half late runs out of budget'}
if __name__=='__main__':
    mk('ctl')
    mk('UNSAFE-ser',(REF,'[#lessThanByteString [#serialiseData [#constrData tag dl]]]'),(ST,'(\\ _ [#serialiseData bnd])'))
    # third opening shared: award without a start is refused (hole), the prize for a repair
    mk('UNSAFE-start-open',('[O [O (\\ bnd closed _ g','[O [O [O (\\ st _ closed _ g'),(ST,'(\\ _ [#unIData st])'),(' error unit))]]))]]))]))))))]])',' error unit))]]]))]]))]))))))]])'))
    O0='(\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))'
    # the same with the hole closed in the opener: no fields hands on two fillers
    mk('open-filler',('[O [O (\\ bnd closed _ g','[O [O [O (\\ st _ closed _ g'),(ST,'(\\ _ [#unIData st])'),(' error unit))]]))]]))]))))))]])',' error unit))]]]))]]))]))))))]])'),(O0,'(\\ k x (case [#unConstrData x] (\\ _ fs (case fs k [k x x]))))'))
    mk('fields-first',('(\\ bnd closed _ g','(\\ bnd (case [#unConstrData bnd] (\\ _ bf closed _ g'),(ST,'(\\ _ [#unIData [#headList bf]])'),(' error unit))]]))]]))]))))))]])',' error unit))))]]))]]))]))))))]])'))
    # start under the path, deadline under the tag; the comparison needs a lambda to turn it round
    mk('turned',(REF,'(\\ d [#lessThanInteger d [#unIData (case [#unConstrData bnd] (\\ _ #headList))]])'),(ST,'(\\ _ [#unIData [#headList dl]])'))
    # the signature's own #headList reads the start: tag picks list and reader
    mk('sig-reads',('(case tag #unMapData (\\ _ [#unIData (case [#unConstrData bnd] (\\ _ #headList))]))','(case tag (\\ h [#unMapData [h rest]]) (\\ h [#unIData (case [#unConstrData bnd] (\\ _ h))]))'),
       ('(case g [W [#equalsData cre]])','[W [#equalsData cre] sg]'),('closed _ g\n (case [(case fs','closed _ g\n (case g (\\ sg rest (case [(case fs'),(' error unit))]]))',' error unit))))]]))'))
    R='(\\ l [#unIData [#headList l]])'
    mk('reader-named',(' O '+O0,' R '+R+' O '+O0),(REF,'[#lessThanInteger [R dl]]'),(ST,'(\\ _ (case [#unConstrData bnd] (\\ _ R)))'))
    mk('UNSAFE-drop',(REF,'(\\ s [#dropList [#subtractInteger s [#unIData [#headList dl]]] dl])'))
    N='(\\ _ #headList)'
    # tag 1 hands the path a #headList that has eaten the redeemers map: it reads both dates, and it proves the tag
    HD=((REF,'(\\ h [#lessThanInteger [#unIData [h dl]] [#unIData (case [#unConstrData bnd] (\\ _ h))]])'),(ST,N))
    a=mk('hands-head',*HD)
    a=mk('hands-head-lit',(REF,'(\\ h [#lessThanInteger [#unIData [h dl]] [#unIData (case [#unConstrData bnd] (\\ _ #headList))]])'),(ST,N))
    b=a.replace(N,'N'); mk('hands-head-named',(' O '+O0,' N '+N+' O '+O0),src=b)
    # the same, but tag 1 hands over the whole reader
    mk('hands-reader',(REF,'(\\ r [#lessThanInteger [r dl] (case [#unConstrData bnd] (\\ _ r))])'),(ST,'(\\ _ '+R+')'))
    # path and tag-given value the other way about
    mk('value-first',('(case fs (\\ w ex','(case fs (\\ w ex') ,(REF,'[#unIData [#headList dl]]'),('[(case fs','[(\\ p v [v p]) (case fs'),(ST,'(\\ _ d [#lessThanInteger d [#unIData (case [#unConstrData bnd] (\\ _ #headList))]])'),('(case tag #unMapData','(case tag (\\ m p [p [#unMapData m]])'))
    mk('through-opener',(ST,'(\\ _ [O (\\ s _ [#unIData s]) bnd])'))
    mk('map-eaten-inside',(ST,'[O (\\ s _ _ [#unIData s])]'),('(case g [W [#equalsData cre]])]] error','bnd (case g [W [#equalsData cre]])]] error'),('(case tag #unMapData','(case tag (\\ _ #unMapData)'))
    mk('subtract',(REF,'(\\ s (case [#lessThanInteger 0 [#subtractInteger s [#unIData [#headList dl]]]] false true))'))
