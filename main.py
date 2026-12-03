import json,os,re,unicodedata as u
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'calm','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
W=re.compile(r'[^\W_]+')
C='.,!?:;"\'’()[]'
def k(s):return{w.lower() for w in W.findall(s) if len(w)>2}
def t(s):
 o=[]
 for x in s.split():
  x=u.normalize('NFC',x.strip(C))
  if x and x!='I' and x[0].isupper():o.append(x)
 return o
def b(x):
 l=x.lower()
 return x[:-2] if l.endswith("'s") else x
def f(d):
 n=u.normalize('NFC',d['name']);g=u.normalize('NFC',d['message']);h=[u.normalize('NFC',x) for x in d['history']]
 w=M.get((d.get('mood') or '').strip().lower(),'glad')
 m=k(g);o=[]
 for x in h:
  if x[:6]=='user: ':
   y=x[6:]
   if v:=len(k(y)&m):
    for z in t(y):o.append((v,b(z)))
 o.sort(key=lambda p:-p[0])
 s=set();R=[]
 for v,z in o:
  if z not in s:s.add(z);R.append(z)
 e=[]
 for z in t(g):
  z=b(z)
  if z not in e:e.append(z)
 a='Oh ' if len(h)%2 else ''
 p=f"{a}{n}, {w}! "+(f"I remember {' and '.join(R)}." if R else 'Tell me more.')
 return{'reply':p,'remember':['mentioned '+' and '.join(e)] if e else []}
os.makedirs(O:=os.environ.get('MAKEFUN_OUTPUT_DIR','/output'),exist_ok=True)
for fn in os.listdir(I:=os.environ.get('MAKEFUN_INPUT_DIR','/input')):
 if fn.endswith('.in'):
  d=json.load(open(I+'/'+fn,encoding='utf-8'))
  json.dump(f(d),open(O+'/'+fn[:-3]+'.out','w',encoding='utf-8'))
