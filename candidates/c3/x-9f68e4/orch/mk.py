from pathlib import Path
O=Path(__file__).parent
OPT="[#unConstrData [#headList (case [#unConstrData (case rest (\\ _ #headList))] #dropList)]]"
KEYS="[#unListData (case %s (\\ _ #headList))]"%OPT
SIG="[#unListData [#headList (case [#unConstrData tx] (\\ _ [#dropList 8]))]]"
SIGN=SIG
def ctx(b): return "(\\ ctx (case (case [#unConstrData ctx] #dropList) (\\ tx rest %s)))"%b
def keys3(b): return "(case %s (\\ a t (case t (\\ b u (case u (\\ c _ %s))))))"%(KEYS,b)
def keys2(b): return "(case %s (\\ a t (case t (\\ b u %s))))"%(KEYS,b)
def main(G): return "[(\\ G [(\\ _ unit) (case (case %s [G G]) [G G])]) %s]"%(SIG,G)
E_="[(\\ e %s) [#equalsData s]]"
nest="(case [e a] (case [e b] (case [e %s] (case ss [g g]) ss) ss) ss)"
orr="(case (case [e a] (case [e b] [e %s] true) true) (case ss [g g]) ss)"
v={}
v['u1']=ctx(keys3(main("(\\ g s ss %s)"%(E_%(nest%'c')))))
v['u2']=ctx(keys3(main("(\\ g s ss %s)"%(E_%(orr%'c')))))
v['u3']=ctx(keys2(main("(\\ g s ss %s)"%(E_%(nest%'[#headList u]')))))
v['u4']=ctx(keys2(main("(\\ g s ss %s)"%(E_%(orr%'[#headList u]')))))
# bytes: e = equalsByteString of the signer, keys unwrapped in the test
eb=lambda b:"[(\\ e %s) [#equalsByteString [#unBData s]]]"%b
v['u1b']=ctx(keys3(main("(\\ g s ss %s)"%eb("(case [e [#unBData a]] (case [e [#unBData b]] (case [e [#unBData c]] (case ss [g g]) ss) ss) ss)"))))
# no e
v['u5']=ctx(keys3(main("(\\ g s ss (case [#equalsData s a] (case [#equalsData s b] (case [#equalsData s c] (case ss [g g]) ss) ss) ss))")))
for n,s in v.items(): (O/f"{n}.src").write_text(s+"\n")
print(*v)
# second round: the pair test shared, openings lazily, hits by identity
w={}
w['w1']=ctx(keys2(main("(\\ g s ss (case [#equalsData s a] (case [#equalsData s b] (case [#equalsData s [#headList u]] (case ss [g g]) ss) ss) ss))")))
w['w2']=ctx("(case %s (\\ a t %s))"%(KEYS,main("(\\ g s ss %s)"%(E_%"(case [e a] (case t (\\ b u (case [e b] (case [e [#headList u]] (case ss [g g]) ss) ss))) ss)"))))
for n,s in w.items(): (O/f"{n}.src").write_text(s+"\n")
print(*w)
