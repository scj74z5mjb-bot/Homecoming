"""t09 · 6bo.13 punto 9 · EL ORDEN (6bo.6 regla 4): el «Ya pagué» de la fila del mes siguiente de una deuda NO sale mientras esa deuda tenga una fila del mes de hoy sin pagar
(`monthDone`, que cuenta también el modo «cubierto»). Así el interés del adelanto se calcula sobre el saldo que queda (E14b deja ₡833 que no se deben si se anota fuera de orden).

Estado (febrero de 2027, día de pago 30, hoy 28 feb): Banco (día 28) con DOS filas en la ventana, 28 feb y 28 mar; el 28 feb a medias (se pagó el 40 % del mínimo este mes);
Préstamo (10) ya pagado. La hoja de «Sí» muestra las filas Banco 28 feb (pendiente), Banco 28 mar (en espera) y las demás:
  · la fila de marzo del Banco no se puede elegir ni anotar (su selector está deshabilitado y el botón «Ya pagué» no apunta a ella), mientras la de febrero siga sin pagar;
  · se anota lo que falta de febrero (hoja sin tocar); entonces la de marzo sí se puede elegir y su «Ya pagué» abre con el interés de marzo (sobre el saldo que quedó).
Caso `cubierto`: la deuda cubierta por el pago de la bienvenida (modo «cubierto», cuenta como hecha este mes) deja anotar el mes siguiente en seguida.
Mutante: no mirar `monthDone` (dejar elegir la fila de marzo con febrero sin pagar): `febrero_a_medias` falla en «no se puede elegir». Otro: mirar solo si hay pagos (en vez de `monthDone`):
el caso a medias (con un pago) deja elegir marzo y falla.
"""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _p006 import *  # noqa: F401,F403


def estado():
    d = [deuda('p', 'Préstamo', 'loan', 1200000, 60000, 10, apr=20), deuda('b', 'Banco', 'loan', 2000000, 80000, 28, apr=18)]
    return est(d, [pago_mes('o1', 'p', '2027-02-10'), pago_mes('o2', 'b', '2027-02-01', 32000)], payday=30, budget=140000)


JS_FILAS = "()=>{" + JS_N + r"""
 const s=document.getElementById('sheet');if(!s)return [];
 const sel=s.querySelector('#mpPay');
 return [...s.querySelectorAll('.mp-row')].map(r=>{const p=r.querySelector('.mp-pick');return {id:r.getAttribute('data-id'),mes:r.getAttribute('data-mes'),done:r.classList.contains('done'),
   pick_deshabilitado:!!p&&(p.disabled||p.getAttribute('aria-disabled')==='true'),elegida:r.classList.contains('sel'),pago_id:sel?sel.getAttribute('data-id'):null,pago_mes:sel?sel.getAttribute('data-mes'):null}})}"""


async def febrero_a_medias(nueva):
    ctx, pg, errs = await abrir(nueva, estado(), '2027-02-28')
    R = {}
    R0, c, forma, t = await verificar(pg, None, 'a_', nudge={})
    R.update(R0)
    R['ok_a_dos_filas_del_banco'] = t is not None and [(r[0], r[1]) for r in leidas_filas(t) if r[0] == 'b'] == [('b', '2027-02'), ('b', '2027-03')]
    h = await tocar_si(pg)
    R['ok_hoja'] = bool(h)
    filas = await pg.evaluate(JS_FILAS)
    marzo = [f for f in filas if f['id'] == 'b' and f['mes'] == '2027-03']
    feb = [f for f in filas if f['id'] == 'b' and f['mes'] == '2027-02']
    R['ok_las_dos_filas_estan'] = len(marzo) == 1 and len(feb) == 1
    R['ok_marzo_no_se_puede_elegir'] = bool(marzo) and marzo[0]['pick_deshabilitado'] and not marzo[0]['elegida']
    R['ok_el_ya_pague_no_apunta_a_marzo'] = all(not (f['pago_id'] == 'b' and f['pago_mes'] == '2027-03') for f in filas)
    # se toca la fila de marzo igual (un toque en la fila): no cambia nada
    if marzo:
        fila = pg.locator('#sheet .mp-row[data-id="b"][data-mes="2027-03"]').first
        await fila.click(force=True); await esperar(pg, 300)
        f2 = await pg.evaluate(JS_FILAS)
        R['ok_tocar_marzo_no_lo_elige'] = all(not (f['pago_id'] == 'b' and f['pago_mes'] == '2027-03') for f in f2)
    # se anota lo que falta de febrero (la hoja sin tocar): ahora marzo sí
    feb_pend = [f for f in filas if f['id'] == 'b' and f['mes'] == '2027-02' and not f['done']]
    R['ok_febrero_pendiente'] = bool(feb_pend)
    hechas = await anotar_en_hoja_abierta(pg, filtro_id=None, tope=1)
    R['info_primera_anotada'] = hechas
    f3 = await pg.evaluate(JS_FILAS)
    marzo3 = [f for f in f3 if f['id'] == 'b' and f['mes'] == '2027-03']
    R['ok_despues_de_febrero_marzo_se_puede_elegir'] = bool(marzo3) and not marzo3[0]['pick_deshabilitado'] or any(f['pago_id'] == 'b' and f['pago_mes'] == '2027-03' for f in f3)
    s = await estado_app(pg)
    R['ok_el_primer_pago_fue_de_febrero'] = hechas and hechas[0][1] in ('2027-02', None) and not any(p.get('mes') for p in s['payments'])
    await cerrar(pg); await cerrar(pg)
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


async def cubierto(nueva):
    """El pago de la bienvenida (sin deuda a la que ir) cubre el pago al mes (modo «cubierto», d1State: R ≤ 0): el Banco, sin pagos propios este mes, cuenta como hecho
    (`monthDone` lo cuenta) y no tiene fila de febrero; la de marzo se puede elegir enseguida."""
    d = [deuda('p', 'Préstamo', 'loan', 1200000, 60000, 10, apr=20), deuda('b', 'Banco', 'loan', 2000000, 80000, 28, apr=18)]
    pagos = [pago_mes('o1', 'p', '2027-02-10'), {'id': 'pre1', 'debt': 'gone1', 'date': '2027-02-01', 'total': 200000, 'interest': 0, 'ins': 0, 'pre': True}]
    ctx, pg, errs = await abrir(nueva, est(d, pagos, payday=30, budget=140000), '2027-02-28')
    R = {}
    fm = await filas_mes_de_hoy(pg)
    R['info_filas_mes'] = [(r['id'], r['done']) for r in fm]
    R['ok_ctrl_banco_sin_fila_de_febrero'] = all(r['id'] != 'b' for r in fm)   # el modo «cubierto» ya existe en la v7.114: es un control del estado armado
    R0, c, forma, t = await verificar(pg, None, 'a_', nudge={})
    R.update(R0)
    if t:
        await tocar_si(pg)
        f = await pg.evaluate(JS_FILAS)
        marzo = [x for x in f if x['id'] == 'b' and x['mes'] == '2027-03']
        R['ok_cubierto_marzo_se_puede_elegir'] = bool(marzo) and not marzo[0]['pick_deshabilitado']
        await cerrar(pg)
    else:
        R['ok_cubierto_marzo_se_puede_elegir'] = False
    R['errores'] = sin_errores(errs)
    await ctx.close()
    return R


CASOS = [('febrero_a_medias', febrero_a_medias), ('cubierto', cubierto)]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 't09_orden'))
