import sys; sys.path.insert(0,"lab"); import uplc
real=uplc.bits
def b(t,at=24):
    if t[0]=="con" and t[1]=="data": print("  pad", 8-((at+10)%8), end="")
    return real(t,at)
uplc.bits=b; real.__globals__["bits"]=b
for f in sys.argv[1:]:
    print(f, end=""); print("  bits", b(uplc.parse(open(f).read())))
