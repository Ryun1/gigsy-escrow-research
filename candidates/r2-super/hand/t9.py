from var import *
G=open('../n2-cleanroom/g1.pm.src').read()
sc("g0",G)
def mk(st,n):
    e=rep(G,("start (\\ p raw (case [#unListData raw] [p p]))","start "+st),
     ("(\\ q h t (case [#equalsData poster h] (case t [q q]) (\\ y ","(\\ q h (case [#equalsData poster h] q (\\ t y "),
     ("(\\ a p tp (case","(\\ a p (case"),("(case tp [q q]) (\\ y extra)","q (\\ tp y extra)"),
     ("(case tl [s s])","[s tl]"))
    sc(n,e); return e
mk("(\\ p raw [[(\\ w [w w]) (\\ w l (case l [p [w w]]))] [#unListData raw]])","m1")
mk("(\\ p raw [(\\ w [w w [#unListData raw]]) (\\ w l (case l [p [w w]]))])","m2")
mk("(\\ p raw [(\\ w (case [#unListData raw] [p [w w]])) (\\ w l (case l [p [w w]]))])","m3")
mk("(\\ p [(\\ w raw [w w [#unListData raw]]) (\\ w l (case l [p [w w]]))])","m4")
