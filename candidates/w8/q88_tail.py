"""Address compared alone, then value + datum + script slots in one comparison; and the same with the last two slots free (floor)."""
import sys; sys.path.insert(0,"candidates/w8")
from q88 import *
g=lambda x:f"[open (\\ a r (case [#equalsData a w] false [#equalsData [#listData r] [#listData [#mkCons {VAL} {x}]]]))]"
(D/"UNSAFE-q88-5-tail.src").write_text(full(viadrop(g(f"[#unListData {CONST}]")))+"\n")
