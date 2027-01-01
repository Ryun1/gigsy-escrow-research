"""lib.py  pieces of the escrow, a millisecond price, and which rule each wrong answer belongs to (rules and cases from x-9ee18e/holes/facts.py, scratch files in ./tmp)"""
import sys, os
C='/Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3/'; ME=C+'x-c05188/e-relax/'
sys.path[:0]=[C+'x-c05188/fractions',C+'x-9ee18e/holes']; sys.dont_write_bytecode=True
import price as P, facts, pathlib
facts.H=pathlib.Path(ME); ctx=P.scored('escrow')
Wh=lambda hit:"(\\ test raw (case [#unListData raw] [(\\ p [p p]) (\\ s h t (case [test h] (case t [s s]) "+hit+"))]))"
W=Wh("#headList"); O="(\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))"
H="(\\ _ #headList)"; SIG="(case g [W [#equalsData cre]])"; OUTS=f"(case tx {H})"; MAP=f"(case g {H})"
V=f"[O {H} [W [O (\\ r res (case [#equalsData r own] false (constr 1 res)))] ins]]"
DL="[#unIData [#headList dl]]"; ST=f"[#unIData (case [#unConstrData bnd] {H})]"
first=lambda x: f"(case [#unConstrData {x}] {H})"
def pay(a="kt",b="kt",v=V,ex="ex"): return f"[W [#equalsData [#constrData {a} [#mkCons w [#mkCons {v} [#mkCons [#constrData {b} {ex}] closed]]]]] {OUTS}]"
def KEY(a="kt",b="kt",v=V,ex="ex",c=None,pat="\\ kt"): return f"(case [#unConstrData {c or first('w')}] ({pat} {pay(a,b,v,ex)}))"
def AW(end="#tailList",**k): return f"(\\ w ex (case [#equalsData cre {KEY(**k)}] {end}))"
def prog(z,w=W,o=O,end="error unit",pre="",g="g",n="nil",tag="tag"): return f"""(let ({pre}W {w} O {o})
[O [O (\\ ins tx cr (case cr (\\ red (case [#unConstrData red] (\\ {tag} fs more (case more [O (\\ own opt _ (case opt [O [O (\\ cre dl {n} _ (case [#dropList 6 tx] [O [O (\\ bnd closed _ {g}
 (case {z} {end}))]]))]]))]))))))]])
"""
def named(s,t=H,n="N"): return s.replace(t,n).replace("(let (",f"(let ({n} {t} ",1)
def show(D,what=True):
    for n,s in D.items():
        r=P.price(s,ctx); f=ME+n+".src"; open(f,"w").write(s)
        print(f"{n:28}",f"{r[2]:.2f} {r[0]} bits run {r[1]:.1f}" if r else "refuses a scored one",flush=True)
        if what: facts.what("escrow",[f])
