from gen import *
out('b1','''[(\\ K [(\\ m [(\\ v [(\\ z unit) (case (case $S v) v)]) (case K [m m])])
  (\\ m k ks h (case EQ [(case ks [m m] (\\ z t (case t (case K [m m])))) h] (\\ t t)))]) $K]''')
# C' : single walker, state h t then k ks
out('c1','''[(\\ K [(\\ x [(\\ z unit) (case K (case (case K (case $S [x x])) [x x]))])
  (\\ x h t k ks (case EQ (case ks [x x h t] (case K (case t [x x]))) t))]) $K]''')
# K outer, S inner, S from case
out('k1','''(case (case [#unConstrData tx] (\\ z [#dropList 8])) (\\ s z [(\\ f [(\\ z unit) (case (case $K [f f]) [f f])])
  (\\ f k ks [(\\ m (case [#unListData s] [m m])) (\\ m h t (case EQ (case t [m m] (case ks [f f])) ks))])]))''')
# fold: strict count from the end of S, true->false->unit->unit
out('f1','''[(\\ K [(\\ f (case $S [f f]))
  (\\ f h t [(\\ r [(\\ m (case K [m m])) (\\ m k ks (case EQ (case ks [m m] r) (case r unit false)))]) (case t [f f] true)])]) $K]''')
# misses forward: K outer, z consumed
out('m1','''[(\\ s [(\\ f [(case $K [f f]) unit])
  (\\ f k ks z [(case ks [f f] (\\ z unit)) [(\\ m (case s [m m])) (\\ m h t (case EQ (case t [m m] (case z true)) z))]])]) $S]''')
