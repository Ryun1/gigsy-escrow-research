import g
g.OK=g.OK[:60]
from g import *
J="(\\ k x (case [#unConstrData x] (\\ _ f (case f k))))"
def cw(form=1,G=1,hit=0,tl=0):
    # form 1: redeemers checked last on what the last search returns; 0: first
    k3="[#dropList 6]" if form else "unit"
    h=["(case r (case V k))"][hit]
    W=f"[J (\\ key V k [(\\ z [z z]) (\\ z l (case l [J (\\ a r (case [#equalsData a key] [z z] {h}))] k))])]"
    g_="G" if G else "[W o]"; app=(lambda a,b=None: f"[{g_[1:-1] if not G else g_} {a}{' '+b if b else ''}]")
    outs="[#unListData outs]" if form else "[#unListData (case T (\\ _ #headList))]"
    K2=f"(\\ val _ v D (case [#equalsData v val] error (case D [J (\\ m _ _ (case [#subtractInteger [#unIData m] [#unIData n]] error {app(k3)}))])))"
    s2=app(K2,outs)
    if G: s2=let(s2,"G","[W o]")
    K1=f"[J (\\ n _ _ o _ _ {s2})]"
    S=f"[W (case q (\\ _ #headList)) {K1} [#unListData ins]]"
    if form: b=f"(case [#tailList [#unMapData [#headList (case [#tailList T] (\\ outs {S}))]]] error unit)"
    else: b=f"(case [#tailList [#unMapData [#headList [#dropList 8 T]]]] error {S})"
    return let(let(f"[J [J (\\ ins T q {b})]]","W",W),"J",J)
if __name__=='__main__':
    for f in (0,1):
        for G in (0,1): price(f"W{f}{G}",cw(f,G))
