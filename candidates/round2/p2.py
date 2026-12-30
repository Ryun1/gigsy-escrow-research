import sys; sys.path[:0]=['candidates/round2','lab']
from price import *
W=awards(lambda w,l:out(w,l*ADA),lambda i:I(i))
if __name__=="__main__":
    for p in sys.argv[1:]:
        try: print(p.split('/')[-1],cost.score(uplc.parse(open(p).read()),W))
        except Exception as e: print(p,type(e).__name__,e)
