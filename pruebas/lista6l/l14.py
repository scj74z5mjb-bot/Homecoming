"""(spec 6l Q decidido, 5 oct: lo de más ya no va a «Faltan de anotar»; ver ok_reparto_faltan_solo_su_pago) l14 · arreglo 1, filas, con «Faltan de anotar» (spec 6l S): «Con «Todas mis deudas» o «Faltan de anotar», las filas dicen «₡150,000 al mes · 20% ·
toca pagar el 15». […] Con lo de más, la fila dice «₡20,000 + ₡5,000», sin palabra.»
Bienvenida 100,000 (pago 20,000); en Deudas, «+ Agregar una deuda»: Tarjeta 80,000 al 30 %, mínimo 5,000. Queda «Faltan de anotar» 20,000 con su
pago de 4,000 (6l N, K-2), y es la más pequeña: lo de más (20,000 − 9,000 = 11,000) va a ella. En Deudas su fila dice «₡4,000 al mes · 20% ·
toca pagar el 15»; en Tu plan, «Cuánto va a cada deuda», su fila dice «₡4,000 + ₡11,000 · toca pagar el 15» (sin «cuota»). La fila de la tarjeta,
que sí es tuya, sigue diciendo «mínimo» (guardia). Si el paso 5 de Armá tu plan muestra «Faltan de anotar» (arreglos de v7.55, 6l Q), su fila
tampoco dice «cuota» ni «mínimo» (con v7.55 sin esos arreglos la fila no está: «info_paso5_fila_faltan» es None)."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comun import *
from l08 import agregar_deuda

PAL = re.compile(r'\b(cuota|cuotas|mínimo|mínimos)\b', re.I)


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(reloj='2026-10-02T10:00:00-06:00', reducir=True)
    await bienvenida(pg, '100000', '20000', '900000')
    await agregar_deuda(pg, 'Tarjeta', '80000', '5000', '30', '10')
    filas = dict(await filas_deudas(pg))
    R['filas'] = filas
    # v8 (spec 6v8.1 fila 31): en «El camino a casa» la línea de cada parada es la de «Cuánto va a cada deuda este mes» con «Este mes {amt}» delante
    # (la tasa sale de la lista); «Faltan de anotar» sigue sin palabra y Tarjeta sigue diciendo «mínimo»
    if await pg.locator('#view .rc-ruta small.rc-linea-chica').count():
        R['ok_fila_faltan'] = filas.get('Faltan de anotar') == 'Este mes ₡4,000 · toca pagar el 15'
        R['ok_fila_tarjeta_sigue'] = filas.get('Tarjeta') == 'Este mes ₡16,000 · mínimo ₡5,000 + ₡11,000 · toca pagar el 10'
    else:
        R['ok_fila_faltan'] = filas.get('Faltan de anotar') == '₡4,000 al mes · 20% · toca pagar el 15'
        R['ok_fila_tarjeta_sigue'] = filas.get('Tarjeta') == 'mínimo ₡5,000 · 30% · toca pagar el 10'
    rep = dict(await filas_plan(pg))
    R['cuanto_va'] = rep
    fr = rep.get('Faltan de anotar') or ''
    # spec 6l Q decidido (5 oct): lo de más nunca va a «Faltan de anotar»; los ₡11,000 van a Tarjeta y ella recibe solo su pago, sin «+» y sin palabra
    # (antes: ok_reparto_faltan_sin_palabra con «₡4,000 + ₡11,000»)
    R['ok_reparto_faltan_solo_su_pago'] = '+' not in fr and 'toca pagar el 15' in fr and not PAL.search(fr) and rep.get('Tarjeta', '').startswith('mínimo ₡5,000 + ₡11,000')
    R['ok_reparto_tarjeta_sigue'] = rep.get('Tarjeta', '').startswith('mínimo')
    # paso 5 de Armá tu plan (cuando la muestra)
    await abrir_armar_plan(pg)
    await wiz_hasta(pg, 2)
    for _ in range(4):
        if await paso_wiz(pg) == 5: break
        sel = '.wiz [data-action=wiz-choose]' if await pg.locator('.wiz [data-action=wiz-choose]').count() else '.wiz [data-action=wiz-next]'
        if not await pg.locator(sel).count(): break
        await pg.click(sel); await esperar(pg, 450)
    R['info_paso'] = await paso_wiz(pg)
    f5 = await pg.evaluate("""()=>{const r=[...document.querySelectorAll('.wiz .wz-row')].find(x=>x.innerText.trim().startsWith('Faltan de anotar'));
      return r?r.innerText.replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim():null}""")
    R['info_paso5_fila_faltan'] = f5
    R['ok_paso5_fila_faltan_sin_palabra'] = f5 is None or not PAL.search(f5)
    R['errores'] = errs; await ctx.close(); return R

if __name__ == '__main__':
    correr('l14', caso)
