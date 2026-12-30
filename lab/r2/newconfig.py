#!/usr/bin/env python3
"""newconfig.py PLUTUS.JSON NAME [VALIDATOR TITLE]: copies a published contract into refs/, prints the shape of its datum and redeemer, and writes a
first configs/NAME.py from them. The datum and redeemer functions are guesses made from the field types: read them against the contract."""
import json, re, shutil, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
def main(a):
    if len(a) < 2: sys.exit(__doc__)
    src, name = Path(a[0]), a[1]
    if not re.fullmatch(r"[A-Za-z0-9_]+", name): sys.exit("NAME may hold only letters, digits and _")
    j = json.loads(src.read_text()); D = j.get("definitions", {}); vs = [v for v in j["validators"] if (v["title"] == a[2] if len(a) > 2 else v["title"].endswith(".spend"))]
    if len(vs) != 1: sys.exit(f"name one validator: {[v['title'] for v in j['validators']]}")
    v = vs[0]; cfg = HERE / f"configs/{name}.py"
    if cfg.exists(): sys.exit(f"{cfg} already exists")
    def look(s):
        n = ""
        while "$ref" in s: n = s["$ref"].split("/")[-1].replace("~1", "/"); s = D[n]
        return n.split("/")[-1], s
    def show(s, pad=1, seen=()):
        n, s = look(s); alts = s.get("anyOf", [s]); r = ""
        for x in alts:
            if x.get("dataType") == "constructor":
                r += "  " * pad + f"Constr {x['index']}  {x.get('title', '')}\n"
                for f in x.get("fields", []): m, y = look(f); r += "  " * (pad + 1) + f"{f.get('title', '-')}: {m or y.get('dataType', 'anything')}\n" + (show(f, pad + 2, (*seen, m)) if ("anyOf" in y or y.get("dataType") == "constructor") and m not in seen and pad < 7 else "")
            else: r += "  " * pad + f"{n or s.get('title', '')}: {x.get('dataType', 'anything')}\n"
        return r
    def leaf(s, datum):
        n, y = look(s)
        if datum: return "owner" if "KeyHash" in n else "I(deadline)" if y.get("dataType") == "integer" else "key(1)" if "Credential" in n else "addr('poster')" if n == "Address" else "TODO"
        return "v.winner" if n == "Address" else "I(v.index)" if y.get("dataType") == "integer" else "v.own" if n == "OutputReference" else "v.winner.v[1][0]" if "Credential" in n else "h28(2)" if "KeyHash" in n else "TODO"
    def code(x, s, datum):          # its text is written into a Python file that we run, and the blueprint is someone else's: let nothing but a real integer through
        if x is None: return "TODO"
        if x.get("dataType") == "constructor" and (type(x.get("index")) is not int or x["index"] < 0): sys.exit(f"bad constructor index in the blueprint: {x.get('index')!r}")
        return f"C({', '.join([str(x['index'])] + [leaf(f, datum) for f in x.get('fields', [])])})" if x.get("dataType") == "constructor" else leaf(s, datum)
    ds, rs = v.get("datum", {}).get("schema", {}), v["redeemer"]["schema"]; da, ra = look(ds)[1], look(rs)[1]; dx, rx = da.get("anyOf", [da]), ra.get("anyOf", [ra])
    print(f"datum ({v.get('datum', {}).get('title', 'none')}):\n{show(ds)}redeemer ({v['redeemer'].get('title')}):\n{show(rs)}", end="")
    if v.get("parameters"): print("PARAMETERS, to be filled in as PARAMS: " + ", ".join(p.get("title", "?") + ": " + look(p["schema"])[0] for p in v["parameters"]))
    s = (HERE / "configs/round1.py").read_text(); shutil.copy(src, HERE / f"refs/{name}.json"); body = s[s.index("# The transactions the judge prices"):]
    full = [x for x in rx if x.get("fields")] or rx[:1]; bare = [x for x in rx if not x.get("fields")] or rx[-1:]
    todo = lambda t: t + ("          # TODO" if "TODO" in t else "")
    cfg.write_text(f'''"""{name}: written by newconfig.py from {re.sub(r'[^A-Za-z0-9_.-]', '_', src.name)}. The three functions are guesses: check each against the contract, and PRICED against its judge."""
from tx import *
REFERENCE = "refs/{name}.json"
VALIDATOR = {v["title"]!r}
PARAMS = []                         # Data applied to the reference first{" - THIS CONTRACT NEEDS THEM" if v.get("parameters") else ""}
RECORD = TARGET = "probe"           # "probe" asks bin/probe-target; or put numbers here, or None

def datum(owner, deadline):         # owner: the poster's key hash (Data); deadline: milliseconds
    return {todo(code(dx[0], ds, True))}
def award(v):                       # v.winner: the address being paid; v.index, v.paid and the rest are in the README
    return {todo(code(full[0], rs, False))}
def refund(v):
    return {todo(code(bare[0], rs, False))}

{body}''')
    print(f"\nwrote {cfg}:\n" + "\n".join(l for l in cfg.read_text().split("\n") if l.startswith(("def ", "    return"))))
if __name__ == "__main__": main(sys.argv[1:])
