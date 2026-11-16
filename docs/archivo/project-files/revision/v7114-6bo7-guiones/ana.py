"""Lee la salida de adel.py y revisa la regla 9 (F1 = F2 en «Terminás», meses y fechas de fin) y la regla 8 (FA = FB, menos fechas, mes y logros sorpresa).
Uso: python3 ana.py salida.jsonl [-v]"""
import json, sys, re, difflib, collections
V = '-v' in sys.argv
R9 = re.compile(r'\bmes(es)?\b|Termin|termin|\b(ene|feb|mar|abr|may|jun|jul|ago|sept?|oct|nov|dic)\.? (de )?20\d\d|\b(enero|febrero|marzo|abril|mayo|junio|julio|agosto|setiembre|octubre|noviembre|diciembre)( de)? 20\d\d', re.I)
OK8 = re.compile(r'^pagado el \d+$|^\d+ de 26$|^Un consejo(, ya que hay espacio)?$')  # el rótulo del consejo depende de justPaid (pagar en la misma sesión), no del estado
HRS = re.compile(r' h para | h menos')
CUO = re.compile(r'al mes · faltan \d+')
SORP = {'s_early', 's_double', 's_dec'}

def lineas(f, t):
    x = (f['tabs'] or {}).get(t) or ''
    return x.split('\n')

def dif(a, b):
    return [l for l in difflib.unified_diff(a, b, lineterm='', n=0) if l[:1] in '+-' and l[:3] not in ('+++', '---')]

C = collections.Counter(); malos = collections.defaultdict(list)
for l in open(sys.argv[1]):
    r = json.loads(l)
    C['estados'] += 1
    if 'excepcion' in r:
        C['excepcion'] += 1; malos['excepcion'].append((r['id'], r['excepcion'][:160])); continue
    if r['err']:
        C['con_errores_de_consola'] += 1; malos['consola'].append((r['id'], r['err'][:2]))
    F1, F2, FA, FB = r['F1'], r['F2'], r['FA'], r['FB']
    n_adel = len(r['adel'])
    C['adelantos'] += n_adel
    if n_adel == 0:
        C['sin_adelanto'] += 1; continue
    C['con_adelanto'] += 1
    if any(F1['f5']): C['con_F5A'] += 1
    if F1['mode'] != 'none': C['modo_' + F1['mode']] += 1
    if any(b <= .005 for _, b in F2['bal']) and not any(b <= .005 for _, b in F1['bal']): C['adelanto_deja_en_cero'] += 1
    if any(a[3] for a in r['adel']): C['pregunta_pagaste_todo_en_adelanto'] += 1
    # regla 9
    k9 = [k for k in ('m', 'sh', 'cal', 'payoff', 'f5') if F1[k] != F2[k]]
    t9 = []
    for t in F1['tabs']:
        a = [x for x in lineas(F1, t) if R9.search(x) and not HRS.search(x)]; b = [x for x in lineas(F2, t) if R9.search(x) and not HRS.search(x)]
        if a != b: t9.append((t, dif(a, b)[:6]))
    if not k9 and t9 and all(CUO.search(x) for _, d in t9 for x in d):
        C['R9_solo_cuotas_faltan_n'] += 1; malos['R9_cuotas'].append((r['id'], t9[:2]))
    elif k9 or t9:
        C['R9_falla'] += 1; malos['R9'].append((r['id'], {k: (F1[k], F2[k]) for k in k9 if k != 'payoff'}, 'payoff' in k9, t9[:3], F1['f5'], F1['mode']))
    else:
        C['R9_igual'] += 1
    # regla 8: solo si todas las filas del mes de hoy quedaron pagadas antes del adelanto (condición c) y no hubo pregunta
    todo = all(x[2] for x in F1['rows'])
    if not todo:
        C['R8_no_aplica_fila_sin_pagar'] += 1; continue
    k8 = []
    for k in ('m', 'sh', 'cal', 'payoff', 'rows', 'streak'):
        if FA[k] != FB[k]: k8.append(k)
    if any(abs(a[1] - b[1]) > .005 for a, b in zip(FA['bal'], FB['bal'])): k8.append('bal')
    ea = set(FA['earned']) - SORP; eb = set(FB['earned']) - SORP
    if ea != eb: k8.append('earned')
    t8 = []
    for t in FA['tabs']:
        d = [x for x in dif(lineas(FA, t), lineas(FB, t)) if not OK8.match(x[1:].strip())]
        if d: t8.append((t, d[:8]))
    if k8 or t8:
        C['R8_falla'] += 1; malos['R8'].append((r['id'], {k: (FA.get(k), FB.get(k)) for k in k8 if k not in ('payoff',)}, t8[:3], r['adel'], r['pagB']))
    else:
        C['R8_igual'] += 1
print(json.dumps(C, ensure_ascii=False))
for k, L in malos.items():
    print(f'== {k}: {len(L)}')
    for x in L[: (40 if V else 6)]:
        print('  ', json.dumps(x, ensure_ascii=False)[:900])
