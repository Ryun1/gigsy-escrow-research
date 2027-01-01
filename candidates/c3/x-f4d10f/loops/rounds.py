import json,sys
d=json.load(open("lab/c3/work/%s.json"%sys.argv[1])); print(type(d), list(d)[:10] if isinstance(d,dict) else len(d))
for k,v in d.items(): print(k, str(v)[:600])
