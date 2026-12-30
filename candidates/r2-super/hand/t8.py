from var import *
E=open('../n2-cleanroom/e1.pm.src').read()
# sg via tailList / dropList 7, range recomputed in refund
R="(case [#dropList 6 txr] (\\ range sg [(case sg [search [#equalsData poster]]) "
assert R in E
i=E.index(R); 
# close paren of lambda+case after "error lock)"
e=E.replace(R,"[(case [#dropList 7 txr] [search [#equalsData poster]]) ").replace("error lock)]))","error lock)]").replace("[first range]","[first [#headList [#dropList 6 txr]]]")
sc("k1a",e)
# e2-style EQ with K2 nil unused
F=open('../n2-cleanroom/e2.pm.src').read()
print([len(x) for x in (E,F)])
