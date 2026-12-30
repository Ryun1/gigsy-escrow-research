import sys; sys.path.insert(0,'lab')
import uplc,cost
def go(p):
    t=cost.load(p); pads=[]; o=uplc.bits
    def b(t,at=24):
        if t[0]=='con' and t[1]=='bytes': pads.append((at, 8-((at+10)%8)))
        return o(t,at)
    uplc.bits=b
    try: n=uplc.bits(t)
    finally: uplc.bits=o
    print(p,n,'pads',pads)
for p in sys.argv[1:]: go(p)
