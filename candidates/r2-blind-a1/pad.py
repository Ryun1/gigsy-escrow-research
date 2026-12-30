import sys
R="/Users/xxxx/auto-research/gigsy-escrow-research"; sys.path[:0]=[R+"/lab/r2",R+"/lab"]
import uplc
orig=uplc.bits
def b(t,at=24):
    if t[0]=="con" and t[1]=="data": print("data at",at+10,"pad",8-(at+10)%8)
    return orig(t,at)
uplc.bits=b
for f in sys.argv[1:]: print(f,b(uplc.parse(open(f).read())))
