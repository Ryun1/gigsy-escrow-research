import re
D="candidates/c3/x-f4d10f/"; W=lambda n,s: open(D+f"budget/{n}.src","w").write(s)
s=open(D+"inversion/tt11.src").read()
old="[(\\ m (case k [m m])) (\\ m y q (case [#equalsData x y] (case q [m m] (case r [s s])) r))]"; assert old in s
v={
"tc1":"[(\\ e [(\\ m (case k [m m])) (\\ m y q (case [e [#unBData y]] (case q [m m] (case r [s s])) r))]) [#equalsByteString [#unBData x]]]",
"tc2":"[(\\ m (case k [(\\ e [m m e]) [#equalsByteString [#unBData x]]])) (\\ m e y q (case [e [#unBData y]] (case q [m m e]) r))]",
"tc3":"[(\\ e m (case k [m m])) [#equalsByteString [#unBData x]] (\\ m y q (case [#equalsByteString [#unBData x] [#unBData y]] (case q [m m] (case r [s s])) r)))]"}
for n in ("tc1",): W(n,s.replace(old,v[n]))
# signers handled as bytes by the caller of the inner loop
W("tc4",s.replace(old,"[(\\ b m (case k [m m])) [#unBData x] (\\ m y q (case [#equalsByteString [#unBData y] [#unBData x]] (case q [m m] (case r [s s])) r))]"))
t=open(D+"inversion/tl9.src").read(); a="[#equalsData x owner]"; assert a in t
W("tlb1",t.replace(a,"[#equalsByteString [#unBData x] [#unBData owner]]"))
W("tlb2",t.replace(a,"[#equalsByteString [#unBData owner] [#unBData x]]"))
