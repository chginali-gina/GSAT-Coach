import json,csv,sys,os
H=os.path.dirname(os.path.abspath(__file__))
d=json.load(open(os.path.join(H,'../../lexicon-empire-l3.json'),encoding='utf-8'))
out=sys.argv[1] if len(sys.argv)>1 else 'question-bank.csv'
only=sys.argv[2] if len(sys.argv)>2 else None
rows=[['campaign','chapter','chapter_name','type','no','question_en','answer','options','zh','en']]
def nar(cid,chid,nm,typ,ls):
  for i,x in enumerate(ls or []):rows.append([cid,chid,nm,typ,i+1,'','','',x['zh'],x['en']])
for c in d['campaigns']:
  if only and c['id']!=only:continue
  authored=any('q1' in ch for ch in c['chapters'])
  nar(c['id'],'',c['nm'],'campaign_intro',c.get('intro'))
  for ch in c['chapters']:
    nar(c['id'],ch['id'],ch['nm'],'open',ch.get('open'))
    if 'q1' in ch:
      for i,w in enumerate(ch['words']):rows.append([c['id'],ch['id'],ch['nm'],'word',i+1,ch['q1'][w],w,' / '.join(ch['words']),'',''])
    else:
      for i,w in enumerate(ch['words']):rows.append([c['id'],ch['id'],ch['nm'],'word_auto',i+1,'(uses dictionary example sentence)',w,'','',''])
    if 'q2' in ch:rows.append([c['id'],ch['id'],ch['nm'],'cloze',1,ch['q2']['t'],' / '.join(ch['q2']['a']),' / '.join(sorted(ch['q2']['a'])),'',''])
    if 'q3' in ch:rows.append([c['id'],ch['id'],ch['nm'],'order',1,' | '.join(f'{"ABCDE"[i]}. {s}' for i,s in enumerate(ch['q3']['s'])),' → '.join(ch['q3']['a']),'','',''])
    nar(c['id'],ch['id'],ch['nm'],'end',ch.get('end'))
  b=c['boss'];bid=c['id']+'-BOSS'
  nar(c['id'],bid,b['nm'],'boss_open',b.get('open'))
  for i,(w,q) in enumerate((b.get('q1') or {}).items()):rows.append([c['id'],bid,b['nm'],'word',i+1,q,w,'','',''])
  if b.get('q2'):rows.append([c['id'],bid,b['nm'],'cloze',1,b['q2']['t'],' / '.join(b['q2']['a']),'','',''])
  if b.get('read'):
    for i,q in enumerate(b['read']['q']):rows.append([c['id'],bid,b['nm'],'reading',i+1,b['read']['t']+' || Q: '+q['q'],q['o'][0],' / '.join(q['o']),'',''])
  nar(c['id'],bid,b['nm'],'boss_win',b.get('win'))
with open(out,'w',newline='',encoding='utf-8-sig') as f:csv.writer(f).writerows(rows)
print(len(rows)-1,'rows')
