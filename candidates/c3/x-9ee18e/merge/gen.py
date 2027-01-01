#!/usr/bin/env python3
"""gen.py   writes the one-path programs (a*.src, r*.src) and the merges (m*.src) from parts"""
import re
W='W (\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) #headList))]))'
O='O (\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))'
VAL='[O (\\ _ #headList) [W [O (\\ r res (case [#equalsData r own] false (constr 1 res)))] ins]]'
OUT='(case tx (\\ _ #headList))'
CON='[#unListData (data 82d87980d87a80)]'; NON='[#unListData (data 81d87a80)]'
def fix(s):
    """closes what's still open, drops what's closed too often at the end"""
    st=[]; out=[]
    for c in s.rstrip(")] \n"):
        if c in "([": st.append(c); out.append(c)
        elif c in ")]":
            if not st: continue
            assert (st[-1]=="(")==(c==")"), "".join(out)[-80:]+c; st.pop(); out.append(c)
        else: out.append(c)
    return "".join(out)+"".join(")" if c=="(" else "]" for c in reversed(st))
def put(name,why,body,defs=(W,O)): open(name+".src","w").write(f"; {why}\n"+fix(f"(let ({' '.join(defs)})\n{body}")+"\n")
