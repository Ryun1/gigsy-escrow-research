"""run2.py LOG ARGS..: one region sweep, same battery and time rules as run.py"""
import sys,subprocess,time; sys.argv0=sys.argv; import importlib.util,re,os
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
def pct(): return int(re.search(r"(\d+)%",subprocess.run(["pmset","-g","batt"],capture_output=True,text=True).stdout)[1])
def say(x):
    with open("BATTERY","a") as f: f.write(time.strftime("%H:%M:%S ",time.gmtime())+x+"\n")
log=sys.argv[1]; c=pct(); say(f"{log} starts at {c}%")
if c<=30: sys.exit(1)
t=time.monotonic(); p=subprocess.Popen(["nice","-n","15","./conv4","../x8/cases/q6.txt"]+sys.argv[2:],stdout=open(log,"w"),stderr=subprocess.STDOUT)
while p.poll() is None:
    try: p.wait(10)
    except subprocess.TimeoutExpired: pass
    if pct()<=30: p.kill(); say("killed: 30% or less"); sys.exit(1)
    if p.poll() is None and time.monotonic()-t>590: p.kill(); say(f"{log} ended at 590 s")
say(f"{log} done, {time.monotonic()-t:.0f} s, {pct()}%")
