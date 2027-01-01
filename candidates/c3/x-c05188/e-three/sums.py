"""sums.py: every sum of up to four exchanges with a place in d6b (or two-a), bits and averaged run; prints the nearest to a win.
Rows come from t2.py, t3.py, share.py, e-rows, e-pairs, e-left. Rows with the same letter touch the same text and can't both be taken."""
import itertools
A=[ # name, bits, run, places
("name (\\ _ #headList), four uses",-1,20.8,"NAB"),("start and deadline by one named (\\ d _ [#unIData d])",-3,51.5,"BD"),("name first-field through O, winner and start",-4,82.0,"ABN"),
("winner from the redeemer's fields",-1,34.6,"A"),("opener by #sndPair",-3,96.7,"O"),("name [#equalsData cre]",5,13.8,"T"),("name [#constrData kt]",5,3.5,"K"),("name #headList",8,0.0,"HNB"),
("two openings named",8,83.1,"O2"),("map opened by case, tag picks what takes it",11,3.1,"D"),("map tail by case under the tag",3,3.1,"D"),("map opened under tag 0",20,1.7,"D"),
("deadline read under the tag",23,2.1,"D"),("knot tied at the let",29,-41.5,"W"),("one opener call by hand, both paths",47,-20.8,"X"),("value taken out in the hit",7,-0.5,"V"),("range shut, each path opens it",60,-40.7,"R"),
("input opened by hand",47,-10.4,"V"),("start as first field by O",0,30.7,"B"),("info opened by #sndPair",44,-8.7,"X")]
own={A[0][0]:(6,20.8),A[1][0]:(4,51.0),"name [#equalsData cre]":(5,13.8)}   # two-a has fewer uses (t4.py)
drop={x[0] for x in A if x[3]=="D"}|{A[2][0],A[3][0]}                      # d6b's list isn't in two-a
A2=[(x[0],*own.get(x[0],x[1:3]),x[3]) for x in A if x[0] not in drop]+[("deadline by case",7,-0.5,"D"),("map's tail named (two-t)",0,12.2,"M")]
def pr(b,r):
    n=b; k=-(-(n+1)//8)*8-1; return 8140+(k-1463)/8*44+r
for nm,b0,r0 in (("d6b",1460,2042.0),("two-a",1458,2069.7)):
    out=[]
    for n in range(1,5):
        for c in itertools.combinations(A if nm=='d6b' else A2,n):
            if any(set(x[3])&set(y[3]) for x,y in itertools.combinations(c,2)): continue
            b=b0+sum(x[1] for x in c); r=r0+sum(x[2] for x in c); out.append((pr(b,r),b,r,' + '.join(x[0] for x in c)))
    out.sort(); print(nm,'start',round(pr(b0,r0),2),'sums',len(out))
    for x in out[:7]: print(f'  {x[0]:.1f} {x[1]} bits {x[2]:.1f}  {x[3]}')
