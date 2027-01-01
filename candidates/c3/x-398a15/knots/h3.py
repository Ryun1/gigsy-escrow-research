import sys
O="(\\ k x (case (case [#unConstrData x] #dropList) k))"; J="(\\ k x (case [#unConstrData x] (\\ _ f (case f k))))"
P = "hit 0 60 1 recs:hm|hit 0 99 0 recs:mhm|hit 0 120 0 recs:mmhm|hit 0 60 0 recs:hh|end 1 60 0 recs:|end 1 90 0 recs:m|end 1 120 0 recs:mm".split("|")
def w(name, leaves, sk, extra="", P=P):
    open(f"p/{name}.txt","w").write(f"loops\nleaves {leaves}\n{extra}"+"".join(f"probe {p} {sk}\n" for p in P))
for n,d in (("o",O),("J",J)):
    w("r-"+n,"L T H",f"[(\\ o ?P) {d}]","hneed 1\nnl 56\n")
w("r-0","L T H","?P","bi #headList #tailList #dropList #unConstrData\n")

C = "hit 0 90 1 cnt:hm|hit 0 160 1 cnt:mhm|hit 0 90 0 cnt:hh|end 1 60 0 cnt:|end 1 120 0 cnt:mm".split("|")
import itertools
for q in itertools.permutations("XHL"):
    q = "".join(q)
    if q.index("X") == 2: continue
    w("w-" + q, "", f"[(\\ o [?W {' '.join(q)}]) {J}]", "bi #equalsData\neqneed\nhneed 1\nnv 218\nnl 250\n", C)

OP = ["open 2 90 0 rec:3", "open 2 90 0 rec:2"]
for name, call in (("j", "[?M (\\ a [K a]) X]"), ("jj", "[(\\ m [m m (\\ a [K a]) X]) ?M]"), ("jx", "[?M X (\\ a [K a])]")):
    f = f"p/{name}.txt"; sk = "[(\\ o ?P) ?M]"
    open(f, "w").write("joint\nloops\nleaves L T H\nhneed 1\nnl 56\nbi #headList #tailList #dropList #unConstrData\n" + "".join(f"probe {p} {call}\n" for p in OP) + "".join(f"probe {p} {sk}\n" for p in P))
