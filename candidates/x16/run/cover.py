"""cover.py: regions finished for each program and depth over all logs, each region counted once"""
import re,glob,collections
D=collections.defaultdict(lambda:[0,set(),set(),0])
for l in open("jobs1.txt").read().splitlines()+open("jobs2.txt").read().splitlines()+open("jobs3.txt").read().splitlines()+open("jobs4.txt").read().splitlines()+open("jobs5.txt").read().splitlines():
    n,p,*a=l.split(); o=dict(zip(a[::2],a[1::2]))
    if n.startswith("ctl"): continue
    try: t=open(n+".log").read()
    except OSError: continue
    m=re.search(r"^(\d+) regions$",t,re.M)
    if not m: continue
    d=D[(p,o.get("--kept","0"),o["--lo"]+" to "+o["--hi"],o.get("--repair","-"))]; d[0]=int(m[1])
    for i,r in re.findall(r"^#(\d+) (.*)$",t,re.M):
        d[1].add(int(i)); " COMPLETE" in r and d[2].add(int(i))
    d[3]+=len(re.findall(r"^  (?:FOUND|REPAIR)",t,re.M))
for k,d in sorted(D.items()): print(f"| {k[0]} | {k[1]} | {k[2]} | {k[3]} | {len(d[2])} of {d[0]} | {len(d[1])-len(d[2])} | {d[0]-len(d[1])} | {d[3]} |")
