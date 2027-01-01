import json,glob,html,sys
for f in sorted(sys.argv[1:]):
    d=json.load(open(f)); print('##',f.split('/')[-1],d.get('quota_remaining'),d.get('error_message',''))
    for q in d.get('items',[])[:70]: print(q['question_id'],q['score'],q['answer_count'],html.unescape(q['title'])[:90])
