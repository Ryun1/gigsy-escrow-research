#!/usr/bin/env python3
"""turn.py [secs]: one turn in slot.sh, at most 510 s. Works down tasks.txt (tag|command|seconds), results in out/t-TAG.txt, finished tags are skipped."""
import subprocess, sys, os, time
os.chdir(os.path.dirname(os.path.abspath(__file__))); T0 = time.time(); LIM = float(sys.argv[1]) if len(sys.argv) > 1 else 500
for l in open("tasks.txt"):
    if not l.strip() or l[0] == "#": continue
    tag, cmd, secs = [x.strip() for x in l.split("|")]; out = f"out/t-{tag}.txt"
    if os.path.exists(out) and "again" not in open(out).read()[-60:]: continue
    left = LIM - (time.time() - T0)
    if left < 15: print("turn over"); break
    s = min(int(secs), int(left)); t = time.time()
    if s < int(secs) and s < 60 and "python" not in cmd: print("turn over"); break
    with open(out, "w") as f: subprocess.run(cmd.replace("SECS", str(s)).replace("PIPE", "|").replace("max!f0", "max|f0"), shell=True, stdout=f, stderr=subprocess.STDOUT)
    print(tag, f"{time.time() - t:.0f}s", open(out).readline().strip()[:150], flush=True)
