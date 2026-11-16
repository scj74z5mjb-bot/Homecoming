# Desde el 16, ¿alguna frase de la quincena engaña? Lee la salida de toggle_v787b.py del código nuevo. Solo lee.
#  A · después de hacer lo que dice «Pasá ₡X», las dos cajitas quedan en ₡0 o más;
#  B · si hay «Pasá…», «Lo que te queda» es ₡0 o más y arriba dice «Lo que te queda»;
#  C · si una cajita está en rojo y no hay frase, «Lo que te queda» es negativo y arriba dice «No alcanza por»;
#  D · del 16 en adelante nunca sale «Esta quincena no alcanza…»;
#  E · (informativo) «Pasá» de la primera a la segunda cuando G trae gastos de antes del 16; y lo que la primera guardó de verdad (supuesto: lo de antes del 16 se pagó con la primera);
#  F · (informativo) «Pasá» hacia la primera (q1 < 0); días de pago a mitad de mes; deudas que vencen después del 15.
# Uso: python frases.py <toggle_nuevo.json>
import json, sys
from collections import Counter, defaultdict
R = json.load(open(sys.argv[1], encoding='utf-8')); cnt = Counter(); mal = defaultdict(list); ej = defaultdict(list)
IDS = {'casa', 'comida', 'pasajes', 'familia', 'gustos'}


def money(x):
    r = int(x + 0.5) if x >= 0 else -int(-x + 0.5)
    return '₡' + format(abs(r), ',')


for c in R['casos']:
    if 'error' in c: continue
    for lado in ('off', 'on'):
        x = c[lado]
        if not x or not x['Q'] or not x['bg']['card']: continue
        Q = x['Q']
        if Q['h'] != 2: continue
        cnt['h2_con_quincena'] += 1; p = x['pant']; tx = x['tx']; et = {'reloj': c['reloj'][:10], 'k': c['k'], 'lado': lado}
        q1, q2p, left, G = Q['q1'], Q['q2p'], x['left'], x['bg']['G']
        if G > 0: cnt['h2_con_G'] += 1
        frase = p['qFrase']; corta = tx['pf_q_short'].split('@')[0]
        if Q['short'] is not None or (frase and frase.startswith(corta)): mal['D_sale_no_alcanza'].append(et)
        if Q['move'] is not None:
            cnt['h2_pasa'] += 1; X = Q['move']
            n1, n2 = (q1 + X, q2p - X) if q1 < 0 else (q1 - X, q2p + X)
            if n1 < 0 or n2 < 0: mal['A_despues_de_pasar_queda_rojo'].append({**et, 'q1': q1, 'q2p': q2p, 'X': X})
            if left < 0 or p['eb'] != tx['mn_left_eb']: mal['B_pasa_con_no_alcanza'].append({**et, 'left': left, 'eb': p['eb']})
            if frase != tx['pp_move'].replace('@', money(X)): mal['texto_de_la_frase'].append({**et, 'frase': frase, 'X': X})
            if q1 < 0: cnt['F_pasa_hacia_la_primera'] += 1
            else:
                cnt['h2_pasa_de_la_primera_a_la_segunda'] += 1
                I = c['reloj'][:7] + '-16'; L = x['payLast']; hoy = x['hoy']
                antes = [g for g in (c['g']['pro'] or {}).get('g', []) if L <= g['d'] < I and g['d'] <= hoy]
                Oa = sum(g['a'] for g in antes if g['k'] == 'otros'); Sa = sum(g['a'] for g in antes if g['k'] in IDS)
                if antes and (Oa > 0 or Sa > 0):
                    cnt['E_G_trae_gastos_de_antes_del_16'] += 1
                    if X > q1 - Oa:
                        cnt['E_pide_pasar_mas_de_lo_que_la_primera_guardo'] += 1
                        if len(ej['E']) < 4: ej['E'].append({**et, 'pago': c['g']['payday'], 'L': L, 'q1': q1, 'q2': Q['q2'], 'G': G, 'q2p': q2p, 'X': X, 'Otros_antes_del_16': Oa, 'grupos_antes_del_16': Sa, 'left': left})
        else:
            if (q1 < 0 or q2p < 0):
                cnt['h2_rojo_sin_frase'] += 1
                if left >= 0 or p['eb'] != tx['mn_short']: mal['C_rojo_sin_frase_y_sin_no_alcanza'].append({**et, 'q1': q1, 'q2p': q2p, 'left': left, 'eb': p['eb']})
            if frase: mal['frase_sin_move'].append({**et, 'frase': frase})
        pd = c['g']['payday']; cnt['h2_pago_%s' % ('mitad (15, 16, 24)' if pd in (15, 16, 24) else 'otro (1, 30, 31)')] += 1
        if any(d['due'] >= 16 for d in c['g']['debts']): cnt['h2_con_deuda_que_vence_despues_del_15'] += 1
        if G == 0: cnt['h2_G_cero'] += 1
print(json.dumps({'cuenta': cnt, 'fallas': {k: (len(v), v[:3]) for k, v in mal.items()}, 'ejemplos_E': ej['E']}, ensure_ascii=False, indent=1))
