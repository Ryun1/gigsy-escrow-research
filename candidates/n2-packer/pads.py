import sys; sys.path[:0]=['lab']; import uplc,cost
def pads(t):
    seen=[]; o0=uplc.bits
    def b(t,at=24):
        r=o0(t,at)
        if t[0]=='con' and t[1]=='bytes': seen.append((at+10)//8*8+8-(at+10))
        return r
    uplc.bits=b
    try: n=b(t)
    finally: uplc.bits=o0
    return n,seen
if __name__=="__main__":
    for p in sys.argv[1:]: print(p,*pads(cost.load(p)))
