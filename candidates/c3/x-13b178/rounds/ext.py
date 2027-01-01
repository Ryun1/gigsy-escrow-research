import json,re,hashlib,sys
D=sys.argv[1]
seen={}
for n in (16,20,47):
    cs=json.load(open(f"{D}/c{n}.json")); iss=json.load(open(f"{D}/issue{n}.json"))
    out=open(f"{D}/t{n}.md","w")
    for c in [iss]+cs:
        b=c["body"] or ""
        def f(m):
            h=m.group(0)
            if len(h)<120: return h
            k=hashlib.sha256(h.lower().encode()).hexdigest()[:8]
            if k not in seen:
                seen[k]=(n,c["user"]["login"],c["created_at"],len(h)//2,c.get("id"))
                open(f"{D}/hex/{n}-{c['user']['login'].replace('[','').replace(']','')}-{len(h)//2}-{k}.hex","w").write(h.lower())
            return f"<HEX {len(h)//2}b {k}>"
        t=re.sub(r"[0-9a-fA-F]{120,}",f,b)
        out.write(f"\n\n######## {n} {c['user']['login']} {c['created_at']} {c.get('id')} reactions={c.get('reactions',{}).get('total_count')}\n{t}")
for k,v in seen.items(): print(k,*v)
