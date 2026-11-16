# Lee la salida de toggle_v787.py y cuenta: (1) diferencias con el PRO prendido y apagado; (2) diferencias con el modelo (modelo_v787.py),
# en funciones, en Tu plata, en Hoy y en la hoja de la quincena; (3) «Lo que te queda» contra la suma de las dos cajitas; (4) estados sin S.pro. Solo lee.
# Uso: python compara_v787.py <salida.json>
import json, os, sys
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from modelo_v787b import modelo  # noqa: E402

R = json.load(open(sys.argv[1], encoding='utf-8'))
cnt = Counter(); dif = defaultdict(list); mod = defaultdict(list); cuadra = []; sinpro = defaultdict(list)


def money(x):
    r = int(x + 0.5) if x >= 0 else -int(-x + 0.5)
    return '₡' + format(abs(r), ',')


def signed(x):
    return ('−' if x < 0 else '') + money(abs(x))


def chk(nombre, a, b, c):
    if a != b: mod[nombre].append({'reloj': c['reloj'][:10], 'k': c['k'], 'app': a, 'modelo': b})


SALTA = {'tarjeta', 'tBig', 'tAll'}   # con grupos válidos la tarjeta se ve por grupos: es lo único que cambia (6ad.2)
for c in R['casos']:
    if 'error' in c:
        cnt['error'] += 1; dif['error'].append(c['error']); continue
    cnt['casos'] += 1; v = c['g']['variant']; cnt['variante_' + v] += 1
    off, on = c['off'], c['on']
    lados = [('apagado', off)] + ([('prendido', on)] if on else [])
    if on:
        cnt['grupos_validos_con_pro' if on['bg']['ok'] else 'sin_grupos_validos'] += 1
        pares = [('free', off['free'], on['free']), ('left', off['left'], on['left']), ('dia', off['dia'], on['dia']), ('G', off['bg']['G'], on['bg']['G']),
                 ('Q', off['Q'], on['Q']), ('hoja', off.get('hoja'), on.get('hoja'))] + [('pant.' + k, off['pant'][k], on['pant'][k]) for k in off['pant'] if k not in SALTA]
        for nombre, a, b in pares:
            if a != b: dif[nombre].append({'reloj': c['reloj'][:10], 'k': c['k'], 'ok_con_pro': on['bg']['ok'], 'apagado': a, 'prendido': b})
    for lado, x in lados:
        Q = x['Q']
        m = modelo(c['g'], x['hoy'], x['payLast'], x['free'], Q['q1'] if Q else None, Q['q2'] if Q else None)
        chk('card_' + lado, x['bg']['card'], m['card'], c); chk('G_' + lado, x['bg']['G'], m['G'], c); chk('left_' + lado, x['left'], m['left'], c)
        chk('X_' + lado, x['bg']['X'], m['X'], c); chk('quin_existe_' + lado, Q is not None, m['quin'], c)
        if Q is not None and m['quin']:
            for k in ('Gh', 'qhp', 'q1p', 'q2p', 'move', 'short'): chk(k + '_' + lado, Q[k], m[k], c)
        p = x['pant']
        chk('mano_' + lado, p['mano'], m['card'], c)
        if m['card'] and p['total'] is not None:
            chk('filaG_' + lado, p['filaG'], ('−' + money(m['G'])) if m['G'] > 0 else None, c)
            chk('filaGNombre_' + lado, p['filaGNombre'], x['tx'][m['nombre']] if m['nombre'] else None, c)
        if m['card'] and Q is not None and m['quin']:
            fr = (x['tx']['pp_move'].replace('@', money(m['move'])) if m['move'] is not None else x['tx']['pf_q_short'].replace('@', money(m['short'])) if m['short'] is not None else None)
            chk('fraseEnPantalla_' + lado, p['qFrase'], fr, c)
        if m['card'] and Q is not None:
            chk('cajita1_' + lado, p['q1'], signed(m['q1p']), c); chk('cajita2_' + lado, p['q2'], signed(m['q2p']), c)
        if m['card'] and not x['bg']['ok']:
            chk('tarjetaNumero_' + lado, p['tBig'], signed(m['X']), c)
            chk('loQueAnotaste_' + lado, p['tAll'], money(m['Sg'] + m['O']) if m['Sg'] + m['O'] > 0 else None, c)
        if Q is not None and x.get('hoja'):
            caja = x['hoja']['b1' if Q['h'] == 1 else 'b2']; fila = [r for r in caja if r[0] in x['tx'].values() and r[0] != x['tx']['pp_rest']]
            esperado = [[x['tx'][m['nombre']], '−' + money(m['G'])]] if m['G'] > 0 else []
            chk('hojaFilaG_' + lado, fila, esperado, c)
            queda = [r[1] for r in caja if r[0] == x['tx']['pp_rest']]
            chk('hojaQueda_' + lado, queda, [signed(m['qhp'])], c)
        if Q is not None and m['card']:
            cnt['con_quincena_y_tarjeta_' + lado] += 1
            if Q['q1p'] + Q['q2p'] != x['left']: cuadra.append({'lado': lado, 'reloj': c['reloj'][:10], 'k': c['k'], 'left': x['left'], 'suma': Q['q1p'] + Q['q2p']})
    if v != 'normal':
        if off['bg']['G'] != 0 or off['left'] != off['free'] or off['Q'] is not None: sinpro['cuenta'].append((c['reloj'][:10], c['k'], off['bg'], off['Q']))
        if not off.get('sal', {}).get('ask'): sinpro['sin_pregunta_quincena'].append((c['reloj'][:10], c['k'], off.get('sal')))
        cnt['sinpro_' + v + '_S.pro_despues_' + off['proDespues']] += 1
        cnt['sinpro_' + v + '_S.pro_antes_' + off['proAntes']] += 1

out = {'app': R['app'], 'errores_consola': R['errores'][:5], 'n_errores_consola': len(R['errores']), 'cuenta': cnt,
       'prendido_vs_apagado': {k: (len(v), v[:3]) for k, v in dif.items()},
       'contra_el_modelo': {k: (len(v), v[:3]) for k, v in mod.items()},
       'quincena_no_cuadra': (len(cuadra), cuadra[:5]),
       'sin_S.pro': {k: (len(v), v[:3]) for k, v in sinpro.items()}}
print(json.dumps(out, ensure_ascii=False, indent=1, default=str))
