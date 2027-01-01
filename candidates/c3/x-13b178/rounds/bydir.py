import re
W='/Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3/escrow/w-0d26ba/'
wrong={}
for l in open(W+'table.tsv'):
    if l[0]==';': continue
    p=l.rstrip('\n').split('\t'); wrong[p[6].split()[0]]=int(p[2])
best={}
for l in open(W+'all.txt'):
    if l[0]==';': continue
    p=l.split()
    try: price,bits,aw,rf=int(p[0]),int(p[2]),int(p[4]),int(p[5])
    except: continue
    if price<10000 or aw<1500: continue
    fs=[x for x in p[7:] if '/' in x]
    ws=[wrong[f] for f in fs if f in wrong]
    for f in fs:
        d=f.split('/')[0]
        if 'UNSAFE' in f or (ws and ws[0]): continue
        if d not in best or price<best[d][0]: best[d]=(price,bits,aw,rf,f,ws[0] if ws else '?')
for d,b in sorted(best.items(),key=lambda x:x[1][0]): print(d,*b)
