"""Argument orders of u, find, kk and lov, letting eta-reduction and builtin partials fall out; body otherwise ramosn's."""
import sys,itertools; sys.path[:0]=['candidates/auto','lab']
from core import *
import open1
H="#headList"
# u order: kx / xk ; does u also hand over the tag; own search result shape; signer flag from a nil already in scope; time path through u twice; dropList shared
OPT=dict(lv=("r","ada","v"),uo=("kx","xk"),flag=("true","n1","fields"),dead=(0,1),hd=(0,1),ul=(0,1),tl=(0,1),lpos=(0,1,2),un=(0,1))
def build(o):
    H="hd" if o['hd'] else "#headList"
    U=(lambda F,*x:"[u "+" ".join((F,)+x)+"]") if o['uo']=="kx" else (lambda F,*x:(f"[u {x[0]} {F}"+"".join(" "+y for y in x[1:])+"]") if x else f"(\\ xx [u xx {F}])")
    UV="uv" if o['un'] else "#unValueData"
    LV={"r":f"(\\ r [#lookupCoin $ $ [{UV} [{H} r]]])","ada":"[#lookupCoin $ $]","v":f"(\\ v [#lookupCoin $ $ [{UV} v]])"}[o['lv']]
    rd={"r":"[lov r]","ada":f"[lov [{UV} [{H} r]]]","v":f"[lov [{H} r]]"}[o['lv']]
    uu="u" if o['uo']=="kx" else "(\\ kk xx [u xx kk])"
    if o['uo']=="xk" : return None
    OUT=f"[find {uu} own false ins]"
    F0="[#lessThanEqualsInteger "+{"r":U("(\\ _ lov)",OUT),"ada":f"[lov [{UV} {U(f'(\\ _ {H})',OUT)}]]","v":f"[lov {U(f'(\\ _ {H})',OUT)}]"}[o['lv']]+"]"
    un_list="ul" if o['ul'] else "#unListData"
    find=(f"(\\ K v c raw [(\\ w (case [{un_list} raw] [w w])) (\\ s [K (\\ a b (case [#equalsData a v] (case b (case c (\\ p _ t [(\\ z (case [#equalsData [cr p] [cr z]] z)) (case t [s s])]) [s s])) (\\ _ (case c [{H} b] v))))])])")
    cr=U(f"(\\ a _ (case [#unConstrData a] (\\ tag (case tag {H} #listData))))")
    if o['ul']: return None
    kk=f"(\\ j {U(f'(\\ q r [j (case [funded {rd}] creator q)])')})"
    X=f"[#lessThanEqualsInteger [#unIData (case [#unConstrData [cr range]] (\\ _ {H}))] [#unIData [{H} dl]]]"
    fl={"true":"true","n1":"n1","fields":"dl"}[o['flag']]
    if fl=="dl": return None
    outs="[#tailList txr]" if not o['tl'] else "[#dropList 1 txr]"
    M=f"(case [#equalsData [cr (case (case tag {outs} {X}) (case fields [find {kk}] range))] (case sg [find (\\ x x) creator {fl}])] unit)"
    M=f"(let (funded {F0}) {M})"
    M=f"(case [#dropList 6 txr] (\\ range sg {M}))"; M=f"(case [#unConstrData red] (\\ tag fields {M}))"
    G=f"(\\ creator dl n1 _ _ {M})"
    if o['dead']:  # datum reached by heads, no leftover arguments from the option and list
        P=f"(case more {U('(\\ own dt '+U(G.replace('n1 _ _','n1'),f'{U(chr(40)+chr(92)+" d _ d)",f"[{H} dt]")}')+')')})"
        if o['flag']=="true": P=P
        # the outer leftover from `case more` is swallowed here
        P=P.replace("(\\ own dt ","(\\ own dt _ ",1)
    else: P=f"(case more {U('(\\ own dt (case dt '+U(U(G))+'))')})"
    b=U(U(f"(\\ ins txr ctxr (case ctxr (\\ red more {P})))"))
    L=lambda i,b:f"(let (lov {LV}) {b})" if o['lpos']==i else b
    b=L(0,b); b=f"(let (find {find}) {b})"; b=L(1,b); b=f"(let (cr {cr}) {b})"; b=L(2,b)
    b=f"(let (u (\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))) {b})"
    if o['un']: b=f"(let (uv #unValueData) {b})"
    return f"(let (hd #headList) {b})" if o['hd'] else b
open1.OPT=OPT; open1.build=build
if __name__=="__main__": open1.main('candidates/ram-open/open4-best.src')
