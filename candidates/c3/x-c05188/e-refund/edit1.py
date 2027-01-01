p='/Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3/x-c05188/e-refund/gen.py'
s=open(p).read()
s=s.replace("mk('tmp',","mk('hands-head-lit',")
s=s.replace("(H/(name+'.src')).write_text(src); r=price.price(src,ctx)\n","(H/(name+'.src')).write_text(('; '+WHY[name]+chr(10) if name in WHY else '')+src); r=price.price(src,ctx); q=[price.price(src,[c]) for c in ctx]\n")
s=s.replace("price {r[2]:.2f}')","price {r[2]:.2f}  each path '+' '.join(f'{x[1]:.1f}' for x in q))")
s=s.replace("if __name__","""WHY={'UNSAFE-ser':'wrong: byte order puts every negative deadline above every start, so a right refund is refused; it also takes an infinite start, which the ledger never makes',
 'UNSAFE-start-open':'wrong: opens the start on both paths, so an award without a start is refused, one of the scored two among them',
 'UNSAFE-drop':'wrong: the drop costs 1,957 cpu for each millisecond past the deadline, so a refund an hour and a half late runs out of budget'}
if __name__""",1)
s+=r'''    mk('through-opener',(ST,'(\\ _ [O (\\ s _ [#unIData s]) bnd])'))
    mk('map-eaten-inside',(ST,'[O (\\ s _ _ [#unIData s])]'),('(case g [W [#equalsData cre]])]] error','bnd (case g [W [#equalsData cre]])]] error'),('(case tag #unMapData','(case tag (\\ _ #unMapData)'))
    mk('subtract',(REF,'(\\ s (case [#lessThanInteger 0 [#subtractInteger s [#unIData [#headList dl]]]] false true))'))
'''
open(p,'w').write(s)
