from gen_t import *
D={"UNSAFE-t-one": prog(f"[(\\ _ unit) (case {SIG} {S})]")}
for n,b in D.items(): open(f"d/{n}.src","w").write(b+"\n")
