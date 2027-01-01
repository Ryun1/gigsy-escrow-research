#!/usr/bin/env python3
"""ready_posts.py DIR: writes a comment (N-NAME.md) for every contract where our best kept version is cheaper than the last one we posted. Secret uses candidates/c3/secret/post.hex (the bot needs 100 hex characters).
Posts nothing. Only the hex that passed goes in, and each file is read back and compared."""
import subprocess, sys; from pathlib import Path
R = Path(__file__).resolve().parents[2]; C = R / "candidates/c3"; D = Path(sys.argv[1]); D.mkdir(parents=True, exist_ok=True)
N = "secret owner time-lock two-of-three shop swap counter escrow".split(); posted = {}
for l in (C / "posted.tsv").read_text().splitlines():
    a = l.split("\t"); posted[a[0]] = int(a[1])
for i, n in enumerate(N, 1):
    if n == "secret":
        p = C / "secret/post.hex"
        if not p.exists() or n in posted: continue
        h, c = p.read_text().strip(), "see secret/post.txt"
    else:
        c = min(int(f.stem[5:]) for f in (C / n).glob("best-*.src"))
        if c >= posted.get(n, 10**9): continue
        s = D / f"{i}-{n}.src"; s.write_text((C / n / f"best-{c}.src").read_text()); subprocess.run([str(R / ".venv/bin/python"), str(R / "lab/r2/tohex.py"), str(s)], check=True, stdout=subprocess.DEVNULL); h = s.with_suffix(".hex").read_text().strip()
    m = D / f"{i}-{n}.md"; m.write_text(f"/cheaper {i} in UPLC\n{h}\n"); assert m.read_text().split()[-1] == h; print(i, n, c, "last posted", posted.get(n, "-"), len(h) // 2, "bytes of text", m)
