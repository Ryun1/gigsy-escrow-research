"""sums.py: known rewrites that keep the meaning, alone and in sums of 2 or 3, whose net is -1 to -3 bits; run once each"""
import itertools
R=[('a head named by the case that is there (list named twice -> once)',+1,-7.84),
('head by case, tail thrown away',+7,-.92),('tail by case',+7,-.81),('open a tag-0 record by two cases',+5,-1.72),
('refusal turned round: false is good',-5,0),('#ifThenElse picks the head, for a refusal with error',-5,-2.30),
('fields by #sndPair, not by the tag',+2,+10.36),('a record\'s field list named, both fields read from it, no #dropList',+4,+6.12),
('context opened twice, tx and rest unnamed (time-lock only)',-6,+52.1),('the open pair named, not opened twice',+5,+3.30),
('a value in hand for false',+1,0),('three arguments by constr',+10,-6.92),('tag by #fstPair',-3,+12.08),
('leftover list eaten by \\ _ and head by case',+7,-.92),('second branch for an argument that waits',-3,-6.92)]
R=[r for i,r in enumerate(R) if i!=13]
rows=[]
for k in (1,2,3):
    for c in itertools.combinations(range(len(R)),k):
        for sg in itertools.product((1,-1),repeat=k):
            b=sum(s*R[i][1] for s,i in zip(sg,c)); r=sum(s*R[i][2] for s,i in zip(sg,c))
            if -3<=b<=-1 and r<=8: rows.append((k,b,r,[('' if s>0 else 'UNDO ')+R[i][0] for s,i in zip(sg,c)]))
rows.sort(key=lambda x:(x[0],-x[1],x[2]))
print(len(rows),'sums')
for k,b,r,n in rows:
    if k<3 or r<=0.9: print(f'{k} | {b:+d} | {r:+.2f} | '+' + '.join(n))
