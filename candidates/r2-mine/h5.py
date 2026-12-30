from h3 import *
print('--- exact')
OPEN2="(case [#unConstrData x] (\\ kind (case kind #headList #listData)))"
# E: tag picks the last operation; the award one opens the credential, so Constr 0 [] crashes on an integer for free
sub('exact-op',RE[0],RE[1],(S0,f"(case [(case tag (\\ x [#equalsData {OPEN2}]) (\\ x _ {OP1X})) [f0 (case fields (case {OUTS} {FK}) [f0 [f0 range]])] {SIGN}] unit)"))
sub('exact-op-start',RE[0],RE[1],(S0,f"(case [(case tag (\\ x [#equalsData {OPEN2.replace('data x','data x').replace('[#unConstrData x]','[#unConstrData [f0 x]]')}]) (\\ x _ [#lessThanEqualsInteger x [#unIData [f1 datum]]])) (case fields (case {OUTS} {FK}) [#unIData [f0 [f0 [f0 range]]]]) {SIGN}] unit)"))
W=lambda s:f"[#constrData zero [#mkCons {s} nil]]"
sub('exact-op-wrap',RE[0],RE[1],(S0,f"(case [(case tag #equalsData (\\ x _ {OP1X})) [f0 (case fields (case {OUTS} {FK.replace('datum','red')}) (case tag error [f0 [f0 range]]))] {W(SIGN)}] unit)"),("(\\ _ ins","(\\ zero ins"))
