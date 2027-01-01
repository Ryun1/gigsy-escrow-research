"""tab.py FILE..: each part of a program with bits, steps, builtin cost and lovelace on the scored runs (own part only, down to parts of 45 bits)"""
import sys, subprocess, re
from pathlib import Path
R=Path(__file__).resolve().parents[4]
for f in sys.argv[1:]:
    o=subprocess.run([sys.executable,str(R/'candidates/c3/x-9ee18e/count/prof.py'),f,'99'],capture_output=True,text=True).stdout.split('\n')
    print('==',Path(f).name,o[-2])
    for l in o[:-2]:
        m=re.match(r'\s*(\d+)\s+([\d.]+)\s+([\d.]+)\s+(\d+)  (\s*)([\d.]+)x (\S+) ?(.*)',l)
        if m and 45<=int(m[1])<130 : print(l[:175])
