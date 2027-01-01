from gen import *
# q: walker started per list, set K re-evaluated
Mq='(\\ m k ks h (case EQ [(case ks [m m] (\\ z [q m])) h] (\\ t t)))'
out('q1','''[(\\ q [(\\ L [(\\ z unit) [L [L $S]]]) [q %s]]) (\\ m t (case t (case $K [m m])))]'''%Mq)
out('q2','''[(\\ K [(\\ q [(\\ L [(\\ z unit) [L [L $S]]]) [q %s]]) (\\ m t (case t (case K [m m])))]) $K]'''%Mq)
# K outer, S inner, p form
Mk='(\\ m h t k (case EQ [(case t [m m] (\\ z ks (case ks [p m]))) k] (\\ ks ks)))'
out('kp1','''[(\\ p [(\\ v [(\\ z unit) (case (case $K v) v)]) [p %s]]) (\\ m (case $S [m m]))]'''%Mk)
Mkq='(\\ m h t k (case EQ [(case t [m m] (\\ z [q m])) k] (\\ ks ks)))'
out('kq1','''(case (case [#unConstrData tx] (\\ z [#dropList 8])) (\\ s z [(\\ q [(\\ L [(\\ z unit) [L [L $K]]]) [q %s]]) (\\ m ks (case ks (case [#unListData s] [m m])))]))'''%Mkq)
