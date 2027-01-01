s=open('parts.py').read()
s=s.replace("{'(case [#equalsData v val] error [S D9])' if ro else test('S')}","{'(case [#equalsData v val] error S)' if ro else test('S')}")
s=s.replace('''            LL = f"[S (\\\\ {pre} ''','''            LL = f"[S (\\\\ {pre.replace(' D9', '')} ''').replace('''            BODY = f"[S (\\\\ {pre} {'(case''','''            BODY = f"[S (\\\\ {pre.replace(' D9', '')} {'(case''')
open('parts.py','w').write(s)
