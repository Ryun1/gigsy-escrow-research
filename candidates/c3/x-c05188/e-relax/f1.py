"""f1.py  first frames, one check left out each"""
from lib import *
D={}
D["ctl"]=prog(f"[(case fs {AW()} [#lessThanInteger {DL}]) [(case tag #unMapData (\\ _ {ST})) {SIG}]]")
# no signature
D["UNSAFE-sign-a"]=named(prog(f"[(case fs {AW()} [#lessThanInteger {DL}]) [(case tag #unMapData (\\ _ {ST})) {MAP}]]"))
one=lambda m,x="cre": f"(case [#tailList [#unMapData {m}]] error {x})"
D["UNSAFE-sign-b"]=prog(f"[(case fs (\\ w ex [#equalsData {KEY()}]) [#lessThanEqualsInteger {ST}]) (case tag {one(MAP)} {DL})]",end="unit")
D["UNSAFE-sign-bN"]=named(D["UNSAFE-sign-b"])
# fc with one lambda less: right on everything?
D["fc4"]=prog(f"[(case fs (\\ w ex [#equalsData {KEY()}]) [#lessThanEqualsInteger {ST}]) [(\\ m (case tag {one('m')} {DL})) {SIG}]]",end="unit")
# no "one redeemer"
D["UNSAFE-alone-cut"]=prog(f"[(case fs {AW('#nullList')} [#lessThanEqualsInteger {ST}]) [(case tag #unMapData (\\ _ {DL})) {SIG}]]",end="unit")
D["UNSAFE-alone-a"]=prog(f"[(case fs (\\ w ex [#equalsData {KEY()}]) [#lessThanEqualsInteger {ST}]) [(\\ _ (case tag cre {DL})) {SIG}]]",end="unit")
# no tag
D["UNSAFE-tag-a"]=prog(f"[(case fs {AW()} (\\ _ [#lessThanInteger {DL} {ST}])) [#unMapData {SIG}]]",tag="_")
D["UNSAFE-tag-b"]=prog(f"[(case fs {AW(b='tag')} (\\ _ [#lessThanInteger {DL} {ST}])) [#unMapData {SIG}]]")
D["UNSAFE-tag-c"]=prog(f"[(case (case [#unConstrData red] #dropList) {AW()} (\\ _ [#lessThanInteger {DL} {ST}])) [#unMapData {SIG}]]").replace("(case [#unConstrData red] (\\ tag fs more (case more","(case MORE").replace("(case cr (\\ red (case MORE","(case cr (\\ red more (case more")
D["UNSAFE-tag-c"]=D["UNSAFE-tag-c"].replace("))))))]])\n","))))]])\n")
# no deadline
D["UNSAFE-dl-a"]=prog(f"[(case fs {AW(b='tag')} (\\ l l)) [(case tag #unMapData (\\ _ fs)) {SIG}]]")
D["UNSAFE-dl-b"]=prog(f"[(case tag (\\ m [(case fs {AW()}) [#unMapData m]]) (\\ _ fs)) {SIG}]")
# no poster check
D["UNSAFE-poster-a"]=prog(f"[(case fs (\\ w ex [(\\ _ #tailList) {KEY()}]) [#lessThanInteger {DL}]) [(case tag #unMapData (\\ _ {ST})) {SIG}]]")
for n,s in D.items(): assert s.count("(")==s.count(")") and s.count("[")==s.count("]"),n
show(D)
