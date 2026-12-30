"""count.py: exact bits of the pieces compared in inbox/Q59-y7.md (every variable is 12 bits, so names don't matter)"""
import sys; sys.path[:0]=["candidates/y7","lab"]
import inv, uplc
def b(s):
    names=[n for n in "own red ins txr poster dl range rd rest nil w a t o extra tag fs O F S unused".split()]
    return uplc.bits(uplc.conv(uplc.read(uplc.tokens(s)),names),24)-24
A={"wrap: Constr 0 [w]":inv.wrap(0,"w"),"compare it with the redeemer":f"[#equalsData red {inv.wrap(0,'w')}]","unwrap: first red":"[F red]",
"open red, name tag and fields":"(case [#unConstrData red] (\\ tag fs unit))","rebuilt map entry":inv.ent,"rest check":"(case rest error unit)","red equals None":f"[#equalsData red {inv.NONE}]",
"refund end (case LE tag)":f"(case {inv.LE} tag)","LE alone":inv.LE}
for k,v in A.items(): print(f"{b(v):5} {k}")
