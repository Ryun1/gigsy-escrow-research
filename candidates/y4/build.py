"""Variants of drop-both.src whose refund orders start and deadline with a failing builtin. Writes .src and .hex (lab/uplc.py doesn't know these builtins, so only the judge can price them)."""
import sys; from pathlib import Path
sys.path[:0]=["lab","lab/r2"]; sys.setrecursionlimit(100000); import uplc
uplc.ARITY.update(expModInteger=3,integerToByteString=3,replicateByte=2,divideInteger=2,indexByteString=2,readBit=2)
import tohex; tohex.NUM.update(expModInteger=87,integerToByteString=73,indexByteString=14,readBit=79)
s=Path("candidates/y4/drop-both.src").read_text(); S="[#unIData [first2 [first2 [first2 range16]]]]"; D="[#unIData [#headList dl13]]"
old=f"(case [#lessThanEqualsInteger {S} {D}] tag20)"; assert s.count(old)==1
V={"g-expmod":f"[(\\ u99 tag20) [#expModInteger tag20 tag20 [#subtractInteger {S} {D}]]]",
   "g-expmod-case":f"(case [#expModInteger 0 1 [#subtractInteger {S} {D}]] tag20)",
   "g-i2b":f"[(\\ u99 tag20) [#integerToByteString true 0 [#subtractInteger [#subtractInteger {S} {D}] tag20]]]",
   "g-i2b-width":f"[(\\ u99 tag20) [#integerToByteString true [#subtractInteger [#subtractInteger {S} {D}] tag20] 0]]"}
for n,x in V.items():
    p=Path(f"candidates/y4/UNSAFE-{n}.src"); p.write_text(s.replace(old,x)); h=tohex.tohex(p.read_text()); p.with_suffix(".hex").write_text(h+"\n"); t=uplc.parse(p.read_text()); print(p.name,uplc.bits(t),"bits",uplc.size(t),"bytes",len(h)//2)
Path("candidates/y4/drop-both.hex").write_text(tohex.tohex(s)+"\n")
