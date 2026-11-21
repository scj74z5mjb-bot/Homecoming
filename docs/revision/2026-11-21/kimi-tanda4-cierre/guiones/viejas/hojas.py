import json,sys
# uso: hojas.py nombre1=archivo1.json nombre2=archivo2.json ...
cols=[a.split('=',1) for a in sys.argv[1:]]
data={n:json.load(open(p)) for n,p in cols}
def hojas(d):
    h=d.get('hojas',{})
    return {k:(len(v['rutas']) if isinstance(v.get('rutas'),list) else v.get('rutas'), len(v['conPerdida']) if isinstance(v.get('conPerdida'),list) else v.get('conPerdida')) for k,v in h.items()}
H={n:hojas(d) for n,d in data.items()}
keys=sorted(set().union(*[set(h) for h in H.values()]))
print('hoja\t'+'\t'.join(f'{n} (rutas/con pérdida)' for n,_ in cols))
tot={n:[0,0,0] for n,_ in cols}
for k in keys:
    row=[]
    for n,_ in cols:
        r=H[n].get(k)
        if r is None: row.append('-'); continue
        row.append(f'{r[0]}/{r[1]}'); tot[n][0]+=1 if r[1] else 0; tot[n][1]+=r[0] or 0; tot[n][2]+=r[1] or 0
    print(k+'\t'+'\t'.join(row))
print('hojas con pérdida / rutas / rutas con pérdida\t'+'\t'.join(f'{t[0]} de {len(H[n])} / {t[1]} / {t[2]}' for (n,_),t in zip(cols,tot.values())))
