from gen import *
M='(\\ m k ks h (case EQ [(case ks [m m] (\\ z t (case t [p m]))) h] (\\ t t)))'
B='''[(\\ p [(\\ v [(\\ z unit) (case (case $S v) v)]) [p %s]]) (\\ m (case $K [m m]))]'''%M
out('p1',B)
CTX2='(\\ c (case [#unConstrData c] (\\ z l (case l (\\ tx r %s)))))'
out('p2',B,CTX2)
