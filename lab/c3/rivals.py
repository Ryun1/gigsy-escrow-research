#!/usr/bin/env python3
"""rivals.py [--watch MINUTES] [--from COMMENTS.json]   Challenge 3's thread (issue 78), read only: never posts.
Every contract entered is kept in candidates/c3/ID/rivals/COST-LOGIN.{hex,src}, checked with our own tougher tests, and shown beside our best.
--watch: looks every minute, and stops with the table when somebody enters something new. --from: comments from a file, for testing."""
import json, re, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
R = Path(__file__).resolve().parents[2]; C = R / "candidates/c3"; STATE = R / "lab/c3/work/rivals.json"
def gh(p): return json.loads(subprocess.run(["gh", "api", "--paginate", "--slurp", p], capture_output=True, text=True, check=True).stdout)
def comments(src): return json.loads(Path(src).read_text()) if src else [c for page in gh("repos/Ennyw/Gigsy/issues/78/comments?per_page=100") for c in page]
def levels():
    """number, id, price to beat and title of every open contract, from the organiser's own code"""
    r = subprocess.run(["node", "--no-warnings", "--import", "./third_party/Gigsy-round3/scripts/ts-hooks.mjs", "lab/c3/judge.mjs", "levels"], cwd=R, capture_output=True, text=True)
    try: return [(l["n"], l["id"], l["par"], l["name"]) for l in json.loads(r.stdout)]
    except ValueError: sys.exit("couldn't list the contracts: " + r.stderr[-300:])
def entries(cs, ids):
    """the bot's replies hold the contract, the price and who; the contract's name comes from its text"""
    o = []
    for c in cs:
        h = re.search(r"<!-- gigsy-contract ([0-9a-f]+) -->", c["body"] or ""); w = re.search(r"\*\*([\w-]+)\*\*, (.+?) works", c["body"] or ""); p = re.search(r"It costs \*\*([\d,]+) lovelace", c["body"] or "")
        if h and w and p and c["user"]["type"] == "Bot": o.append(dict(hex=h[1], login=w[1], name=w[2], cost=int(p[1].replace(",", "")), at=c["created_at"], id=c["id"]))
    return o
def ours(i): return min([int(m[1]) for f in (C / i).glob("best-*.src") if (m := re.match(r"best-(\d+)$", f.stem))], default=None)
def look(src=None):
    ls = levels(); st = json.loads(STATE.read_text()) if STATE.exists() else {}; es = entries(comments(src), ls); new = []; titles = {}
    for n, i, p, name in ls: titles[name.lower()] = i; titles[i] = i
    for e in es:
        e["level"] = titles.get(e["name"].lower())
        if str(e["id"]) in st: continue
        if not e["level"]: print("can't tell which contract:", e["name"]); continue
        d = C / e["level"] / "rivals"; d.mkdir(parents=True, exist_ok=True); f = d / f"{e['cost']}-{e['login']}.hex"; f.write_text(e["hex"] + "\n")
        s = subprocess.run([R / ".venv/bin/python", R / "lab/c3/c3.py", "src", f], capture_output=True, text=True); f.with_suffix(".src").write_text(s.stdout if s.returncode == 0 else f"; couldn't be written as .src: {s.stderr.strip().splitlines()[-1]}\n"); e["file"] = str(f); new.append(e)
    def test(e): r = subprocess.run([R / "lab/c3/any.sh", e["level"], e["file"]], capture_output=True, text=True); return e, r.returncode, r.stdout
    with ThreadPoolExecutor(2) as ex:
        for e, rc, out in ex.map(test, new):
            why = re.search(r'"why":"([^"]+)"', out); loose = re.search(r"OPENS FOR .*", "\n".join(l for l in out.splitlines() if not l.startswith("reference")))
            e["exact"] = "exact" if rc == 0 else "WRONG: " + why[1] if why else loose[0] if loose else "not checked"; del e["hex"]; st[str(e["id"])] = e
            if why: (C / e["level"] / "rivals" / f"{e['cost']}-{e['login']}.fails.txt").write_text(out)
    STATE.write_text(json.dumps(st, indent=1)); tot = [0, 0, 0]
    print(f"{'':2} {'contract':18}{'theirs':>8}{'our best':>10}{'crown':>8}  held by")
    for n, i, p, _ in ls:
        if n == 0: continue
        es = sorted([e for e in st.values() if e["level"] == i], key=lambda e: (e["cost"], e["at"])); b = ours(i); k = es[0] if es else None; tot[0] += p; tot[1] += min(p, b or p); tot[2] += min(p, k["cost"] if k else p)
        print(f"{n:2} {i:18}{p:8,}{b or '-':>10}{k['cost'] if k else '-':>8}  {k['login'] + ' (' + k['exact'] + ')' if k else ''}{'   WE ARE CHEAPER by ' + str(k['cost'] - b) if k and b and b < k['cost'] else ''}")
    print(f"   {'all eight':18}{tot[0]:8,}{tot[1]:>10,}{tot[2]:>8,}  (crowns together, not one player)"); by = {}
    for e in st.values(): d = by.setdefault(e["login"], {}); d[e["level"]] = min(e["cost"], d.get(e["level"], 1e9))
    par = {i: p for n, i, p, _ in ls if n}
    for l, d in sorted(by.items(), key=lambda x: sum(min(p, x[1].get(i, p)) for i, p in par.items())): print(f"   {l:18}{sum(min(p, d.get(i, p)) for i, p in par.items()):8,}  {len(d)} of {len(par)}")
    return new
def main(a):
    src = a[a.index("--from") + 1] if "--from" in a else None; end = time.time() + 60 * float(a[a.index("--watch") + 1]) if "--watch" in a else 0
    if not end: look(src); return
    seen = set(json.loads(STATE.read_text())) if STATE.exists() else set()
    while time.time() < end:
        try: fresh = [e for e in entries(comments(src), []) if str(e["id"]) not in seen]
        except Exception as x: print("couldn't read the thread:", str(x)[:100], flush=True); fresh = []
        if fresh: look(src); return
        time.sleep(60)
    print("nothing new")
if __name__ == "__main__": main(sys.argv[1:])
