from m import *
s=Path("candidates/gigsy-217.src").read_text()
W="(case (case tag (case ins (\\ _ #tailList)) [#lessThanEqualsInteger [#unIData [f0 [f0 [f0 range]]]] [#unIData [f1 datum]]])\n                   (case fields [find (\\ o (case [funded [ada [#unValueData [f1 o]]]] datum [f0 o]))] purpose))"
assert W in s
old=f"[f0 [f0 {W}]]"; assert old in s
V={
 "x-list":f"(case [#unConstrData [f0 {W}]] (\\ q (case q #headList #listData)))",
 "x-list2":f"[(case [#unConstrData [f0 {W}]] (\\ q (case q #headList #listData)))]",
 "x-fb":None}
for n,e in V.items():
    if not e or n=="x-list2": continue
    m(n,s.replace(old,e))
    # argument order and marker variants shift the padding
    a=s.replace(old,e)
    m(n+"-red",a.replace("] datum [f0 o]","] red [f0 o]"))
