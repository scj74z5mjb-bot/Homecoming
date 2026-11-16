# Lee la salida de toggle.py y cuenta: (1) diferencias con el PRO prendido y apagado; (2) diferencias con el modelo de 6ad.2;
# (3) «Lo que te queda» contra la suma de las dos cajitas de la quincena. Solo lee.
# Uso: python compara_6ad.py <salida.json>
import json, sys
from collections import Counter, defaultdict

R = json.load(open(sys.argv[1], encoding='utf-8'))
cnt = Counter(); dif = defaultdict(list); mod = defaultdict(list); cuadra = defaultdict(list)


def money(x):
    r = int(x + 0.5) if x >= 0 else -int(-x + 0.5)
    return '₡' + format(abs(r), ',')


for c in R['casos']:
    if 'error' in c:
        cnt['error'] += 1; dif['error'].append(c['error']); continue
    cnt['casos'] += 1
    off, on, m = c['off'], c['on'], c['modelo']
    ok_on = on['bg']['ok']
    cnt['grupos_validos_con_pro' if ok_on else 'sin_grupos_validos'] += 1
    # (1) prendido contra apagado
    pares = [('free', off['free'], on['free']), ('left', off['left'], on['left']), ('dia', off['dia'], on['dia']), ('G', off['bg']['G'], on['bg']['G']),
             ('Q', off['Q'], on['Q'])] + [('pant.' + k, off['pant'][k], on['pant'][k]) for k in off['pant'] if k != 'tarjeta']
    for nombre, a, b in pares:
        if a != b:
            dif[nombre].append({'reloj': c['reloj'][:10], 'k': c['k'], 'ok_con_pro': ok_on, 'apagado': a, 'prendido': b})
    # (2) contra el modelo, en los dos lados
    for lado, x in (('apagado', off), ('prendido', on)):
        if x['bg']['G'] != m['G']:
            mod['G_' + lado].append((c['reloj'][:10], c['k'], x['bg']['G'], m['G']))
        if x['left'] != m['left']:
            mod['left_' + lado].append((c['reloj'][:10], c['k'], x['left'], m['left']))
        if (x['Q'] is not None) != m['quin']:
            mod['quin_existe_' + lado].append((c['reloj'][:10], c['k'], x['Q'] is not None, m['quin']))
        elif x['Q'] is not None:
            if x['Q']['Gh'] != m['Gh']:
                mod['Gh_' + lado].append((c['reloj'][:10], c['k'], x['Q']['Gh'], m['Gh']))
            if x['Q']['qhp'] != x['Q']['qh'] - m['Gh']:
                mod['qhp_' + lado].append((c['reloj'][:10], c['k']))
        filaG = x['pant']['filaG']
        if m['G'] > 0 and x['pant']['total'] is not None and filaG != '−' + money(m['G']):
            mod['filaG_' + lado].append((c['reloj'][:10], c['k'], filaG, m['G']))
    # (3) ¿cuadran «Lo que te queda» y las dos cajitas de la quincena? (con tarjeta y quincena)
    Q = off['Q']
    if Q is not None and m['card']:
        cnt['con_quincena_y_tarjeta'] += 1
        s = Q['q1p'] + Q['q2p']
        if s != off['left']:
            fuera = m['G'] - m['Gh']
            por = 'gastos del período fuera de la quincena de hoy' if (m['O'] != m['Oh']) else 'el tope: lo básico entero contra la mitad'
            cuadra[por].append({'reloj': c['reloj'][:10], 'k': c['k'], 'payday': c['g']['payday'], 'L': off['payLast'], 'I': Q['I'], 'left': off['left'], 'q1p+q2p': s,
                                'G': m['G'], 'Gh': m['Gh'], 'Sg': m['Sg'], 'M': m['M'], 'Sgh': m['Sgh'], 'eh': m['eh'], 'O': m['O'], 'Oh': m['Oh'], 'dif': off['left'] - s})

out = {'app': R['app'], 'errores_consola': R['errores'][:5], 'cuenta': cnt,
       'prendido_vs_apagado': {k: (len(v), v[:3]) for k, v in dif.items()},
       'contra_el_modelo': {k: (len(v), v[:3]) for k, v in mod.items()},
       'quincena_no_cuadra': {k: (len(v), v[:3]) for k, v in cuadra.items()}}
print(json.dumps(out, ensure_ascii=False, indent=1, default=str))
