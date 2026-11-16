# Resume las corridas (raw/serie*.jsonl, raw/arreglos.jsonl): mediana, mín–máx y n por caso.
# Excluye las corridas que coincidieron con un atasco del servidor de prueba (compresión de un archivo nuevo, ver VENTANAS_MALAS).
import json,glob,os,statistics as st,sys
W=os.path.dirname(os.path.abspath(__file__))
VENTANAS_MALAS=[(1794649474569,1794649474569+25000),(1794649957721,1794649973415+2000)]
def mala(r): return any(r['t0']<b and r.get('t1',r['t0'])>a for a,b in VENTANAS_MALAS)
rows=[]
for f in sorted(glob.glob(os.path.join(W,'raw','serie*.jsonl')))+[os.path.join(W,'raw','arreglos.jsonl')]:
    if os.path.exists(f): rows+= [json.loads(l) for l in open(f)]
def choca(a0,a1): return any(a0<b and a1>a for a,b in VENTANAS_MALAS)
excl=[]
for r in rows:
    if r.get('primera') and choca(r['t0'],r['t0']+r['primera']['wall']):
        # solo se descarta si el atasco se notó: la descarga del HTML (respEnd) se alejó más de 2 % de las corridas limpias del mismo caso
        lim=[x['primera']['nav']['respEnd'] for x in rows if x is not r and x.get('primera') and (x['etiqueta'],x['perfil'],x['cpu'])==(r['etiqueta'],r['perfil'],r['cpu']) and not choca(x['t0'],x['t0']+x['primera']['wall'])]
        if not lim or abs(r['primera']['nav']['respEnd']/st.median(lim)-1)>0.02: excl.append((r['etiqueta'],r['perfil'],r['cpu'],r['i'],'primera')); r.pop('primera')
        else: r['nota']='coincidió con un atasco del servidor sin efecto en respEnd'
    if r.get('repetida') and choca(r['t1']-r['repetida']['wall']-3000,r['t1']): excl.append((r['etiqueta'],r['perfil'],r['cpu'],r['i'],'repetida')); r.pop('repetida')
excl+=[(r['etiqueta'],r['perfil'],r['cpu'],r['i'],'error') for r in rows if r.get('error')]
rows=[r for r in rows if not r.get('error')]
def g(p,k):
    if k in ('respEnd','dcl','load','ttfb'): return p['nav'][k]
    if k=='lt_total': return p['lt']['total']
    if k=='lt_max': return p['lt']['max']
    if k=='lt_n': return p['lt']['n']
    if k=='kB': return p['cdpBytes']/1000
    return p.get(k)
def fmt(v,k):
    if not v: return '–'
    m=st.median(v); lo,hi=min(v),max(v)
    if k in ('kB','lt_n'): return f'{m:.0f} ({lo:.0f}–{hi:.0f})'
    if k in ('ScriptDuration','TaskDuration','lt_total','lt_max'): return f'{m/1000:.2f} ({lo/1000:.2f}–{hi/1000:.2f})'
    return f'{m/1000:.1f} ({lo/1000:.1f}–{hi/1000:.1f})'
casos={}
for r in rows: casos.setdefault((r['etiqueta'],r['perfil'],r['cpu']),[]).append(r)
NOM={'fcp':'FCP s','respEnd':'fin HTML s','dcl':'DCL s','lcp':'LCP s','usable':'usable s','quieto':'quieto s','load':'load s','TaskDuration':'hilo ocupado s','lt_n':'tareas largas n','lt_total':'tareas largas s','lt_max':'tarea más larga s','kB':'kB página'}
K=['fcp','respEnd','dcl','lcp','usable','quieto','load','TaskDuration','lt_n','lt_total','lt_max','kB']
out=[]
for vis in ('primera','repetida'):
    out.append(f'\n### Visita {vis}\n')
    out.append('| versión | red | CPU | n | '+' | '.join(NOM[k] for k in K)+' |'); out.append('|'+'---|'*(len(K)+4))
    for (e,p,c),rs in sorted(casos.items()):
        rs=[r for r in rs if r.get(vis)]
        if not rs: continue
        cells=[fmt([g(r[vis],k) for r in rs if g(r[vis],k) is not None],k) for k in K]
        out.append(f'| {e} | {p} | {c}× | {len(rs)} | '+' | '.join(cells)+' |')
out.append('\nExcluidas: '+json.dumps(excl))
out.append('\nCarga del sistema (loadavg 1 min) por caso: '+'; '.join(f"{e}/{p}/{c}×: "+','.join(r['loadavg'].split()[0] for r in rs) for (e,p,c),rs in sorted(casos.items())))
# clic
cl=[]
for (e,p,c),rs in sorted(casos.items()):
    d=[r['repetida']['click']['delay'] for r in rs if r.get('repetida') and r['repetida'].get('click') and r['repetida']['click'].get('delay') is not None]
    n=sum(1 for r in rs if r.get('repetida'))
    if d: cl.append(f'{e}/{p}/{c}×: el clic llegó al manejador en {len(d)}/{n}, retraso mediana {st.median(d):.0f} ms (máx {max(d):.0f})')
out.append('\nClic en «Empezar» (al final de la visita repetida): '+'; '.join(cl))
print('\n'.join(out))
