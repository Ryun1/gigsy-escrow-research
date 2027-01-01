s=open('parts.py').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
a='''if ref != "whole" or c["slot"] == "kt" and c["cred"] != "drop": return None          # the award's tag stands in the payment'''
r(a,'''if ref != "whole" or c["cred"] != "drop": return None          # the award's tag stands in both places of the payment; in one alone `Constr 1 [winner, hash]` gets through (e-tag/memo.md)''')
r('"two-a", "two-b"]','"two-a", "two-b", "d6"]'); r('"split", "pk"]','"split", "pk", "list", "list-case", "list-pair"]')
r('"info": ["o", "pair", "snd", "list", "each", "second"]','"info": ["o", "pair", "snd", "list", "each", "second", "straight", "head"], "ours": ["info", "more", "key", "key-case", "whole"]')
r('"cred": ["arg", "fields", "drop"]','"cred": ["arg", "fields", "drop", "hit"]')
r('"FO", "FON"]','"FO", "FON", "I", "IN"]')
r('''map    how''','''       d6     e-pairs/d6b.src: the tag picks a list, one case on it gives the deadline or the poster's key
cred   hit    the payment's hit takes the credential from the address, #dropList's opener proves its tag; the payment's tags are the redeemer's
ours   where our own reference comes from when the opener drops it: the purpose again, the redeemers map's only key
map    how''')
r('if op == "drop" and c["info"] == "o": return None','if op == "drop" and c["info"] == "o" or (c["info"] == "straight") != (c["ours"] != "info"): return None\n    if c["info"] == "straight" and op != "drop" or c["cred"] == "hit" and (op != "drop" or c["frame"] in ("both", "flag") or c["slot"] != "kt"): return None\n    ours = c["ours"]')
r('"second": first("i")}.get(info, "own")','"second": first("i"), "straight": {"more": first("[#headList more]"), "key": first("[#fstPair p8]"), "key-case": f"(case p8 (\\\\ u8 _ {first(\'u8\')}))", "whole": "?"}.get(ours)}.get(info, "own")\n    if ours in ("key", "key-case", "whole") and not (c["frame"] == "d6" and c["map"] == "list-pair"): return None')
r('''    eq = lambda r: f"[#equalsData {r} {OWN}]"''','''    if ours == "whole": eq = lambda r: f"[#equalsData [#constrData 1 [#mkCons {r} nil]] [#fstPair p8]]"
    else: eq = lambda r: f"[#equalsData {r} {OWN}]"''')
r('kt = "tag" if c["cred"] == "drop" else "kt"','kt = "tag" if c["cred"] in ("drop", "hit") else "kt"')
r('''    KEY = {"arg":''','''    if c["cred"] == "hit" and (one != "pick" and wi != "first" or one == "pick" and wi != "o" or w != "w"): return None
    KEY = f"[O {PICK if one == 'pick' else '(' + chr(92) + ' h _ h)'} (case {U('w')} (\\\\ _ {PAY}))]" if c["cred"] == "hit" else {"arg":''')
r('''    if fr == "open":
        if mp != "m"''','''    if fr == "d6":
        if one != "test" or mp[:4] != "list" or ref != "number": return None
        PICK = TAIL = LST = None
    elif mp[:4] == "list": return None
    if fr == "open":
        if mp != "m"''')
s=s.replace('"tailcase": (None,) * 4, "split"','"tailcase": (None,) * 4, "list": (None,) * 4, "list-case": (None,) * 4, "list-pair": (None,) * 4, "split"')
r('"early": (None,) * 4, "split": (None,) * 4, "pk"','"early": (None,) * 4, "split": (None,) * 4, "list": (None,) * 4, "list-case": (None,) * 4, "list-pair": (None,) * 4, "pk"')
r('"two-b": f"[#equalsData {KEY}]"}','"two-b": f"[#equalsData {KEY}]", "d6": f"[#equalsData {KEY}]"}')
r('body = guard(VAL)','body = VAL if fr == "d6" else guard(VAL)')
r('if fr[:3] == "two" else sp','if fr in ("two-a", "two-b", "d6") else sp')
r('''    elif fr[:3] == "two":''','''    elif fr == "d6":
        if c["datum"] in ("list", "named") or c["dl"] != "b": return None
        S9 = "(\\\\ d8 _ [#unIData d8])"
        if mp == "list-pair": CORE = f"(case [#unMapData {RED}] (\\\\ p8 t [(case fs {A} {T}) (case (case tag t dl) {S9} cre)]))"
        else:
            L9 = f"[(case tag #tailList (\\\\ _ dl)) [#unMapData {RED}]]" if mp == "list" else f"(case [#unMapData {RED}] (\\\\ _ t (case tag t dl)))"
            CORE = f"[(case fs {A} {T}) (case {L9} {S9} cre)]"
    elif fr[:3] == "two":''')
r('''        if info == "second": return f''','''        if info == "straight": return f"[O {S}]" if c["left"] == "front" and c["some"] == "o" and c["datum"] == "o" and c["somev"] == "case" and c["infov"] == "case" and pos != "early-list" else None
        if info == "second": return f''')
r('''K = of(c["datum"], f"(\\\\ cre dl {sk}{body})")''','''K = of(c["datum"], f"(\\\\ cre dl {sk}{'_ ' if info == 'straight' else ''}{body})")''')
r('''        go = f"(case {opt} {S})"''','''        if info == "head": return "HEAD" + S if c["left"] == "front" and c["somev"] == "case" and c["infov"] == "case" and pos != "early-list" else None
        go = f"(case {opt} {S})"''')
r('''        use = f"(case more {I})"''','''        if I[:4] == "HEAD": use = f"(case [#sndPair {U('[#headList more]')}] (\\\\ own opt (case opt {I[4:]})))"
        else: use = f"(case more {I})"''')
s=s.replace('''"(\\\\ own opt (case opt {I[4:]})))"\n        else: use = f"(case more {I})" if''','''"(\\\\ own opt (case opt {I[4:]})))"\n        else: use = f"(case more {I})" if''')
r('''    if n in ("F", "FN"):''','''    if n in ("I", "IN"):          # first field as a number (e-pairs/d6i.src)
        a = f"[#unIData {first(BND)}]"
        if fr != "d6" or c["start"] != "first" or a not in p or op in ("drop", "all") or "[O " not in p: return None
        cut = p.rindex(") " + OP + "]") if p.startswith(q) else -1
        if cut < 0: return None
        nm = "(\\\\ d8 _ [#unIData d8])"; p = q + "[(\\\\ I9 " + p[len(q):cut].replace(a, f"[O I9 {BND}]").replace(nm, "I9") + ") " + nm + "]" + p[cut:]
        return "[(\\\\ N " + p.replace(SKIP, "N") + ") " + SKIP + "]" if n == "IN" else p
    if n in ("F", "FN"):''')
r('BASE = dict(PICK0, frame="two-a")          # e-tag/two-a.src','TWOA = dict(PICK0, frame="two-a")          # e-tag/two-a.src\nBASE = dict(PICK0, frame="d6", map="list", one="test", winner="first")          # e-pairs/d6b.src')
s=s.replace("\\\\\\\\","\\\\")
open('parts.new','w').write(s)
s=open('solve.py').read()
if "NOT COMPLETE" not in s:
    s=s.replace('T1 = time.time()','T1 = time.time(); print("frames", dict(collections.Counter({**BASE, **o}["frame"] for o in opts["frame"])), flush=True)',1).replace('import sys, time, itertools','import sys, time, itertools, collections',1)
    s=s.replace('''    global seen; seen += 1
''','''    global seen; seen += 1
    if time.time() - T2 > 150: raise SystemExit(f"{TAG}: NOT COMPLETE after 150 s, {seen} nodes, {len(found)} sets")
''',1).replace('"red": ["red", "info", "infov"]','"red": ["red", "info", "infov", "ours"]').replace('**parts.BASE, **SET','**(parts.TWOA if "twoa" in A else parts.BASE), **SET')
    open('solve.py','w').write(s)
s=open('t0.py').read()
if "D6 =" not in s:
    s=s.replace('for n, d in ((','D6 = {k: parts.BASE[k] for k in ("frame", "map", "one", "winner")}\nfor n, d in (("../e-pairs/d6b", D6), ("../e-pairs/d6b-n", dict(D6, names="N")), ("../e-pairs/d6a", dict(D6, map="list-case")), ("../e-pairs/d6i", dict(D6, names="I")), ("../e-pairs/d6i-n", dict(D6, names="IN")), (',1)
    s=s.replace('for k, v in parts.SLOTS',"DR = dict(opener='drop')\nfor d in (dict(DR, info='snd'), dict(DR, info='head'), dict(DR, info='head', cred='hit'), dict(DR, info='snd', cred='hit'), dict(DR, info='straight', ours='more'), dict(DR, info='straight', ours='more', cred='hit'), dict(DR, info='straight', ours='more', cred='hit', names='N')) + tuple(dict(DR, info='straight', ours=o, map='list-pair', cred='hit') for o in ('key', 'key-case', 'whole')):\n    s = parts.build({**B, **d}); q = s and price(s, C); print('d6b +', d, q and (q[0] - b0[0], round(q[1] - b0[1], 2), round(q[2], 2)))\nfor k, v in parts.SLOTS",1)
    open('t0.py','w').write(s)
