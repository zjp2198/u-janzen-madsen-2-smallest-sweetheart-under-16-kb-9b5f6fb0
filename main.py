import json,os,re,unicodedata
U=unicodedata.normalize
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'calm','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
W=re.compile(r'[^\W_]+')
def k(s):return{w.lower()for w in W.findall(s)if len(w)>2}
def n(s):return[w for w in W.findall(s)if w!='I'and w[0].isupper()]
def f(d):
 g=U('NFC',d['message']);h=[U('NFC',x)for x in d['history']];m=k(g);R=[]
 for x in h:
  if x[:6]=='user: ':
   y=x[6:]
   if k(y)&m:R+=n(y)
 R=list(dict.fromkeys(R));e=list(dict.fromkeys(n(g)))
 b=f"{U('NFC',d['name'])}, {M.get((d.get('mood')or'').strip().lower(),'glad')}! "+('I remember '+' and '.join(R)+'.'if R else'Tell me more.')
 s=lambda t:' '.join(w.lower()for w in W.findall(t))
 L={s(x[11:])for x in h if x[:11]=='companion: '}
 p=next((q+b for q in('','Oh ','Hey ','Well, ')if s(q+b)not in L),b)
 while s(p)in L:p+=' again'
 return{'reply':p,'remember':['mentioned '+z for z in e]}
I=os.environ.get('MAKEFUN_INPUT_DIR')or'/input'
O=os.environ.get('MAKEFUN_OUTPUT_DIR')or'/output'
os.makedirs(O,exist_ok=True)
for x in sorted(os.listdir(I)):
 if x.endswith('.in'):
  with open(I+'/'+x,encoding='utf-8')as a,open(O+'/'+x[:-3]+'.out','w',encoding='utf-8')as c:json.dump(f(json.load(a)),c)
