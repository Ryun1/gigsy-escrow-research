# shop: every same-meaning order of the parts, to find the cheapest place for the two empty bytestrings (their padding depends on the bit before them)
import itertools,subprocess,sys,re
P,S=sys.argv[1:3]
E="(\\ k h (case (case [#unConstrData h] #dropList) k))"
R="[#tailList [#unMapData [#headList [#dropList 8 v]]]]"
LK="[#lookupCoin $ $ [#unValueData [#headList w]]]"; AM="[#unIData [#headList d]]"
OUT="[#unListData (case v (\\ u #headList))]"
res=[]
for eq in ("[#equalsData a m]","[#equalsData m a]"):
 for le in (0,1):
  for first in (0,1):
   LE=f"[#lessThanEqualsInteger {AM} {LK}]" if le==0 else f"[#lessThanInteger {LK} {AM}]"
   if le==0: C=f"(case {eq} false {LE})" if first==0 else f"(case {LE} false {eq})"
   else: C=f"(case {eq} true {LE})" if first==0 else None
   if C is None: C=f"(case {LE} {eq} false)"; le_=0
   else: le_=le
   for loop in range(4):
    N={0:"[(case t f) f]",1:"[(case t f) f]",2:"(case t [f f])",3:"(case t [f f])"}[loop]
    for chain in (0,1,2):
     for ret in (0,1):
      D=R if ret else f"(case {R} error unit)"
      body=f"(case {C} {D} {N})" if le_ else f"(case {C} {N} {D})"
      K={0:"a w t f",1:"a w t f",2:"a w t",3:"a w t"}[loop]
      def F(k): return ("" if loop<2 else "(\\ f ")+f"[E {k}]"+("" if loop<2 else ")")
      def L(k):
        if loop==0: x=f"(let (f {F(k)}) [(case {OUT} f) f])"
        elif loop==1: return None
        elif loop==2: x=f"(let (f {F(k)}) (case {OUT} [f f]))"
        else: x=f"(case {OUT} [(\\ g [g g]) {F(k)}])"
        return f"(case {x} error unit)" if ret else x
      if chain==0:
        l=L(f"(\\ {K} {body})")
        if not l: continue
        s=f"(case [#tailList r] [E [E [E (\\ m d z1 z2 z3 {l})]]])"
      elif chain==1:
        s=L(f"(case [#tailList r] [E [E [E (\\ m d z1 z2 z3 {K} {body})]]])")
        if not s: continue
      else:
        l=L(f"(\\ {K} {body})")
        if not l: continue
        s=f"[E [E [E (\\ m d z1 z2 {l})]] (case r (\\ y #headList))]"
      res.append(((eq,le,first,loop,chain,ret),f"(let (E {E}) [E [E (\\ x v r {s})]])"))
out=[]
for k,s in res:
  open(f"{S}/a.src","w").write(s+"\n")
  o=subprocess.run(["lab/c3/moves.sh","shop",f"{S}/a.src","--check"],capture_output=True,text=True).stdout
  m=re.search(r"approx ([\d.]+) (\d+) bits \| (\d+)",o)
  if m: out.append((float(m[1]),int(m[2]),int(m[3]),k,s))
  else: out.append((9e9,0,0,k,o))
out.sort(key=lambda t:t[0])
for t in out[:6]: print(*t[:4])
print(len(out),"tried;",sum(t[2]>0 for t in out),"wrong")
open(f"{P}/h-align.src","w").write(out[0][4]+"\n")
