import sys,re,glob
for f in sorted(glob.glob('pairs/p1-*-?.log')):
    cur='';hit=[];n=c=0;pre=''
    for l in open(f):
        if 'panicked' in l or 'base price' in l: pre=l.strip()[:60]
        if l[0]=='#': cur=l; n+=1; c+='COMPLETE' in l
        if l.startswith('  FOUND 11038.0 1511'): hit.append(re.sub(r'searched.*?sharp \d+ ','',cur.strip())[:260])
    print('==',f[9:-4],pre,'|',n,'regions',c,'finished; original from',len(hit)); [print('   ',h) for h in hit[:3]]
