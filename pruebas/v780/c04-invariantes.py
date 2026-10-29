"""c04-invariantes · 6u.6 «Invariantes», sobre estados al azar con tarjeta (semilla 781; solo los que el modelo dice que tienen grupos buenos):

  1. X = Σ r_i  (en bgState(), en el modelo y en la pantalla: el número grande es la suma de lo que dicen las cinco cajitas)
  2. ess = M cuando hay grupos  (S.essentials y monthParts().ess son la suma de los montos; no hay dos números de lo básico)
  3. «Lo que te queda» baja exactamente lo que sube G  (se agrega un gasto en «Otros» y otro en un grupo ya pasado: la resta en pantalla es la suba de G)
  4. al empezar el período todo vuelve al monto  (hoy = día de pago y solo gastos de antes: X = M, r_i = a_i, G = 0, sin fila de «Otros»)
  5. el día de pago no trae nada del período anterior  (agregar gastos de ayer, grandes, no cambia nada el día de pago)
  6. un gasto con la fecha del día de pago cuenta; el de un día antes no (B4, L ≤ d)
Con la v7.70.4 falla: «bgState no existe».
"""
import os, sys, datetime, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v780 import *  # noqa: E402,F401,F403
from _rev780 import aplicar_estado  # noqa: E402
from _azar780 import lote  # noqa: E402


def signed(q):
    """«Lo que te queda» de la pantalla con signo: «No alcanza por X» es −X."""
    return None if not q else (int(q['big'].replace('₡', '').replace('$', '').replace(',', '')) * (1 if q['eb'] and 'alcanza' not in q['eb'].lower() and 'short' not in q['eb'].lower() else -1))


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(est=est_base(grp=grp_de(MAQUETA_A)), arriba=False)
    D = await diccionario(pg)
    if not await requiere(pg, R, ('bgState',)):
        R['errores'] = errs
        return R
    malos = {k: [] for k in ('1_X_suma_r', '1b_X_suma_r_en_pantalla', '2_ess_es_M', '3_queda_baja_lo_que_sube_G', '4_vuelve_al_monto', '5_dia_de_pago_limpio', '6_borde_de_L')}
    n = 0
    for i, (est, reloj, hoy) in enumerate(lote(781, 420)):
        await aplicar_estado(pg, est, reloj)
        mp = await partes(pg)
        m = modelo(est, hoy, mp)
        if not m['ok'] or m['cur'] != '₡':
            continue
        n += 1
        et = f'[#{i} {reloj[:10]} pago {est["payday"]}] '
        bs = await pg.evaluate("()=>bgState()")
        s_r = sum(x['r'] for x in bs['grp'])
        if not (bs['X'] == s_r == m['X'] == sum(m['r'].values())):
            malos['1_X_suma_r'].append(f"{et}X {bs['X']} Σr {s_r} modelo {m['X']}")
        if n % 3 == 0:
            rd = await leer(pg, D, est['lang'])
            if rd['card']:
                # lo que dice cada cajita (su primer monto es r_i; con a_i = 0 solo hay monto si gastó: «−s», que también es su r_i)
                rs = sum(a_num(tokens(c['texto'])[0]) for c in rd['card']['cajas'] if tokens(c['texto']))
                if a_num(rd['card']['big']) != rs:
                    malos['1b_X_suma_r_en_pantalla'].append(f"{et}grande {rd['card']['big']} ≠ Σ cajitas {rs}")
        ess_app = await pg.evaluate("()=>[S.essentials, monthParts().ess]")
        if not (ess_app[0] == ess_app[1] == bs['M'] == sum(x['a'] for x in est['pro']['grp'])):
            malos['2_ess_es_M'].append(f"{et}essentials {ess_app} M {bs['M']}")
        # 3. agregar un gasto en «Otros» y otro de un grupo que ya se pasó (o que se pasa): la resta es la suba de G
        rd0 = await leer(pg, D, est['lang'])
        q0 = signed(rd0['queda']) if rd0['queda'] else None
        e2 = json.loads(json.dumps(est))
        L = periodo(hoy, est['payday'])[0]
        dia = max(L, hoy).isoformat()
        extra = [gasto(9001, dia, 123400, OTROS), gasto(9002, dia, m['M'] + 777, 'casa')]
        e2['pro']['g'] = est['pro']['g'] + extra
        await aplicar_estado(pg, e2, reloj)
        bs2 = await pg.evaluate("()=>bgState()")
        rd2 = await leer(pg, D, est['lang'])
        q2 = signed(rd2['queda']) if rd2['queda'] else None
        dG = bs2['G'] - bs['G']
        if q0 is None or q2 is None or (q0 - q2) != dG or dG <= 0:
            malos['3_queda_baja_lo_que_sube_G'].append(f"{et}queda {q0}→{q2} y G {bs['G']}→{bs2['G']}")
        # 4. al empezar el período todo vuelve al monto: hoy = día de pago y solo gastos de antes
        L = periodo(hoy, est['payday'])[0]
        e4 = json.loads(json.dumps(est))
        e4['pro']['g'] = [dict(x, d=(L - datetime.timedelta(days=1 + (j % 20))).isoformat()) for j, x in enumerate(est['pro']['g'])] + [gasto(9003, (L - datetime.timedelta(days=1)).isoformat(), 987654, OTROS)]
        await aplicar_estado(pg, e4, f'{L.isoformat()}T10:00:00-06:00')
        b4 = await pg.evaluate("()=>bgState()")
        if not (b4['ok'] and b4['X'] == b4['M'] and b4['G'] == 0 and b4['Sg'] == 0 and b4['O'] == 0 and all(x['r'] == x['a'] and x['s'] == 0 for x in b4['grp'])):
            malos['4_vuelve_al_monto'].append(f"{et}en {L}: {json.dumps({k: b4[k] for k in ('ok', 'M', 'X', 'Sg', 'O', 'G')})}")
        # 5. el día de pago: los mismos gastos de hoy con o sin gastos grandes de ayer dan lo mismo
        e5a = json.loads(json.dumps(est)); e5b = json.loads(json.dumps(est))
        e5a['pro']['g'] = [dict(x, d=L.isoformat()) for x in est['pro']['g'][:6]]
        e5b['pro']['g'] = e5a['pro']['g'] + [gasto(9004, (L - datetime.timedelta(days=1)).isoformat(), 5000000, 'casa'), gasto(9005, (L - datetime.timedelta(days=2)).isoformat(), 777777, OTROS)]
        await aplicar_estado(pg, e5a, f'{L.isoformat()}T10:00:00-06:00')
        a5 = await pg.evaluate("()=>bgState()")
        await aplicar_estado(pg, e5b, f'{L.isoformat()}T10:00:00-06:00')
        b5 = await pg.evaluate("()=>bgState()")
        if a5 != b5 or not a5['ok']:
            malos['5_dia_de_pago_limpio'].append(f"{et}en {L}: con ayer {json.dumps({k: b5[k] for k in ('X', 'Sg', 'O', 'G')})} sin ayer {json.dumps({k: a5[k] for k in ('X', 'Sg', 'O', 'G')})}")
        # 6. el borde: el gasto del día de pago cuenta, el de ayer no
        e6 = json.loads(json.dumps(est))
        e6['pro']['g'] = [gasto(9006, L.isoformat(), 4000, 'comida'), gasto(9007, (L - datetime.timedelta(days=1)).isoformat(), 90000, 'comida')]
        await aplicar_estado(pg, e6, f'{L.isoformat()}T10:00:00-06:00')
        b6 = await pg.evaluate("()=>bgState()")
        if not (b6['Sg'] == 4000 and b6['X'] == b6['M'] - 4000):
            malos['6_borde_de_L'].append(f"{et}en {L}: Sg {b6['Sg']} (esperado 4000)")
        if n >= 90:
            break
    R['info_estados_con_grupos'] = n
    R['ok_hubo_estados_suficientes'] = n >= 60
    for k, lst in malos.items():
        R[f'ok_inv_{k}'] = not lst
        if lst:
            R[f'info_inv_{k}_n'] = len(lst)
            R[f'info_inv_{k}_primeras'] = lst[:3]
    R['errores'] = errs
    await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('c04-invariantes', caso)
