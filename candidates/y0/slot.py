import fcntl, subprocess, sys, time
from pathlib import Path
H = Path(__file__).resolve().parent; k, f = sys.argv[1], sys.argv[2:]; py = sys.executable
cmd = {"price": [py, "lab/r2/price.py", "round2", *f], "check": [py, "lab/r2/check.py", "round2", *f],
       "full": [py, "lab/r2/check.py", "round2", *f, "--full"], "judge": ["sh", "lab/r2/judge2.sh", *f]}[k]
if k == "price": sys.exit(subprocess.call(cmd))
fs = [open(H / f"slot{i}.lock", "w") for i in range(2)]
while True:
    for h in fs:
        try: fcntl.flock(h, fcntl.LOCK_EX | fcntl.LOCK_NB); sys.exit(subprocess.call(cmd))
        except BlockingIOError: pass
    time.sleep(0.5)
