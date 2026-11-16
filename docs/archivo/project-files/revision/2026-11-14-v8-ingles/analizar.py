import json, re, sys, glob, collections
D = json.load(open('dic.json')); ES, EN = D['es'], D['en']
def plano(s):
    s = re.sub(r'<[^>]*>', ' ', s); return re.sub(r'\s+', ' ', s).strip()
def partes(s):  # pedazos fijos de un valor del diccionario (sin marcadores)
    return [p.strip(' ·:,.') for p in re.split(r'\{[^}]*\}', plano(s)) if len(p.strip(' ·:,.')) >= 4]
esv = set(); env = set()
for k, v in ES.items():
    if isinstance(v, str): esv.update(partes(v)); esv.add(plano(v))
for k, v in EN.items():
    if isinstance(v, str): env.update(partes(v)); env.add(plano(v))
SW = re.compile(r'\b(de|del|las|los|el|que|tus|con|para|por|una|mes|meses|año|años|hoy|deuda|deudas|ahorro|pagar|cuota|cuotas|semana|quincena|gasto|gastos|plata|sueldo|ya|vos|tocá|anotá|pagá|pagado|pagás|debés|sin|más|menos|lo|te|tu)\b', re.I)
ACC = re.compile(r'[áéíóúñ¿¡ÁÉÍÓÚÑ«»]')
NUM = re.compile(r'[₡$]\s?[\d,]+(?:\.\d+)?|\d+(?:[.,]\d+)?\s?%|\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+[.,]\d+')
OK_EN = {'Español', 'homecoming', 'Homecoming'}
res = collections.defaultdict(list)
for f in sorted(glob.glob('*.json')):
    if f in ('dic.json',): continue
    R = json.load(open(f)); est = R.get('estado', f)
    P = R['pantallas']
    es = collections.defaultdict(list); en = collections.defaultdict(list)
    for p in P: (es if p['lang'] == 'es' else en)[p['ruta']].append(p)
    for ruta, L in en.items():
        for i, p in enumerate(L):
            q = es.get(ruta, [None] * (i + 1))[i] if i < len(es.get(ruta, [])) else None
            datos = set(p.get('datos', []))
            for t in p['T']:
                if t in OK_EN or any(d and d in t for d in datos): continue
                sp = ACC.search(t) or SW.search(t)
                igualES = (t in esv) and (t not in env)
                if (sp and t not in env and not any(t in e for e in env if len(t) > 3)) or igualES:
                    res['es_en_ingles'].append((t, est, ruta))
            for a in p['A']:
                v = a.split(': ', 1)[1]
                if v in OK_EN or any(d and d in v for d in datos): continue
                if (ACC.search(v) or SW.search(v)) and v not in env: res['atrib_es_en_ingles'].append((a, est, ruta))
            for m in p['faltan']: res['faltan'].append((m, est, ruta))
            if p['hs']: res['corre_de_lado'].append((p['hs'], est, ruta, (q or {}).get('hs', '')))
            qP = {(x['k'], x['por'].split(' (')[0]) for x in (q or {}).get('P', [])}
            for x in p['P']:
                if (x['k'], x['por'].split(' (')[0]) not in qP: res['cortes_solo_en'].append((x['t'], x['por'], est, ruta))
            if q:
                for k, v in p['L'].items():
                    w = q['L'].get(k)
                    if w and v['n'] > w['n']: res['mas_renglones'].append((v['t'], w['t'], w['n'], v['n'], v['h'] - w['h'], est, ruta))
                # cifras
                ne = collections.Counter(NUM.findall(' '.join(q['T']))); nn = collections.Counter(NUM.findall(' '.join(p['T'])))
                if ne != nn:
                    res['cifras_distintas'].append((dict(ne - nn), dict(nn - ne), est, ruta))
    # inglés en la pantalla en español
    for ruta, L in es.items():
        for p in L:
            datos = set(p.get('datos', []))
            for t in p['T']:
                if t in ('English',) or any(d and d in t for d in datos): continue
                if t in env and t not in esv and re.search(r'[A-Za-z]{3}', t): res['en_en_espanol'].append((t, ruta, R.get('estado')))
def uniq(L, key=lambda x: x[0]):
    seen = collections.OrderedDict()
    for x in L:
        k = key(x)
        if k not in seen: seen[k] = [x, 1]
        else: seen[k][1] += 1
    return seen
out = {}
for k, L in res.items():
    u = uniq(L, key=(lambda x: (x[0], x[1])) if k in ('cortes_solo_en', 'mas_renglones') else (lambda x: str(x[0]) + str(x[1]) if k == 'cifras_distintas' else x[0]))
    out[k] = [(v[0], v[1]) for v in u.values()]
    print('==', k, len(L), 'casos,', len(u), 'distintos')
json.dump(out, open('hallazgos.out', 'w'), ensure_ascii=False, indent=0)
