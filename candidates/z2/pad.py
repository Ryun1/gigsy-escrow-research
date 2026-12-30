"""pad.py FILE.src..: total bits, and how many padding bits the Data constant takes"""
import sys; sys.path.insert(0,'lab')
import uplc
for f in sys.argv[1:]:
    t=uplc.parse(open(f).read()); pads=[]
    o=uplc.bits
    def b(t,at=24):
        r=o(t,at)
        if t[0]=='con' and t[1]=='data': pads.append(((at+10)//8+1)*8-(at+10))
        return r
    uplc.bits=b; n=b(t); uplc.bits=o
    print(f,'end',n,'bytes',n//8+1,'spare',(n//8+1)*8-n,'pads',pads)
