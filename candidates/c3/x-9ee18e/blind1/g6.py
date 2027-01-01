from gen import *
DL='(case [#unConstrData tx] (\\ z [#dropList 8]))'
# G: after a hit go on from the NEXT key, with the next signer but the whole tail behind it, so running out of keys retries that signer on all three keys
top='[(\\ p [(\\ z unit) (case '+DL+' (\\ s (case [#unListData s] [p %s])))]) (\\ m (case $K [m m]))]'
R='(case ks [m m] (\\ z t (case t [p m])))'
out('r1',top%('(\\ m k ks h [(\\ g (case EQ [g h] (\\ t z [g [#headList t] t]))) %s])'%R))
out('r2',top%('(\\ m k ks h (case EQ [%s h] (\\ t z [%s [#headList t] t])))'%(R,R)))
# list walker: nil means next signer
A='(\\ a l (case l (\\ k ks h (case EQ [a a ks h] (\\ t z [a a ks [#headList t] t]))) (\\ z t (case t [p a]))))'
out('r3',('[(\\ p [(\\ z unit) (case '+DL+' (\\ s (case [#unListData s] [p %s])))]) (\\ a [a a $K])]')%A)
# UNSAFE: same without the retry (a signer whose key stands before the first hit's key is skipped)
out('UNSAFE-r4',top%('(\\ m k ks h (case EQ [%s h] (\\ t z (case t %s))))'%(R,R)))
