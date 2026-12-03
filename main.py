import json,re,glob
def w(s):return re.findall(r'[^\W_]+',s)
def nm(a):return[x for x in a if x!='I'and x[0].isupper()]
f=glob.glob('/input/*.in')[0]
d=json.load(open(f))
g=w(d['message'])
mw={x.lower()for x in g if len(x)>=3}
R=[]
for l in d['history']:
 if l[:4]=='user':
  a=w(l[6:])
  if mw&{x.lower()for x in a if len(x)>=3}:R+=nm(a)
C=', '.join(R)+', 'if R else''
r=d['name']+', '+{'happy':'yay','sad':'hug','tired':'nap','anxious':'calm','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}.get(d['mood'].lower(),'glad')+'! '+C+["I'm",'always'][len(d['history'])&1]+' here with you.'
json.dump({'reply':r,'remember':nm(g)},open('/output/'+f[7:-3]+'.out','w'))
