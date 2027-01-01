s=open('parts.py').read()
s=s.replace('"state", "end-number"]','"state", "end-number", "list"]').replace('"work": ["end", "hit", "number"]','"work": ["end", "hit", "number", "list"]')
s=s.replace('''        else:
          if P == "end-number": return None
''','''        elif W0 == "list":        # the third walk carries the output's fields after the value and gives them back
            LL = f"[S (\\\\ {pre} {'(case [#equalsData v val] error [S D9])' if ro else test('S')}) {OUTS}]"
            if P == "datum" and d not in ("J", "pair", "snd"): return None
            y = new(f"(case {LL} {PICK})" if P == "list" else f"[#headList {LL}]")
            if y is None or P in ("state", "end-number"): return None
            BODY = fin(y) % chk
        else:
          if P in ("end-number", "list"): return None
''')
s=s.replace('''P == "end-number" and W0 != "number": return None''','''P == "end-number" and W0 != "number" or P == "list" and W0 != "list": return None''')
open('parts.py','w').write(s)
