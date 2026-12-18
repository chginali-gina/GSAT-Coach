import json
c=json.load(open('scripts/F-02.raw.json'))
EN_END={'F-02-01':'A new page with a menu is added to your book. Anna says, "Tomorrow, the traders will bring more good things."',
'F-02-02':'The hall is full of laughter. Anna says quietly, "Good food starts with fresh food."',
'F-02-03':'You copy the rule on the wall into your book, too.',
'F-02-04':'In one corner of your book, you draw the happy faces of the workers.',
'F-02-05':'The feast is tomorrow. You draw an empty table in your book. Tomorrow it will be full.',
'F-02-06':'The accounts are right, and there is enough food. The bell rings outside. The feast is about to begin.'}
FIX={('F-02-04','sip'):'He likes to ____ the hot tea slowly.'}
APART={'F-02-02':[['crisp','crunchy']],'F-02-03':[['raw','rotten','stale']],'F-02-05':[['bucket','pail']]}
for ch in c['chapters']:
  ch['end'][0]['en']=EN_END[ch['id']]
  for (cid,w),s in FIX.items():
    if ch['id']==cid:ch['q1'][w]=s
  if ch['id'] in APART:ch['apart']=APART[ch['id']]
  ch['q2']={'t':ch['q2']['t'],'a':ch['q2']['a']}
b=c['boss'];b['ic']='ti-bowl'
b['open'][0]['en']='Soon after the feast begins, the lights in the hall go dark for a moment. A tall shadow sits at the main table, and the plates become empty one by one. It is the Empty Plate King, who eats all the good food at feasts. Answer the questions to win the food back, dish by dish.'
b['win'][0]['en']='The last plate is full again. The Empty Plate King takes off his hat and laughs. "I haven\'t had such a good feast in years!" He stands up and leaves a heavy bag of gold coins behind.'
b['q2']={'t':b['q2']['t'],'a':b['q2']['a']}
b['read']['q']=[{'q':'What does Mia put on the bread?','o':['Cheese.','Honey.','Jelly.','Bacon.']},{'q':'How do the guests drink the tea?','o':['They sip it slowly.','They drink it very fast.','They pour it on the bread.','They take it home.']}]
b['reward']={'title':'豐年宴總管','bld':'kitchen','res':{'w':60,'g':40}}
b.pop('boss',None)
c['intro']=[{'s':'nar','zh':'麥田的收成已經入倉，村長決定舉辦第一場豐年宴。','en':'The harvest is safe in the barn. The village head decides to hold the first harvest feast.'}]
c['hook']='收成變成食物，迎接第一場豐年宴';c['ic']='ti-tools-kitchen-2'
c['next']=['宴會上來了許多新客人，他們想留下，村莊要蓋更多房子。','Many new guests came to the feast, and they want to stay. The village must build more houses.']
del c['reward']
json.dump(c,open('scripts/F-02.json','w'),ensure_ascii=False,indent=1)
print(sum(len(ch['words']) for ch in c['chapters']))
