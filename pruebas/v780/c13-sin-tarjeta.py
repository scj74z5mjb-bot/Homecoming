"""c13-sin-tarjeta · 6u.2 B1b, B1d y B7: cuándo no hay tarjeta y no se resta nada, y lo que sigue mirando el plan (free < 0).

  apagado        PRO apagado con grupos y gastos guardados. 6ad.2, 6ad.3 y 6ad.7 (v7.87; antes, B1d: sin tarjeta y G = 0): hay #bgCard de un solo número
                 (₡800,000 − ₡200,000 = ₡600,000, sin cajitas ni #bgOther), G = ₡25,000 (lo de «Otros») resta: «Lo que te queda» ₡225,000, «Por día» ₡7,200
                 y la fila #bgMore de −₡25,000 en «Tu mes»
  nunca          un teléfono que nunca tuvo el PRO (sin S.pro): la pantalla no se rompe y bgState() no tira; 6ad.2 y 6ad.6: con salario y lo básico hay
                 tarjeta (₡800,000, nada anotado) y no se resta nada
  sin_salario    B1b con inc = 0 y sin lo básico (ess = 0): sin tarjeta; queda la fila «Presupuesto PRO · Activo ›»; lo anotado no resta nada
  plan_corto     free < 0: «No alcanza por {x}», el consejo r_short_b, «Qué podés mover ›» y el rótulo del total de «Tu mes» (siguen mirando el plan); con Otros encima,
                 «No alcanza por {G − free}»
  gasto_pasa     free ≥ 0 y G > free: «No alcanza por {G − free}», sin «Por día», con la fila de G en «Tu mes», sin el consejo ni «Qué podés mover» (free ≥ 0)
  justo          free − G = 0: «Lo que te queda» dice ₡0, sin «No alcanza» y sin «Por día»
  en_ingles      lo mismo en inglés y en dólares
Cada estado también se compara entero con el modelo (revisar). Con la v7.70.4 falla: «bgState no existe».
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v780 import *  # noqa: E402,F401,F403
from _rev780 import aplicar_estado, revisar  # noqa: E402

G800 = MAQUETA_A


def con_pro(e, **k):
    e['pro'] = {**e['pro'], **k}
    return e


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(est=est_base(grp=grp_de(G800)), arriba=False)
    D = await diccionario(pg)
    if not await requiere(pg, R, ('bgState',)):
        R['errores'] = errs
        return R
    T = lambda kk, lang='es', **v: tx(D, lang, kk, **v)   # noqa: E731
    gastos = gastos_de({'casa': 50000, 'comida': 30000, 'gustos': 120000}, '2026-10-26') + [gasto(80, '2026-10-27', 25000, OTROS, 'cafe')]

    async def mira(nombre, est, lang='es', extra=None):
        est = dict(est); est['lang'] = lang
        dif, m, rd = await revisar(pg, est, RELOJ, D, etiqueta=f'[{nombre}] ')
        resumen_dif(R, nombre, dif)
        R[f'ok_{nombre}_igual_al_modelo'] = not dif.d
        return m, rd

    # ---------------- apagado
    e = con_pro(est_base(grp=grp_de(G800), gastos=gastos), on=False)
    m, rd = await mira('apagado', e)
    # 6ad.2 y 6ad.3 (reemplazan B1d): con el PRO apagado hay tarjeta de un solo número, X = ess − Sg = ₡800,000 − ₡200,000, sin cajitas
    R['ok_apagado_tarjeta_de_un_numero_6ad'] = rd['card'] is not None and not rd['card']['cajas'] and rd['card']['big'] == '₡600,000'
    R['ok_apagado_sin_otros'] = rd['otros'] is None
    # 6ad.7: «con gastos en «Otros» o pasados, sale la fila −{G} en «Tu mes»»: G = máx(0, ₡200,000 − ₡800,000) + ₡25,000 = ₡25,000
    R['ok_apagado_fila_de_G_25000_6ad'] = rd['mes'] is not None and rd['mes']['bgMore'] is not None and '₡25,000' in rd['mes']['bgMore']['monto']
    # 6ad.2: «Lo que te queda» es free − G = ₡250,000 − ₡25,000; «Por día» ⌊⌊225,000 ÷ 31⌋ ÷ 100⌋ × 100 = ₡7,200 (antes ₡250,000 y ₡8,000)
    R['ok_apagado_queda_es_free_menos_G_6ad'] = rd['queda'] is not None and a_num(rd['queda']['big']) == 225000
    R['ok_apagado_por_dia_7200_6ad'] = rd['pordia'] is not None and '₡7,200' in rd['pordia']['texto']
    bs = rd['bgState']
    R['ok_apagado_bgState_resta_G_6ad'] = isinstance(bs, dict) and bs.get('ok') is False and bs.get('on') is False and bs.get('card') is True and bs.get('G') == 25000

    # ---------------- nunca
    e = est_base(grp=None)
    e.pop('pro', None)
    await aplicar_estado(pg, e, RELOJ)
    rd = await leer(pg, D, 'es')
    # 6ad.2 (hay tarjeta con inc > 0 y ess > 0, con el PRO o sin él; 6ad.6: «la prueba incluye un estado sin S.pro»): tarjeta de un número, ₡800,000
    R['ok_nunca_con_tarjeta_6ad'] = rd['card'] is not None and not rd['card']['cajas'] and rd['card']['big'] == '₡800,000'
    R['ok_nunca_queda_es_free'] = rd['queda'] is not None and a_num(rd['queda']['big']) == 250000
    ok = await pg.evaluate("()=>{try{const b=bgState();return b&&b.ok===false&&b.card===true&&(b.G||0)===0}catch(e){return 'tira: '+e.message}}")
    R['ok_nunca_bgState_no_tira_ni_resta'] = ok is True
    R['info_nunca_bgState'] = ok if ok is not True else 'ok'

    # ---------------- sin_salario (inc = 0) y sin lo básico (ess = 0)
    for nombre, kw in (('sin_salario', dict(salary=0)), ('sin_basico', dict(essentials=0))):
        e = est_base(grp=grp_de(G800), gastos=gastos, **kw)
        m, rd = await mira(nombre, e)
        R[f'ok_{nombre}_sin_tarjeta'] = rd['card'] is None
        # 20 nov (spec 6v8.45 punto 3, sin PRO): la fila «Presupuesto PRO · Activo» salió de Tu plata; antes se pedía que quedara
        R[f'ok_{nombre}_sin_la_fila_Presupuesto_PRO'] = len(rd['filaPro']) == 0
        R[f'ok_{nombre}_sin_otros_ni_fila_de_G'] = rd['otros'] is None and (rd['mes'] is None or rd['mes']['bgMore'] is None)
        bs = rd['bgState']
        R[f'ok_{nombre}_G_es_cero'] = (not isinstance(bs, dict)) or (bs.get('ok') is False and bs.get('G', 0) == 0)

    # ---------------- plan_corto (free < 0)
    e = est_base(grp=grp_de({'casa': 600000, 'comida': 400000, 'pasajes': 200000, 'familia': 60000, 'gustos': 40000}), essentials=1300000)       # 1,150,000 − 1,300,000 − 100,000
    m, rd = await mira('plan_corto', e)
    R['ok_plan_corto_free_es_negativo'] = m['free'] < 0
    R['ok_plan_corto_no_alcanza_por_el_faltante'] = (rd['queda'] is not None and hay(T('mn_short'), rd['queda']['eb'])
                                                    and din(-m['free']) in rd['queda']['big'].replace(MENOS, ''))
    R['ok_plan_corto_el_consejo'] = rd['queda'] is not None and rd['queda']['corto'] is True
    R['ok_plan_corto_que_podes_mover'] = rd['mes'] is not None and rd['mes']['mover'] is True
    R['ok_plan_corto_sin_por_dia'] = rd['pordia'] is None
    e = est_base(grp=grp_de({'casa': 600000, 'comida': 400000, 'pasajes': 200000, 'familia': 60000, 'gustos': 40000}), essentials=1300000,
                 gastos=[gasto(1, '2026-10-26', 70000, OTROS, 'x')])
    m, rd = await mira('plan_corto_con_otros', e)
    R['ok_plan_corto_con_otros_faltante_mas_G'] = rd['queda'] is not None and din(m['G'] - m['free']) in rd['queda']['big'].replace(MENOS, '') and m['G'] == 70000
    R['ok_plan_corto_con_otros_sigue_el_consejo_y_mover'] = rd['queda']['corto'] is True and rd['mes']['mover'] is True

    # ---------------- gasto_pasa (free ≥ 0 y G > free): la tele de 6u.2 B7
    e = est_base(grp=grp_de(G800), gastos=[gasto(1, '2026-10-26', 300000, OTROS, 'TELE')])
    m, rd = await mira('gasto_pasa', e)
    R['ok_gasto_pasa_No_alcanza_por_50000'] = rd['queda'] is not None and hay(T('mn_short'), rd['queda']['eb']) and '₡50,000' in rd['queda']['big']
    R['ok_gasto_pasa_sin_por_dia'] = rd['pordia'] is None
    R['ok_gasto_pasa_fila_de_G_arriba_del_total'] = rd['mes'] is not None and rd['mes']['bgMore'] is not None and rd['mes']['bgMore']['antes_del_total'] is True and '₡300,000' in rd['mes']['bgMore']['monto']
    R['ok_gasto_pasa_sin_consejo_ni_mover_porque_free_es_positivo'] = rd['queda']['corto'] is False and rd['mes']['mover'] is False

    # ---------------- justo (free − G = 0)
    e = est_base(grp=grp_de(G800), gastos=[gasto(1, '2026-10-26', 250000, OTROS, 'x')])
    m, rd = await mira('justo', e)
    R['ok_justo_queda_en_cero'] = rd['queda'] is not None and a_num(rd['queda']['big']) == 0
    R['ok_justo_sin_No_alcanza'] = rd['queda'] is not None and hay(T('mn_left_eb'), rd['queda']['eb'])
    R['ok_justo_sin_por_dia'] = rd['pordia'] is None

    # ---------------- en_ingles y dólares
    e = est_base(grp=grp_de({'casa': 500, 'comida': 300, 'pasajes': 100, 'familia': 100, 'gustos': 100}), salary=2500, essentials=1100, cur='$', fund={'balance': 0, 'monthly': 100},
                 gastos=[gasto(1, '2026-10-26', 1500, OTROS, 'TV')])
    m, rd = await mira('en_ingles_dolares', e, lang='en')
    R['ok_en_ingles_dolares_no_alcanza'] = m['free'] >= 0 and m['G'] > m['free'] and rd['queda'] is not None and hay(tx(D, 'en', 'mn_short'), rd['queda']['eb'])
    R['errores'] = errs
    return R


if __name__ == '__main__':
    solo_este('c13-sin-tarjeta', caso)
