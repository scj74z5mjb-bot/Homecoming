"""c33_centimos · v7.114 · spec 6bn.2 (C33, 8d.5, 8e.7, 6t.7 punto 6): una deuda que su pago del mes deja en céntimos no recibe «lo de más».

Caso del spec (diciembre 2026, bola de nieve, sin pagos): «Grande» ₡14,449,122.95 con mínimo ₡781,087.46; «Chica» ₡99,928.03 con mínimo ₡6,798.80;
pago al mes ₡1,733,349.77 (alcanza para terminar a Chica este mes: lo de más, ₡945,463.51, es mucho más que lo que le falta). La tasa de Chica va en
0, 20, 25, 30, 36, 36,5, 40, 42,52 y 49 %, y la de Grande en 0 y en 24 %: 18 casos (nombre g{Grande}_c{Chica}, p. ej. g24_c42.52).
En cada caso se mira en pantalla (ES, 390 px, reloj fijo 5 dic 2026):
  (a) la hoja «Lo que te llega al mes» (con aguinaldo de ₡2,000,000 de 2026): la sugerencia dice «A Grande», no «A Chica»;
  (b) «Anotar un pago extra» (el botón «Me cayó plata extra» de Hoy) viene con Grande marcada en «¿A cuál deuda?»;
  (c) ¿Y si…? «Pongo un pago extra» con ₡300,000: no nombra a Chica ni dice «₡1»;
  (d) con Chica como única deuda (pago al mes ₡200,000: la termina este mes), «Pongo un pago extra» no sale (8d.5): ni la ficha ni el campo.
Caso 'control_sigue_nombrada': una deuda a la que el plan del mes NO termina se sigue nombrando en los tres lugares (lo que 6bn.2 no puede cambiar). El caso 'h6_sinfila'
arma H6 (resto de céntimos SIN fila, Revisión P1): Cara ₡500,000 al 48 % y Centimos ₡0.40 al 10 % con pago del mes ₡0 (la hoja «Cambiar» de Deudas deja guardar ₡0 en una
tarjeta), avalancha, ₡40,000 al mes; ¿Y si…? con ₡2,000,000 tiene que decir «₡1 a Centimos». Falla sin la guarda `x&&` de `wiNeed` (mutante m2b).
Las expectativas vienen del spec 6bn.2, no del JS de la app. Falla con la v7.113 en las tasas de Chica de 25, 36, 40 y 42,52 %.
Usa assert; imprime un JSON por caso; SOLO=caso (o varios, con coma) corre esos. App: primer argumento o APP=. Ayudantes de v766 y aguinaldo.py.
"""
import asyncio, os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(AQUI, '..', 'v766'))
from _v766 import estado, deuda, poner, a_pestana, reloj_de, fecha, esperar  # noqa: E402,F401
from _v764 import async_playwright, CHROME, hacer_nueva, correr_casos  # noqa: E402,F401
import aguinaldo as AG  # noqa: E402  (LEE_HOJA y abrir_hoja; no corre nada: su main está protegido)

RELOJ = reloj_de(fecha('2026-12-05'))
TASAS_CHICA = [0, 20, 25, 30, 36, 36.5, 40, 42.52, 49]
TASAS_GRANDE = [0, 24]
HOY_TIPS = {'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True}


def est(deudas, budget, agui=0):
    return estado(deudas, salary=3500000, essentials=400000, budget=budget, method='snowball', payday=30, hours=173,
                  fund={'balance': 0, 'monthly': 0}, aguinaldo=agui, aguiYear=2026 if agui else None, lang='es', theme='light', cur='₡',
                  name='Ana', tips=HOY_TIPS, toured=True)


def grande_chica(apr_g, apr_c):
    return [deuda('g', 'Grande', 'loan', 14449122.95, 781087.46, 10, apr=apr_g),
            deuda('c', 'Chica', 'card', 99928.03, 6798.80, 20, apr=apr_c)]


def sin_uno(s):
    """True si el texto dice «₡1» como monto (no ₡1,000 ni ₡10)."""
    return re.search(r'[₡]1(?![\d,.])', s or '') is not None


async def abrir_extra(pg):
    """«Me cayó plata extra» en Hoy → la deuda marcada, o None si no sale el botón."""
    await a_pestana(pg, 'today'); await esperar(pg, 250)
    btn = await pg.query_selector('#view [data-action=extra]')
    if not btn:
        return None
    await pg.evaluate("()=>document.querySelector('#view [data-action=extra]').click()"); await esperar(pg, 350)  # v8 (spec 6v8.1 fila 26): el acceso de Hoy queda escondido (se llega por «Anotar» de la barra); se toca con JS, como en v8/anotar.cjs
    r = await pg.evaluate("()=>{const s=document.querySelector('#xDebt');return s&&s.selectedOptions[0]?s.selectedOptions[0].textContent.trim():null}")
    await pg.evaluate("()=>closeSheet(true)"); await esperar(pg, 200)
    return r


async def abrir_ysi(pg, monto=None):
    """Deudas → ¿Y si…? → (chips, texto del resultado con «Pongo un pago extra» y `monto`). chips None si no sale el botón."""
    await a_pestana(pg, 'debts'); await esperar(pg, 300)
    if not await pg.query_selector('#planCard [data-action=whatif], #view .rc-acciones [data-action=whatif]'):
        return None, None
    await pg.click('#planCard [data-action=whatif], #view .rc-acciones [data-action=whatif]'); await esperar(pg, 350)
    chips = await pg.evaluate("()=>[...document.querySelectorAll('#sheet [data-action=whatif][data-k]')].map(b=>b.dataset.k+(b.classList.contains('on')?'*':''))")
    res = None
    if monto and any(c.startswith('extra') for c in chips) and await pg.query_selector('#wAmt'):
        await pg.fill('#wAmt', str(monto)); await esperar(pg, 300)
        res = await pg.evaluate("()=>{const e=document.getElementById('wRes');return e?e.innerText.replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim():null}")
    await pg.evaluate("()=>closeSheet(true)"); await esperar(pg, 200)
    return chips, res


def hacer_caso(apr_g, apr_c):
    async def caso(nueva):
        R = {}
        ctx, pg, errs = await nueva(390, 844, reloj=RELOJ)
        # (a) la hoja del aguinaldo
        await poner(pg, est(grande_chica(apr_g, apr_c), 1733349.77, agui=2000000), espera=300)
        await AG.abrir_hoja(pg, 'es')
        lee = await pg.evaluate(AG.LEE_HOJA)
        filas = [x['l'] for x in lee['sug']] if lee else None
        R['info_a_filas'] = filas
        R['ok_a_sugiere_grande'] = bool(filas) and 'A Grande' in filas and not any('Chica' in f for f in filas)
        # (b) «Anotar un pago extra»
        marcada = await abrir_extra(pg)
        R['info_b_marcada'] = marcada
        R['ok_b_extra_marca_grande'] = marcada == 'Grande'
        # (c) ¿Y si…? con ₡300,000
        chips, res = await abrir_ysi(pg, 300000)
        R['info_c_chips'] = chips; R['info_c_resultado'] = res
        R['ok_c_ysi_sin_chica'] = bool(res) and 'Chica' not in res and not sin_uno(res) and 'Grande' in res
        # (d) Chica sola, pago al mes ₡200,000: no hay «Pongo un pago extra»
        await poner(pg, est([deuda('c', 'Chica', 'card', 99928.03, 6798.80, 20, apr=apr_c)], 200000), espera=300)
        chips_d, _ = await abrir_ysi(pg, None)
        R['info_d_chips'] = chips_d
        R['ok_d_sin_pago_extra'] = chips_d is not None and not any(c.startswith('extra') for c in chips_d) and len(chips_d) > 0
        R['errores'] = errs; await ctx.close()
        return R
    return caso


async def caso_control_sigue_nombrada(nueva):
    """Control: una deuda a la que el plan de este mes NO termina sí se nombra (el arreglo de 6bn.2 no puede apagar el nombre de todas). Mismo caso del spec con el
    pago al mes apenas sobre los mínimos (₡800,000; los mínimos suman ₡787,886.26): Chica recibe solo su mínimo y le falta casi todo; con la tasa de Chica en 25, 36 y 42,52 % (las que fallan arriba)
    la hoja del aguinaldo dice «A Chica», «Anotar un pago extra» trae Chica marcada y ¿Y si…? la nombra.
    Nota (H6): el resto de céntimos SIN fila sí se arma (la hoja «Cambiar» de Deudas guarda un pago del mes de ₡0 en una tarjeta; con avalancha lo de más va a la
    de tasa más alta y la de céntimos queda sin fila): lo prueba el caso 'h6_sinfila'. Este control prueba que nombrar a una deuda con falta real sigue igual."""
    R = {}
    ctx, pg, errs = await nueva(390, 844, reloj=RELOJ)
    malos = {}
    for apr_c in (25, 36, 42.52):
        await poner(pg, est(grande_chica(0, apr_c), 800000, agui=2000000), espera=300)
        await AG.abrir_hoja(pg, 'es')
        lee = await pg.evaluate(AG.LEE_HOJA)
        filas = [x['l'] for x in lee['sug']] if lee else []
        marcada = await abrir_extra(pg)
        chips, res = await abrir_ysi(pg, 300000)
        R[f'info_c{tag(apr_c)}'] = {'filas': filas, 'marcada': marcada, 'ysi': res}
        d = []
        if 'A Chica' not in filas: d.append('aguinaldo no dice A Chica')
        if marcada != 'Chica': d.append('extra no marca Chica')
        if not res or 'Chica' not in res: d.append('¿Y si…? no nombra a Chica')
        if d: malos[tag(apr_c)] = d
    R['ok_sigue_nombrada'] = not malos
    if malos: R['diferencias'] = malos
    R['errores'] = errs; await ctx.close()
    return R


def tag(x):
    return ('%g' % x)


async def caso_h6_sinfila(nueva):
    """H6 (Revisión P1): Cara ₡500,000 al 48 % (mínimo ₡25,000) y Centimos ₡0.40 al 10 % con pago del mes ₡0; avalancha; ₡40,000 al mes. Lo de más va a Cara (tasa más
    alta) y Centimos queda sin fila del mes; le faltan ₡0.40 más el interés, que se redondea a ₡1. ¿Y si…? con ₡2,000,000 tiene que decir «₡1 a Centimos». Se mira en dos
    estados: (a) guardado con el pago del mes en ₡0; (b) llegando ahí por la hoja «Cambiar» de Deudas (pago del mes de ₡500 → ₡0 → Guardar), que es como se arma en la app."""
    R = {}
    ctx, pg, errs = await nueva(390, 844, reloj=RELOJ)

    def e6(minimo):
        return estado([deuda('a', 'Cara', 'card', 500000, 25000, 10, apr=48), deuda('b', 'Centimos', 'card', 0.4, minimo, 20, apr=10)], budget=40000,
                      salary=3500000, essentials=400000, method='avalanche', payday=30, hours=173, fund={'balance': 0, 'monthly': 0}, lang='es', theme='light',
                      cur='₡', name='Ana', tips=HOY_TIPS, toured=True)

    await poner(pg, e6(0), espera=300)
    chips, res = await abrir_ysi(pg, 2000000)
    R['info_a_chips'] = chips; R['info_a_resultado'] = res
    R['ok_a_ysi_dice_1_a_Centimos'] = bool(res) and '₡1 a Centimos' in res
    await poner(pg, e6(500), espera=300)
    await a_pestana(pg, 'debts'); await esperar(pg, 300)
    await pg.evaluate("()=>shDebt('b')"); await esperar(pg, 400)
    await pg.fill('#dMin', '0'); await pg.dispatch_event('#dMin', 'input')
    await pg.click('[data-action="debt-save"]'); await esperar(pg, 500)
    R['info_b_hoja_cerrada'] = not await pg.query_selector('#dMin')
    chips, res = await abrir_ysi(pg, 2000000)
    R['info_b_chips'] = chips; R['info_b_resultado'] = res
    R['ok_b_ysi_dice_1_a_Centimos'] = bool(res) and '₡1 a Centimos' in res
    R['errores'] = errs; await ctx.close()
    return R


CASOS = [(f'g{tag(g)}_c{tag(c)}', hacer_caso(g, c)) for g in TASAS_GRANDE for c in TASAS_CHICA] + [('control_sigue_nombrada', caso_control_sigue_nombrada),
                                                                                                  ('h6_sinfila', caso_h6_sinfila)]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 'c33_centimos v7.114'))
