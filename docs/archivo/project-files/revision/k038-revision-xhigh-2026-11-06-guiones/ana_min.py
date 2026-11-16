"""Aparte: una fila «Por pagar» (sin pagos) con menos que la cuota o el mínimo exacto del banco, con un pago al mes que alcanza para todos los mínimos redondeados hacia arriba."""
import json, sys, math, re, collections
AMT = re.compile(r'₡\s*([\d,]+)')
n = collections.Counter(); ex = []
for line in open(sys.argv[1], encoding='utf-8'):
    r = json.loads(line)
    if 'genErr' in r or 'err' in r['base']: continue
    st = json.loads(r['st']); V = r['base']; M = V.get('month')
    if not M: continue
    live = [d for d in st['debts'] if d['balance'] > .005]
    if not live: continue
    need = sum(math.ceil(d['min'] - .005) for d in live)
    if st['budget'] + 1e-9 < need: continue
    n['estados'] += 1
    hit = False
    for row in M['rows']:
        if row['done'] or row['sm'] != V['lab']['toPay']: continue
        d = next((x for x in st['debts'] if x['id'] == row['id']), None)
        if not d or d['balance'] < 3 * d['min']: continue
        a = int(AMT.search(row['amt']).group(1).replace(',', ''))
        n['filas'] += 1
        if a < d['min'] - .005:
            n['filas_bajo_min'] += 1; hit = True
            if len(ex) < 5: ex.append({'i': r['i'], 'hoy': r['hoy'], 'fam': r['fam'], 'fila': row['name'], 'muestra': a, 'min': d['min'], 'budget': st['budget'], 'mins': [x['min'] for x in live]})
    if hit: n['estados_con_fila_bajo_min_' + r['fam']] += 1
    n['estados_' + r['fam']] += 1
print(json.dumps(n)); print(json.dumps(ex, ensure_ascii=False, indent=1))
