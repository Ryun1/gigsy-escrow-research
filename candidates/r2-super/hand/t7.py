from var import *
E=open('../n2-cleanroom/e1.pm.src').read()
a="(case opt [open [open (\\ poster dl nil x2 (case [#dropList 6 txr] (\\ range sg "
i=E.index(a); 
assert "[(\\ w1 unit) [start (\\ s" in E
h=E.replace(a+"[(case sg [search [#equalsData poster]]) (case (case [#unConstrData red]","(case (case [#unConstrData red]")
assert h!=E
h=h.replace(" error lock)])))]])))]]))]) ins]]"," error lock)))]]))]) ins]])))]])")
h=h.replace("[(\\ w1 unit) [start",a+"[(\\ w1 [(case sg [search [#equalsData poster]]) unit]) [start")
sc("h1",h)
