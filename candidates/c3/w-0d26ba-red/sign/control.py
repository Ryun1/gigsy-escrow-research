"""Positive control for the budget part: 48 owner locks, 105 signers, places adding up to 4,979. owner/batch-gap/3307 is known to miss the budget there; theirs and 3350 must not. All on scalus."""
import sys, json, subprocess, tempfile
from pathlib import Path
sys.argv = ['attack.py', 'none']; sys.path.insert(0, str(Path(__file__).resolve().parent)); import attack as A
s = [A.num(A.ZERO, 1000 + j) for j in range(105)]; L, tot = 48, 4979; pos = [104] * (tot // 104); pos += [tot - sum(pos)]; pos += [0] * (L - len(pos))
f = Path(tempfile.mkdtemp()) / 'x'; hx = [(A.C3 / 'owner/ours.hex').read_text().strip()] + [A.tohex.tohex((A.C3 / p).read_text()) for p in ('owner/batch-gap/3307.src', A.SRC['owner'])]
f.write_text(json.dumps(hx) + '\n' + '\n'.join(A.cbor(A.ctx(A.spend(A.B(s[p])), A.I(0), s, None, A.B(s[p]))).hex() for p in pos) + '\n')
S = [json.loads(l) for l in subprocess.run(['node', str(A.H / 'sc.mjs'), str(f)], capture_output=True, text=True, check=True).stdout.split('\n') if l]
for i, n in enumerate(('theirs', '3307', '3350')): print(n, 'all open', all(x[i][0] for x in S), 'mem', sum(x[i][1] for x in S), 'cpu', sum(x[i][2] for x in S))
