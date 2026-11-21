"""t66-u6a · spec 6o.3 y U6 «Cálculo» (C26, C27), K5 del borrador: las cuentas de las horas. Pruebas 1, 2, 11 y 13 de U6, y la revelación = Hoy.

Qué mide:
  1. Ajustes › «Horas que trabajás a la semana», para cada entero h de 1 a 112: guardar h deja S.hours = round(h × 52 ÷ 12) (40 → 173, 48 → 208,
     60 → 260, 112 → 485) y la fila vuelve a decir h (ida y vuelta exacta).
  2. La bienvenida con «Otro número» y h en 1, 20, «37,5» (→ 38), 40, 48, 60 y 112, con tres pares de deuda e ingreso: la revelación dice
     round(deuda ÷ (ingreso ÷ S.hours)) h; al entrar, S.hours es el del modelo y la cajita de horas de Hoy dice el mismo número (K5). Con 60 h,
     ₡650,000 y ₡1,000,000: 400 h. Con 40, el número de la v7.65 (÷ 173).
  11. Con S.hours = 260: Hoy, el centro de «Debés en total» (dos deudas, reparto por resto mayor), el historial de una deuda y la columna de horas
     del CSV salen con 260 (modelo aparte); ninguno con 173.
  13. Después de la bienvenida, las claves de S son las de la v7.65 más las dos que la v7.114 aprobó guardar al terminar la bienvenida, más «pro» (con on = true)
     y «proTour» de la capa 69 (spec 6v8.45 punto 1, 20 nov) (ninguna otra):
     «diaOk» = true (spec 6bo.8 a.4: el día de pago se contesta en la bienvenida) y «nudge» = {yp: el próximo día de pago} (spec 6bo.2 regla 8: la marca
     de «¿Ya pagaste?»; la tarjeta no sale en ese período). Con la v7.113 falla: no guarda ninguna de las dos.
     Desde la v7.116 también «startAt» = el día de hoy (spec 6bu.18, 116-Q19: se escribe una vez al terminar la bienvenida). Con la v7.115 falla.
Sin cubrir aquí (dicho en el informe): ¿Y si…? y Armá tu plan con 260 (la regla de 40 horas no tiene un caso armado).
Con la v7.65 falla: no hay «Horas que trabajás a la semana» ni pregunta de horas; la revelación divide entre 173.
Mutantes: 4,33 o 4 en vez de 52 ÷ 12; floor; la revelación con 173; onbFinish con 173.
"""
import asyncio, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v766 import (V8_ENTRAR, solo_este, estado, deuda, pago, poner, tx, esperar, abrir_ajustes, tocar_texto, estado_app, campos_hoja, hasta_horas, vista,  # noqa: E402
                   boton, horas_mes, horas_semana, rnd, lr_round, horas_pagos, cajita, t, a_pestana, texto_hoja, plano, cerrar_hoja, U6, tocar_cajita_txt)

TIPS = {'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True}
CLAVES_V765 = sorted(['aguinaldo', 'budget', 'cur', 'debts', 'essentials', 'fund', 'hours', 'lang', 'method', 'name', 'nameAsked', 'onboarded', 'payday',
                      'payments', 'planDone', 'salary', 'theme', 'yearly'])
CLAVES_V7114 = sorted(CLAVES_V765 + ['diaOk', 'nudge'])   # spec 6bo.8 a.4 y 6bo.2 regla 8 (v7.114)
CLAVES_V7116 = sorted(CLAVES_V7114 + ['startAt'])   # spec 6bu.18 (116-Q19): S.startAt se escribe una vez al terminar la bienvenida (onbFinish)
# 20 nov (spec 6v8.45 punto 1, sin PRO): la capa 69 prende el PRO para todos y lo guarda: S.pro (con on = true) y S.proTour. Ninguna otra. «proBeta» ya no se escribe.
CLAVES_V8 = sorted(CLAVES_V7116 + ['pro', 'proTour'])


def marca_yp_bien(S, hoy='2026-10-02'):
    """spec 6bo.2 regla 8: S.nudge es solo {yp: AAAA-MM-DD}, el próximo día de pago (después de hoy, con el día de S.payday o el último del mes)."""
    import calendar
    n = S.get('nudge')
    if not (isinstance(n, dict) and sorted(n) == ['yp'] and isinstance(n['yp'], str) and re.fullmatch(r'\d{4}-\d{2}-\d{2}', n['yp'])):
        return False
    a, m, d = (int(x) for x in n['yp'].split('-'))
    return n['yp'] > hoy and d == min(int(S.get('payday') or 0), calendar.monthrange(a, m)[1])


async def valor_fila(pg, rotulo):
    return await pg.evaluate("(L)=>{for(const b of document.querySelectorAll('#view button')){const t=b.innerText.replace(/[\\u00a0\\u202f]/g,' ');if(t.startsWith(L))return t.slice(L.length).replace('›','').trim()}return null}", rotulo)


async def caso(nueva):
    R = {}
    # 1 · Ajustes, h de 1 a 112
    ctx, pg, errs = await nueva(390, 844, est=estado([deuda('a', 'Tarjeta', 'card', 300000, 15000, 15)], [], tips=dict(TIPS), toured=True, name='Ana'))
    await abrir_ajustes(pg)
    malos = []
    L = U6['es']['f_hours_w']
    for h in range(1, 113):
        if not await tocar_texto(pg, L, 'empieza', 'view', 500):
            malos.append((h, 'sin fila')); break
        cs = await campos_hoja(pg)
        if not cs:
            malos.append((h, 'sin campo')); break
        await pg.fill('#' + cs[0]['id'], str(h))
        await tocar_texto(pg, tx('es', 'save'), 'igual', 'raiz', 450)
        S = await estado_app(pg)
        v = await valor_fila(pg, L)
        if S.get('hours') != horas_mes(h) or v != str(h):
            malos.append((h, S.get('hours'), v))
    R['info_1_malos'] = malos[:10]
    R['ok_1_ajustes_112'] = not malos
    R['ok_1_modelo'] = (horas_mes(40), horas_mes(48), horas_mes(60), horas_mes(112)) == (173, 208, 260, 485) and all(horas_semana(horas_mes(h)) == h for h in range(1, 113))
    R['errores_1'] = errs; await ctx.close()
    # 2 · la bienvenida con «Otro número»
    pares = [(1000000, 650000), (450000, 380000), (2500000, 1450000)]
    malos2, vistos = [], {}
    for debt, sal in pares:
        for h in ('1', '20', '37,5', '40', '48', '60', '112'):
            ctx, pg, errs = await nueva(390, 844)
            await hasta_horas(pg, str(debt), '50000', str(sal))
            ok = await boton(pg, U6['es']['ob_h_other'])
            cs = [c for c in await pg.evaluate("()=>[...document.querySelectorAll('#view input')].filter(i=>i.getClientRects().length).map(i=>i.id)")]
            if ok and cs:
                await pg.fill('#' + cs[0], h)
            await boton(pg, 'Ver mis horas')
            for _ in range(2):   # el aviso «por hora» pide tocar otra vez el mismo botón
                if not re.search(r'Tu deuda en horas de tu vida\s*[\d,]+\s*h', await vista(pg), re.I):   # el rótulo va en mayúsculas por CSS; con el número, porque la pregunta de horas también dice «tu deuda en horas de tu vida»
                    await boton(pg, 'Ver mis horas')
            txt = await vista(pg)
            m = re.search(r'Tu deuda en horas de tu vida\s*([\d,]+)\s*h', txt, re.I)
            hm = horas_mes(float(h.replace(',', '.')))
            esp = rnd(debt / (sal / hm))
            rev = int(m.group(1).replace(',', '')) if m else None
            await pg.evaluate(V8_ENTRAR); await esperar(pg, 600)  # v8: «Tus horas» en dos páginas
            from _v766 import cerrar_recorrido
            await cerrar_recorrido(pg)
            S = await estado_app(pg)
            c = await cajita(pg, await t(pg, 'eb_hours'))
            hoy = int(re.search(r'([\d,]+)\s*h', c['texto']).group(1).replace(',', '')) if c and re.search(r'([\d,]+)\s*h', c['texto']) else None
            vistos[f'{debt}_{sal}_{h}'] = (rev, hoy, S and S.get('hours'), esp, hm)
            if not (rev == esp and hoy == esp and S and S.get('hours') == hm):
                malos2.append(f'{debt}_{sal}_{h}')
            if debt == 1000000 and h == '40':
                R['ok_13_claves'] = bool(S) and sorted(k for k in S if k not in ('tips', 'toured')) == CLAVES_V8
                R['ok_13_pro_prendido'] = bool(S) and isinstance(S.get('pro'), dict) and S['pro'].get('on') is True   # 6v8.45 punto 1
                R['ok_13_startAt_hoy'] = bool(S) and S.get('startAt') == '2026-10-02'   # spec 6bu.18: AAAA-MM-DD con localISO, el día del reloj fijo
                R['ok_13_diaOk_y_marca'] = bool(S) and S.get('diaOk') is True and marca_yp_bien(S)   # spec 6bo.8 a.4 y 6bo.2 regla 8
                R['info_13_claves'] = S and sorted(S)
                R['info_13_marca'] = S and {'diaOk': S.get('diaOk'), 'nudge': S.get('nudge'), 'payday': S.get('payday')}
            R[f'errores_2_{debt}_{h}'] = errs; await ctx.close()
    R['info_2'] = vistos
    R['ok_2_revelacion_igual_hoy_y_modelo'] = not malos2
    R['info_2_malos'] = malos2
    R['ok_2_60h_400'] = vistos.get('1000000_650000_60', (None,))[0] == 400
    # 11 · S.hours = 260
    e = estado([deuda('a', 'Tarjeta', 'card', 310000, 15000, 5, apr=36), deuda('b', 'Préstamo', 'loan', 900000, 40000, 15, apr=20)],
               [pago('p1', 'a', '2026-09-05', 45000, 5000), pago('p2', 'b', '2026-09-15', 95000, 15000), pago('p3', 'a', '2026-09-20', 20000, 2000)],
               salary=650000, hours=260, tips=dict(TIPS), toured=True, name='Ana')
    hr = 650000 / 260
    ctx, pg, errs = await nueva(390, 844, est=e)
    c = await cajita(pg, await t(pg, 'eb_hours'))
    R['ok_11_hoy'] = bool(c) and f"{rnd((310000 + 900000) / hr):,} h" in c['texto']
    R['info_11_hoy'] = c and c['texto']
    # «Debés en total»: el centro de la dona
    await tocar_cajita_txt(pg, await t(pg, 'eb_hours'), 800)
    ring = await pg.evaluate("()=>{const g=document.getElementById('sheet');return g?[...g.querySelectorAll('svg text')].map(x=>x.textContent).join(' | '):''}")
    dh = sum(lr_round([310000 / hr, 900000 / hr]))
    R['ok_11_dona'] = f'{dh:,} h' in ring
    R['info_11_dona'] = (ring[:160], dh)
    await cerrar_hoja(pg)
    # historial de la Tarjeta: las horas de cada pago
    PH = horas_pagos(e)
    await pg.evaluate("()=>{shHist('a')}"); await esperar(pg, 600)   # la hoja de la deuda (lo que ya existía); se abre como la abre «dhist»
    hist = plano(await texto_hoja(pg))
    R['ok_11_historial'] = all(f'{PH[p]} h' in hist for p in ('p1', 'p3'))
    R['info_11_historial'] = (hist[:240], PH)
    await cerrar_hoja(pg)
    # CSV
    csv_txt = await pg.evaluate("()=>csv()")
    filas = [l.split('","') for l in csv_txt.splitlines()[1:]]
    col = {f[0].strip('"'): f[-1].strip('"') for f in filas}
    R['ok_11_csv'] = col.get('2026-09-05') == str(PH['p1']) and col.get('2026-09-15') == str(PH['p2']) and col.get('2026-09-20') == str(PH['p3'])
    R['info_11_csv'] = (col, PH)
    R['ok_control_11_no_es_173'] = rnd((310000 + 900000) / (650000 / 173)) != rnd((310000 + 900000) / hr)
    R['errores_11'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t66-u6a', caso)
