from pathlib import Path
O="[(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) #headList))]"
def sw(f,g,rep=()):
    s=Path(f).read_text(); a="(case [#unListData raw] "+O+")"; assert s.count(a)==1
    s=s.replace(a,"[(\\ s [(case [#unListData raw] s) s]) (\\ h t s (case [test h] [(case t s) s] #headList))]")
    for x,y in rep: assert s.count(x)==1,x; s=s.replace(x,y)
    Path("candidates/r2-steps/"+g).write_text(s)
sw("candidates/y6/s1.src","a1.src"); sw("candidates/y6/s2.src","a2.src"); sw("candidates/r3-orch/snap4.src","a4.src"); sw("candidates/r2-bits/t1.src","a3.src")
