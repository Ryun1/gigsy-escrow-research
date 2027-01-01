from gen import *
DL='(case [#unConstrData tx] (\\ z [#dropList 8]))'
top='[(\\ z unit) (case '+DL+' (\\ s [(\\ q [q %s [#unListData s]]) (\\ m t (case t (case $K [m m])))]))]'
R='(case ks [m m] (\\ z [q m]))'
out('r5',top%('(\\ m k ks h [(\\ g (case EQ [g h] (\\ t z [g [#headList t] t]))) %s])'%R))
out('r6',top%('(\\ m k ks [(\\ g h (case EQ [g h] (\\ t z [g [#headList t] t]))) %s])'%R))
# same chain, plain second pass over all keys through frames, to see what the chain alone is worth
out('r7','''[(\\ p [(\\ v [(\\ z unit) (case (case $S v) v)]) [p (\\ m k ks [(\\ g h (case EQ [g h] (\\ t t))) (case ks [m m] (\\ z t (case t [p m])))])]]) (\\ m (case $K [m m]))]''')
