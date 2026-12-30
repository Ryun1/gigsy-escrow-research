"""redeemers map eaten by the ending: the award's ending is tailList, the refund's ignores it"""
from n import make
from r import C,KT
EAT=dict(MAIN="(case [#dropList 6 txr] [open [open (\\ bnd closed _ g (case [{BODY} [#unMapData (case g [search [#equalsData poster]])]] error unit))]])",
 AWARD="(case {EQ} #tailList)",REFUND="(case {LE} (\\ _ tag))")
make("s1",**{**C,**EAT})
make("s2",**{**C,**KT,**EAT,**dict(REFUND="(case {LE} (\\ _ fields))")})
