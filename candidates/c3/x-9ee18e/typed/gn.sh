#!/bin/bash
# gn.sh: templates of n1's build. H hit, N end of the keys, E outer step, S start, G the named round, M miss
cd "$(dirname "$0")"
g(){ # name hit end E start round miss
 echo "(case FLD (\\ s [(case OPT (\\ o [(\\ E [(\\ ! b $5) (\\ x n h y [(\\ g (eq x y $7 $2)) $6])]) $4])) (UL s)]))" > t/$1.t; }
H='(\ m t [g (HL m) m])'; E='(\ h _ m (case m [(case (KO o) h) h]))'; S='[E b]'; M='[g y]'; R='[(case n h E) h]'
g N0 "$H" E "$E" "$S" "$R" "$M"
g N-H '?16;' E "$E" "$S" "$R" "$M"
g N-HE '?16;' E '?30:o;' "$S" "$R" "$M"
g N-HN '?16;' E "$E" "$S" '[(case n h ?10;) h]' "$M"
g N-HNE '?16;' E '?30:o;' "$S" '[(case n h ?10;) h]' "$M"
g N-HNES '?16;' E '?30:o;' '?12:b;' '[(case n h ?10;) h]' "$M"
g N-HES '?16;' E '?30:o;' '?12:b;' "$R" "$M"
g N-HM '?16;' E "$E" "$S" "$R" '?12;'
g N-HR '?16;' E "$E" "$S" '?40:n;' "$M"
g N-HRM '?16;' E "$E" "$S" '?40:n;' '?12;'
g N-HRE '?16;' E '?30:o;' "$S" '?40:n;' "$M"
