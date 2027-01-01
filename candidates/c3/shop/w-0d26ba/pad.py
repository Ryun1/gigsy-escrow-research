"""pad.py FILE.src..: padding before each bytestring constant, and spare bits at the end"""
import sys; sys.path.insert(0,'/Users/xxxx/auto-research/gigsy-escrow-research/lab')
import uplc
for f in sys.argv[1:]:
    out=[]; o=uplc.bits
    def bits(t,at=24):
        if t[0]=='con' and t[1]=='bytes': out.append((8-(at+10)%8))
        return o(t,at)
    uplc.bits=bits; n=bits(uplc.parse(open(f).read())); uplc.bits=o
    print(f,n,'bits; pads',out,'; spare',7-n%8 if n%8!=0 else 7, '; to lose a byte', n%8+1)
