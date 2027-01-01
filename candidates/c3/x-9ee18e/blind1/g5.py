from gen import *
DL='(case [#unConstrData tx] (\\ z [#dropList 8]))'
OL='(case [#unConstrData (case r (\\ z #headList))] #dropList)'
# J: the count is one spare stack entry (a tail left behind by a case); the second hit finds none, leaves a closure, and the wrapper accepts it
# K outer, S inner, keys list one after the other
Mk='(\\ m h t k (case EQ [(case t [m m] (\\ z [q m])) k] (\\ ks z [q m ks])))'
out('j1','[(\\ z unit) (case %s (\\ s [(\\ q [q %s $K]) (\\ m ks (case ks (case [#unListData s] [m m])))]))]'%(DL,Mk))
Mkp='(\\ m h t k (case EQ [(case t [m m] (\\ z ks (case ks [p m]))) k] (\\ ks z (case ks [p m]))))'
out('j2','[(\\ z unit) (case %s (\\ s [(\\ p (case $K [p %s])) (\\ m (case [#unListData s] [m m]))]))]'%(DL,Mkp))
# S outer, K inner
Ms='(\\ m k ks h (case EQ [(case ks [m m] (\\ z [q m])) h] (\\ t z [q m t])))'
out('j3','[(\\ z unit) (case %s (\\ o [(\\ q [q %s $S]) (\\ m t (case t (case [#unListData (case [#unConstrData o] (\\ z #headList))] [m m])))]))]'%(OL,Ms))
# full walker carried on itself: K read once, no p
Mx='(\\ m k ks x h (case EQ [(case ks [m m] (\\ x z t (case t [x x]))) x h] (\\ t z (case t [x x]))))'
out('j4','[(\\ x [(\\ z unit) (case %s (\\ s (case [#unListData s] [x x])))]) [(\\ m (case $K [m m])) %s]]'%(DL,Mx))
# spare entry = the walker itself
Mv='(\\ m k ks h (case EQ [(case ks [m m] (\\ z t (case t [p m]))) h] (\\ t v (case t v))))'
out('j5','[(\\ p [(\\ v [(\\ z unit) [(case $S v) v]]) [p %s]]) (\\ m (case $K [m m]))]'%Mv)
# p1 with the signers list opened by a case, tail swallowed on a hit
Mh='(\\ m k ks h (case EQ [(case ks [m m] (\\ z t (case t [p m]))) h] (\\ t z t)))'
out('p3','[(\\ p [(\\ v [(\\ z unit) (case (case %s (\\ s (case [#unListData s] v))) v)]) [p %s]]) (\\ m (case $K [m m]))]'%(DL,Mh))
