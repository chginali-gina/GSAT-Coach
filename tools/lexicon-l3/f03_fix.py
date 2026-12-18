import json
c=json.load(open('scripts/F-03.raw.json'))
TAP={'tap1':'tap','tap2':'tap (v.)'}
EN_END={'F-03-01':'A map is added to your book. There is only one house on it. The chief says, "Don\'t worry. Soon there will be many more."',
'F-03-02':'At last, the door of the inn opens. The first guest is a trader with a big bag on his back.',
'F-03-03':'You write a new rule in your book: A good host keeps the house clean first.',
'F-03-04':'The trader sleeps well. The next morning, he says he will bring more friends.',
'F-03-05':'In your book, the shape of the town becomes clearer and clearer.',
'F-03-06':'That night, for the first time, the village has a light that is not fire.',
'F-03-07':'The square has its first statue. On its base, these words are cut into the stone: "Every word is a piece of land."',
'F-03-08':'As you write this page, the first snowflake falls outside the window.'}
APART={'F-03-01':[['faucet','tap'],['tap','tap (v.)']],'F-03-06':[['ceramic','porcelain','pottery']],'F-03-07':[['shovel','spade']]}
for ch in c['chapters']:
  ch['words']=[TAP.get(w,w) for w in ch['words']];ch['q1']={TAP.get(k,k):v for k,v in ch['q1'].items()}
  ch['end'][0]['en']=EN_END[ch['id']]
  if ch['id'] in APART:ch['apart']=APART[ch['id']]
  ch['q2']={'t':ch['q2']['t'],'a':ch['q2']['a']}
b=c['boss'];b.pop('boss',None);b['ic']='ti-wind'
b['open'][0]['en']='On the night the first snow falls, a strange wind blows into the town. It pushes the doors open, blows tiles off the roofs, and hides the tools on top of the houses. It is not a bad wind. It only wants to find its way home. To calm it, you must fix the houses one by one.'
b['win'][0]['en']='The wind stops. The houses stand quietly in the snow, and every window is bright. The wind goes around the roof once, as if to say thank you, and then leaves in peace.'
b['q2']={'t':b['q2']['t'],'a':b['q2']['a']}
b['read']['q']=[{'q':'Where does Mr. Wren turn on the bulb?','o':['In the lobby of the inn.','In the hallway of a new house.','In the clinic.','In the gymnasium.']},
 {'q':'What does the old craftsman say?','o':['Even a small light can make a house warm.','A bulb is better than a fire.','The children should go to bed early.','Every house needs a big window.']}]
b['reward']={'title':'築城者','bld':'workshop','res':{'w':60,'s':60}}
c['intro']=[{'s':'nar','zh':'空盤王留下了金幣，宴會上的客人也想留在格林菲爾德。村長決定，把村莊蓋成小鎮。','en':'The Empty Plate King left his gold, and the guests from the feast want to stay in Greenfield. The chief decides to turn the village into a town.'}]
c['hook']='新居民湧入，村莊要蓋成小鎮';c['ic']='ti-home'
c['next']=['第一場雪落下了，村民們需要冬衣。','The first snow has fallen. The villagers need winter clothes.']
c['extra']=[{'w':'tap (v.)','lv':3,'m':'vt.vi.輕拍，輕敲','c':'tap on the door 輕敲門；tap sb. on the shoulder 輕拍某人的肩膀','e':'Someone tapped on the window, and I looked up from my book.'}]
del c['reward']
json.dump(c,open('scripts/F-03.json','w'),ensure_ascii=False,indent=1)
print(sum(len(x['words']) for x in c['chapters']))
