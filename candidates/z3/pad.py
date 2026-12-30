import sys; sys.path.insert(0,'lab')
import uplc
orig=uplc.bits
def b(t,at=24):
    if t[0]=='con' and t[1]=='data': print('  data const starts',(at+10)%8,'pad',8-(at+10)%8)
    return orig(t,at)
uplc.bits=b
for f in sys.argv[1:]:
    t=uplc.parse(open(f).read()); print(f,b(t),uplc.size(t))
