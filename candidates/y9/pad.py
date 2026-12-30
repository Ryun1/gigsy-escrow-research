import sys; sys.path.insert(0,'lab'); import uplc
for f in sys.argv[1:]:
    t=uplc.parse(open(f).read()); o=uplc.bits
    def b(t,at=24):
        if t[0]=='con' and t[1]=='data': print(f,'data padding',((at+10)//8+1)*8-(at+10))
        return o(t,at)
    uplc.bits=b; print(b(t)); uplc.bits=o
