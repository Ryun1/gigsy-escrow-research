import glob,re,os,sys
seen=set()
for f in sorted(glob.glob('words/*.md')):
    if 'Ryun1' in f: continue
    s=open(f).read(); s=re.sub(r'[0-9a-f]{72,}','<HEX>',s)
    s=re.sub(r'(```+|~~~+)[^\n]*\n.*?\n\1',lambda m:'<CODE %d>'%len(m[0]),s,flags=re.S)
    ps=[]
    for p in re.split(r'\n\s*\n',s):
        k=re.sub(r'\W+','',p)
        if k and k not in seen: seen.add(k); ps.append(p.strip())
    print(f'##### {os.path.basename(f)[:-3]}'); print('\n'.join(ps))
