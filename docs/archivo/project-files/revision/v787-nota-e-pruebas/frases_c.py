# Desde el 16, con la nota E (G repartido por fecha), ¿alguna frase o cajita engaña? Lee la salida de toggle_v787c.py. Solo lee.
#  A · después de hacer lo que dice «Pasá ₡X», las dos cajitas (q1' y q2') quedan en ₡0 o más;
#  B · si hay «Pasá…», «Lo que te queda» es ₡0 o más y arriba dice «Lo que te queda»;
#  C · si una cajita está en rojo y no hay frase, «Lo que te queda» es negativo y arriba dice «No alcanza por»;
#  D · del 16 en adelante nunca sale «Esta quincena no alcanza…»;
#  E2 · la dirección: «Pasá» de la primera a la segunda solo si lo que la primera gastó hasta el 15 (G1, del modelo) cabe en q1 y deja X;
#       y si la primera gastó más que q1, la frase nunca pide sacar de la primera;
#  S · las cajitas en pantalla suman «Lo que te queda» (q1' + q2' = left) y G2 ≥ 0.
# Uso: python frases_c.py <toggle_nuevo.json>
import json, sys, os
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from modelo_v787c import modelo  # noqa: E402
R = json.load(open(sys.argv[1], encoding='utf-8')); cnt = Counter(); mal = defaultdict(list); ej = defaultdict(list)


def money(x):
    r = int(x + 0.5) if x >= 0 else -int(-x + 0.5)
    return '₡' + format(abs(r), ',')


def num(s):  # «−₡1,234» → -1234
    if s is None: return None
    neg = s.startswith('−') or s.startswith('-')
    v = int(''.join(ch for ch in s if ch.isdigit()) or 0)
    return -v if neg else v


for c in R['casos']:
    if 'error' in c: continue
    for lado in ('off', 'on'):
        x = c[lado]
        if not x or not x['Q'] or not x['bg']['card']: continue
        Q = x['Q']
        if Q['h'] != 2: continue
        cnt['h2_con_quincena'] += 1; p = x['pant']; tx = x['tx']; et = {'reloj': c['reloj'][:10], 'k': c['k'], 'lado': lado}
        m = modelo(c['g'], x['hoy'], x['payLast'], x['free'], Q['q1'], Q['q2'])
        q1p, q2p, left = Q['q1p'], Q['q2p'], x['left']
        c1, c2 = num(p['q1']), num(p['q2'])
        if c1 is not None and c1 + c2 != left: mal['S_cajitas_en_pantalla_no_suman_left'].append({**et, 'c1': c1, 'c2': c2, 'left': left})
        if (Q.get('G2') or 0) < 0: mal['S_G2_negativo'].append({**et, 'G2': Q['G2']})
        frase = p['qFrase']; corta = tx['pf_q_short'].split('@')[0]
        if Q['short'] is not None or (frase and frase.startswith(corta)): mal['D_sale_no_alcanza'].append(et)
        if m['G1'] > m.get('q1', Q['q1']) and Q['move'] is not None and q1p >= 0: mal['E2_la_primera_gasto_de_mas_y_se_le_pide'].append({**et, 'G1': m['G1'], 'q1': Q['q1']})
        if Q['move'] is not None:
            cnt['h2_pasa'] += 1; X = Q['move']
            n1, n2 = (q1p + X, q2p - X) if q1p < 0 else (q1p - X, q2p + X)
            if n1 < 0 or n2 < 0: mal['A_despues_de_pasar_queda_rojo'].append({**et, 'q1p': q1p, 'q2p': q2p, 'X': X})
            if left < 0 or p['eb'] != tx['mn_left_eb']: mal['B_pasa_con_no_alcanza'].append({**et, 'left': left, 'eb': p['eb']})
            if frase != tx['pp_move'].replace('@', money(X)): mal['texto_de_la_frase'].append({**et, 'frase': frase, 'X': X})
            if q1p < 0:
                cnt['h2_pasa_hacia_la_primera'] += 1
                if m['G1'] > 0: cnt['h2_pasa_hacia_la_primera_por_lo_gastado_hasta_el_15'] += 1
            else:
                cnt['h2_pasa_de_la_primera_a_la_segunda'] += 1
                if Q['q1'] - m['G1'] < X: mal['E2_pide_mas_de_lo_que_la_primera_guardo'].append({**et, 'q1': Q['q1'], 'G1': m['G1'], 'X': X})
        else:
            if (q1p < 0 or q2p < 0):
                cnt['h2_rojo_sin_frase'] += 1
                if left >= 0 or p['eb'] != tx['mn_short']: mal['C_rojo_sin_frase_y_sin_no_alcanza'].append({**et, 'q1p': q1p, 'q2p': q2p, 'left': left, 'eb': p['eb']})
            if frase: mal['frase_sin_move'].append({**et, 'frase': frase})
        if m['G1'] > 0 and m['G2'] > 0: cnt['h2_gasto_en_las_dos'] += 1
        if m['G1'] > 0 and m['previo']: cnt['h2_G1_trae_gastos_del_mes_pasado'] += 1
        if m['G1'] > Q['q1'] and len(ej['primera_gasto_de_mas']) < 3: ej['primera_gasto_de_mas'].append({**et, 'pago': c['g']['payday'], 'L': x['payLast'], 'q1': Q['q1'], 'q2': Q['q2'], 'G1': m['G1'], 'G2': m['G2'], 'q1p': q1p, 'q2p': q2p, 'move': Q['move'], 'frase': frase, 'left': left})
print(json.dumps({'cuenta': cnt, 'fallas': {k: (len(v), v[:3]) for k, v in mal.items()}, 'ejemplos': ej}, ensure_ascii=False, indent=1))
