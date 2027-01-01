s=open("candidates/c3/x-f4d10f/inversion/tt11.src").read()
T="(case [#equalsData x y] (case q [m m] (case r [s s])) r)"; assert T in s
b="(case [#equalsByteString [#unBData x] [#unBData y]] (case q [m m] (case r [s s])) r)"
open("candidates/c3/x-f4d10f/budget/tb1.src","w").write(s.replace(T,b))
# the partial equality made once a signer, and handed in as x's replacement
o="[(\\ m (case k [m m])) (\\ m y q "; assert o in s
p=s.replace(T,"(case [e y] (case q [m m] (case r [s s])) r)").replace("[(\\ m (case k [m m]))","[(\\ e m (case k [m m])) [#equalsData x]")
open("candidates/c3/x-f4d10f/budget/tb2.src","w").write(p)
