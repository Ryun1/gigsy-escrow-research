"""After real.sh, with the repair tool as it is then: controls; every run of real.sh that is older than the tool, whole; then each region size that isn't COMPLETE, one at a time."""
import re,subprocess,time,os,datetime
O='/Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3/coord-f46f26/repair/out/'; TOOL=O+'../target/release/refill'
while 'DONE' not in open('real.log').read(): time.sleep(20)
A={'w1':(0,4,30,8,50),'w2':(0,31,40,14,56),'k1':(1,4,20,6,55),'k2':(1,21,25,10,56),'k3':(1,26,29,14,56),'t1':(2,4,16,8,55),'t2':(2,17,20,10,56),'t3':(2,21,23,14,56)}
def run(c,tag,k,lo,hi,secs,total,below='10173.7'):
    return subprocess.run(['./e.sh',c,below,tag,*(['--kept',str(k)] if k else []),'--lo',str(lo),'--hi',str(hi),'--secs',str(secs),'--total',str(total)],capture_output=True,text=True).stdout.strip()
print('tool of',datetime.datetime.fromtimestamp(os.path.getmtime(TOOL)),flush=True)
for c in ('sign','poster','deadline','pay','extra'):
    r=run(c,'c2',1 if c=='poster' else 0,4,26,6,55,'10173.9'); print('control',r,flush=True)
    if 'FOUND 10173.781' not in r: raise SystemExit('CONTROL FAILED '+c)
runs=[m.groups() for l in open('real.log') if (m:=re.match(r'(\S+) (\S+) under 10173.7',l)) and m[2] in A]
for c,t in runs:
    if os.path.getmtime(O+f'c051-e-{c}-{t}/x.tok')<os.path.getmtime(TOOL): print('again',run(c,t,*A[t]),flush=True)
todo=set()
for c,t in runs:
    x=open(O+f'c051-e-{c}-{t}/out').read(); L=[(int(m[1]),'COMPLETE' in m[0]) for m in re.finditer(r'^#\d+ region (\d+) bits.*$',x,re.M)]; k,lo,hi=A[t][:3]
    bad={b for b,ok in L if not ok}
    if 'stopped before region' in x: bad|=set(range(max([b for b,_ in L] or [lo]),hi+1))
    todo|={(k,b,c) for b in bad}
print(len(todo),'sizes to do again',flush=True)
for k,b,c in sorted(todo): print(run(c,f'r{k}-{b}',k,b,b,28,57),flush=True)
print('DONE',flush=True)
