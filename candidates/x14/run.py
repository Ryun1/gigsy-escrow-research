"""run.py JOBS LOG [KEEP] [BIN]: one search process at nice 15, at most 590 s; battery read before, during and after; stops at 30%."""
import sys,re,subprocess,time,os; from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
def pct(): return int(re.search(r"(\d+)%",subprocess.run(["pmset","-g","batt"],capture_output=True,text=True).stdout)[1])
def say(x):
    with open("BATTERY","a") as f: f.write(time.strftime("%H:%M:%S ",time.gmtime())+x+"\n")
j,log=sys.argv[1:3]; keep=sys.argv[3] if len(sys.argv)>3 else "60"; b=sys.argv[4] if len(sys.argv)>4 else "./conv4"
c=pct(); say(f"{j} starts at {c}%")
if c<=30: say("30% or less: not started"); sys.exit(1)
t=time.monotonic(); p=subprocess.Popen(["nice","-n","15",b,"../x8/cases/q6.txt",os.environ.get("PROG","snap5.tok"),"--sharp",os.environ.get("SHARP","live.sharp"),"--conv",j,"--keep",keep,"--total","540"],stdout=open(log,"w"),stderr=subprocess.STDOUT)
while p.poll() is None:
    try: p.wait(10)
    except subprocess.TimeoutExpired: pass
    if pct()<=30: p.kill(); say(f"{j} killed: 30% or less"); sys.exit(1)
    if p.poll() is None and time.monotonic()-t>590: p.kill(); say(f"{j} ended at 590 s")
say(f"{j} done, {time.monotonic()-t:.0f} s, {pct()}%")
