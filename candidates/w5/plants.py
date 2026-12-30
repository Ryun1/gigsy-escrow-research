"""Known answers for fsyn: every loop that x5's knots.py found on its own (hit = identity, 16 bits), given back to fsyn at exactly its own size, following only that term. Any miss means a bound is wrong."""
import re,subprocess,sys
sys.path[:0]=['../../lab']; import uplc
P={'D':'r','P':'t','L':'l'}
rows=[l for l in open('../x5/knots-id.txt') if '|' in l and '(\\ v0' in l]
seen=set(); ok=bad=skip=0
for l in rows:
    a,t=l.split('|'); f=a.split(); order=f[5]
    t=t.strip(); 
    if any(c not in P for c in order) or t.count('(\\ z z)')!=1 or (order,t) in seen: skip+=1; continue
    seen.add((order,t)); proto=''.join(P[c] for c in order); t=t.replace('(\\ z z)','RES')
    # knots writes [f a b]; fsyn prints binary applications
    n=uplc.bits(uplc.parse(t.replace('RES','unit')),24)-24-10
    import subprocess
    r=subprocess.run(['./fsyn',proto,str(n),'20',sys.argv[1]],env={'TARGET':t},capture_output=True,text=True)
    if ' 1 solutions' in r.stderr: ok+=1
    else: bad+=1; bad<9 and print('MISS',n,proto,t,r.stderr.strip()[:90])
print('found',ok,'missed',bad,'not run',skip)
def bal(s,i):
    d=0
    for j in range(i,len(s)):
        d+=s[j] in '(['; d-=s[j] in ')]'
        if d==0 and s[j] in ')] ' : return j+1 if s[j] in ')]' else j
def knot(t):
    m=re.search(r'\[\(\\ (v\d) \[\1 \1\]\) \(',t)
    if not m: return
    v=m[1]; i=m.end()-1; j=bal(t,i); body=t[i:j]; return t[:m.start()]+f'[(\\ {v} [(! {v}) {v}]) (~ {body.replace(f"[{v} {v}]",f"[(! {v}) {v}]")})'+t[j:]
def choice(t):
    m=re.search(r'\(case \[v\d v\d\] ',t)
    if not m: return
    i=m.start(); j=bal(t,i); k=bal(t,m.end()); return t[:i]+f'(! (case {t[i+6:m.end()-1]} (~ {t[m.end():k]}) (~ RES)))'+t[j:]
ok=bad=0
for order,t in sorted(seen):
    t=t.replace('(\\ z z)','RES'); proto=''.join(P[c] for c in order)
    for g in (knot,choice,lambda x:(choice(x) and knot(choice(x)))):
        u=g(t)
        if not u: continue
        n=uplc.bits(uplc.parse(u.replace('RES','unit')),24)-24-10
        r=subprocess.run(['./fsyn',proto,str(n),'20',sys.argv[1]+'f'],env={'TARGET':u},capture_output=True,text=True)
        if ' 1 solutions' in r.stderr: ok+=1
        else: bad+=1; bad<6 and print('MISS fd',n,proto,u,r.stderr.strip()[:80])
print('with force and delay: found',ok,'missed',bad)
