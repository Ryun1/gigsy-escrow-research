import json,html,re,sys
for f in sys.argv[2:]:
    d=json.load(open(f)); print('#####',f.split('/')[-1],d.get('error_message',''))
    for a in d.get('items',[]):
        b=html.unescape(re.sub(r'<[^>]+>','',a['body'])); b=re.sub(r'\n\s*\n+','\n',b)
        print('--',a['answer_id'],a['score']); print(b[:int(sys.argv[1])])
