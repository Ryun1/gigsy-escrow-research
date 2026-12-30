"""Runs the lines of a list one at a time at nice 19: LOG|ARGS. Reads the battery before, during and after each run; if the charge has fallen it pauses the run, starts nothing more and says so in BATTERY."""
import sys,subprocess,re,time,os,signal; from pathlib import Path
H=Path(__file__).resolve().parents[1]; os.chdir(H)
def pct(): return int(re.search(r"(\d+)%",subprocess.run(["pmset","-g","batt"],capture_output=True,text=True).stdout)[1])
def say(x):
    with open("BATTERY","a") as f: f.write(time.strftime("%H:%M:%S ",time.gmtime())+x+"\n")
last=pct(); say(f"list {sys.argv[1]} starts at {last}%")
for l in open(sys.argv[1]):
    l=l.strip()
    if not l or l[0]=="#": continue
    log,args=l.split("|"); now=pct()
    if now<last: say(f"FELL {last} to {now}: nothing more started"); sys.exit(1)
    last=now; t=time.monotonic(); p=subprocess.Popen(["nice","-n","19"]+args.split(),stdout=open(log,"w"),stderr=subprocess.STDOUT)
    while p.poll() is None:
        try: p.wait(15)
        except subprocess.TimeoutExpired: pass
        now=pct()
        if now<last:
            if p.poll() is None: p.send_signal(signal.SIGSTOP)
            say(f"FELL {last} to {now}: {log} pid {p.pid} paused"); sys.exit(1)
        last=now
        if p.poll() is None and time.monotonic()-t>590: p.kill(); say(f"{log} ended at 590 s")
    say(f"{log} done, {time.monotonic()-t:.0f} s, {last}%")
say("list finished")
