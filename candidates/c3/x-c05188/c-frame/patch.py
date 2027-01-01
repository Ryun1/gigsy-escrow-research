import re
s=open('parts.py').read()
s=s.replace('"opener": ["pair", "drop", "snd", "none"]','"opener": ["pair", "drop", "snd", "all", "none"]')
s=s.replace('"elem": ["o", "pair", "drop", "snd", "list", "twice", "twice-J"]','"elem": ["o", "pair", "drop", "snd", "list", "twice", "twice-J", "rest-open"]')
s=s.replace('"error", "ours", "info", "field", "whole"]','"error", "ours", "info", "field", "state", "end-number"]')
s=s.replace('"work": ["end", "hit"]','"work": ["end", "hit", "number"]')
# opener "all" hands over tag and all fields
s=s.replace('''    first = lambda X: f"(case {U(X)} (\\\\ _ #headList))"\n''','''    if op == "all":
        ox0 = ox; ox = lambda how, K, X: f"[J (\\\\ _ f8 (case f8 {K})) {X}]" if how == "o" else ox0(how, K, X)
        of = lambda how, K: f"[J (\\\\ _ f8 (case f8 {K}))]" if how == "o" else f"(\\\\ x9 {ox(how, K, 'x9')})"
    first = lambda X: f"[J (\\\\ _ #headList) {X}]" if op == "all" else f"(case {U(X)} (\\\\ _ #headList))"\n''')
# the element's rest opened by the loop
s=s.replace('''    elif e == "list": X =''','''    elif e == "rest-open":
        if W0_(c) == "end": return None
        X = of("o" if op != "none" else "pair", f"(\\\\ a b (case {a_eq('a')} {go} (case b {hit})))")
    elif e == "list": X =''')
s=s.replace('def build(c):','W0_ = lambda c: c["work"]\ndef build(c):',1)
s=s.replace('[J (\\\\ _ r9 [{hit} r9]) x]))"','{ox("o", f"(\\\\ _ r9 [{hit} r9])", "x")}))"')
s=s.replace('''    else: end = "k"''','''    elif W0 == "number":      # the end reads the new number out of k, the rest of our output after the value
        if P not in ("end-number", "outs", "error") or d_(c) != "first": return None
        end = f"[#unIData {first(f'(case k {PICK})' if P == 'end-number' else '[#headList k]')}]"
    else: end = "k"''')
s=s.replace('W0_ = lambda','d_ = lambda c: c["datum"]\nW0_ = lambda',1)
s=s.replace('''        y = new(f"(case r (\\\\ v (case [#equalsData v val] error #headList)))")
        if y is None: return None
        if c["search"] == "twice": return None
''','''        if c["search"] == "twice": return None
        ro = e == "rest-open"       # then the hit leaves the value and its rest apart
        pre = f"val {'' if opened else '_ '}" + ("v D9" if ro else "r")
        test = lambda x: f"(case [#equalsData v val] error {x})" if ro else f"(case r (\\\\ v (case [#equalsData v val] error {x})))"
        head9 = "[#headList D9]"
        if W0 == "number":
            BODY = f"[S (\\\\ {pre} {'(case [#equalsData v val] error [S D9])' if ro else test('S')}) {OUTS}]"
            BODY = f"(case [#subtractInteger {BODY} [#unIData {N}]] error {chk})"
        else:
          if P == "end-number": return None
          y = new(f"(case [#equalsData v val] error {head9})" if ro else test("#headList"))
          if y is None: return None
''')
s=s.replace('''        chk = f"[S {chk}]"
        BODY = f"[S (\\\\ val {'' if opened else '_ '}r {fin(y) % chk}) {OUTS}]"
''','''          if P == "state": BODY = f"[S (\\\\ {pre} (case {M} (\\\\ _ {fin(y) % 'S'}))) {OUTS}]"
          else: BODY = f"[S (\\\\ {pre} {fin(y) % f'[S {chk}]'}) {OUTS}]"
''')
s=s.replace('''    if P == "whole":  # the leftover [] behind info picks unit
        return None
''','''    if P == "state" and W0 != "hit" or P == "end-number" and W0 != "number": return None
''')
# r after rest-open: our output's fields come as address-rest: output, its [] 
s=s.replace('''    body = f"{vtail}r _ {inner}"''','''    if e == "rest-open":          # the hit hands over our output itself and a []
        our = {"W": "[W r]" if vr else None}.get("W" if who.startswith("W:") else "", None)
        if our is None or P == "ours": return None
        inner = inner.replace(OURMARK, our); vtail += ""
    body = f"{vtail}r {'_ ' if e == 'rest-open' else ''}_ {inner}"''')
s=s.replace('''    prog = None''','')
s=s.replace('''else: inner = f"[(\\\\ S {BODY}) {our}]"''','''else: inner = f"[(\\\\ S {BODY}) {OURMARK if e == 'rest-open' else our}]"''')
s=s.replace('W0_ = lambda','OURMARK = "OURS"\nW0_ = lambda',1)
s=s.replace('''    prog = wrap''','''    prog = wrap''')
s=s.replace('''    MAIN = wrap(MAIN)\n''','''    if P == "state": MAIN = f"(case {MAIN} error unit)"
    MAIN = wrap(MAIN)\n''')
s=s.replace('''"snd": "(\\\\ k x (case [#sndPair [#unConstrData x]] k))"}''','''"snd": "(\\\\ k x (case [#sndPair [#unConstrData x]] k))", "all": "(\\\\ k x (case [#unConstrData x] k))"}''')
open('parts.py','w').write(s)
