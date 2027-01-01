"""Writes every layout of this folder: the same way of reading the context, a different core."""
from pathlib import Path
SIG="[#unListData [#headList (case [#unConstrData tx] (\\ _ [#dropList 8]))]]"
KEYS="[#unListData (case [#unConstrData [#headList (case [#unConstrData (case r (\\ _ #headList))] #dropList)]] (\\ _ #headList))]"
EQ="[#equalsByteString [#unBData x] [#unBData y]]"
P=lambda core:"(\\ c (case (case [#unConstrData c] #dropList) (\\ tx r "+core.replace("SIG",SIG).replace("KEYS",KEYS).replace("EQ",EQ)+")))\n"
SG=lambda b:"[(\\ sg "+b+") SIG]"
KS=lambda b:"[(\\ ks "+b+") KEYS]"
L={}
# k1: keys outside, signers inside, both searches fail for free, signers read once
L["k1"]=SG("[(\\ go [(\\ _ unit) (case (case KEYS [go go]) [go go])]) (\\ e x m [(\\ h (case sg [h h])) (\\ h y n (case EQ (case n [h h] (case m [e e])) m))])]")
# k1i: same, signers read for every key
L["k1i"]="[(\\ go [(\\ _ unit) (case (case KEYS [go go]) [go go])]) (\\ e x m [(\\ h (case SIG [h h])) (\\ h y n (case EQ (case n [h h] (case m [e e])) m))])]"
# k2: keys outside, no recursion over them: the handler of a key gets the handler of the next
L["k2"]=SG("[(\\ s [(\\ _ unit) (case (case KEYS [s [s s]]) [s [s s]])]) (\\ z x m [(\\ h (case sg [h h])) (\\ h y n (case EQ (case n [h h] (case m z)) m))])]")
L["k2g"]=SG("[(\\ g [(\\ _ unit) (case (case KEYS g) g)]) [(\\ s [s [s s]]) (\\ z x m [(\\ h (case sg [h h])) (\\ h y n (case EQ (case n [h h] (case m z)) m))])]]")
# d1: at most one miss, success when the keys run out; a miss changes who carries on
L["d1"]=SG("[(\\ go [go go go KEYS]) (\\ g m l (case l (\\ x [(\\ h (case sg [h h])) (\\ h y n (case EQ (case n [h h] [m m unit]) [g g m]))]) unit))]")
# d2: a fold whose state is unBData; a miss applies it to the key, a second miss applies bytes to a key and fails
L["d2"]=SG("[(\\ go [go go #unBData KEYS]) (\\ g t l (case l (\\ x [g g [(\\ h (case sg [h h])) (\\ h y n (case EQ (case n [h h] [t x]) t))]]) unit))]")
# f1: fold over signers, state K(K I), K I, I, I; a hit applies the state to itself, at the end it's applied to unit
L["f1"]=KS("[(\\ go [go go (\\ _ _ z z) SIG]) (\\ e t l (case l (\\ x [e e [(\\ h (case ks [h h])) (\\ h y n (case EQ (case n [h h] t) [t t]))]]) [t unit]))]")
# o1: one recursion over both lists, the keys' tail comes last so nothing names it
L["o1"]=KS("[(\\ go [(\\ _ unit) [(case [(case SIG [go go]) ks] [go go]) ks]]) (\\ f x n q (case q (\\ y (case EQ [f f x n] (\\ _ n))) [(case n [f f]) ks]))]")
L["o1d"]=L["o1"].replace("EQ","[#equalsData x y]")
# o2: the same on whole lists
L["o2"]=KS("[(\\ go [(\\ _ unit) [go go [go go SIG ks] ks]]) (\\ f l q (case l (\\ x n (case q (\\ y (case EQ [f f l] (\\ _ n))) [f f n ks]))))]")
# o3: one recursion, the key's cell first, the signer's last
L["o3"]=KS("[(\\ go [(\\ _ unit) (case (case SIG (case ks [go go])) (case ks [go go]))]) (\\ f y n x m (case EQ [(case n [f f] (\\ _ m (case m (case ks [f f])))) x m] m))]")
# t1: no inner loop, three tests, a fold state instead of two searches
for k,v in L.items(): Path(__file__).with_name(k+".src").write_text(P(v))
