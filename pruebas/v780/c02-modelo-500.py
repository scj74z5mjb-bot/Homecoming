"""c02-modelo-500 · 6u.6: «Compara X, r_i, G, las barras, «Lo que te queda» y «Por día» en 500 estados al azar».

500 estados al azar con semilla fija (780): día de pago 1 a 31 (más el 15, el 24, el 30 y el 31), fecha de hoy entre el 1 sep 2026 y abril 2027,
colones y dólares, español e inglés, día y noche, el PRO prendido o apagado, grupos buenos o con montos que no suman lo básico (B0) o en cero
o sin grupos, sin salario o sin lo básico (B1b), deudas, ahorro, gastos del año, gastos de antes, de dentro y de después del período,
nombres con HTML y colores repetidos. Cada uno se dibuja en Tu plata y en Hoy y se compara con el modelo de 6u.2 (`_v780.modelo`):
bgState() (ok, M, X, Sg, O, G, grp con s y r), #moneyCard .big y su rótulo, «Por día», Hoy, #bgCard (número grande, «te quedan de» o
«te pasaste de», cajitas con r_i, «de a_i», «te pasaste» en negrita, «sin monto», color), las barras, #bgOther, «Tu mes» (la fila #bgMore,
la cuenta que cuadra, sin barras), y que en B1b (sin salario o sin lo básico) no se reste nada.
6ad.2 (v7.87, «anotar gratis»; reemplaza B1d y 6u.6 «con ok falso, G = 0»): con el PRO apagado o en B0, si hay salario y lo básico, hay tarjeta
de un solo número (X = ess − Sg, la barra azul, «Lo que anotaste ›») y G = máx(0, Sg − ess) + O resta de «Lo que te queda», «Por día», Hoy y «Tu mes».
Además exige cobertura: que el azar haya tocado de verdad cada rama (si no, el caso falla por «cobertura», no pasa en vacío).
20 nov (spec 6v8.45, sin PRO): la app prende el PRO para todos; los estados guardados con el PRO apagado (cobertura «pro_apagado», ≥ 40) se comparan
con el modelo prendido. La rama «sin grupos con tarjeta» la cubren los de B0.
Con la v7.70.4 falla: «bgState no existe».
"""
import os, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v780 import *  # noqa: E402,F401,F403
from _rev780 import revisar  # noqa: E402
from _azar780 import lote  # noqa: E402

N = int(os.environ.get('V780_N', '500'))
SEMILLA = 780


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(est=est_base(grp=grp_de(MAQUETA_A)), arriba=False)
    D = await diccionario(pg)
    if not await requiere(pg, R, ('bgState',)):
        R['errores'] = errs
        return R
    cob = collections.Counter()
    malos = collections.defaultdict(list)
    for i, (est, reloj, hoy) in enumerate(lote(SEMILLA, N)):
        dif, m, rd = await revisar(pg, est, reloj, D, etiqueta=f'[#{i} {reloj[:10]} pago {est["payday"]} {est["cur"]} {est["lang"]}] ')
        cob['estados'] += 1
        if m['guardado_apagado']: cob['pro_apagado'] += 1   # 6v8.45: guardado apagado; la app lo prende y el estado sigue por las ramas de abajo
        if m['b1b']: cob['B1b'] += 1
        elif m['b0']: cob['B0'] += 1
        else:
            cob['tarjeta'] += 1
            if m['X'] < 0: cob['X_negativo'] += 1
            if m['G'] > 0: cob['G_positivo'] += 1
            if m['O'] > 0: cob['con_Otros'] += 1
            if m['Sg'] > m['M']: cob['Sg_mayor_que_M'] += 1
            if any(r < 0 for r in m['r'].values()): cob['alguna_cajita_negativa'] += 1
            if any(a == 0 for a in m['a'].values()): cob['alguna_a_cero'] += 1
            if any(a == 0 and m['s'][k] > 0 for k, a in m['a'].items()): cob['a_cero_con_gastos'] += 1
            if m['Sg'] == 0 and m['O'] == 0: cob['sin_gastos'] += 1
            if len(m['cuenta']) < len(m['gastos']): cob['gastos_fuera_del_periodo'] += 1
            if m['queda'] < 0 <= m['free']: cob['queda_negativo_con_free_positivo'] += 1
            if m['pordia'] == 0: cob['sin_por_dia'] += 1
            if m['cur'] != '₡': cob['dolares'] += 1
            if est['lang'] == 'en': cob['ingles'] += 1
            if est['theme'] == 'dark': cob['noche'] += 1
        # 6ad.2: la rama nueva (tarjeta sin grupos, PRO apagado o B0) también tiene que tocarse, y con G > 0
        if m['singrp']:
            cob['sin_grupos_con_tarjeta'] += 1
            if m['G'] > 0: cob['sin_grupos_G_positivo'] += 1
            if m['X'] < 0: cob['sin_grupos_X_negativo'] += 1
        if m['free'] < 0: cob['free_negativo'] += 1
        for asp, lst in dif.d.items():
            malos[asp].extend(lst)
    R['info_cobertura'] = dict(cob)
    minimos = {'tarjeta': 150, 'B0': 40, 'B1b': 10, 'pro_apagado': 40, 'X_negativo': 20, 'G_positivo': 50, 'con_Otros': 40, 'alguna_cajita_negativa': 40,
               'a_cero_con_gastos': 5, 'gastos_fuera_del_periodo': 40, 'queda_negativo_con_free_positivo': 5, 'free_negativo': 10, 'dolares': 15, 'ingles': 60,
               'noche': 100, 'sin_por_dia': 5,
               'sin_grupos_con_tarjeta': 100, 'sin_grupos_G_positivo': 40, 'sin_grupos_X_negativo': 10}   # 6ad.2
    if N >= 500:
        falta = {k: (cob[k], v) for k, v in minimos.items() if cob[k] < v}
        R['ok_cobertura'] = not falta
        if falta:
            R['info_cobertura_falta'] = falta
    for asp in ('bgState', 'queda', 'pordia', 'hoy', 'tumes', 'tarjeta', 'cajitas', 'otros', 'barras', 'colores', 'control'):
        R[f'ok_modelo_{asp}'] = asp not in malos
        if asp in malos:
            R[f'info_modelo_{asp}_n'] = len(malos[asp])
            R[f'info_modelo_{asp}_primeras'] = malos[asp][:4]
    R['errores'] = errs
    await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('c02-modelo-500', caso)
