"""Z2's loop that eats one spare argument, in c10: the outputs are entered as a case branch and the rest of the transaction is swallowed, so the hit's headList still gets the key"""
import itertools, sys; from pathlib import Path
R=Path(__file__).resolve().parents[3]; sys.path[:0]=[str(R/"lab/r2"),str(R/"lab")]; sys.setrecursionlimit(100000)
import engine, gen, price
cfg=gen.load_config("round2"); aw,rf=price.contexts(cfg); d=Path(__file__).parent/"q"; d.mkdir(exist_ok=True)
def rep(s,a,b): assert s.count(a)==1,(s.count(a),a); return s.replace(a,b)
out=[]
for base in ("c2","c3","c10","c11"):
    s=(R/f"candidates/y0/mix/h/{base}.src").read_text()
    s=rep(s,"(\\ test raw (case","(\\ test raw spare (case")
    # outputs: [search PAY (case txr (\ _ #headList))]  ->  (case [#tailList txr] [search PAY])
    i=s.index("[#equalsData [#constrData"); j=s.index("(case txr (\\ _ #headList))"); st=s.rindex("[",0,i); st2=s.rindex("search",0,i)-1
    pay=s[i:j].strip(); pay=pay[:-1] if pay.endswith("]]") and pay.count("[")<pay.count("]") else pay
    head=s[:st2].rstrip(); double=head.endswith("["); 
    if double: head=head[:-1]
    tail=s[j+len("(case txr (\\ _ #headList))"):]; assert tail[0]=="]"; tail=tail[1:]
    s1=head+"(case [#tailList txr] [search "+pay+"])"+tail
    for ln,la,lb in (("own"," ins]"," ins own]"),("txr"," ins]"," ins txr]")):
        for sn,sa,sb in (("reds2","[#unMapData (case g [search [#equalsData poster]])]","[#unMapData [(case g [search [#equalsData poster]]) [#tailList g]]]"),):
            t=rep(rep(s1,la,lb),sa,sb); f=d/f"{base}-{ln}-{sn}.src"; f.write_text(t)
            try: p=engine.Program(str(f)); r=engine.score(p,aw); q=engine.score(p,rf); out.append((r and r["award"],r and r["bits"],r and round(r["steps"],1),q and q["award"],f.name))
            except Exception as e: print(f.name,type(e).__name__,str(e)[:120])
for o in sorted(out,key=lambda o:o[0] or 1e9): print(o)
