"""Spoiled single regions: each file is base-11038 with one region made longer but still exact; the sweep must give the original back from the marked region."""
import sys; sys.path.insert(0,str(__import__('pathlib').Path(__file__).resolve().parent)); from mark import *
P={
 "const":("[search [#equalsData [#constrData kt","[search [1101 (\\ z [#equalsData [#constrData kt","(data 82d87980d87a80)]]]]]","(data 82d87980d87a80)]]]] z])]"),
 "bound":("[search [open (\\ r res (case [#equalsData r own] false (constr 1 res)))] ins]","[search [1101 [open (\\ r [(\\ q (\\ res (case [#equalsData r own] false (constr 1 res)))) unit])]] ins]"),
 "drop":("[#unIData [#headList dl]]","[1101 (case true unit [#unIData [#headList dl]])]"),
 "drop2":("(case [#unConstrData w] (\\ _ #headList))","[1101 [(\\ _ (case [#unConstrData w] (\\ _ #headList))) [#equalsData poster]]]"),
 "arg":("[open (\\ _ #headList) [search","[1101 [(\\ q [open (\\ _ #headList) q]) [search","ins]]","ins]]]"),
 "whole":("(case txr (\\ _ #headList))","[1101 [(\\ q (case q (\\ _ #headList))) txr]]"),
}
for k,v in P.items():
    s=rep(B["s"],*[(v[i],v[i+1]) for i in range(0,len(v),2)])
    (H/f"p1-{k}.src").write_text(s); (H/f"p1-{k}.m.tok").write_text(" ".join(tok.tok(uplc.parse(s)))+"\n")
    import re
    c=s
    # the same without the mark
    i=c.index("[1101 "); d=0
    for j in range(i,len(c)):
        d+=(c[j] in "([")-(c[j] in ")]")
        if d==0: break
    c=c[:i]+c[i+6:j]+c[j+1:]
    (H/f"p1-{k}.tok").write_text(" ".join(tok.tok(uplc.parse(c)))+"\n")
