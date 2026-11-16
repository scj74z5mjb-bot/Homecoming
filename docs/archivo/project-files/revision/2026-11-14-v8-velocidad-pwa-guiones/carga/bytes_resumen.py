# Bytes por visita según el registro del servidor (raw/server.jsonl), para los prefijos v8b y v7115b (corridas de bytes.sh).
import json,os,collections
W=os.path.dirname(os.path.abspath(__file__))
L=[json.loads(l) for l in open(os.path.join(W,'raw','server.jsonl'))]
for pre in ('/v8b/','/v7115b/'):
    R=[r for r in L if r['url'].startswith(pre)]
    if not R: continue
    navs=[i for i,r in enumerate(R) if r['mode']=='navigate' and r['url']==pre]
    fases={'primera (página)':[], 'primera (instalación del SW)':[], 'repetida':[]}
    for i,r in enumerate(R):
        if len(navs)>1 and i>=navs[1]: fases['repetida'].append(r)
        elif r['dest'] in ('empty','serviceworker') and r['mode'] in ('cors','same-origin') : fases['primera (instalación del SW)'].append(r)
        else: fases['primera (página)'].append(r)
    print('==',pre)
    for f,rs in fases.items():
        tot=sum(r['bytes'] for r in rs); st=collections.Counter(r['status'] for r in rs)
        big=sorted(rs,key=lambda r:-r['bytes'])[:4]
        print(f'  {f}: {len(rs)} pedidos, {tot/1e6:.3f} MB, estados {dict(st)}; más grandes: '+', '.join(f"{r['url'][len(pre):] or 'index'} {r['bytes']/1e3:.0f} kB {r['enc']}" for r in big))
    stk=[r for r in fases['primera (página)'] if '/stk/' in r['url']]
    noche=[r for r in stk if any(x in r['url'] for x in ('noche','estrellas','luces'))]
    print(f'  arte de la calle pedido por la página: {len(stk)} archivos, {sum(r["bytes"] for r in stk)/1e6:.3f} MB (de noche: {len(noche)}, {sum(r["bytes"] for r in noche)/1e6:.3f} MB)')
    idx=[r for r in R if r['url']==pre]
    print('  pedidos del index:',[(r['status'],r['bytes'],r['mode'],r['dest'],bool(r['inm'])) for r in idx])
