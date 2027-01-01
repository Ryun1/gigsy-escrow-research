"""diffs.py SOL..: the largest difference between pj's price and price.py's, over every line."""
from real import *
for f in sys.argv[1:]:
    d=[]
    for l in open(f):
        p,b,_,_,c,t=l.strip().split(" ",5); r=P.price(prog_of(c,t,"named" in f),ctx); d.append((abs(r[2]-float(p)) if r else 9e9,int(b)-(r[0] if r else 0),t))
    print(f,len(d),"lines; bits differ on",sum(x[1]!=0 for x in d),"; largest price difference",max(d)[0] if d else 0, max(d)[2][:120] if d else "")
