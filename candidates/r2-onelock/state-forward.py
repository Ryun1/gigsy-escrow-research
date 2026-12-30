"""Forward state: one comparison in the loop. Once own is found the SAME loop goes on with key = credential and
c = own output (data), so a second lock is a second match and `case` on data fails; the end of the list returns c."""
from gen import *
find = ("(\\ k v c raw _ [(\\ w (case [#unListData raw] [w w k v c])) (\\ s k v c h t (case [#equalsData [k h] v] "
        "(case t [s s k v c] c) (case c (case t [s s %s [f0 [f0 [f1 h]]] [f1 h]] [f1 h]) v)))])" % Q)
s = prog(find, IN, SG); (H / "forward-state.src").write_text(s + "\n"); print(cost.score(uplc.parse(s)))
