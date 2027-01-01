SIG="[#unListData [#headList (case [#unConstrData tx] (\\ _ [#dropList 8]))]]"; KEYS="[#unListData (case [#unConstrData [#headList (case [#unConstrData (case r (\\ _ #headList))] #dropList)]] (\\ _ #headList))]"
def prog(main, k="(\\ h (case "+KEYS+" [h h]))"): return f"(\\ c (case (case [#unConstrData c] #dropList) (\\ tx r [(\\ K {main}) {k}])))"
D={}
S="[K (\\ p h t y (case [#equalsData y h] [(case t [p p] (\\ x m (case m [K p]))) y] (\\ m m)))]"
D["live"]=prog(f"[(\\ S [(\\ _ unit) (case (case {SIG} S) S)]) {S}]")
S0="[K (\\ p h t y (case [#equalsData y h] [(case t [p p]) y] (\\ m m)))]"
D["UNSAFE-t-nostr"]=prog(f"[(\\ S [(\\ _ unit) (case (case {SIG} S) S)]) {S0}]")
# no strangers, tidy: hit gives unit-taker; K inlined
S1="(\\ y (case "+KEYS+" [(\\ p [p p]) (\\ p h t (case [#equalsData y h] (case t [p p]) (\\ m m)))]))"
D["UNSAFE-t-nostr-b"]=f"(\\ c (case (case [#unConstrData c] #dropList) (\\ tx r [(\\ S [(\\ _ unit) (case (case {SIG} S) S)]) {S1}])))"
# hit simply unit; both looked up
S2="(\\ y (case "+KEYS+" [(\\ p [p p]) (\\ p h t (case [#equalsData y h] (case t [p p]) (\\ m (case m S))))]))"
if __name__=="__main__":
    for n,b in D.items(): open(f"d/{n}.src","w").write(b+"\n")
