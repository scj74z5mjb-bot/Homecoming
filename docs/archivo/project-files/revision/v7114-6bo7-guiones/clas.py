"""Clasifica la salida de adel.py por hallazgo. Uso: python3 clas.py salida.jsonl [...]
interno: m, sh, cal, payoff y f5 (F5 A) iguales antes y después del adelanto (regla 9)
K1: en modo cubierto o con pago de la bienvenida asignado, una fecha por deuda o «te ahorrás» cambia el día del adelanto y vuelve el día 1 (rebote)
K2a: «faltan N» de las cuotas baja el día del adelanto; K2b: «La próxima termina en …» de las cuotas rebota
K3: el día del adelanto aparece una fila de este mes sin pagar que antes no estaba
cero: el adelanto deja una deuda en ₡0 (cambia el texto del plan ese mismo día; no rebota)"""
import json, re, sys, collections

def lin(F, t):
    return (F['tabs'].get(t) or '').split('\n')

def tras(F, t, clave):
    L = lin(F, t)
    return [L[k + 1] if k + 1 < len(L) else None for k, x in enumerate(L) if clave in x]

def fechas(F):
    # «Se va primero» de Hoy y la lista de Progreso (cada «en N meses» seguido del mes corto)
    return tras(F, 'today', 'Se va primero') + [x for x in lin(F, 'progress') if re.match(r'^(ene|feb|mar|abr|may|jun|jul|ago|sept?|oct|nov|dic)\. 20\d\d$', x)]

C = collections.Counter(); ej = collections.defaultdict(list)
for f in sys.argv[1:]:
    for l in open(f):
        r = json.loads(l)
        if 'F1' not in r:
            C['excepcion'] += 1; continue
        if not r['adel']:
            C['sin_adelanto'] += 1; continue
        C['con_adelanto'] += 1
        F1, F2, FA, FB = r['F1'], r['F2'], r['FA'], r['FB']
        cub = F1['mode'] == 'covered' or 'onb0' in [x[0] for x in F1['rows']] or r['id'] == 'att'
        if cub: C['cubierto_o_asignado'] += 1
        k = [x for x in ('m', 'sh', 'cal', 'payoff', 'f5') if F1[x] != F2[x]]
        if k: C['interno_distinto'] += 1; ej['interno'].append((r['id'], k))
        cero = any(b <= .005 for _, b in F2['bal']) and not any(b <= .005 for _, b in F1['bal'])
        if cero: C['cero'] += 1
        a1, a2, aA = tras(F1, 'progress', 'te ahorrás'), tras(F2, 'progress', 'te ahorrás'), tras(FA, 'progress', 'te ahorrás')
        f1, f2, fA = fechas(F1), fechas(F2), fechas(FA)
        if a1 != a2:
            C['K1_ahorras_cambia'] += 1; ej['K1_ahorras'].append((r['id'], F1['mode'], a1, a2, aA))
        if f1 != f2 and not cero:
            C['K1_fechas_cambian'] += 1
            if f1 == fA: C['K1_fechas_rebotan'] += 1
            ej['K1_fechas'].append((r['id'], F1['mode'], f1, f2, fA))
        c1 = [x for x in lin(F1, 'debts') if re.search(r'al mes · faltan \d+', x)]; c2 = [x for x in lin(F2, 'debts') if re.search(r'al mes · faltan \d+', x)]
        if c1 != c2: C['K2a_faltan_baja'] += 1; ej['K2a'].append((r['id'], c1[:1], c2[:1]))
        g1, g2, gA = [[x for x in lin(F, 'debts') if 'La próxima termina en' in x] for F in (F1, F2, FA)]
        if g1 != g2:
            C['K2b_grupo_cambia'] += 1
            if g1 == gA: C['K2b_grupo_rebota'] += 1
            ej['K2b'].append((r['id'], g1, g2, gA))
        n1 = [x for x in F1['rows'] if not x[2]]; n2 = [x for x in F2['rows'] if not x[2]]
        if len(n2) > len(n1): C['K3_fila_sin_pagar_aparece'] += 1; ej['K3'].append((r['id'], F1['mode'], n1, n2))
print(json.dumps(C, ensure_ascii=False))
for k, L in ej.items():
    print('==', k, len(L))
    for x in L[:8]:
        print('  ', json.dumps(x, ensure_ascii=False)[:400])
