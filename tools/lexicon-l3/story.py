import json,re,random,math,os
H=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(H,'themes.py')).read())
d=json.load(open(os.path.join(H,'../../ceec-vocab-data.json')));L=[x for x in d if x['lv']==3];W={x['w']:x for x in L}
asg={}
for k in sorted(T):
  for w in T[k].split():
    w=w.rstrip('?')
    if w in W: asg.setdefault(w,k)
def g(m):
  p=re.match(r'[a-z.]*',m).group(0)
  return 'n' if p.startswith('n.') else 'v' if p.startswith('v') else 'adj' if p.startswith('adj') else 'o'
for x in L:
  if x['w'] not in asg: asg[x['w']]={'v':'F-05','adj':'F-08','n':'F-13','o':'F-20'}[g(x['m'])]
CAMP=[
('F-01','麥田與糧倉','村莊缺糧，你幫農夫清點收成','ti-wheat',None,None,
 '霜之夜','ti-snowflake',
 [('nar','寒流提前來襲！天亮前，所有收成都得搬進 barn。','The cold has come early! Before sunrise, all the harvest must go into the barn.'),
  ('elin','霜之夜降臨了。每答錯一題，霜就多結一層；用小隊能力可以融霜。','The Frost Night is here. Each wrong answer adds a layer of frost. Use your team\'s powers to melt it.')],
 [('nar','天亮了，糧倉滿滿的。霜之夜退去，格林菲爾德撐過了第一個寒夜。','The sun comes up, and the barn is full. The Frost Night is over. Greenfield has made it through its first cold night.')]),
('F-02','廚房與餐桌','收成變成食物，迎接第一場村宴','ti-tools-kitchen-2','收成進了倉，村長決定辦第一場村宴。廚房裡香味四溢，你負責記下每一道菜。','The harvest is safe. The village head plans the first village feast. The kitchen smells wonderful, and you write down every dish.','打翻的宴席','ti-bowl',[('nar','客人就要到了，廚房卻亂成一團！','The guests are coming, but the kitchen is a mess!')],None),
('F-03','城鎮與家宅','新居民湧入，村莊要蓋房子','ti-home','新居民湧入格林菲爾德。大家要蓋房子、鋪路，你得記下每一間屋子的需要。','New people are moving to Greenfield. They need houses and roads, and you must write down what each home needs.','倒塌的街巷','ti-home-off',[('nar','一夜大雨，新蓋的街道塌了一角。','After a night of heavy rain, part of the new street has fallen.')],None),
('F-04','衣櫃與裁縫鋪','為冬天準備衣物，學會分辨布料','ti-shirt','冬天快來了，裁縫鋪忙不過來。你幫裁縫分辨布料、記下每件衣服。','Winter is coming, and the tailor\'s shop is very busy. You help the tailor tell the cloth apart and list every piece of clothing.','打結的織布機','ti-needle-thread',[('nar','織布機一夜之間把布料全纏成一團！','Overnight, the old weaving machine has tied all the cloth into one big knot!')],None),
('F-05','行動與指令','村長交給你一連串任務，動詞登場','ti-list-check','村長交給你一張長長的任務清單，每一項都是一個動作。','The village head gives you a long to-do list. Every task is an action.','做不完的任務單','ti-clipboard-list',[('nar','任務清單突然變得好長，今天之內要全部完成！','The list suddenly grows very long, and everything must be done today!')],None),
('F-06','市集與商路','村莊開市，第一批商人到來','ti-building-store','村莊開市了！第一批商人推著車來到廣場，你負責記帳。','The market is open! The first traders push their carts into the square. You keep the accounts.','假帳本','ti-receipt',[('nar','有人在帳本裡動了手腳，數字對不上了。','Someone has changed the account book. The numbers don\'t match.')],None),
('F-07','港口與旅途','沿河而下，開通通往海港的路','ti-anchor','沿著河往下走，就能到海港。村莊要開一條通往大海的路。','Follow the river down and you will reach the harbor. The village will open a road to the sea.','迷霧航道','ti-ship',[('nar','濃霧蓋住了河道，船隊看不見燈塔。','Thick mist covers the river. The boats cannot see the lighthouse.')],None),
('F-08','描述與評價','商人要你寫報告，學會形容貨物與人','ti-file-description','商人們要你寫一份報告：貨物好不好、人可不可靠，都要用對的形容詞。','The traders ask you to write a report. Are the goods good? Can the people be trusted? You need the right words to describe them.','含糊的報告','ti-file-alert',[('nar','國王的使者說你的報告寫得太含糊，要你重寫！','The king\'s messenger says your report is not clear. Write it again!')],None),
('F-09','學院與抄寫室','創辦第一間學堂，招收學生','ti-school','你創辦了村裡第一間學堂。孩子們坐好了，等著你上第一堂課。','You open the village\'s first school. The children sit down and wait for their first lesson.','打翻的墨水','ti-droplet',[('nar','抄寫室裡墨水瓶倒了，課本一片模糊。','A bottle of ink falls over in the writing room. The textbooks are hard to read.')],None),
('F-10','修道院與神殿','與修士同行，抄寫古老典籍','ti-building-church','山上的修道院請你幫忙，和修士一起抄寫古老的典籍。','The monks on the hill ask for your help. Together, you copy very old books.','褪色的古書','ti-book-off',[('nar','最古老的那本書，字跡正一點一點消失。','The oldest book is fading, word by word.')],None),
('F-11','醫館與藥草房','疾病傳聞傳來，村莊建立醫館','ti-first-aid-kit','遠方傳來疾病的消息。村莊決定蓋一間醫館，你幫醫生整理藥品和紀錄。','News of a disease comes from far away. The village builds a clinic, and you help the doctor sort medicine and notes.','發燒之夜','ti-temperature',[('nar','好多村民同時病倒了，醫館擠滿了人。','Many villagers fall sick at the same time. The clinic is full.')],None),
('F-12','心情與性格','村民之間起了爭執，你負責調解','ti-mood-smile','村民之間起了爭執。你要聽懂每個人的心情，才能調解。','The villagers are arguing. You must understand how each person feels before you can help.','爭吵的廣場','ti-messages',[('nar','兩家人在廣場上吵得不可開交！','Two families are shouting at each other in the square!')],None),
('F-13','概念與事物','整理冊子，把抽象概念寫成條文','ti-notebook','冊子越寫越厚。你要把抽象的概念整理成條文，讓後人看得懂。','Your book is getting thicker. Now you turn big ideas into clear rules that others can read.','吹散的條文','ti-wind',[('nar','條文被風吹散了，得重新排好。','The wind has blown the pages of rules everywhere. Put them back in order.')],None),
('F-14','風雨與山林','暴風雨逼近，必須搶救村莊','ti-cloud-storm','暴風雨逼近！山林、河流和天氣都在變，必須搶救村莊。','A storm is coming! The mountains, rivers, and weather are all changing. Save the village!','暴風雨之夜','ti-bolt',[('nar','雷聲大作，河水快要漫過水壩了。','Thunder roars. The river is almost over the dam.')],None),
('F-15','工坊與發明','災後重建，工匠發明新機具','ti-tool','暴風雨過後，工匠們開始重建，還發明了新機具。','After the storm, the workers rebuild the village and invent new machines.','生鏽的機器','ti-settings-exclamation',[('nar','新機器卡住了，到處都是鐵鏽。','The new machine is stuck, and there is rust everywhere.')],None),
('F-16','廣場與慶典','重建完成，舉辦豐年祭','ti-confetti','重建完成！村莊舉辦豐年祭，廣場上有音樂、比賽和煙火。','The rebuilding is done! The village holds a harvest festival with music, games, and fireworks.','受潮的煙火','ti-sparkles',[('nar','慶典的煙火受潮了，點不著！','The festival fireworks got wet and will not light!')],None),
('F-17','王宮與議會','國王召見，你代表村莊進宮','ti-crown','國王召見！你代表格林菲爾德走進王宮，面對議會。','The king calls for you! You enter the palace for Greenfield and stand before the king\'s advisers.','議會的質問','ti-gavel',[('nar','議員們一個接一個提問，你要答得清楚。','The advisers ask question after question. Answer them clearly.')],None),
('F-18','衛兵與罪案','宮中出現竊案，你協助調查','ti-shield-search','王宮裡出現竊案，國王的皇冠不見了！你協助衛兵調查。','Something has been stolen from the palace. The king\'s crown is missing! You help the guards find the thief.','消失的皇冠','ti-zoom-question',[('nar','線索都指向同一個房間……','Every clue points to the same room...')],None),
('F-19','騎士團與戰場','邊境告急，騎士團出征','ti-sword','邊境告急！騎士團要出征，你負責傳遞命令。','Trouble at the border! The knights are leaving for battle, and you carry their orders.','邊境之戰','ti-swords',[('nar','敵軍越過了邊界，你的命令必須準確無誤。','The enemy has crossed the border. Your orders must be exactly right.')],None),
('F-20','時間與方位','終章前的整理，學會時間與方位詞','ti-compass','終章之前，你要把時間和方位整理清楚，冊子才算完整。','Before the last chapter, you must put times and directions in order. Then your book will be complete.','停擺的大鐘','ti-clock-pause',[('nar','城堡的大鐘停了，沒有人知道現在幾點。','The castle clock has stopped. Nobody knows what time it is.')],None),
]
def ln(s,zh,en):return {'s':s,'zh':zh,'en':en}
# F-01 authored chapters
F1=[
dict(nm='初到麥田',words='agriculture barn hay wheat grain harvest ripe',
 open=[('nar','格林菲爾德靠 agriculture 過活。田裡的 wheat 已經金黃，等著人收割。',"Greenfield lives on agriculture. The wheat in the fields is golden."),
       ('farmer','冬天來之前，我們得把每一粒 grain 都存進那座 barn。','An old farmer points at the barn and says, "Before winter, we must keep every grain safe."')],
 q1={'agriculture':'Most people in Greenfield work in ____. We grow food.','barn':'The farmer keeps his tools in the old ____.','hay':'The cows eat ____ in winter.','wheat':'This field is full of ____. We will make bread from it.','grain':'Every ____ must be counted before it goes into the bag.','harvest':'Autumn is the time to ____ the fields.','ripe':'These apples are ____. They are ready to eat.'},
 q2=('In Greenfield, (1)____ is the main work. In autumn, everyone goes to the fields to (2)____ the wheat. They put each (3)____ into bags and keep the bags in the (4)____.',['agriculture','harvest','grain','barn']),
 q3=(['The wheat turns golden.','The farmers go to the fields.','They carry the bags to the barn.','Spring rain comes to Greenfield.','They cut the wheat and collect the grain.'],'DABEC'),
 end=[('farmer','冊子的第一頁寫滿了。明天，輪到動物們上場。','The first page of your book is full. The old farmer smiles. "Tomorrow, it\'s the animals\' turn."')]),
dict(nm='動物們的清晨',words='hatch hive cattle buffalo bull pony stable',
 open=[('nar','清晨的 stable 裡，小 pony 正在吃草。遠處的 hive 嗡嗡作響，母雞的蛋剛要 hatch。','In the early morning, a little pony is eating in the stable. Far away, a hive is humming, and the eggs are about to hatch.'),
       ('trav','我在遠方見過成群的 buffalo，比這裡的 cattle 還要壯呢！','A traveler passes by. "In far lands, I have seen many buffalo. They are even bigger than your cattle!"')],
 q1={'hatch':'The little chicks will ____ from the eggs soon.','hive':'The bees fly back to their ____.','cattle':'The farmer has forty ____ on the hill.','bull':'The ____ stood in the road, and nobody could pass.','pony':'The ____ is small, but it can run fast.','stable':'At night, the horses sleep in the ____.','buffalo':'The traveler saw a big ____ in a faraway land.'},
 q2=('The (1)____ walk slowly to the field. In the (2)____, a new pony is sleeping. Near the tree, bees go in and out of their (3)____. Tomorrow, the eggs will (4)____.',['cattle','stable','hive','hatch']),
 q3=(['The sun comes up.','The farmer opens the stable.','The pony walks out.','A bull stops in the road.','Everyone waits until it moves away.'],'ABCDE'),
 end=[('nar','第二頁寫著：動物也是村莊的一份子。','Page two says: Animals are part of the village, too.')]),
dict(nm='牧人與花園',words='shepherd flock scarecrow dairy greenhouse bud tulip',
 open=[('nar','shepherd 帶著一群羊（flock）走下山坡。田邊的 scarecrow 站得歪歪的，dairy 的主人正在修它。','A shepherd walks his flock down the hill. By the field, the scarecrow is leaning, and the man from the dairy is fixing it.'),
       ('nar','greenhouse 裡，一株 tulip 剛長出 bud。','In the greenhouse, a tulip has just grown a bud.')],
 q1={'shepherd':'The ____ takes the sheep up the hill every morning.','flock':'A ____ of birds flew over the field.','scarecrow':'The ____ keeps birds away from the wheat.','dairy':'We buy fresh milk and cheese at the ____.','greenhouse':'It is cold outside, but the flowers grow well in the ____.','bud':'A small ____ will soon become a flower.','tulip':'The red ____ is the first flower of spring.'},
 q2=('The (1)____ walks in front of his (2)____. By the field, a (3)____ stands in the wind. In the (4)____, the flowers are warm and safe.',['shepherd','flock','scarecrow','greenhouse']),
 q3=(['A bud appears in the greenhouse.','The shepherd looks at it.','Days later, it becomes a tulip.','He tells the children to be careful.','The children smile and wait.'],'ABDEC'),
 end=[('nar','第三頁：花會開，羊會回家，冊子越來越厚。','Page three: Flowers open, sheep come home, and your book grows thicker.')]),
dict(nm='草地與樹林',words='meadow oak pine willow twig bush weed',
 open=[('nar','村莊北邊有一片 meadow，大 oak 和高高的 pine 守在旁邊。河邊的 willow 垂下長長的枝條。','North of the village is a wide meadow. A big oak and a tall pine stand beside it. By the river, a willow hangs its long branches.'),
       ('farmer','草地上的 weed 越長越多了，得找人來拔。','The old farmer looks worried. "There are more and more weeds in the meadow. We need help."')],
 q1={'meadow':'The cows like to eat the green grass in the ____.','oak':'This old ____ tree is two hundred years old.','pine':'A ____ tree stays green even in winter.','willow':'The ____ by the river looks like long, soft hair.','twig':'The bird picked up a small ____ to build its nest.','bush':'A rabbit hid behind the ____.','weed':'We must pull out every ____, or the wheat cannot grow well.'},
 q2=('The children run across the (1)____. They sit under a (2)____ by the river. A little girl picks up a dry (3)____ and draws in the dirt. Her brother helps the farmer pull a (4)____ out of the ground.',['meadow','willow','twig','weed']),
 q3=(['The farmer sees weeds in the meadow.','He calls the children to help.','They pull the weeds out one by one.','By evening, the meadow is clean.','They rest under the old oak.'],'ABCDE'),
 end=[('nar','冊子第四頁：草地乾淨了，老 oak 在晚風裡沙沙作響。','Page four is full. The meadow is clean, and the old oak moves in the evening wind.')]),
dict(nm='果園的秋天',words='berry plum cherry coconut mushroom rot garlic',
 open=[('nar','果樹上掛滿了 plum 和 cherry，孩子們在樹下找 berry 和 mushroom。','Plums and cherries hang from every branch. The children look for berries and mushrooms under the trees.'),
       ('farmer','掉在地上太久的果子，很快就會 rot，要趕快撿起來。','"Fruit that stays on the ground too long will soon rot," says the farmer. "Pick it up quickly."')],
 q1={'berry':'This blue ____ is small and sweet.','plum':'A ____ is a purple fruit with a hard seed inside.','cherry':'She put a red ____ on top of the cake.','coconut':'The traveler drank the water inside a ____ on his trip to the island.','mushroom':'Don\'t eat a ____ you find in the woods. Some of them can make you sick.','rot':'If you leave fruit in the sun too long, it will ____.','garlic':'Grandma grows ____ in the garden. It smells strong.'},
 q2=('Mom picked a purple (1)____ and a red (2)____ from the trees. In the woods, Dad found a big (3)____. But the apples on the ground began to (4)____.',['plum','cherry','mushroom','rot']),
 q3=(['Autumn comes to the fruit trees.','The plums and cherries turn ripe.','The children pick them quickly.','A few fruits fall, and nobody finds them.','Soon those fruits begin to rot.'],'ABCDE'),
 end=[('nar','冊子第五頁寫著：好果子要趁早摘，晚了就會 rot。','Page five says: Pick good fruit early, or it will rot.')]),
dict(nm='小蟲大軍',words='caterpillar grasshopper flea pest cricket buzz hawk',
 open=[('nar','田裡出了怪事：grasshopper 跳過麥田，葉子上爬滿 caterpillar。','Something strange is happening. Grasshoppers jump across the wheat, and caterpillars cover the leaves.'),
       ('elin','這些 pest 會吃掉收成！你看，天上那隻 hawk 正盯著田地。','"These pests will eat the harvest!" says the village head. "Look, a hawk is watching the fields from the sky."')],
 q1={'caterpillar':'A ____ eats leaves and later becomes a butterfly.','grasshopper':'The green ____ jumped high into the air.','flea':'Our dog keeps scratching. I think it has a ____.','pest':'Farmers do not like this insect. It is a ____ that eats their crops.','cricket':'At night, we can hear a ____ singing in the grass.','buzz':'Bees ____ around the flowers all day.','hawk':'The ____ flew down and caught a mouse.'},
 q2=('Every summer, a (1)____ jumps into our garden. My father calls it a (2)____ because it eats our vegetables. Bees (3)____ around the flowers, and a (4)____ flies high above the trees.',['grasshopper','pest','buzz','hawk']),
 q3=(['Caterpillars appear on the leaves.','The farmers worry about the harvest.','Then birds and a hawk come to the fields.','The birds eat many of the insects.','The wheat is safe again.'],'ABCDE'),
 end=[('nar','冊子第六頁：連小蟲和老鷹，都是村莊故事的一部分。','Page six: Even the insects and the hawk are part of the village\'s story.')]),
dict(nm='旅人的動物故事',words='tortoise kangaroo beast creature tame paw wag',
 open=[('nar','那位旅人又來了。他的小狗 wag 著尾巴，把一隻 paw 放在你手上。','The traveler is back. His little dog wags its tail and puts one paw in your hand.'),
       ('trav','遠方有好多奇妙的 creature：跳得好遠的 kangaroo、活了一百歲的 tortoise，還有沒人能 tame 的 beast。','"Far away, there are many strange creatures," he says. "A kangaroo that jumps very far, a tortoise that is one hundred years old, and a beast that nobody can tame."')],
 q1={'tortoise':'A ____ moves slowly and carries its house on its back.','kangaroo':'A mother ____ keeps her baby in a pocket.','beast':'In the story, a terrible ____ lived in the dark forest.','creature':'Have you ever seen such a strange ____? It has six legs!','tame':'The horse was wild at first, but now it is ____.','paw':'The cat licked its ____ after dinner.','wag':'When I come home, my dog runs to me and starts to ____ its tail.'},
 q2=('The traveler has a dog that likes to (1)____ its tail. He also keeps an old (2)____ in a box. "It is a quiet (3)____," he says. "It is very (4)____, so it never bites."',['wag','tortoise','creature','tame']),
 q3=(['The traveler arrives at the village.','His dog runs to the children.','It wags its tail and gives them its paw.','The children laugh and sit around the traveler.','He begins to tell a story about a kangaroo.'],'ABCDE'),
 end=[('nar','冊子第七頁畫滿了動物。孩子們說，長大也要去遠方看看。','Page seven is full of animals. The children say they will travel far away when they grow up.')]),
dict(nm='農具與磨坊',words='mill load bait sack dust heap dump',
 open=[('nar','冬天快到了，麥子要送到 mill 磨成麵粉。大家把麥子一次運一 load，dump 在磨坊旁堆成一大 heap。磨好的麵粉裝進 sack，空氣裡飄著白色的 dust。','Winter is near. The wheat must go to the mill to become flour. The farmers move the wheat one load at a time and dump it onto a big heap beside the mill. The flour goes into sacks, and white dust fills the air.'),
       ('nar','只有一個小男孩偷偷在挖蟲，想拿來當 bait 去河邊釣魚。','But one little boy is digging for worms. He wants to use them as bait at the river.')],
 q1={'sack':'They put the flour into a big ____ and carry it home.','dust':'After the flour is made, white ____ covers everything in the mill.','heap':'There is a big ____ of wheat next to the mill.','dump':'Don\'t ____ the wheat on the wet ground. Put it on the dry floor.','mill':'The farmers take their wheat to the ____ to make flour.','load':'The wagon is carrying a heavy ____ of wood.','bait':'My uncle puts a worm on the hook as ____.'},
 q2=('In the morning, the farmers put a big (1)____ of wheat on the wagon. They drive it to the (2)____ by the river. A boy holds open a (3)____ for the flour, and soon everyone is covered in white (4)____.',['load','mill','sack','dust']),
 q3=(['The farmers put the wheat on the wagon.','They drive to the mill.','The mill turns the wheat into flour.','They carry the flour bags home.','That night, the village has fresh bread.'],'ABCDE'),
 end=[('nar','麥子變成了麵粉，冊子也寫到第八頁。可是遠方的天空，吹來一陣冷風……','The wheat has become flour, and your book has reached page eight. But a cold wind is blowing from the far sky...')]),
]
f1words=[w for c in F1 for w in c['words'].split()]
assert sorted(f1words)==sorted(w for w,k in asg.items() if k=='F-01'),(set(f1words)^set(w for w,k in asg.items() if k=='F-01'))
for c in F1:
  for w in c['words'].split(): assert w in c['q1'],w
AUTH={};EXTRA=[]
import glob
for f in sorted(glob.glob(os.path.join(H,'scripts/F-[0-9][0-9].json'))):
  a=json.load(open(f));AUTH[a['id']]=a
camps=[]
for (cid,nm,hook,ic,izh,ien,bnm,bic,bin_,bwin) in CAMP:
  ws_=[w for w,k in asg.items() if k==cid]
  ch=[]
  A=AUTH.get(cid)
  if A:ch=A['chapters']
  elif cid=='F-01':
    for i,c in enumerate(F1):
      ch.append({'id':f'{cid}-{i+1:02d}','nm':c['nm'],'words':c['words'].split(),'open':[ln(*x) for x in c['open']],'end':[ln(*x) for x in c['end']],
        'q1':c['q1'],'q2':{'t':c['q2'][0],'a':c['q2'][1]},'q3':{'s':c['q3'][0],'a':c['q3'][1]}})
  else:
    random.Random(cid).shuffle(ws_);n=math.ceil(len(ws_)/7);per=[len(ws_)//n+(1 if i<len(ws_)%n else 0) for i in range(n)];k=0
    for i in range(n):ch.append({'id':f'{cid}-{i+1:02d}','nm':f'第 {i+1} 章','words':ws_[k:k+per[i]]});k+=per[i]
  c={'id':cid,'nm':nm,'hook':hook,'ic':ic,'chapters':ch,'boss':{'nm':bnm,'ic':bic,'open':[ln(*x) for x in bin_],'win':[ln(*x) for x in bwin] if bwin else None}}
  if izh:c['intro']=[ln('nar',izh,ien)]
  if A:
    c['intro']=A['intro'];c['hook']=A['hook'];c['boss']=A['boss'];c['boss']['win']=A['boss']['win']+[ln('elin',*A['next'])];c['notes']=A['notes']
    EXTRA.extend(A.get('extra',[]))
  if cid=='F-01':
    c['boss']['read']={'t':'It is the night before the frost. The farmers carry the last bags of wheat to the barn. A shepherd brings his flock into the stable. In the greenhouse, a small bud is still alive.',
      'q':[{'q':'Where do the farmers put the wheat?','o':['In the barn.','In the greenhouse.','In the stable.','At the mill.']},
           {'q':'What does the shepherd do?','o':['He brings his flock into the stable.','He cuts the last of the wheat.','He waters the bud in the greenhouse.','He fixes the scarecrow.']}]}
  camps.append(c)
out={'level':3,'extra':EXTRA,'prologue':[ln('nar','春天來到王國邊境的小村莊格林菲爾德。你是新來的書記官，背包裡只有一支筆和一本空白的冊子。','Spring has come to Greenfield, a small village at the edge of the kingdom. You are the new clerk. You have only a pen and an empty book.'),
  ln('elin','這裡缺糧、缺路，也缺會讀會寫的人。','The villagers say, "We need food, roads, and someone who can read and write."'),
  ln('elin','我是村長艾琳。你每學會一個字，冊子就多一頁，村裡也多一位幫手。','I am Elin, the village head. Each new word you learn adds a page to your book and a helper to our village.'),
  ln('elin','名詞帶回木材、動詞帶回糧食、形容詞帶回石材，其他詞帶回黃金。用它們到「城鎮」蓋農田和伐木場吧。','Nouns bring wood, verbs bring food, adjectives bring stone, and other words bring gold. Use them to build in the town.'),
  ln('elin','前面有 20 場戰役等著你，每場最後都有一個難關。闖過它們，國王就會召見你。','Twenty campaigns are waiting for you, and each one ends with a big challenge. Pass them, and the king will call for you.')],
 'agePre':[ln('nar','國王召見。你要向宮廷證明：格林菲爾德已經識字、會算帳，也懂得保護自己。','The king calls for you. You must show the court that Greenfield can read, count money, and protect itself.')],
 'ageWin':[ln('nar','冊子寫滿了最後一頁。國王合上它，說：「你的下一本，要寫在城堡裡。」','The last page of your book is full. The king closes it and says, "Your next book will be written in a castle."'),
  ln('elin','城堡時代來了！但新領土上出現了「沉默帝國」的要塞，他們想奪走所有文字。','The Castle Age is here! But in the new lands, the Silent Empire has built forts. They want to take away every word.'),
  ln('elin','第 4 級的詞語更難了。蓋好採石場和金礦場，再到兵營集結軍隊。','The Level 4 words are harder. Build a quarry and a gold mine, and get your army ready at the barracks.')],
 'campaigns':camps}
json.dump(out,open(os.path.join(H,'../../lexicon-empire-l3.json'),'w'),ensure_ascii=False,separators=(',',':'))
print(len(camps),sum(len(c['chapters']) for c in camps),sum(len(ch['words']) for c in camps for ch in c['chapters']))
print([(c['id'],len(c['chapters'])) for c in camps])
