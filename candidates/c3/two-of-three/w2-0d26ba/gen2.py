"""Second batch: see gen.py."""
import gen; from pathlib import Path
SG,KS,P=gen.SG,gen.KS,gen.P; L={}
D="[#equalsData x y]"
L["k1d"]=gen.L["k1"].replace("EQ",D)
L["k2gd"]=gen.L["k2g"].replace("EQ",D)
# k1o: inner recursion written on whole lists; k1t: the key opened once for every signer
L["k1t"]=SG("[(\\ go [(\\ _ unit) (case (case KEYS [go go]) [go go])]) (\\ e x m [(\\ t [(\\ h (case sg [h h])) (\\ h y n (case [t [#unBData y]] (case n [h h] (case m [e e])) m))]) [#equalsByteString [#unBData x]]])]")
# k3: one handler for a key, built once: signers' cell first, key's cell last
L["k3"]=SG("[(\\ q [(\\ _ unit) (case (case KEYS q) q)]) [(\\ h (case sg [h h])) (\\ h y n x m (case EQ [(case n [h h] (\\ _ m (case m (case sg [h h])))) x m] m))]]")
# o4: o1 with the search on a signers' cell shared, all keys already given
L["o4"]=KS("[(\\ g [(\\ _ unit) (case (case SIG g) g)]) [(\\ f [f f ks]) (\\ f q x n (case q (\\ y s (case EQ [f f s x n] n)) (case n [f f ks])))]]")
L["o4d"]=L["o4"].replace("EQ",D)
# b1: three tests as one bool, two searches
A="(case KEYS (\\ a q [(\\ go [(\\ _ unit) (case (case SIG [go go]) [go go])]) (\\ e x m BODY)]))"
L["b1"]=A.replace("BODY","[(\\ t (case (case [t a] (case [t [#headList q]] [t (case q (\\ _ #headList))] true) true) (case m [e e]) m)) [#equalsData x]]")
# b2: three tests on bytes
L["b2"]=A.replace("BODY","[(\\ t (case [t [#unBData a]] (case [t [#unBData [#headList q]]] (case [t [#unBData (case q (\\ _ #headList))]] (case m [e e]) m) m) m)) [#equalsByteString [#unBData x]]]")
# b3: three tests, fold state instead of two searches
L["b3"]="(case KEYS (\\ a q [(\\ go [go go (\\ _ _ z z) SIG]) (\\ e s l (case l (\\ x [e e [(\\ t (case (case [t a] (case [t [#headList q]] [t (case q (\\ _ #headList))] true) true) s [s s])) [#equalsData x]]]) [s unit]))]))"
for k,v in L.items(): Path(__file__).with_name(k+".src").write_text(P(v))
