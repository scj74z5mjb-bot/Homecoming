"""k104_k105_todo.py · v7.116, spec 116-Q56 (K104 y K105, en 6bu.9): «lo que se debe» se mide con el plan que se muestra. Usa assert.

Regla 12: lo escribió un agente que NO escribió el spec ni escribe el código, desde 6bu.9 y 116-Q56 (commit cc466824), partiendo de la prueba de
Revisión `/mnt/project-files/revision/2026-11-14-v7116-mate-guiones/h1h2-15nov/aviso_todo.py` (casos W, Wc, Q y Qc). Reloj fijo: 13 nov 2026,
10:00 de Costa Rica. De la app se usa lo que ya existía en la v7.115 para llegar (wizOpen, shBudget, los campos y botones) y para leer (S,
monthPayments, wizMins, mins, el texto de la pantalla). Lo esperado sale del spec, no de la app.

La regla (116-Q56): si sale «Con ese monto pagás todas tus deudas de una vez» (wz_budget_all), el plan guardado dice «este mes»: Tu plan dice
«Terminás todo este mes.» (plan_end_now), la cajita del paso 5 dice «Terminás nov. 2026 este mes» y cada fila de «Cuánto va a cada deuda este
mes» con saldo queda en cero (clears) o ya está pagada. Y el monto guardado (S.budget) es el más chico que lo logra: con ₡1 menos, escrito en el
mismo lugar, no sale el aviso y Tu plan ya no dice «este mes».

Lugares (6bu.9, 116-Q13): paso2 (wBudget en Armá tu plan, el aviso en wBudgetR, y «Listo» al final), paso5 (la fila «Lo de más» del paso 5,
wMore5 con Enter, toast, y «Listo») y bAmt («Cuánto pago al mes», toast al guardar). En los tres se escribe ₡5,000,000 de más.

Estados (lo de Revisión, más dos):
  h1     H1 · Tarjeta Roja ₡392,000 al 36 % (mín. ₡20,000, vence el 5) con un pago del 3 nov de ₡20,000 (₡12,000 de interés), y Préstamo del
         banco ₡720,000 al 24 % con póliza ₡5,000 (cuota ₡36,000). La v7.116 de 09759673 guardaba ₡1,143,160 y el préstamo quedaba con ₡8,240.
  h1c    control de H1, sin el pago (Tarjeta Roja ₡400,000): el ejemplo de 6bu.9, lo que se debe es ₡1,151,400.
  h2     H2 · Préstamo Verde ₡100,000 al 24 % (mín. ₡10,000) y ₡50,000 pagados el 3 nov a una deuda quitada («Tarjeta Vieja»): hacen falta
         ₡152,000 (116-Q56; 09759673 guardaba ₡102,000).
  h2c    control de H2, sin el pago a la quitada: ₡102,000.
  h12    las dos cosas juntas: el estado de H1 más ₡50,000 pagados el 3 nov a la deuda quitada.
  cent   céntimos: el ejemplo de 6bu.9 (₡100,000 y ₡200,000 al 10 %, ₡300,001 al 7 %) con un pago del 2 nov de ₡10,000.50 (₡833.33 de interés)
         a la primera y ₡25,000.25 pagados a una deuda quitada.
  centc  control: el ejemplo de 6bu.9 sin pagos; lo que se debe es ₡604,252.
  n2     116-Q57: el escenario i=104 de bu_todo t16 (semilla 7116), con nombres propios: avalancha, Préstamo del banco ₡1,511,506.50 al 51.51 %
         con póliza ₡2,350.50, una compra a cuotas en su última cuota (₡14,996.50) y Tarjeta Roja ₡1,869,128.50 al 51.51 % con un pago del 2 nov
         de ₡18,691.29 y ₡81,466.90 de interés anotado (más que el pago). Ahí «Terminás» puede decir «este mes» con una fila que no queda en cero.
  u57    116-Q57: el i=57 de bu_todo t16: un préstamo de ₡2,257,146 al 36.48 % (cuota ₡112,857.30, póliza ₡5,000) con su pago del 2 nov.

Casos: <estado>_<lugar> (27). Las claves:
  ok_control_con_5M_dice_este_mes    Tu plan, el paso 5 y las filas dicen «este mes» con lo guardado (pasa con la v7.115, que guarda ₡5,056,000;
                                     falla con 09759673 en H1, H2 y h12).
  ok_control_si_avisa_es_este_mes    si salió el aviso, lo de arriba se cumple (pasa con la v7.115, que no avisa).
  ok_control_si_avisa_cada_fila_queda_en_cero_116Q57   si salió el aviso, toda fila no quitada de «Cuánto va» queda en cero (clears), está
                                     pagada o no tiene saldo (116-Q57, commit edeccd52). Las filas se leen en la pantalla (#splitCard,
                                     «con esto queda en cero» o «pagado el …»); con una sola deuda con saldo (h2, h2c, u57) esa tarjeta no
                                     sale y se sigue con monthPayments, el mismo dato del código (info: fuente_filas).
  ok_control_menos_1_sin_aviso       con lo guardado − ₡1 en el mismo lugar no sale el aviso.
  ok_aviso_sale                      con ₡5,000,000 de más sale el aviso (6bu.9; falla con la v7.115).
  ok_monto_minimo                    con lo guardado − ₡1, Tu plan ya no dice «Terminás todo este mes.» o alguna fila ya no queda en cero
                                     (116-Q57: lo más chico que cumple las dos cosas; antes pedía también que el paso 5 cambiara) (falla con la
                                     v7.115, que no recorta; falla con un mutante que guarda ₡1 de más).
  ok_monto_del_spec                  en h1c, h2, h2c y centc, lo guardado es la cifra del spec (₡1,151,400, ₡152,000, ₡102,000, ₡604,252).

Medido el 16 nov (Chromium, reloj fijo), con 116-Q57 (27 casos):
  · cc466824/edeccd52 (app de 09759673): fallan h1_paso2, h1_paso5, los tres de h2, h12 y cent, y n2 y u57 en el paso 2 y el paso 5 (los
    control_ de «este mes» y de las filas; en h2 también ok_monto_del_spec, guarda ₡102,000). Pasan h1_bAmt, n2_bAmt, u57_bAmt y los controles
    h1c, h2c y centc.
  · la opción A del constructor (pide solo «Terminás este mes», sin las filas): pasan los 21 de antes y fallan los 6 de n2 y u57 (control_ de
    las filas y de «este mes»: en n2 y u57, con lo guardado, una fila no queda en cero).
  · la opción B del constructor (también las filas; index_B.html, todavía no está en origin/proto/v7116): pasan los 27.
  · v7.115 (a6787f8f): pasan todos los ok_control_; fallan solo ok_aviso_sale, ok_monto_minimo y ok_monto_del_spec (no avisa ni recorta).
  · mutante que guarda ₡1 de más en «Cuánto pago al mes»: fallan los nueve _bAmt (ok_monto_minimo y ok_control_menos_1_sin_aviso).

Uso (desde pruebas/):  CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python v7116/k104_k105_todo.py   (APPDIR=copia; SOLO=h1_paso2)
Solo Chromium; no comprobado en iPhone.
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _c116 as C  # noqa: E402
import _campos as K  # noqa: E402

AVISO = 'Con ese monto pagás todas tus deudas de una vez.'   # wz_budget_all (6bu.11)
TU_PLAN = 'Terminás todo este mes.'                         # plan_end_now
PASO5 = 'Terminás nov. 2026 este mes'                       # la cajita del paso 5 (wz5_k_end, el mes corto y «este mes»), con el reloj fijo
MAS = 5000000


def _tarjeta(saldo):
    return C.deuda('a', 'Tarjeta Roja', 'card', saldo, 20000, 5, apr=36)


def _prestamo():
    return C.deuda('b', 'Préstamo del banco', 'loan', 720000, 36000, 20, apr=24, ins=5000)


QUITADA = C.pago('q1', 'gone1', '2026-11-03', 50000, interest=0, name='Tarjeta Vieja')


def estados():
    pa = C.pago('p1', 'a', '2026-11-03', 20000, interest=12000)
    ce = [C.deuda('c1', 'Tarjeta Azul', 'card', 100000, 5000, 8, apr=10), C.deuda('c2', 'Préstamo Gris', 'loan', 200000, 8000, 12, apr=10),
          C.deuda('c3', 'Préstamo Verde', 'loan', 300001, 9000, 22, apr=7)]
    ce_p = [dict(ce[0], balance=90832.83)] + ce[1:]   # ₡10,000.50 − ₡833.33 de interés = ₡9,167.17 de capital
    return {
        'h1': (C.estado([_tarjeta(392000), _prestamo()], [pa], budget=100000, salary=1500000), None),
        'h1c': (C.estado([_tarjeta(400000), _prestamo()], [], budget=100000, salary=1500000), 1151400),
        'h2': (C.estado([C.deuda('b', 'Préstamo Verde', 'loan', 100000, 10000, 20, apr=24)], [QUITADA], budget=60000, salary=1500000), 152000),
        'h2c': (C.estado([C.deuda('b', 'Préstamo Verde', 'loan', 100000, 10000, 20, apr=24)], [], budget=60000, salary=1500000), 102000),
        'h12': (C.estado([_tarjeta(392000), _prestamo()], [pa, QUITADA], budget=100000, salary=1500000), None),
        'cent': (C.estado(ce_p, [C.pago('p1', 'c1', '2026-11-02', 10000.50, interest=833.33),
                                 C.pago('q1', 'gone1', '2026-11-04', 25000.25, interest=0, name='Tarjeta Vieja')], budget=50000, salary=1500000), None),
        'centc': (C.estado(ce, [], budget=50000, salary=1500000), 604252),
        # 116-Q57: el i=104 de bu_todo t16 (semilla 7116), con nombres propios: interés anotado (₡81,466.90) mayor que el pago (₡18,691.29)
        'n2': (C.estado([C.deuda('d0', 'Préstamo del banco', 'loan', 1511506.5, 15115.07, 13, apr=51.51, ins=2350.5),
                         C.deuda('d1', 'Compra de la refri', 'cuotas', 14996.5, 14996.5, 18, apr=0),
                         C.deuda('d2', 'Tarjeta Roja', 'card', 1869128.5, 18691.29, 5, apr=51.51)],
                        [C.pago('p2', 'd2', '2026-11-02', 18691.29, interest=81466.9)], budget=300000, salary=3000000, method='avalanche'), None),   # en t16 el pago era mínimos + ₡1,000; con eso Armá tu plan no pasa del paso 2 y no se llega a la fila del paso 5
        # 116-Q57: el i=57 de bu_todo t16: una deuda con céntimos en la cuota y un pago de este mes
        'u57': (C.estado([C.deuda('d0', 'Préstamo del banco', 'loan', 2257146, 112857.3, 14, apr=36.48, ins=5000)],
                         [C.pago('p0', 'd0', '2026-11-02', 112857.3, interest=500)], budget=113857.3, salary=3000000, method='avalanche'), None),
    }


async def terminar(pg):
    for _ in range(8):
        st = await pg.evaluate("()=>wiz&&wiz.step")
        if st is None or st == 5:
            break
        if st == 4 and await pg.locator('.wiz [data-action=wiz-choose]').count():
            await pg.locator('.wiz [data-action=wiz-choose]').first.click(); await C.esperar(pg, 400); continue
        await K.clic(pg, '.wiz [data-action=wiz-next]', 450)
    await K.clic(pg, '.wiz [data-action=wiz-finish]', 900)


async def mins_de(pg, lugar):
    """Los mínimos que el lugar suma a lo de más (wizMins en Armá tu plan, mins en «Cuánto pago al mes»)."""
    if lugar == 'bAmt':
        return await pg.evaluate("()=>mins()")
    await K.wiz_al(pg, 2)
    m = await pg.evaluate("()=>wizMins()")
    await K.ev(pg, "()=>{closeSheet(true);wiz=null;render(true)}", 300)
    return m


async def poner(pg, lugar, mas):
    """Escribe lo de más en el lugar y guarda. Devuelve si salió el aviso."""
    texto = f'{mas:,}'
    t0 = await C.ahora(pg)
    if lugar == 'paso2':
        await K.wiz_al(pg, 2)
        await pg.fill('#wBudget', texto); await C.esperar(pg, 300)
        r = C.norm(await pg.evaluate("()=>{const r=document.getElementById('wBudgetR');return r?r.innerText:''}"))
        aviso = AVISO in r
        await K.clic(pg, '.wiz [data-action=wiz-next]', 450)
        await terminar(pg)
    elif lugar == 'paso5':
        await K.wiz_more5(pg)
        await pg.fill('#wMore5', texto)
        await pg.press('#wMore5', 'Enter'); await C.esperar(pg, 600)
        aviso = AVISO in ' '.join(await C.toasts(pg, t0))
        await K.clic(pg, '.wiz [data-action=wiz-finish]', 900)
    else:
        await K.ev(pg, "()=>{closeSheet(true);shBudget()}", 500)
        await pg.fill('#bAmt', texto)
        await K.clic(pg, '#sheet [data-action=budget-save]', 700)
        aviso = AVISO in ' '.join(await C.toasts(pg, t0))
    return aviso


async def leer(pg):
    d = {'budget': await pg.evaluate("()=>S.budget"), 'wiz_abierto': await pg.evaluate("()=>!!wiz")}
    await C.ir(pg, 'debts')
    # 116-Q57: las filas de «Cuánto va a cada deuda» se leen en la pantalla (#splitCard). Con una sola deuda con saldo (h2, h2c, u57) esa
    # tarjeta no sale y se sigue con monthPayments (C.filas_cuanto_va lo dice en 'fuente_filas').
    d['filas_en_cero'], d['filas'], d['fuente_filas'] = await C.filas_cuanto_va(pg)
    v = C.norm(await pg.evaluate("()=>document.getElementById('view').innerText"))
    d['tu_plan_este_mes'] = TU_PLAN in v
    i = v.find('Terminás todo'); d['tu_plan'] = v[i:i + 60] if i >= 0 else None
    await K.wiz_al(pg, 5)
    w = C.norm(await pg.evaluate("()=>{const w=document.querySelector('.wiz');return w?w.innerText:''}"))
    d['paso5_este_mes'] = PASO5 in w
    i = w.find('Terminás'); d['paso5'] = w[i:i + 60] if i >= 0 else None
    return d


def caso(nombre, lugar):
    async def fn(b):
        R = {}
        est, cifra = estados()[nombre]
        ctx, pg, errs = await C.abrir(b, est)
        aviso = await poner(pg, lugar, MAS)
        d = await leer(pg)
        R['info_con_5M'] = dict(d, aviso=aviso)
        R['errores'] = list(errs); await ctx.close()
        este_mes = (not d['wiz_abierto']) and d['tu_plan_este_mes'] and d['paso5_este_mes'] and d['filas_en_cero']
        C.ok(R, 'control_con_5M_dice_este_mes', este_mes, R['info_con_5M'])
        C.ok(R, 'control_si_avisa_es_este_mes', (not aviso) or este_mes, R['info_con_5M'])
        C.ok(R, 'control_si_avisa_cada_fila_queda_en_cero_116Q57', (not aviso) or d['filas_en_cero'], d['filas'])
        C.ok(R, 'aviso_sale', aviso, R['info_con_5M'])
        if cifra is not None:
            C.ok(R, 'monto_del_spec', abs(d['budget'] - cifra) < .005, {'guardado': d['budget'], 'spec': cifra})
        # ₡1 menos, en el mismo lugar, en una página nueva con el mismo estado
        ctx, pg, errs = await C.abrir(b, est)
        m = await mins_de(pg, lugar)
        menos = int(round(d['budget'] - 1 - m))
        if menos >= 0:
            aviso1 = await poner(pg, lugar, menos)
            d1 = await leer(pg)
            R['info_menos_1'] = dict(d1, mins=m, lo_de_mas=menos, aviso=aviso1)
            C.ok(R, 'control_menos_1_sin_aviso', not aviso1, R['info_menos_1'])
            # 116-Q57: lo más chico con lo que Tu plan dice «este mes» Y cada fila queda en cero; con ₡1 menos, alguna de las dos ya no
            C.ok(R, 'monto_minimo', not (d1['tu_plan_este_mes'] and d1['filas_en_cero']) and abs(d1['budget'] - (d['budget'] - 1)) < .005, R['info_menos_1'])
        else:
            C.ok(R, 'monto_minimo', False, {'mins': m, 'guardado': d['budget']})
        R['errores_menos_1'] = list(errs); await ctx.close()
        return R
    return fn


CASOS = [(f'{e}_{l}', caso(e, l)) for e in ('h1', 'h1c', 'h2', 'h2c', 'h12', 'cent', 'centc', 'n2', 'u57') for l in ('paso2', 'paso5', 'bAmt')]

if __name__ == '__main__':
    C.correr(CASOS, 'v7116/k104_k105_todo.py (spec 116-Q56, 6bu.9)')
