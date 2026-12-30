import sys; sys.path.insert(0,'lab'); import uplc,collections
for f in sys.argv[1:]:
    t=uplc.parse(open(f).read()); c=collections.Counter()
    def go(t):
        k=t[0]; c[k if k!='builtin' else t[1]]+=1
        for x in t[1:]:
            if isinstance(x,tuple) and x and isinstance(x[0],str) and k!='con': go(x)
            if isinstance(x,list): [go(y) for y in x]
    go(t); print(f,uplc.bits(t),dict(c))
