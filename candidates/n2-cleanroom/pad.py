import sys; sys.path.insert(0,'lab'); sys.path.insert(0,'candidates/n2-cleanroom')
import uplc; from t import load
_b=uplc.bits
def b(t,at=24):
    r=_b(t,at)
    if t[0]=='con' and t[1]=='bytes': print('  $ at',at%8,'bits',r-at)
    return r
uplc.bits=b
for f in sys.argv[1:]: print(f); print(b(uplc.parse(load(f))))
