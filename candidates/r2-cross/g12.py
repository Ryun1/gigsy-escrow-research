"""Second session: open the range's two outer layers in MAIN, so that its closure's tail stands in for [None] in the expected output."""
from mk import run
from g8 import B
from g10 import Y
M="(case [#dropList 6 txr] [open [open (\\ ext clos _ g (case [#unMapData (case g [search [#equalsData poster]])] (\\ _ rest {FINAL})))]])"
P=dict(z6={**Y,"MAIN":M,"K":"[#mkCons (data d87980) clos]","REFUND":Y["REFUND"].replace("{LE}",B["LE"].replace("[first [first range]]","ext"))})
if __name__=="__main__": run(P)
