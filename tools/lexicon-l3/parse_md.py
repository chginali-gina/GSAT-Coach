"""把 Gina 的戰役劇本 .md 轉成字彙帝國題庫 JSON。用法：python3 parse_md.py F-02.md out.json"""
import re,sys,json
def strip_q(s):return s.strip().strip('「」"“”').strip()
def parse(md):
  L=[l.rstrip() for l in md.splitlines()]
  camp={'chapters':[],'notes':[]};cur=None;sec=None;i=0
  def nextpara(j):
    out=[]
    while j<len(L) and not L[j].strip():j+=1
    while j<len(L) and L[j].strip() and not re.match(r'^(#|英文版|關卡|答案|結尾旁白|開場旁白|情境旁白|勝利旁白|單字題|克漏字|閱讀|規則|戰役獎勵|小註|製作提醒|-|\d+\.)',L[j]):out.append(L[j].strip());j+=1
    return ' '.join(out),j
  m=re.match(r'#\s*(F-\d+)\s*(\S+?)[:：]',L[0]);camp['id'],camp['nm']=m.group(1),m.group(2)
  while i<len(L):
    s=L[i].strip()
    mh=re.match(r'^##\s*(F-\d+-\d+)\s+(.+)$',s);mb=re.match(r'^##\s*F-\d+\s*Boss[:：]\s*(.+)$',s)
    if mh:cur={'id':mh.group(1),'nm':mh.group(2).strip(),'open':[],'end':[]};camp['chapters'].append(cur);sec=None
    elif mb:cur={'boss':1,'nm':mb.group(1).strip(),'open':[],'win':[]};camp['boss']=cur;sec=None
    elif s.startswith('## '):cur=None
    elif cur is None:pass
    elif s.startswith('本章單字'):cur['words']=[w.strip() for w in re.split(r'[、,，]',s.split(':',1)[-1].split('：',1)[-1]) if w.strip()]
    elif re.match(r'^(開場旁白|情境旁白)',s):t,i=nextpara(i+1);cur['open'].append({'s':'nar','zh':strip_q(t),'en':''});continue
    elif s.startswith('英文版'):t,i=nextpara(i+1);cur['open'][-1]['en']=t;continue
    elif s.startswith('結尾旁白') or s.startswith('勝利旁白'):t,i=nextpara(i+1);cur['end' if 'end' in cur else 'win'].append({'s':'nar','zh':strip_q(t),'en':''});continue
    elif re.match(r'^(關卡 1|單字題)',s):sec='q1';cur['q1']={}
    elif re.match(r'^(關卡 2|克漏字)',s):
      sec='q2';o=re.search(r'選項[:：](.+?)[)）]',s);t,i=nextpara(i+1);cur['q2']={'t':t,'o':[x.strip() for x in o.group(1).split('/')]};continue
    elif re.match(r'^(關卡 3)',s):sec='q3';cur['q3']={'s':[]}
    elif s.startswith('閱讀'):sec='read';t,i=nextpara(i+1);cur['read']={'t':t,'q':[]};continue
    elif s.startswith('答案'):
      a=s.split(':',1)[-1].split('：',1)[-1]
      if sec=='q2':cur['q2']['a']=[x.split()[-1] for x in re.split(r'[、,，]',a) if x.strip()]
      elif sec=='q3':cur['q3']['a']=''.join(re.findall(r'[A-E]',a))
    elif sec=='q3' and re.match(r'^- [A-E]\.',s):cur['q3']['s'].append(s[5:].strip())
    elif sec in('q1','read') and re.match(r'^\d+\.',s):
      q,a=[x.strip() for x in re.sub(r'^\d+\.\s*','',s).split('→')]
      if sec=='q1':cur['q1'][a]=q
      else:cur['read']['q'].append({'q':q,'a':a})
    elif s.startswith('小註'):cur.setdefault('notes',[]).append(s.split(':',1)[-1].split('：',1)[-1].strip())
    elif s.startswith('製作提醒'):camp['notes'].append(s.split(':',1)[-1].split('：',1)[-1].strip())
    elif s.startswith('戰役獎勵'):sec='rew';camp['reward']=[]
    elif sec=='rew' and re.match(r'^\d+\.',s):camp['reward'].append(re.sub(r'^\d+\.\s*','',s))
    i+=1
  return camp
if __name__=='__main__':
  c=parse(open(sys.argv[1],encoding='utf-8').read());json.dump(c,open(sys.argv[2],'w',encoding='utf-8'),ensure_ascii=False,indent=1)
