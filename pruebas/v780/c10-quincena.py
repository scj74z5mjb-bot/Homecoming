"""c10-quincena · 6u.2 B9 (con 6q.3 N6 a N10): la quincena de hoy con las cajitas por grupo.

  6ad (v7.87, «anotar gratis»), puesta al día a propósito:
    · 6ad.2 (DECIDIDO, Wilmer 1 nov 00:17:46Z): la cajita de hoy resta el mismo G que «Lo que te queda» (qh' = qh − G, G del período de B4 con
      L ≤ d ≤ hoy), no Gh desde el 1 o el 16; reemplaza la resta de Gh de B9 y la regla de N7. Así q1' + q2' = free − G siempre (se comprueba).
      En B0 (y con el PRO apagado) G es el de 6ad.2, ya no 0 (B1d).
    · 6ad.1 y 6ad.4 (1 A): la quincena es gratis; con el PRO apagado las cajitas salen igual.
    · 6ad.3: en la hoja, la fila de lo gastado muestra G y solo si G > 0.
    · 6ad.2 «La frase de la quincena desde el 16» (Wilmer, 1 nov): desde el 16 «Pasá» sale de las cajitas y «Esta quincena no alcanza…» no sale nunca;
      del 1 al 15 igual. Donde abajo se dice «tanto que no hay de dónde pasar» o «Esta quincena no alcanza» hoy 16 en adelante, ya no vale (el modelo es el de _v780.quincena).
    · 6ad.2 nota E (Wilmer, 1 nov 11:16:56Z, «Arreglalo ok»): desde el 16 G se reparte por la fecha de cada gasto: G1 (de L al 15) la primera y G2 (el resto) la
      segunda; q1' = q1 − G1, q2' = q2 − G2 y la frase es «Pasá» con q1' y q2' (regla de N9). La hoja trae en cada quincena su fila de G solo si es > 0.
      Del 1 al 15, G1 = G y G2 = 0 (lo de siempre). Los casos a mano (E1 a E3) tienen los números escritos desde el spec.
  Lo de abajo es lo de la v7.80; donde dice Gh, léase G.

  B9: Gh = máx(0, Sgh − eh) + Oh, con todo lo anotado desde el 1 o el 16 (Sgh = lo de los cinco grupos, Oh = lo de «Otros»); en B0 y B1b Gh = 0 (B1d).
  Las cajitas «Primera» y «Segunda» salen de q1 y q2 del plan (N6) y NO restan dos veces: la de hoy dice qh − Gh y la otra su q del plan; q1 + q2 = free.
  Aquí no hay deudas ni pagos del mes: dA = dB = 0 (N6 con deudas lo cubre la v7.70). Se prueba con el modelo de _v780.quincena().

  fijos      el plan de la pregunta N2 (₡1,000,000; ₡700,000 del 1 al 15; lo básico ₡400,000; ahorro ₡200,000) hoy el 20 sin gastos, el 10 con Gustitos, el 10 con
             tanto que no hay de dónde pasar («Esta quincena no alcanza por…»); el 16 con «Otros»; gastos del 1 al 15 que no cuentan el 20; la cuenta desde el 16
             aunque el 16 sea antes del día de pago; B0 (Gh = 0); mitad de mes en el 15 y el 16; dólares
  azar       120 estados al azar (semilla 781) con la quincena prendida: monto de la primera quincena, lo básico, el ahorro, gastos del año, el día de pago, hoy y
             los gastos (de antes, de dentro y de después), con grupos buenos y sin ellos
  hoja       la hoja «Por quincena» (N8) dice lo mismo que las cajitas: Entra − Sale − Lo gastado = Queda = la cajita, y la frase de abajo es la misma
  sin_cajitas la quincena apagada, a ≥ inc, a = 0: no hay cajitas
Con la v7.70.4 falla: «bgState no existe».
"""
import os, sys, random, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v780 import *  # noqa: E402,F401,F403
from _rev780 import aplicar_estado  # noqa: E402
from _ui780 import hoja, cerrar_todo  # noqa: E402

G400 = {'casa': 160000, 'comida': 100000, 'pasajes': 60000, 'familia': 40000, 'gustos': 40000}   # Σ = 400,000


def qest(inc=1000000, a=700000, grp=G400, ess=None, fund=200000, gastos=(), payday=30, yearly=(), cur='₡', lang='es', on=True):
    e = est_base(grp=(grp_de(grp) if grp else None), gastos=list(gastos), q={'on': True, 'a': a}, salary=inc,
                 essentials=(sum(grp.values()) if (grp and ess is None) else (ess if ess is not None else 400000)), payday=payday, fund={'balance': 0, 'monthly': fund},
                 cur=cur, lang=lang)
    e['pro']['on'] = on
    if yearly:
        e['yearly'] = list(yearly)
    return e


def cmp_quin(dif, est, hoy, mp, m, rd, D, lang, e):
    """Compara las cajitas, la frase y los invariantes con el modelo."""
    cur = est.get('cur', '₡')
    Q = quincena(est, hoy, mp, m)
    q = rd['quin']
    if Q is None:
        dif.verifica('cajitas', q is None, lambda: f'{e}hay cajitas de quincena y el modelo dice que no: {q}')
        return None
    if q is None:
        dif.mal('cajitas', f'{e}no hay cajita de quincena (#pfQNow) ni hoja con las dos y el modelo dice que sí')
        return Q
    # v7.95 · spec 6an: afuera hay UNA cajita, la de hoy (rótulo, número igual a la caja de hoy de la hoja, «te falta» / «te queda»), y ya no hay frase debajo; las dos quincenas se leen en la hoja
    ah = q.get('ahora') or {}
    hoy_n = a_num(q['q1']) if Q['h'] == 1 else a_num(q['q2'])
    dif.verifica('cajitas', ah.get('eb') == tx(D, lang, 'pf_qn1' if Q['h'] == 1 else 'pf_qn2'), lambda: f"{e}la cajita de hoy dice {ah.get('eb')!r} (h={Q['h']})")
    # v7.95 · spec 6an.4.1 (Wilmer, 3 nov 14:29:15Z, «A · Arrastra lo que faltó»): del 16 en adelante la cajita es q2' + mín(0, q1'); la caja de hoy de la hoja sigue en q2'
    # v7.97 · spec 6an.5: del 1 al 15 también es q1' + mín(0, q2') (antes q1'); la caja de hoy de la hoja sigue en q1'
    # v7.113 · spec 6bl.1 (Wilmer eligió «L», 10 nov 02:20:17Z): del 16 al fin de mes la cajita es «Lo que te queda» de Tu plata (= q1' + q2'; la caja de hoy de la hoja no cambia);
    # del 1 al 15 sigue q1' + mín(0, q2') (6an.5)
    caj = Q['q1p'] + min(0, Q['q2p']) if Q['h'] == 1 else m['queda']
    dif.verifica('cajitas', a_num(ah.get('num')) == caj and hoy_n == (Q['q1p'] if Q['h'] == 1 else Q['q2p']), lambda: f"{e}la cajita de hoy dice {ah.get('num')} y el modelo {sg(caj, cur)} (caja de hoy de la hoja {hoy_n}, modelo {sg(Q['qhp'], cur)})")
    dif.verifica('cajitas', ah.get('sub') == tx(D, lang, 'pf_q_falta' if caj < 0 else 'pf_q_queda'), lambda: f"{e}la cajita de hoy dice {ah.get('sub')!r} con {caj}")
    dif.verifica('frase', q.get('fraseFuera') is False, f'{e}sigue la frase debajo de la cajita (#pfQPh)')
    dif.verifica('cajitas', a_num(q['q1']) == Q['q1p'], lambda: f"{e}Primera dice {q['q1']} y el modelo {sg(Q['q1p'], cur)} (h={Q['h']}, Gh={Q['Gh']}, q1={Q['q1']})")
    dif.verifica('cajitas', a_num(q['q2']) == Q['q2p'], lambda: f"{e}Segunda dice {q['q2']} y el modelo {sg(Q['q2p'], cur)} (h={Q['h']}, Gh={Q['Gh']}, q2={Q['q2']})")
    dif.verifica('invariante', Q['q1'] + Q['q2'] == mp['inc'] - mp['ess'] - mp['debt'] - mp['fund'] - mp['yr'], lambda: f"{e}q1 + q2 del plan no suma lo que te queda")
    # 6ad.2 (decidido 1 nov 00:17:46Z) y 6ad.8: «las dos cajitas suman siempre «Lo que te queda» (±₡0,50)»: q1' + q2' = free − G, en pantalla
    v1, v2 = a_num(q['q1']), a_num(q['q2'])
    dif.verifica('invariante', v1 is not None and v2 is not None and abs(v1 + v2 - m['queda']) <= 0.5,
                 lambda: f"{e}las cajitas suman {v1} + {v2} y «Lo que te queda» es {m['queda']} (6ad.2)")
    # la frase: una sola, «Pasá…» o «no alcanza» (N9, N10)
    f = q['fraseTexto']
    if Q['move'] is not None:
        esperada = tx(D, lang, 'pp_move', amount=sg(Q['move'], cur))
    elif Q['short'] is not None:
        esperada = tx(D, lang, 'pf_q_short', amount=sg(Q['short'], cur))
    else:
        esperada = None
    dif.verifica('frase', (f or None) == esperada, lambda: f'{e}la frase de la quincena dice {f!r} y el modelo {esperada!r} (Gh={Q["Gh"]}, q1p={Q["q1p"]}, q2p={Q["q2p"]}, qh={Q["qh"]})')
    return Q


async def revisar_q(pg, est, reloj, D, abrir_hoja=False, e=''):
    hoy = hoy_de(reloj)
    lang = est.get('lang', 'es')
    await aplicar_estado(pg, est, reloj)
    mp = await partes(pg)
    rd = await leer(pg, D, lang)
    m = modelo(est, hoy, mp)
    dif = Dif()
    Q = cmp_quin(dif, est, hoy, mp, m, rd, D, lang, e)
    if abrir_hoja and Q is not None and rd['quin'] is not None:
        await pg.evaluate("()=>{const c=document.getElementById('pfQNow');if(c){c.scrollIntoView({block:'center'})}}")   # v7.95 · spec 6an: la cajita de hoy abre la hoja
        await pg.click('#pfQNow'); await esperar(pg, 500)
        h = await hoja(pg)
        dif.verifica('hoja', h.get('abierta') is True, f'{e}la cajita de hoy no abre la hoja de la quincena')
        if h.get('abierta'):
            cur = est.get('cur', '₡')
            hecho = await pg.evaluate("""()=>{const N=s=>String(s==null?'':s).replace(/[  ]/g,' ').replace(/\\s+/g,' ').trim();
              return [1,2].map(k=>{const b=document.getElementById('pfQB'+k);return b?N(b.innerText):null})}""")
            for k in (1, 2):
                tk = tokens(hecho[k - 1] or '')
                esperado_queda = Q['q1p'] if k == 1 else Q['q2p']
                dif.verifica('hoja', hecho[k - 1] is not None, f'{e}la hoja no tiene la caja {k} (#pfQB{k})')
                if hecho[k - 1] is None:
                    continue
                nums = [a_num(x) for x in tk]
                dif.verifica('hoja', nums and nums[-1] == esperado_queda, lambda: f'{e}la hoja, caja {k}: Queda {nums[-1:] } y la cajita {esperado_queda}')
                dif.verifica('hoja', nums and nums[0] == (Q['a1'] if k == 1 else Q['a2']), lambda: f'{e}la hoja, caja {k}: Entra {nums[:1]} y el plan {Q["a1"] if k == 1 else Q["a2"]}')
                dif.verifica('hoja', sum(nums[:-1]) == nums[-1], lambda: f'{e}la hoja, caja {k}: Entra − Sale − Lo gastado no da Queda: {tk}')
                # 6ad.3 y 6ad.2 nota E (Wilmer, 1 nov 11:16:56Z): cada quincena lleva su fila de lo gastado (G1 la primera, G2 la segunda) solo si es > 0;
                # del 1 al 15, G2 = 0 y la segunda no la trae (como hoy)
                Gk = Q['G1'] if k == 1 else Q['G2']
                esperado_gasto = -Gk
                dif.verifica('hoja', (esperado_gasto in nums) if Gk > 0 else len(nums) == 3, lambda: f'{e}la hoja, caja {k}: «Lo gastado» −{Gk} {"no está" if Gk > 0 else "sale con G = 0"}: {tk} (6ad.2 nota E)')
            fr = tx(D, lang, 'pp_move', amount=sg(Q['move'], cur)) if Q['move'] is not None else (tx(D, lang, 'pf_q_short', amount=sg(Q['short'], cur)) if Q['short'] is not None else None)
            dif.verifica('hoja', (fr is None) or hay(fr, h['texto']), lambda: f'{e}la hoja no repite la frase {fr!r}')
            if fr is None:
                for clave in ('pp_move', 'pf_q_short'):
                    prefijo = tx(D, lang, clave, amount='@@').split('@@')[0]
                    dif.verifica('hoja', not hay(prefijo, h['texto']), lambda: f'{e}la hoja trae una frase ({clave}) y las cajitas no')
        await cerrar_todo(pg)
    return dif, Q


def dia(y, m, d):
    return f'{datetime.date(y, m, d).isoformat()}T10:00:00-06:00'


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(est=qest(), arriba=False)
    D = await diccionario(pg)
    if not await requiere(pg, R, ('bgState',)):
        R['errores'] = errs
        return R

    def gs(*xs, d='2026-11-03'):
        return [gasto(100 + j, x[2] if len(x) > 2 else d, x[1], x[0], 'x') for j, x in enumerate(xs)]

    fijos = {
        # (estado, reloj, qué debe verse)
        'N2_el_20_sin_gastos': (qest(), dia(2026, 11, 20)),
        'N2_el_10_gustos_450': (qest(gastos=gs(('gustos', 450000, '2026-11-02'))), dia(2026, 11, 10)),
        'N2_el_10_gustos_520': (qest(gastos=gs(('gustos', 520000, '2026-11-02'))), dia(2026, 11, 10)),
        'no_alcanza_la_otra_tampoco': (qest(a=450000, gastos=gs(('gustos', 1000000, '2026-11-02'))), dia(2026, 11, 10)),
        'el_16_con_otros': (qest(a=500000, gastos=gs(('otros', 30000, '2026-11-16'), ('casa', 5000, '2026-11-16'))), dia(2026, 11, 16)),
        # 6ad.2: lo que antes no contaba (del 1 al 15, antes del 16, del día 15 el 16, del 31 el 1) cuenta si está en el período de B4 (L ≤ d ≤ hoy)
        'el_20_cuenta_desde_el_dia_de_pago_6ad': (qest(a=500000, gastos=gs(('gustos', 900000, '2026-11-05'), ('otros', 80000, '2026-11-14'), ('comida', 20000, '2026-11-18'))), dia(2026, 11, 20)),
        'el_28_con_pago_24_cuenta_desde_el_24_6ad': (qest(a=500000, payday=24, gastos=gs(('gustos', 300000, '2026-11-18'), ('otros', 40000, '2026-11-17'))), dia(2026, 11, 28)),
        # 6ad.2 nota E: gastos de antes del 16, de las dos quincenas y con pago a mitad de mes (con la hoja de la quincena abierta, las dos cajas)
        'E_antes_del_16_hoy_20': (qest(gastos=gs(('otros', 200000, '2026-11-05'))), dia(2026, 11, 20)),
        'E_dos_quincenas_hoy_20': (qest(gastos=gs(('otros', 100000, '2026-11-05'), ('otros', 200000, '2026-11-17'))), dia(2026, 11, 20)),
        'E_pago_el_10_con_lo_del_mes_pasado': (qest(a=450000, payday=10, gastos=gs(('otros', 90000, '2026-11-11'), ('otros', 50000, '2026-11-18'))), dia(2026, 11, 20)),
        'E_pago_el_20_ventana_vacia': (qest(a=450000, payday=20, gastos=gs(('otros', 90000, '2026-11-20'), ('otros', 50000, '2026-11-21'))), dia(2026, 11, 22)),
        'E_pago_el_15_hoy_16': (qest(a=450000, payday=15, gastos=gs(('otros', 90000, '2026-11-15'), ('otros', 50000, '2026-11-16'))), dia(2026, 11, 16)),
        # lo que se pasa de lo básico (Sg − M) se reparte por fecha: pasado antes del 16 → G1; pasado solo con lo de después → G2
        'E_pasarse_de_lo_basico_antes_del_16': (qest(a=450000, gastos=gs(('casa', 300000, '2026-11-03'), ('comida', 250000, '2026-11-12'))), dia(2026, 11, 19)),
        'E_pasarse_de_lo_basico_con_lo_de_despues': (qest(a=450000, gastos=gs(('casa', 300000, '2026-11-03'), ('comida', 250000, '2026-11-17'))), dia(2026, 11, 19)),
        'dia_15': (qest(a=500000, gastos=gs(('casa', 400000, '2026-11-01'), ('otros', 10000, '2026-11-15'))), dia(2026, 11, 15)),
        'dia_16_no_empieza_limpio_6ad': (qest(a=500000, gastos=gs(('casa', 400000, '2026-11-15'), ('otros', 10000, '2026-11-15'))), dia(2026, 11, 16)),
        'dia_1_cuenta_desde_el_pago_6ad': (qest(a=500000, gastos=gs(('casa', 400000, '2026-10-31'))), dia(2026, 11, 1)),
        'fin_de_mes': (qest(a=500000, gastos=gs(('comida', 123456, '2026-11-17'), ('otros', 1000, '2026-11-30'))), dia(2026, 11, 30)),
        'febrero_28': (qest(a=500000, payday=30, gastos=gs(('comida', 300000, '2027-02-17'))), dia(2027, 2, 28)),
        'B0_resta_G_de_6ad': (qest(a=500000, grp=None, ess=400000, gastos=gs(('gustos', 900000, '2026-11-02'), ('otros', 50000, '2026-11-03'))), dia(2026, 11, 10)),
        'B0_Sigma_distinta': (qest(a=500000, grp={'casa': 100000, 'comida': 100000, 'pasajes': 0, 'familia': 0, 'gustos': 0}, ess=400000, gastos=gs(('gustos', 900000, '2026-11-02'))), dia(2026, 11, 10)),
        'gasto_del_anio_en_el_plan': (qest(a=500000, yearly=[{'id': 'y1', 'name': 'Marchamo', 'amount': 240000, 'month': 12}], gastos=gs(('casa', 250000, '2026-11-04'))), dia(2026, 11, 12)),
        'dolares': (qest(inc=3000, a=1200, grp={'casa': 500, 'comida': 300, 'pasajes': 100, 'familia': 100, 'gustos': 100}, fund=300, cur='$', gastos=gs(('gustos', 200, '2026-11-02'), ('otros', 40, '2026-11-03'))), dia(2026, 11, 10)),
        'ingles': (qest(a=500000, lang='en', gastos=gs(('gustos', 700000, '2026-11-02'))), dia(2026, 11, 10)),
    }
    malos = {}
    hechos = {'h2_G1': 0, 'h2_G2': 0, 'h2_G1_y_G2': 0, 'con_Gh': 0, 'con_pasa': 0, 'con_no_alcanza': 0, 'sin_cajitas': 0, 'ambas_quincenas': set()}
    for nombre, (est, reloj) in fijos.items():
        dif, Q = await revisar_q(pg, est, reloj, D, abrir_hoja=True, e=f'[{nombre}] ')
        resumen_dif(R, f'fijo_{nombre}', dif)
        R[f'ok_fijo_{nombre}'] = not dif.d
        if Q:
            hechos['con_Gh'] += Q['Gh'] > 0; hechos['con_pasa'] += Q['move'] is not None; hechos['con_no_alcanza'] += Q['short'] is not None
            hechos['h2_G1'] += Q['h'] == 2 and Q['G1'] > 0; hechos['h2_G2'] += Q['h'] == 2 and Q['G2'] > 0; hechos['h2_G1_y_G2'] += Q['h'] == 2 and Q['G1'] > 0 and Q['G2'] > 0
            hechos['ambas_quincenas'].add(Q['h'])
    # números que da el spec (6q.3 N6, caso N2): q1 ₡500,000 y q2 −₡100,000; hoy el 20 sin gastos «Pasá ₡100,000…»
    await aplicar_estado(pg, qest(), dia(2026, 11, 20))
    rd = await leer(pg, D, 'es')
    R['ok_N2_cajitas_500000_y_menos_100000'] = rd['quin'] is not None and (a_num(rd['quin']['q1']), a_num(rd['quin']['q2'])) == (500000, -100000)
    R['ok_N2_frase_pasa_100000'] = rd['quin'] is not None and rd['quin']['fraseTexto'] == tx(D, 'es', 'pp_move', amount='₡100,000')
    # 6ad.2 a mano, sin el modelo (antes B9: Gh = 450,000 − 200,000 = 250,000 → Primera ₡250,000): Gustitos ₡450,000 el 2 con hoy el 10 y pago el 30
    # → G = máx(0, 450,000 − 400,000) + 0 = 50,000 → Primera 500,000 − 50,000 = ₡450,000; la otra no cambia; suman 350,000 = free − G
    await aplicar_estado(pg, qest(gastos=gs(('gustos', 450000, '2026-11-02'))), dia(2026, 11, 10))
    rd = await leer(pg, D, 'es')
    R['ok_6ad_a_mano_gustos_450000_primera_450000'] = rd['quin'] is not None and a_num(rd['quin']['q1']) == 450000 and a_num(rd['quin']['q2']) == -100000
    # y «Otros» entero: ₡30,000 en Otros el 16 → Gh = 30,000 → Segunda −100,000 − 30,000 (con 6ad.2 G = O = 30,000: igual)
    await aplicar_estado(pg, qest(gastos=gs(('otros', 30000, '2026-11-16'))), dia(2026, 11, 16))
    rd = await leer(pg, D, 'es')
    R['ok_B9_a_mano_otros_30000_segunda_menos_130000'] = rd['quin'] is not None and a_num(rd['quin']['q2']) == -130000 and a_num(rd['quin']['q1']) == 500000
    # 6ad.2 «La frase de la quincena desde el 16» (Wilmer, 1 nov): desde el 16 «Pasá» sale de q1 y q2' = q2 − G (N9) y «Esta quincena no alcanza…» no sale nunca.
    # A mano: (a) Otros ₡30,000 el 16: q2' = −130,000, q1 = 500,000 → «Pasá ₡130,000» (antes ₡100,000, la del plan)
    await aplicar_estado(pg, qest(gastos=gs(('otros', 30000, '2026-11-16'))), dia(2026, 11, 16))
    rd = await leer(pg, D, 'es')
    R['ok_16_frase_pasa_130000'] = rd['quin'] is not None and rd['quin']['fraseTexto'] == tx(D, 'es', 'pp_move', amount='₡130,000')
    # (b) a ₡300,000: q1 = 100,000, q2 = 300,000; Otros ₡350,000 el 17, hoy 20: q2' = −50,000 y q1 ≥ 50,000 → «Pasá ₡50,000» (antes «Esta quincena no alcanza por ₡50,000»)
    await aplicar_estado(pg, qest(a=300000, gastos=gs(('otros', 350000, '2026-11-17'))), dia(2026, 11, 20))
    rd = await leer(pg, D, 'es')
    R['ok_20_pasa_50000_y_no_alcanza_no_sale'] = (rd['quin'] is not None and (a_num(rd['quin']['q1']), a_num(rd['quin']['q2'])) == (100000, -50000)
                                                  and rd['quin']['fraseTexto'] == tx(D, 'es', 'pp_move', amount='₡50,000')
                                                  and 'no alcanza' not in (rd['quin']['fraseTexto'] or ''))
    # (c) a ₡100,000: q1 = −100,000, q2 = 500,000; Otros ₡600,000 el 17, hoy 20: q2' = −100,000 y q1 = −100,000: ninguna cubre a la otra → sin frase
    # (antes «Pasá ₡100,000» de la del plan, que ya no cubre)
    await aplicar_estado(pg, qest(a=100000, gastos=gs(('otros', 600000, '2026-11-17'))), dia(2026, 11, 20))
    rd = await leer(pg, D, 'es')
    R['ok_20_ninguna_cubre_sin_frase'] = (rd['quin'] is not None and (a_num(rd['quin']['q1']), a_num(rd['quin']['q2'])) == (-100000, -100000)
                                          and not rd['quin']['fraseTexto'])
    # 6ad.2 nota E, a mano (plan de la pregunta N2: pago el 30 → L = 30 oct; q1 = 500,000 y q2 = −100,000):
    # E1 (ejemplo del spec «gastos de las dos quincenas»): Otros ₡100,000 el 5 y ₡200,000 el 17, hoy 20: G1 = 100,000, G2 = 200,000 → Primera 400,000, Segunda −300,000
    #    y «Pasá ₡300,000» (400,000 ≥ 300,000). Con la regla anterior (todo G a la segunda): Segunda −400,000 y «Pasá ₡400,000».
    await aplicar_estado(pg, qest(gastos=gs(('otros', 100000, '2026-11-05'), ('otros', 200000, '2026-11-17'))), dia(2026, 11, 20))
    rd = await leer(pg, D, 'es')
    R['ok_E1_dos_quincenas_400000_menos_300000_pasa_300000'] = (rd['quin'] is not None and (a_num(rd['quin']['q1']), a_num(rd['quin']['q2'])) == (400000, -300000)
                                                               and rd['quin']['fraseTexto'] == tx(D, 'es', 'pp_move', amount='₡300,000'))
    # E2 (el ejemplo de la nota E): a ₡450,000: q1 = 250,000 y q2 = 150,000; Otros ₡372,000 el 5, hoy 16: G1 = 372,000, G2 = 0 → Primera −122,000, Segunda 150,000
    #    y «Pasá ₡122,000» (antes: Segunda −222,000 y «Pasá ₡222,000» desde la segunda, que no gastó).
    await aplicar_estado(pg, qest(a=450000, gastos=gs(('otros', 372000, '2026-11-05'))), dia(2026, 11, 16))
    rd = await leer(pg, D, 'es')
    R['ok_E2_gasto_de_la_primera_menos_122000_y_150000_pasa_122000'] = (rd['quin'] is not None and (a_num(rd['quin']['q1']), a_num(rd['quin']['q2'])) == (-122000, 150000)
                                                                        and rd['quin']['fraseTexto'] == tx(D, 'es', 'pp_move', amount='₡122,000'))
    # E3: solo lo del 5 (G1 = 200,000), hoy 20: Primera 300,000, Segunda −100,000 (no cambia) y «Pasá ₡100,000» (antes ₡300,000, con la segunda en −300,000)
    await aplicar_estado(pg, qest(gastos=gs(('otros', 200000, '2026-11-05'))), dia(2026, 11, 20))
    rd = await leer(pg, D, 'es')
    R['ok_E3_solo_antes_del_16_300000_menos_100000_pasa_100000'] = (rd['quin'] is not None and (a_num(rd['quin']['q1']), a_num(rd['quin']['q2'])) == (300000, -100000)
                                                                   and rd['quin']['fraseTexto'] == tx(D, 'es', 'pp_move', amount='₡100,000'))
    # (d) del 1 al 15 igual: n2 el 10 con Gustitos ₡1,000,000: G = 600,000, q1' = −100,000 y q2 = −100,000: ninguna cubre a la otra y hoy está en negativo → desde 6an.6 sin frase (q2' < 0)
    await aplicar_estado(pg, qest(gastos=gs(('gustos', 1000000, '2026-11-02'))), dia(2026, 11, 10))
    rd = await leer(pg, D, 'es')
    # v7.97 · spec 6an.6: del 1 al 15 la frase N10 sale solo si q2' ≥ 0; aquí q2' < 0 y arriba la cajita ya dice «No alcanza por», así que la hoja no la repite
    # (ni «no alcanza» ni «Pasá…»: sin frase)
    pasa_pre = tx(D, 'es', 'pp_move', amount='@@').split('@@')[0]
    fr10 = (rd['quin']['fraseTexto'] or '') if rd['quin'] is not None else None
    R['ok_10_las_dos_cortas_sin_frase'] = fr10 is not None and fr10 == '' and 'no alcanza' not in fr10 and pasa_pre not in fr10

    # ---------------- sin_cajitas
    for nombre, kw in (('apagada', dict(a=700000)), ('a_igual_inc', dict(a=1000000)), ('a_mayor_inc', dict(a=1500000)), ('a_cero', dict(a=0))):
        e_ = qest(**kw)
        if nombre == 'apagada':
            e_['pro']['q'] = {'on': False, 'a': 700000}
        await aplicar_estado(pg, e_, dia(2026, 11, 10))
        rd = await leer(pg, D, 'es')
        R[f'ok_sin_cajitas_{nombre}'] = rd['quin'] is None
    # 6ad.1 y 6ad.4 (1 A, «Gratis»): la quincena ya no depende del PRO; con el PRO apagado las cajitas salen y dicen lo del modelo
    # (antes: ok_sin_cajitas_PRO_apagado). Gustitos ₡450,000 el 2: G = ₡50,000 también sin el PRO (6ad.2) → Primera ₡450,000
    e_ = qest(gastos=gs(('gustos', 450000, '2026-11-02'))); e_['pro']['on'] = False
    dif, Q = await revisar_q(pg, e_, dia(2026, 11, 10), D, abrir_hoja=True, e='[PRO apagado] ')
    resumen_dif(R, 'PRO_apagado_6ad', dif)
    rd = await leer(pg, D, 'es')
    R['ok_PRO_apagado_con_cajitas_6ad'] = (rd['quin'] is not None and Q is not None and not dif.d
                                           and (a_num(rd['quin']['q1']), a_num(rd['quin']['q2'])) == (450000, -100000))

    # ---------------- azar
    rng = random.Random(781)
    N = int(os.environ.get('V780_N', '120'))
    fallos, cuantos = [], 0
    for i in range(N):
        inc = rng.choice([rng.randint(600, 3000) * 1000, rng.randint(600, 3000) * 1000 + 137])
        dolar = rng.random() < 0.12
        if dolar:
            inc = rng.randint(800, 4000)
        k = 1 if dolar else 1000
        essv = int(inc * rng.uniform(0.2, 0.7))
        parts = [rng.random() for _ in IDS]
        s = sum(parts)
        monto = [int(essv * p / s) for p in parts]
        monto[0] += essv - sum(monto)
        grp = dict(zip(IDS, monto)) if rng.random() < 0.8 else None
        a = rng.choice([rng.randint(1, inc - 1), rng.randint(1, inc - 1), int(inc / 2), inc - 1])
        fund = rng.choice([0, rng.randint(0, int(inc * 0.25))])
        yearly = [{'id': 'y1', 'name': 'Anual', 'amount': rng.randint(12, 240) * (1 if dolar else 1000), 'month': rng.randint(1, 12)}] if rng.random() < 0.3 else []
        payday = rng.choice([1, 5, 15, 24, 30, 31, rng.randint(1, 31)])
        hoy = datetime.date(2026, 9, 1) + datetime.timedelta(days=rng.randint(0, 200))
        gastos = []
        for j in range(rng.choice([0, 2, 5, 9, 14])):
            d = hoy - datetime.timedelta(days=rng.randint(-3, 40))
            kk = rng.choice(IDS + [OTROS, OTROS])
            gastos.append(gasto(300 + j, d.isoformat(), max(1, int(essv * rng.uniform(0.02, 0.9) / 5)), kk, 'x'))
        est = qest(inc=inc, a=a, grp=grp, ess=essv, fund=fund, gastos=gastos, payday=payday, yearly=yearly, cur='$' if dolar else '₡', lang=rng.choice(['es', 'en']))
        dif, Q = await revisar_q(pg, est, f'{hoy.isoformat()}T10:00:00-06:00', D, abrir_hoja=(i % 4 == 0), e=f'[azar {i} hoy {hoy} pago {payday} inc {inc} a {a}] ')
        cuantos += 1
        if Q:
            hechos['con_Gh'] += Q['Gh'] > 0; hechos['con_pasa'] += Q['move'] is not None; hechos['con_no_alcanza'] += Q['short'] is not None
            hechos['h2_G1'] += Q['h'] == 2 and Q['G1'] > 0; hechos['h2_G2'] += Q['h'] == 2 and Q['G2'] > 0; hechos['h2_G1_y_G2'] += Q['h'] == 2 and Q['G1'] > 0 and Q['G2'] > 0
            hechos['ambas_quincenas'].add(Q['h'])
        else:
            hechos['sin_cajitas'] += 1
        for asp, lst in dif.d.items():
            fallos.extend((asp, x) for x in lst[:1])
    R['info_azar_estados'] = cuantos
    R['info_azar_cobertura'] = {k: (sorted(v) if isinstance(v, set) else v) for k, v in hechos.items()}
    if N >= 100:
        R['ok_azar_cobertura_ambas_quincenas'] = hechos['ambas_quincenas'] == {1, 2}
        R['ok_azar_cobertura_con_Gh'] = hechos['con_Gh'] >= 30
        R['ok_azar_cobertura_nota_E'] = hechos['h2_G1'] >= 5 and hechos['h2_G2'] >= 5 and hechos['h2_G1_y_G2'] >= 3
        R['ok_azar_cobertura_pasa_y_no_alcanza'] = hechos['con_pasa'] >= 10 and hechos['con_no_alcanza'] >= 3
    R['ok_azar_todo_igual_al_modelo'] = not fallos
    if fallos:
        R['info_azar_primeras_diferencias'] = [f'{a}: {x}' for a, x in fallos[:5]]
        R['info_azar_n_diferencias'] = len(fallos)
    R['errores'] = errs
    return R


if __name__ == '__main__':
    solo_este('c10-quincena', caso)
