from sweep2 import *
if __name__=="__main__":
    with mp.get_context("fork").Pool(4) as P_: rows=[r for r in P_.imap_unordered(do,itertools.product(*OPT.values()),chunksize=16) if r and r[0]!='FAIL']
    rows.sort(key=lambda r:5.5*r[0][1]+r[0][2])
    seen=set(); n=0
    for r in rows:
        k=(r[0][1]//6,round(r[0][2]/25))
        if k in seen: continue
        seen.add(k); (Path(__file__).parent/f"s{n}.src").write_text(r[3]); print(n,r[0],r[1]); n+=1
        if n==14: break
