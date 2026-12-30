"""slot.py CMD..  runs CMD at low priority once the one shared slot is free, so the W agents use at most one CPU-bound process between them."""
import fcntl, os, subprocess, sys, time
here = os.path.dirname(os.path.abspath(__file__))
files = [open(os.path.join(here, f"slot{i}.lock"), "a") for i in range(1)]
while True:
    while open(os.path.join(here, 'PAUSE')).read().strip() == 'on': time.sleep(5)  # PAUSE holds the word on or off
    for f in files:
        try: fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError: continue
        sys.exit(subprocess.call(["nice", "-n", "15", *sys.argv[1:]]))
    time.sleep(1)
