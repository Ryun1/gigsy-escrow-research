"""Marks the code of base-11038 that runs many times in one award."""
import sys; sys.path.insert(0,str(__import__('pathlib').Path(__file__).resolve().parent)); from mark import *
s=rep(B["s"],("(let (search (\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) #headList))]))","(let (search [1101 (\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) #headList))]))]"),
 ("open (\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))","open [1102 (\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))]"),
 ("[open (\\ r res (case [#equalsData r own] false (constr 1 res)))]","[1103 [open (\\ r res (case [#equalsData r own] false (constr 1 res)))]]"),
 ("[search [#equalsData poster]]","[search [1105 [#equalsData poster]]]"),
 ("[search [#equalsData [#constrData kt","[search [1104 [#equalsData [#constrData kt"),("(data 82d87980d87a80)]]]]]","(data 82d87980d87a80)]]]]]]"))
(H/"hot.src").write_text(s); (H/"hot.tok").write_text(" ".join(tok.tok(uplc.parse(s)))+"\n"); print("ok")
