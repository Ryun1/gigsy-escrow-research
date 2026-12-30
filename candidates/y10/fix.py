import sys
for p in sys.argv[1:]:
    s=open(p).read().rstrip(); b='\n'.join(l.split(';')[0] for l in s.split('\n')); d=b.count('(')-b.count(')'); q=b.count('[')-b.count(']')
    print(p,'paren',d,'bracket',q)
    if d<0: s=s[:d]
    elif d>0: s+=')'*d
    open(p,'w').write(s+"\n")
