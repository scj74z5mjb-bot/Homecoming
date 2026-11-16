import json,re,subprocess,sys
src,out=sys.argv[1],sys.argv[2]
R='.'  # el repo: correr desde su carpeta
av={}
for l in open(sys.argv[3]):
    m=re.match(r'- ([ADT]\d{3}) ·',l)
    if m: av.setdefault(m.group(1),l.strip())
rows=[]
for l in open(src):
    if not re.match(r'\| [PK]\d{3} \|',l): continue
    c=[x.strip() for x in l.strip().strip('|').split(' | ')]
    if len(c)<7: c+=['']*(7-len(c))
    rid,ped,hora,fu,due,est=c[:6]; ev=' | '.join(c[6:])
    rows.append(dict(id=rid,pedido=ped,hora=hora,fuente=fu,dueno=due,estado=est,ev=ev,line=l))
res=[]
for r in rows:
    if r['estado']!='hecho': continue
    t=r['line']
    hs=sorted(set(re.findall(r'(?<![0-9a-zA-Z_])[0-9a-f]{7,8}(?![0-9a-zA-Z_])',t)))
    cm={}
    for h in hs:
        p=subprocess.run(['git','-C',R,'log','-1','--format=%h %cI %s',h,'--'],capture_output=True,text=True)
        if p.returncode==0 and p.stdout.strip(): cm[h]=p.stdout.strip()
        else: cm[h]='NO EXISTE'
    a={x:av.get(x,'NO EXISTE') for x in sorted(set(re.findall(r'\b[ADT]\d{3}\b',t)))}
    ms=sorted(set(re.findall(r'cmsg_[0-9A-Za-z]{40,}',t)))
    r2=dict(r); del r2['line']; r2.update(commits=cm,avisos=a,cmsg=ms); res.append(r2)
json.dump(res,open(out,'w'),ensure_ascii=False,indent=1)
from collections import Counter
print(len(rows),Counter(r['estado'] for r in rows))
print('hecho',len(res),[r['id'] for r in res])
print('commits NO EXISTE',[(r['id'],h) for r in res for h,s in r['commits'].items() if s=='NO EXISTE'])
print('avisos NO EXISTE',[(r['id'],x) for r in res for x,s in r['avisos'].items() if s=='NO EXISTE'])
