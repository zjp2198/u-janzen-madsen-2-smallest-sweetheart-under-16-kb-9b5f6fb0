import json,glob,os,re,unicodedata as U
N=U.normalize
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'calm','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
S=set('i my the a an today yesterday tomorrow oh hey hi hello this that these those there here when where why how what who is are was were do does did can could would should and but or so if then as at by for from in into of on to with without not no yes please well now just really very still already also even ever never always every each all any some one two first last new old big little good bad great nice it he she we you they let happy sad tired anxious angry excited lonely bored'.split())
A=re.compile(r'[^\W_]+')
T=re.compile(r'[^ \t.,!?:]+')
def wd(s):return [x.lower() for x in A.findall(N('NFC',s))]
def nm(s):
 o=[]
 for t in T.findall(s):
  if not t[0].isupper() or len(t)>1 and t.isupper():continue
  l=t.lower().replace('\u2019',"'")
  if l.endswith("n't") or l.endswith(("'m","'ll","'ve","'d","'re")):continue
  b=t[:-2] if l.endswith("'s") else t
  k=N('NFC',b).lower().replace('\u2019',"'")
  if l.endswith("'s") and k in ('it','he','she','we','you','they','that','this','there','here','what','who','let'):continue
  if k in S:continue
  o.append((k,t))
 return o
for p in glob.glob('/input/*.in'):
 d=json.load(open(p))
 n=d['name'];m=M.get(d.get('mood','').strip().lower(),'glad');h=d.get('history',[]);g=d.get('message','')
 u=[];c=[]
 for x in h:
  a,b=x.split(':',1) if ':' in x else ('user',x)
  (u if a.strip().lower()=='user' else c).append(b.strip())
 mw={w for w in wd(g) if len(w)>=3}
 up=[]
 for x in u:
  w={y for y in wd(x) if len(y)>=3}
  if w&mw:up.append((len(w&mw),x))
 up.sort(key=lambda z:-z[0])
 R=[];s=set()
 for _,x in up:
  for k,t in nm(x):
   if k not in s:s.add(k);R.append(t)
 Rm=[];s=set()
 for k,t in nm(g):
  if k not in s:s.add(k);Rm.append(t)
 lw=wd(c[-1]) if c else []
 rs=' '.join(R)
 v=[f"{n}, {m}!"+(f" {rs}" if rs else ""),f"{n}, {m}, {rs}, always here" if rs else f"{n}, {m}, always here",f"oh {n}, {m}!"+(f" {rs}" if rs else "")]
 r=v[0]
 for x in v:
  if wd(x)!=lw:r=x;break
 os.makedirs('/output',exist_ok=True)
 open('/output/'+os.path.basename(p)[:-3]+'.out','w',encoding='utf-8').write(json.dumps({'reply':r,'remember':Rm},ensure_ascii=False)+'\n')
