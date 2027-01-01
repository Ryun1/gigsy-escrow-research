from gen_t import *
K2="(\\ h m (case m (case "+KEYS+" [h h])))"; K2s="(\\ m h (case m (case "+KEYS+" [h h])))"
B="(\\ p h t y (case [#equalsData y h] [(case t [p p] (\\ _ [K p])) y] (\\ m m)))"
D={}
D["t-listK"]=prog(f"[(\\ S [(\\ _ unit) [S [S {SIG}]]]) [K {B}]]",K2)
D["t-listK-in"]=prog(f"[(\\ S [(\\ _ unit) [S [S {SIG}]]]) [K {B}]]",K2)
# finishing: the outer result is a list: the wrapper as case
D["UNSAFE-t-listK-one"]=prog(f"[(\\ _ unit) [K {B} {SIG}]]",K2)
for n,b in D.items(): open(f"d/{n}.src","w").write(b+"\n")
