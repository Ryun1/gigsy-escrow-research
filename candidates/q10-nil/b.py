from a import *
U=lambda l:f"[#unListData [#headList {l}]]"
def P(lets,body): return prog(base+lets,body,None)
FINDS=dict(tied="[(\\ s [s s]) (\\ s p l (case l (\\ h (case [p h] [s s p] (\\ _ l))) unit))]",
           inner="(\\ p [(\\ s [s s]) (\\ s l (case l (\\ h (case [p h] [s s] (\\ _ l))) unit))])",
           ht="(\\ p [(\\ s [s s]) (\\ s l (case l (\\ h t (case [p h] [s s t] l)) unit))])",
           raw="(\\ p raw _ [(\\ s [s s [#unListData raw]]) (\\ s l (case l (\\ h (case [p h] [s s] (\\ _ l))) unit))])",
           rawt="[(\\ s [s s]) (\\ s p raw _ (case [#unListData raw] (\\ h t (case [p h] [s s p [#listData t] t] (\\ g [g h t]))) unit))]")
best=[]
for fn,F in FINDS.items():
  raw=fn.startswith("raw")
  for cred in (0,1,2):
   for sg in ("case","head"):
    for w in ("w","o"):
     if fn=="rawt": continue
     f=lambda p,l:(f"(case {l} [find {p}])" if raw else f"[find {p} {U(l)}]")
     lt=lambda p:(f"[find {p} [#listData t] nil]" if raw else f"[find {p} t]")
     cr={0:"[#equalsData [f0 [f0 [f1 i]]] [f0 [f0 [f1 x]]]]",1:"[#equalsData [cred i] [cred x]]",2:None}[cred]
     fin=lt(f"(\\ x {cr})") if cred<2 else lt(f"[#equalsData [f0 [f0 [f1 i]]]]".replace("[#equalsData [f0","[(\\ a x [#equalsData a [f0 [f0 [f1 x]]]]) [f0"))
     if cred==2: fin=lt("[(\\ a x [#equalsData a [f0 [f0 [f1 x]]]]) [f0 [f0 [f1 i]]]]")
     pay="(\\ o (case [#equalsData w [f0 o]] false [funded "+LOV('o')+"]))"
     got=lambda src:f"(case {src} (\\ _ _ w))" if w=="w" else f"[f0 [#headList {src}]]"
     AWF=f"(\\ w e o _ (case e error {got('[find '+pay+(' o e]' if raw else ' [#unListData o]]'))}))"
     Wx=f"(case (case tag {OUTS} {EARLY}) (case fields {AWF} purpose))"
     sig=f("[#equalsData [f0 datum]]","signers")
     if sg=="case": tailp=f"(case {sig} (\\ cr _ (case [#equalsData cr [f0 [f0 {Wx}]]] {fin})))"
     else: tailp=f"(case [#equalsData [f0 [f0 {Wx}]] [#headList {sig}]] {fin})"
     body=f"""(case {f('(\\ x [#equalsData [f0 purpose] [f0 x]])','ins')} (\\ i t (let (funded [#lessThanEqualsInteger {LOV('[f1 i]')}]) {tailp})))"""
     r=m(f"v5-{fn}-{cred}{sg}{w}",P((f"cred {CR} " if cred==1 else "")+f"find {F} ada {ADA}",body),verbose=False)
     if r: best.append((r[0],r[1],round(r[2]),r[3],f"v5-{fn}-{cred}{sg}{w}"))
     else: print("bad",fn,cred,sg,w)
for x in sorted(best)[:10]: print(x)
