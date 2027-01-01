import re,sys,html
s=open(sys.argv[1],encoding='utf8',errors='replace').read()
s=re.sub(r'<(script|style|svg)[^>]*>.*?</\1>','',s,flags=re.S)
t=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',s))); i=t.find(sys.argv[3]) if len(sys.argv)>3 else 0
print(len(t)); print(t[max(i,0):max(i,0)+int(sys.argv[2])])
