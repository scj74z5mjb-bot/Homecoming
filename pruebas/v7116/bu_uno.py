"""bu_uno.py · v7.116, spec 6bu.17 (b1-2): en los campos que piden más que 0, un monto menor que ₡1 cuenta como 0. Usa assert.

Regla 12: lo escribió un agente que NO escribió el spec ni escribe el código, desde 6bu.17. Reloj fijo: 13 nov 2026, 10:00 de Costa Rica.
Los montos se escriben (fill). Lo guardado se lee con la columna `leer` de _campos.py; el aviso, donde dice la tabla de 6bu.17.

Casos (SOLO=caso):
 Fallan con la v7.115:
  u_<campo>     «0,01» y «0,99» en onbIn paso 2 y 3 (`ob_err`), wBal (`wz_err_bal`), wMin (`wz_err_min`), dMin de una compra a cuotas
                (`wz_err_min`), pTotal y xAmt (`ob_err` en el toast) y fAmt (`ob_err` en fErr) → no se guarda y sale el aviso.
  u_ya_pague    deuda con ₡100,000 que pagar este mes: «0,01» en «Ya pagué» → S.payments no crece y Hoy sigue pidiendo ₡100,000.
  u_stickers    cinco «Anotar un pago extra» de ₡0,01 → S.earned igual.
  u_040_030     deuda con ₡0,40: «0,30» en «Ya pagué» y en «Anotar un pago extra» → `ob_err` y nada anotado.
 Controles (pasan con la v7.115 y con la v7.116):
  u_uno         «1» se guarda en cada campo de la tabla.                     Mutante: pedir 2 o más.
  u_cero        «0» da lo mismo que en la v7.115 (lo guardado y el aviso).   Mutante: otro aviso con 0 en pTotal.
  u_040_040     con la deuda de ₡0,40, «0,40» en «Ya pagué» y en «Anotar un pago extra» se guarda y la deja en ₡0.   Mutante: pago < ₡1 rechazado siempre.

Uso (desde pruebas/):  CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python v7116/bu_uno.py   (APPDIR=copia; V115=carpeta)
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _c116 as C  # noqa: E402
import _campos as K  # noqa: E402

CUOTAS = K.base(); CUOTAS['debts'].append(C.deuda('c', 'Compra de la refri', 'cuotas', 300000, 50000, 10, apr=0))
FILAS = {
    'onbIn_paso2': ('ob_err', None), 'onbIn_paso3': ('ob_err', None), 'wBal': ('wz_err_bal', None), 'wMin': ('wz_err_min', None),
    'dMin_cuotas': ('wz_err_min', None), 'pTotal': ('ob_err', None), 'xAmt': ('ob_err', None), 'fAmt': ('ob_err', None),
}
DMIN_C = dict(K.POR_NOMBRE['dMin'], nombre='dMin_cuotas', est=CUOTAS, ir=lambda pg: K.ev(pg, "()=>shDebt('c')", 550),
              leer="()=>S.debts.find(d=>d.id==='c').min")


def fila(nm):
    return DMIN_C if nm == 'dMin_cuotas' else K.POR_NOMBRE[nm]


async def probar(b, nm, x, carpeta=None, sin_poliza=False):
    f = fila(nm)
    ctx, pg, errs = await K.preparar(b, f, carpeta=carpeta)
    if sin_poliza and await pg.locator('#wIns').count():
        await pg.fill('#wIns', '')  # 6bu.16: con póliza ₡1,000 y cuota ₡1 sale ins_bad; «Póliza 0 o vacía, como hoy (sin póliza)»
    if nm == 'fAmt':
        await pg.evaluate("()=>{}")
    g0 = await pg.evaluate(f['leer'])
    await pg.fill(f['sel'], x); await C.esperar(pg, 120)
    t0 = await C.ahora(pg)
    await f['guardar'](pg); await C.esperar(pg, 200)
    g1 = await pg.evaluate(f['leer'])
    av = await K.aviso(pg, f, t0)
    n = await pg.evaluate("()=>S.payments?S.payments.length:0")
    await ctx.close()
    return g0, g1, av, n, errs


_TXT = {}


async def texto(b, k):
    """El texto de una clave que ya existe (wz_err_bal, wz_err_min), leído de la v7.115: 6bu.17 dice «como hoy con 0»."""
    if k in C.TX['es']:
        return C.TX['es'][k]
    if k not in _TXT:
        ctx, pg, errs = await C.abrir(b, None, carpeta=C.v115())
        _TXT[k] = await pg.evaluate(f"()=>I18N.es.{k}")
        await ctx.close()
    return _TXT[k]


def c_campo(nm):
    async def fn(b):
        R = {}
        aviso = FILAS[nm][0]
        txt = await texto(b, aviso)
        R['info_texto_' + aviso] = txt
        for x in ('0,01', '0,99'):
            g0, g1, av, n, errs = await probar(b, nm, x)
            k = x.replace(',', '_')
            C.ok(R, f'{k}_no_se_guarda', g1 == g0 or g1 is None or (nm == 'fAmt' and g1 == 0), {'antes': g0, 'despues': g1})
            C.ok(R, f'{k}_sale_{aviso}', any(txt in (a or '') for a in av), av)
            R[f'errores_{k}'] = errs
        return R
    return fn


def cien():
    return C.estado([C.deuda('a', 'Tarjeta Roja', 'card', 100000, 100000, 20, apr=0), C.deuda('o', 'Préstamo Grande', 'loan', 2000000, 80000, 25, apr=24)],
                    budget=180000, salary=1500000, essentials=400000)


async def c_ya_pague(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, cien())
    n0 = await pg.evaluate("()=>S.payments.length")
    await K.ev(pg, "()=>{closeSheet(true);shPay('a')}", 600)
    await pg.fill('#pTotal', '0,01')
    t0 = await C.ahora(pg)
    await K.clic(pg, '#sheet [data-action=pay-confirm]', 700)
    if await pg.locator('#sheet [data-action=pay-all]').count():
        await pg.locator('#sheet [data-action=pay-all]').nth(1).click(); await C.esperar(pg, 700)
    av = await C.toasts(pg, t0); n1 = await pg.evaluate("()=>S.payments.length")
    await C.ir(pg, 'today')
    hoy = C.norm(await pg.evaluate("()=>document.getElementById('view').innerText"))
    C.ok(R, 'S_payments_no_crece', n1 == n0, {'antes': n0, 'despues': n1})
    C.ok(R, 'sale_ob_err', C.tx('ob_err') in av, av)
    C.ok(R, 'control_hoy_sigue_pidiendo_100000', '₡100,000' in hoy, hoy[:300])
    R['errores'] = errs; await ctx.close()
    return R


async def extra(pg, id_, x):
    await K.ev(pg, f"()=>{{closeSheet(true);shExtra();const s=$('xDebt');if(s){{s.value='{id_}';s.dispatchEvent(new Event('change',{{bubbles:true}}))}}}}", 600)
    await pg.fill('#xAmt', x)
  # 6v8.78 (P210): la pregunta «¿De dónde salió?» sale siempre; sin contestar no guarda. «De otro lado» es lo que hacía antes
    if await pg.locator('#xFromSeg [data-v=otro]').is_visible(): await pg.click('#xFromSeg [data-v=otro]'); await pg.wait_for_timeout(200)
    t0 = await C.ahora(pg)
    await K.clic(pg, '#sheet [data-action=extra-confirm]', 700)
    return await C.toasts(pg, t0)


async def c_stickers(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, K.base())
    await C.esperar(pg, 800)
    e0 = await pg.evaluate("()=>JSON.stringify((S.earned||[]).slice().sort())")
    for _ in range(5):
        await extra(pg, 'a', '0,01')
    await K.ev(pg, "()=>{closeSheet(true);render(true)}", 800)
    e1 = await pg.evaluate("()=>JSON.stringify((S.earned||[]).slice().sort())")
    C.ok(R, 'S_earned_igual', e0 == e1, {'antes': e0, 'despues': e1, 'pagos': await pg.evaluate("()=>S.payments.length")})
    R['errores'] = errs; await ctx.close()
    return R


def cuarenta():
    return C.estado([C.deuda('m', 'Tarjeta Roja', 'card', 0.40, 1000, 20, apr=0), C.deuda('o', 'Préstamo Grande', 'loan', 2000000, 80000, 25, apr=24)],
                    budget=180000, salary=1500000, essentials=400000)


async def ya_pague(pg, id_, x):
    await K.ev(pg, f"()=>{{closeSheet(true);shPay('{id_}')}}", 600)
    await pg.fill('#pTotal', x)
    t0 = await C.ahora(pg)
    await K.clic(pg, '#sheet [data-action=pay-confirm]', 700)
    if await pg.locator('#sheet [data-action=pay-all]').count():
        await pg.locator('#sheet [data-action=pay-all]').nth(1).click(); await C.esperar(pg, 700)
    return await C.toasts(pg, t0)


async def c_040_030(b):
    R = {}
    for donde in ('ya_pague', 'extra'):
        ctx, pg, errs = await C.abrir(b, cuarenta())
        n0 = await pg.evaluate("()=>S.payments.length")
        av = await (ya_pague(pg, 'm', '0,30') if donde == 'ya_pague' else extra(pg, 'm', '0,30'))
        r = await pg.evaluate("()=>({n:S.payments.length,bal:S.debts.find(d=>d.id==='m').balance})")
        C.ok(R, f'{donde}_0_30_nada_anotado', r['n'] == n0 and abs(r['bal'] - .4) < .001, r)
        C.ok(R, f'{donde}_0_30_sale_ob_err', C.tx('ob_err') in av, av)
        R['errores_' + donde] = errs; await ctx.close()
    return R


async def c_040_040(b):
    R = {}
    for donde in ('ya_pague', 'extra'):
        ctx, pg, errs = await C.abrir(b, cuarenta())
        n0 = await pg.evaluate("()=>S.payments.length")
        await (ya_pague(pg, 'm', '0,40') if donde == 'ya_pague' else extra(pg, 'm', '0,40'))
        r = await pg.evaluate("()=>({n:S.payments.length,bal:S.debts.find(d=>d.id==='m').balance})")
        C.ok(R, f'control_{donde}_0_40_se_guarda_y_queda_en_0', r['n'] == n0 + 1 and abs(r['bal']) < .001, r)
        R['errores_' + donde] = errs; await ctx.close()
    return R


async def c_uno(b):
    R = {}
    for nm in FILAS:
        g0, g1, av, n, errs = await probar(b, nm, '1', sin_poliza=(nm == 'wMin'))
        bien = g1 is not None and (abs(g1 - 1) < .005 or (nm == 'fAmt' and abs(g1 - (g0 or 0) - 1) < .005))
        C.ok(R, f'control_{nm}_1_se_guarda', bien, {'antes': g0, 'despues': g1, 'avisos': av})
        R['errores_' + nm] = errs
    return R


async def c_cero(b):
    R = {}
    for nm in FILAS:
        ga = await probar(b, nm, '0')
        gv = await probar(b, nm, '0', carpeta=C.v115())
        C.ok(R, f'control_{nm}_0_igual_a_la_v7115', ga[1] == gv[1] and ga[2] == gv[2], {'app': ga[1:3], 'v115': gv[1:3]})
        R['errores_' + nm] = ga[4] + gv[4]
    return R


CASOS = [(f'u_{nm}', c_campo(nm)) for nm in FILAS] + [('u_ya_pague', c_ya_pague), ('u_stickers', c_stickers), ('u_040_030', c_040_030),
                                                     ('u_uno', c_uno), ('u_cero', c_cero), ('u_040_040', c_040_040)]

if __name__ == '__main__':
    C.correr(CASOS, 'v7116/bu_uno.py (spec 6bu.17)')
