"""mk.py: writes the variants from shared pieces"""
from pathlib import Path
D=Path(__file__).resolve().parent
N="N (\\ l (case [#unConstrData [#headList l]] (\\ _ f f)))"
OPEN="""(case [#unConstrData ctx] (\\ _ c
(case [#tailList c] (\\ red p
(case [N p] (\\ own s
(case [N [N s]] (\\ creator dl
(case [N c] (\\ ins r
(case [#dropList 7 r] (\\ sigs v
%s))))))))))))"""
LTE="(case [#lessThanEqualsInteger [#unIData [#headList [N [N [N [#dropList 6 r]]]]]] [#unIData [#headList dl]]] rf)"
OUTS="[#unListData [#headList [#tailList r]]]"
CONST="[#unListData (data 82d87980d87a80)]"
def built(v): return f"[#constrData ct [#mkCons winner [#mkCons {v} {CONST}]]]"
def award(x): return f"""(case rf (\\ winner nil
  (case [#unConstrData [#headList [N rf]]] (\\ ct cf
  (case [#equalsData [#headList cf] creator]
  (case [#tailList [#unMapData [#headList v]]] error
  {x}))))))"""
def body(a): return f"(case [#unConstrData red] (\\ tag rf (case (case tag {a} {LTE}) error unit)))"
def prog(lets,b): return f"(\\ ctx (let ({lets}) {OPEN%b}))"
def w(name,s): (D/f"{name}.src").write_text(s+"\n")
VO="[#headList [#tailList [N o]]]"
def W(r): return f"W (\\ p [(\\ s [s s]) (\\ s l (case l (\\ h t (case [p h] [s s t] {r}))))])"
def ip(f): return f"(\\ i (case [#unConstrData i] (\\ _ f (case f (\\ ref o (case [#equalsData ref own] false {f}))))))"
inner=f"[W [#equalsData {built(VO)}] {OUTS}]"
sig="[W [#equalsData creator] [#unListData sigs]]"
w("w2",prog(N+"\n"+W("true"), f"(case {sig} error {body(award(f'(case [W {ip(inner)} [#unListData ins]] error nil)'))})"))
w("w3",prog(N+"\n"+W("unit"), f"(case {sig} {body(award(f'(case [W {ip(f'(case {inner} true)')} [#unListData ins]] nil)'))})"))
H="H (\\ x [(\\ s [s s]) (\\ s l (case l (\\ h t (case [#equalsData x h] [s s t] unit))))])"
insl=f"[(\\ s [s s [#unListData ins]]) (\\ s l (case [N l] (\\ ref o (case [#equalsData ref own] [s s [#tailList l]] (case [H {built(VO)} {OUTS}] nil)))))]"
w("h1",prog(N+"\n"+H, f"(case [H creator [#unListData sigs]] {body(award(insl))})"))
G="G (\\ f x [(\\ s [s s]) (\\ s l (case [f l] (\\ h t (case [#equalsData x h] [s s [#tailList l]] t))))])"
ID="(\\ l l)"
VG="[#headList [#tailList [N [G N own [#unListData ins]]]]]"
OUTSR="[#unListData [#headList [#tailList (case [#tailList [#unMapData [#headList v]]] error r)]]]"
def award2(x): return f"""(case rf (\\ winner nil
  (case [#unConstrData [#headList [N rf]]] (\\ ct cf
  (case [#equalsData [#headList cf] creator]
  {x})))))"""
w("g3",prog(N+"\n"+G, f"[(\\ _ {body(award2(f'[(\\ _ nil) [G {ID} {built(VG)} {OUTSR}]]'))}) [G {ID} creator [#unListData sigs]]]"))
def H(x,l): return f"[H {x} {l}]"
seqOut=f"[(\\ _ nil) [H {built(VG)} {OUTS}]]"
seqOutR=f"[(\\ _ nil) [H {built(VG)} {OUTSR}]]"
L4=N+"\n"+G+"\nH [G "+ID+"]"
w("g4",prog(L4, f"[(\\ _ {body(award(seqOut))}) [H creator [#unListData sigs]]]"))
w("g5",prog(L4, f"[(\\ _ {body(award2(seqOutR))}) [H creator [#unListData sigs]]]"))
