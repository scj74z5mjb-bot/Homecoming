"""v758test.py · pruebas de v7.58 «Textos» (spec 6l U, «Orden de construcción», fila «v7.58 · Textos»; 6l S, lo planeado para v7.58 con las
respuestas de Wilmer del 6 oct; 6l U7 W4, W5, W6, W8 (W3 y W7 solo del spec); y «Decidido en el cierre de v7.57»). Escritas desde el spec y desde
docs/investigacion/2026-10-03/lista-6l/para-wilmer.md por quien NO construye (regla 12). Qué prueba cada caso y por qué falla con la base (10ded26):
LEEME.md, en esta misma carpeta.

Corre cada caso en Chromium y, los que miran pantalla, también en WebKit; en español y en inglés; a 390 y a 320 px (cada caso dice cuáles).
Reloj fijo (viernes 2 de octubre de 2026, 10:00, o sábado 3 para «todo pagado»). Cada caso levanta su servidor en un puerto al azar entre 20000 y 60000.
Claves «ok_*»: deben ser verdaderas. «ok_control_*»: lo que NO debe cambiar (pasan con la base y tienen que seguir pasando). «info_*»: solo se imprimen.
«errores*»: consola y página, deben estar vacíos. Al final: un assert de que todos los casos pasaron, y un resumen en stderr.

Uso:   CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome python v758test.py [carpeta-de-la-app]     (o APP=carpeta)
       SOLO=p05 python v758test.py              uno o varios (SOLO=p05,p06; o un prefijo: SOLO=p0 corre p01…p09)
       MOTOR=chromium|webkit                    uno solo (sin nada: los dos)
       SPEC=/ruta/HOMECOMING-v7-SPEC.md         el spec que mira el caso p23 (sin nada: ../docs/ de la app y, si no, el del repo principal)
"""
import os, sys, re, json, asyncio, itertools, traceback, time

AQUI = os.path.dirname(os.path.abspath(__file__))
for _c in (os.path.join(AQUI, 'lista6l'), os.path.join(AQUI, 'base', 'pruebas', 'lista6l')):
    if os.path.exists(os.path.join(_c, '_comun.py')):
        sys.path.insert(0, _c); break
if len(sys.argv) > 1 and not os.environ.get('APP'):
    os.environ['APP'] = sys.argv[1]
if not os.environ.get('APP'):
    for _a in (os.path.join(AQUI, '..', 'app'), os.path.join(AQUI, 'base', 'app')):
        if os.path.exists(os.path.join(_a, 'index.html')):
            os.environ['APP'] = os.path.abspath(_a); break
sys.argv = sys.argv[:1]   # _comun lee sys.argv[1]
from _comun import *      # noqa: E402  (servir, estado, deuda, pago, inyectar, abrir_deuda, hoja, txt, limpio, wiz_hasta, abrir_armar_plan, ...)
from playwright.async_api import async_playwright   # noqa: E402

RELOJ = '2026-10-02T10:00:00-06:00'     # viernes 2 de octubre
RELOJ3 = '2026-10-03T10:00:00-06:00'    # sábado 3 de octubre
SPEC_DEFECTO = '/home/user/Homecoming/docs/HOMECOMING-v7-SPEC.md'
LOCALE = {'es': 'es-CR', 'en': 'en-US'}


# ------------------------------------------------------------------ ayudas
async def dic(pg):
    return await pg.evaluate("()=>({es:I18N.es,en:I18N.en})")


def en_ruta(lang):
    return LOCALE[lang]


async def abrir(nueva, lang='es', W=390, H=844, reloj=RELOJ):
    ctx, pg, errs = await nueva(reloj=reloj, reducir=True, W=W, H=H, locale=LOCALE[lang])
    return ctx, pg, errs


async def estado_en(pg, debts, lang='es', **k):
    await inyectar(pg, estado(debts, lang=lang, **k))


async def hoy_texto(pg, sel='#view'):
    await ir(pg, 'today')
    return await txt(pg, sel)


async def click_exacto(pg, scope, texto):
    """Toca el botón visible de scope cuyo texto (sin espacios de más) es exactamente «texto»."""
    ok = await pg.evaluate("""([sc,tx])=>{const n=s=>s.replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim();
      const b=[...document.querySelectorAll(sc+' button')].find(x=>{const r=x.getBoundingClientRect();return r.width>0&&r.height>0&&n(x.innerText)===tx});
      if(b){b.setAttribute('data-v758','1');return true}return false}""", [scope, texto])
    if ok:
        await pg.click('[data-v758="1"]')
        await pg.evaluate("()=>document.querySelectorAll('[data-v758]').forEach(e=>e.removeAttribute('data-v758'))")
        await esperar(pg, 900)
    return ok


async def botones_wiz(pg):
    """Los botones visibles de Armá tu plan (menos «Atrás»): texto, tamaño, bordes, fondo y clase."""
    return await pg.evaluate("""()=>[...document.querySelectorAll('.wiz button')].filter(b=>{const r=b.getBoundingClientRect();return r.width>0&&r.height>0&&!b.classList.contains('onb-back')})
      .map(b=>{const r=b.getBoundingClientRect(),c=getComputedStyle(b);return {t:b.innerText.replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim(),w:Math.round(r.width*10)/10,h:Math.round(r.height*10)/10,
        l:Math.round(r.left),r:Math.round(r.right),top:Math.round(r.top),bot:Math.round(r.bottom),bg:c.backgroundColor,cls:b.className,act:b.dataset.action||''}})""")


async def color_cta(pg):
    # v8 · spec 6v8.1 fila 18 (Armá tu plan «Vidrio con crema», v8/css/21-arma-tu-plan.css): el botón lleno de Armá tu plan es albaricoque (--cr-apri), no --cta.
    # Con la v8 se lee --cr-apri; sin ella (otra versión), --cta como antes. Sigue fallando si el lleno no es el camino tuyo.
    return await pg.evaluate("""()=>{const e=document.createElement('i');e.style.background='var(--cr-apri, var(--cta))';document.body.appendChild(e);const c=getComputedStyle(e).backgroundColor;e.remove();return c}""")


def deudas_est(L):
    """[{n,t,b,m,due,apr,unk}] → deudas del estado (como lo escrito a mano de lista6l/_comun.py)."""
    out = []
    for i, d in enumerate(L):
        k = {'aprUnknown': True, 'aprAssumed': True} if d.get('unk') else {}
        out.append(deuda(f'd{i}', d['n'], d['t'], d['b'], d['m'], d.get('due', 5), apr=d.get('apr', 30), **k))
    return out


async def al_paso4_est(pg, L, lang='es', budget=0, salary=900000, **k):
    """Inyecta las deudas con el plan sin armar y llega al paso 4 de Armá tu plan (con clics: «Armá tu plan» → Empezar → Siguiente…)."""
    await inyectar(pg, estado(deudas_est(L), planDone=False, budget=budget, salary=salary, lang=lang, **k))
    await abrir_armar_plan(pg)
    return await wiz_hasta(pg, 4)


# ------------------------------------------------------------------ escenarios (calculados contra la base: ver LEEME.md)
# W4 / 11 (T7): la tasa de arriba no es clara (la tarjeta «No la sé» supone el tope legal) y los dos órdenes empiezan por la tarjeta; la
# préstamo con cuota grande queda más pequeño que ella con la tarjeta viva (gen): la base dice «Es la más pequeña y también la que cobra más intereses.»
W4_DOS = dict(L=[dict(n='Tarjeta Visa', t='card', b=2000000, m=60000, apr=36.48, unk=1), dict(n='Prestamo Carro', t='loan', b=2600000, m=300000, apr=14)], bud=410000)
# crítica: la misma pareja con la tasa de la tarjeta dicha (36,48 sin «No la sé»): la tasa de arriba es clara
W4_DOS_CLARA = dict(L=[dict(n='Tarjeta Visa', t='card', b=2000000, m=60000, apr=36.48), dict(n='Prestamo Carro', t='loan', b=2600000, m=300000, apr=14)], bud=410000)
# W4 con tres deudas («Después de {prev}…»): A supuesta, B al 10 %, C al 30 %
W4_TRES = dict(L=[dict(n='Tarjeta A', t='card', b=300000, m=30000, apr=36.48, unk=1), dict(n='Prestamo B', t='loan', b=800000, m=40000, apr=10),
                  dict(n='Prestamo C', t='loan', b=2500000, m=60000, apr=30)], bud=130000)
# control: la misma forma, pero la tasa de arriba (40 %) es clara y no hay empate: sigue «y también la que cobra más intereses»
W4_CLARA = dict(L=[dict(n='Tarjeta A', t='card', b=300000, m=30000, apr=40), dict(n='Prestamo B', t='loan', b=800000, m=40000, apr=10),
                   dict(n='Prestamo C', t='loan', b=2500000, m=60000, apr=30)], bud=230000)
# W6: el préstamo de ₡2,400,000 con cuota de ₡500,000 queda de primera para la bola de nieve solo por los pagos de este mes (a la vista es más grande que la tarjeta de ₡2,000,000)
W6 = dict(L=[dict(n='Prestamo Carro', t='loan', b=2400000, m=500000, apr=14), dict(n='Tarjeta Visa', t='card', b=2000000, m=40000, apr=36)], bud=540000)
# D5: los dos caminos empiezan por deudas distintas (la más pequeña no es la más cara)
D5_DIF = dict(L=[dict(n='Tarjeta Chica', t='card', b=500000, m=30000, apr=20), dict(n='Prestamo Grande', t='loan', b=3000000, m=60000, apr=36)], bud=140000)
# W5: tres deudas, las dos más caras empatadas al 36 % y la más pequeña barata: los órdenes son distintos y lo de arriba es un empate
W5 = [deuda('c', 'Tarjeta Chica', 'card', 300000, 15000, 5, apr=10), deuda('a', 'Tarjeta A', 'card', 2000000, 70000, 10, apr=36),
      deuda('b', 'Préstamo B', 'loan', 2400000, 80000, 20, apr=36)]
# crítica · controles de W5 (la base y la referencia ya dicen lo que se espera): empate en la tasa más alta con los dos órdenes iguales, y tasa de arriba clara sin empate
W5_MISMO_ORDEN = [deuda('a', 'Tarjeta A', 'card', 300000, 15000, 5, apr=36), deuda('b', 'Préstamo B', 'loan', 2400000, 80000, 20, apr=36)]
W5_CLARA = [deuda('c', 'Tarjeta Chica', 'card', 300000, 15000, 5, apr=10), deuda('a', 'Tarjeta A', 'card', 2000000, 70000, 10, apr=36), deuda('b', 'Préstamo B', 'loan', 2400000, 80000, 20, apr=20)]
# control de W5: la tasa de arriba es supuesta («No la sé») y no hay empate: sigue plan_first_only
W5_SUPUESTA = [deuda('c', 'Tarjeta Chica', 'card', 300000, 15000, 5, apr=10), deuda('a', 'Tarjeta A', 'card', 2000000, 70000, 10, apr=36.48, aprUnknown=True, aprAssumed=True),
               deuda('b', 'Préstamo B', 'loan', 2400000, 80000, 20, apr=14)]


# ------------------------------------------------------------------ p01 · 1 (hoja): «Pago al mes» (T1)
async def p01(nueva, mo):
    """6l S, arreglo 1: «Su hoja y su formulario dicen «Pago al mes» (T1)»: la deuda de la bienvenida («Todas mis deudas», onb) dice «Pago al mes» /
    «Payment a month» donde decía «Cuota del mes» (hoja) y «Cuota al mes» (formulario). El tipo «Préstamo» de una deuda tuya no cambia (control)."""
    R = {}
    for lang, hoja_rot, form_rot, viejo_h, viejo_f in (('es', 'Pago al mes', 'Pago al mes', 'Cuota del mes', 'Cuota al mes'),
                                                        ('en', 'Payment a month', 'Payment a month', 'Installment', 'Installment a month')):
        ctx, pg, errs = await abrir(nueva, lang)
        ds = [deuda('o1', 'Todas mis deudas' if lang == 'es' else 'All my debts', 'loan', 500000, 50000, 15, apr=20, onb=True, aprAssumed=True)]
        await estado_en(pg, ds, lang)
        await abrir_deuda(pg, 'o1'); h = await hoja(pg); R[f'{lang}_hoja_onb'] = h
        R[f'ok_{lang}_hoja_dice_pago_al_mes'] = bool(re.search(re.escape(hoja_rot) + r'\s*₡50,000', h))
        R[f'ok_{lang}_hoja_sin_cuota'] = not re.search(re.escape(viejo_h) + r'\s*₡', h)
        await pg.click('#sheet [data-action=edit]'); await esperar(pg, 500); f = await hoja(pg); R[f'{lang}_form_onb'] = f
        R[f'ok_{lang}_form_dice_pago_al_mes'] = form_rot in f
        R[f'ok_{lang}_form_sin_cuota_al_mes'] = viejo_f not in f
        await cerrar_hoja(pg)
        await estado_en(pg, [deuda('p1', 'Préstamo Carro', 'loan', 300000, 20000, 10, apr=14)], lang)
        await abrir_deuda(pg, 'p1'); h2 = await hoja(pg); R[f'{lang}_hoja_prestamo_tuyo'] = h2
        R[f'ok_control_{lang}_prestamo_tuyo_sigue_igual'] = bool(re.search(re.escape(viejo_h) + r'\s*₡20,000', h2)) and hoja_rot not in h2
        R[f'errores_{lang}'] = errs; await ctx.close()
    return R


# ------------------------------------------------------------------ p02 · T5: «Día que toca pagar» sin «(1–31)»
async def p02(nueva, mo):
    """6l S, T5 (aprobado: «con la lista 1–31 sobra el «(1–31)». Queda «Día que toca pagar» / «Day the payment is due»»). El alcance de v7.58 no
    nombra a T5 pero está entre T1–T8 aprobados y la lista 1–31 ya salió en v7.57. El rótulo del campo, en Deudas y en el paso 1 de Armá tu plan."""
    R = {}
    for lang, rot, viejo in (('es', 'Día que toca pagar', '(1–31)'), ('en', 'Day the payment is due', '(1–31)')):
        ctx, pg, errs = await abrir(nueva, lang)
        D = await dic(pg)
        R[f'ok_{lang}_diccionario_f_due'] = D[lang]['f_due'] == rot
        await estado_en(pg, [deuda('d1', 'Visa', 'card', 500000, 25000, 15)], lang)
        await nueva_deuda_deudas(pg); h = await hoja(pg); R[f'{lang}_hoja_nueva'] = h
        R[f'ok_{lang}_hoja_nueva_sin_1_31'] = rot in h and viejo not in h
        await cerrar_hoja(pg)
        await abrir_armar_plan(pg)
        await pg.click('#wType [data-v=card]'); await esperar(pg, 200)
        w = await txt(pg, '.wiz')
        R[f'ok_{lang}_paso1_sin_1_31'] = rot in w and viejo not in w
        R[f'errores_{lang}'] = errs; await ctx.close()
    return R


# ------------------------------------------------------------------ p03 · 9 y T2: «Ya pagué» en una compra a cuotas no pasa del saldo
async def p03(nueva, mo):
    """6l S, arreglo 9: «En una compra a cuotas, «Ya pagué» no deja anotar más que el saldo. Sale el aviso de «Me cayó plata extra». Con una sola deuda, el
    aviso es «{name} debe {balance}.» (T2)». Los préstamos al 0 % no cambian. La base guarda el pago de ₡150,000 con saldo de ₡100,000 (el resto «interés»)."""
    R = {}
    for lang, debe, completo in (('es', 'Zapatos debe ₡100,000.', 'Zapatos debe ₡100,000. Anotá ₡100,000 aquí y los otros ₡50,000 en otra deuda.'),
                                 ('en', 'Zapatos owes ₡100,000.', 'Zapatos owes ₡100,000. Log ₡100,000 here and the other ₡50,000 on another debt.')):
        # una sola deuda viva, con clics: Hoy → «Ya pagué»
        ctx, pg, errs = await abrir(nueva, lang)
        await estado_en(pg, [deuda('c1', 'Zapatos', 'cuotas', 100000, 25000, 25)], lang, budget=25000)
        await ir(pg, 'today'); await pg.click('#view [data-action=pay]'); await esperar(pg, 500)
        await pg.fill('#pTotal', '150000'); await esperar(pg, 250)
        prev = await txt(pg, '#pWarn'); R[f'{lang}_aviso_una_deuda'] = prev   # v7.65 · 6n.10 b: el aviso de «debe» va debajo del monto
        R[f'ok_{lang}_aviso_una_sola_deuda'] = prev == debe
        await pg.click('[data-action=pay-confirm]'); await esperar(pg, 700)
        est = await pg.evaluate("()=>[S.debts[0].balance,S.payments.length]")
        R[f'info_{lang}_despues_de_confirmar'] = est
        R[f'ok_{lang}_no_guarda_mas_que_el_saldo'] = est == [100000, 0] and await hoja_abierta(pg)
        R[f'errores_{lang}'] = errs; await ctx.close()
        # control: con el saldo exacto sí se anota
        ctx, pg, errs = await abrir(nueva, lang)
        await estado_en(pg, [deuda('c1', 'Zapatos', 'cuotas', 100000, 25000, 25)], lang, budget=25000)
        await ir(pg, 'today'); await pg.click('#view [data-action=pay]'); await esperar(pg, 500)
        await pg.fill('#pTotal', '100000'); await esperar(pg, 250)
        await pg.click('[data-action=pay-confirm]'); await esperar(pg, 900)
        R[f'ok_control_{lang}_el_saldo_exacto_si_se_anota'] = await pg.evaluate("()=>[S.debts[0].balance,S.payments.length]") == [0, 1]
        R[f'errores_{lang}_exacto'] = errs; await ctx.close()
        # con otra deuda viva: el aviso completo de «Me cayó plata extra»
        ctx, pg, errs = await abrir(nueva, lang)
        await estado_en(pg, [deuda('d1', 'Visa', 'card', 500000, 25000, 15), deuda('c1', 'Zapatos', 'cuotas', 100000, 25000, 25)], lang, budget=50000)
        await ir(pg, 'today')
        await pg.evaluate("()=>shPay('c1',25000)"); await esperar(pg, 500)   # preparar: la hoja de pago de la compra a cuotas (Hoy muestra primero la tarjeta)
        await pg.fill('#pTotal', '150000'); await esperar(pg, 250)
        prev2 = await txt(pg, '#pWarn'); R[f'{lang}_aviso_varias'] = prev2   # v7.65 · 6n.10 b: #pWarn
        R[f'ok_{lang}_aviso_con_otra_deuda_completo'] = prev2 == completo
        await pg.click('[data-action=pay-confirm]'); await esperar(pg, 700)
        R[f'ok_{lang}_con_otra_deuda_tampoco_guarda'] = await pg.evaluate("()=>S.payments.length")== 0
        R[f'errores_{lang}_2'] = errs; await ctx.close()
    # control: un préstamo al 0 % no cambia (se anota todo lo que se escribe)
    ctx, pg, errs = await abrir(nueva, 'es')
    await estado_en(pg, [deuda('p1', 'Préstamo familiar', 'loan', 100000, 25000, 25, apr=0)], 'es', budget=25000)
    await ir(pg, 'today'); await pg.click('#view [data-action=pay]'); await esperar(pg, 500)
    await pg.fill('#pTotal', '150000'); await esperar(pg, 250)
    await pg.click('[data-action=pay-confirm]'); await esperar(pg, 900)
    R['ok_control_prestamo_0_no_cambia'] = await pg.evaluate("()=>[S.debts[0].balance,S.payments.length]") == [0, 1]
    R['errores_prestamo'] = errs; await ctx.close()
    # control (crítica): el tope es solo de la compra a cuotas; una tarjeta con intereses sigue anotando un pago mayor que su saldo (la base lo hace)
    ctx, pg, errs = await abrir(nueva, 'es')
    await estado_en(pg, [deuda('t1', 'Visa', 'card', 100000, 25000, 25, apr=30)], 'es', budget=25000)
    await ir(pg, 'today'); await pg.click('#view [data-action=pay]'); await esperar(pg, 500)
    await pg.fill('#pTotal', '120000'); await esperar(pg, 250)
    await pg.click('[data-action=pay-confirm]'); await esperar(pg, 900)
    R['ok_control_tarjeta_sigue_anotando_mas_que_el_saldo'] = await pg.evaluate("()=>[S.debts[0].balance,S.payments.length]") == [0, 1]
    R['errores_tarjeta'] = errs; await ctx.close()
    return R



async def anotar_extra(pg):
    """v8 · spec 6v8.1 fila 26: el acceso «Anotar un pago extra» de Hoy (#extraCard) sale de la vista; una persona llega por «Anotar» en la barra
    de abajo › «Anotar un pago extra». Tocar la fila cierra esa hoja, va a Hoy y abre la del pago extra."""
    await pg.click('.tabs [data-lg-anotar]'); await esperar(pg, 500)
    await pg.click('#sheet .an-fila[data-an=extra]'); await esperar(pg, 900)


# ------------------------------------------------------------------ p04 · T2 en «Anotar un pago extra» con una sola deuda
async def p04(nueva, mo):
    """6l S, T2: «Pago de más a una compra a cuotas, con una sola deuda: «{nombre} debe {saldo}.» / «{name} owes {balance}.» También arregla «Me cayó plata
    extra», que hoy dice «en otra deuda» aunque tengas una sola.» Con dos deudas, el aviso completo (desde la v7.84, spec 6aa, el que sugiere a dónde pasar lo que sobra) (control)."""
    R = {}
    for lang, una, varias in (('es', 'Visa debe ₡100,000.', 'Visa debe ₡100,000. Te sugiero pasar los otros ₡50,000 a Carro.'),   # v7.84 · spec 6aa.1 punto 2 (antes extra_over)
                              ('en', 'Visa owes ₡100,000.', 'Visa owes ₡100,000. I suggest moving the other ₡50,000 to Carro.')):
        ctx, pg, errs = await abrir(nueva, lang)
        await estado_en(pg, [deuda('d1', 'Visa', 'card', 100000, 25000, 25)], lang, budget=25000)
        await ir(pg, 'today'); await anotar_extra(pg)   # v8 fila 26
        await pg.fill('#xAmt', '150000'); await esperar(pg, 250)
        a = await txt(pg, '#xPrev'); R[f'{lang}_una'] = a
        R[f'ok_{lang}_una_sola_deuda'] = a == una
        await pg.evaluate("()=>{const b=document.querySelector('#sheet.open #xFromSeg [data-v=otro]');if(b)b.click();}")  # 6v8.78 (P210): «¿De dónde salió esta plata?» → «De otro lado», el pago extra de siempre (K175, 29 nov)
        await pg.click('[data-action=extra-confirm]'); await esperar(pg, 500)
        R[f'ok_control_{lang}_no_guarda_de_mas'] = await pg.evaluate("()=>[S.debts[0].balance,S.payments.length]") == [100000, 0]
        await ctx.close()
        ctx, pg, errs2 = await abrir(nueva, lang)
        await estado_en(pg, [deuda('d1', 'Visa', 'card', 100000, 25000, 25), deuda('d2', 'Carro', 'loan', 300000, 20000, 20, apr=14)], lang, budget=45000)
        await ir(pg, 'today'); await anotar_extra(pg)   # v8 fila 26
        await pg.select_option('#xDebt', 'd1'); await pg.fill('#xAmt', '150000'); await esperar(pg, 250)
        b = await txt(pg, '#xPrev'); R[f'{lang}_varias'] = b
        R[f'ok_control_{lang}_con_otra_deuda_aviso_completo'] = b == varias
        R[f'errores_{lang}'] = errs + errs2; await ctx.close()
    return R


# ------------------------------------------------------------------ p05 · D10: «Anotar un pago extra»
async def p05(nueva, mo):
    """6l S, D10: «El botón de Hoy dice lo que hace: «Anotar un pago extra» (T3). La hoja, igual (P5).» EN: «Log an extra payment». Las frases que
    nombraban el botón viejo (wi_extra_how, plan_split_left; inferido, ver LEEME) lo nombran con el nuevo."""
    R = {}
    for lang, nuevo, viejo_r in (('es', 'Anotar un pago extra', r'cayó plata extra'), ('en', 'Log an extra payment', r'extra money (came|come) in')):
        ctx, pg, errs = await abrir(nueva, lang, W=390 if lang == 'es' else 320, H=844)
        await estado_en(pg, [deuda('d1', 'Visa', 'card', 500000, 25000, 25)], lang, budget=25000)
        await ir(pg, 'today')
        # v8 · spec 6v8.1 fila 26: el botón de Hoy sale de la vista; lo que la persona toca es la fila de «Anotar» (barra de abajo), con el mismo texto (extra_door)
        await pg.click('.tabs [data-lg-anotar]'); await esperar(pg, 500)
        puerta = await txt(pg, '#sheet .an-fila[data-an=extra] .an-t'); R[f'{lang}_puerta'] = puerta
        R[f'ok_{lang}_boton_de_hoy'] = puerta.replace('›', '').strip() == nuevo
        await pg.click('#sheet .an-fila[data-an=extra]'); await esperar(pg, 900)
        titulo = await txt(pg, '#sheetBody h3, #sheet h3'); R[f'{lang}_titulo_hoja'] = titulo
        R[f'ok_{lang}_hoja_se_llama_igual'] = titulo == nuevo
        D = await dic(pg)
        R[f'ok_{lang}_ningun_texto_con_el_nombre_viejo'] = not any(re.search(viejo_r, v, re.I) for v in D[lang].values())
        R[f'ok_{lang}_wi_extra_how_y_plan_split_left_usan_el_nuevo'] = nuevo in D[lang]['wi_extra_how'] and nuevo in D[lang]['plan_split_left']
        R[f'errores_{lang}'] = errs; await ctx.close()
    return R


# ------------------------------------------------------------------ p06 · D3: palabras que sirven sin salario («tu día de pago»)
# (clave, ES, EN) con «==» exacto, «in» contiene, «!in» no contiene, «^» empieza con, None = sin condición
D3 = [
    ('eb_until', ('==', 'Hasta tu día de pago'), ('==', 'Until payday')),
    ('ct_today3_t', ('==', 'Hasta tu día de pago'), ('==', 'Until payday')),
    ('mn_order_eb', ('==', 'El día de pago, en este orden'), ('==', 'On payday, in this order')),
    ('sav_lead', ('==', 'Lo que te queda este mes.'), ('==', 'What you have left this month.')),   # v7.70, spec 6q.8 4 A; v7.83 · spec 6z.1 (tarjeta de Wilmer 30 oct 20:06:03Z)
    ('sav_goal_nomo', ('in', 'El día de pago, apartá lo que puedas.'), ('in', 'On payday, set aside what you can.')),
    ('ct_today3_b', ('in', 'lo que te llega, menos lo que sale'), ('in', 'what comes in, minus what goes out')),
    ('focus_done_b', ('in', 'hasta tu día de pago, el {payday}'), ('in', 'until payday on the {payday}')),
    ('rem_pay_title', ('==', 'Día de pago'), ('==', 'Payday')),
    ('rem_hint', ('in', 'y otro el día de pago'), ('in', 'and one on payday')),
    ('tip37', ('in', 'El día de pago, después'), ('^', 'On payday')),   # v7.107 · spec 6bf.4: tip37 con el texto nuevo (antes «el día de pago, antes de gastar» / «on payday»); sigue con «día de pago» (D3)
    ('wi_raise', ('==', 'Me entra más'), ('==', 'More comes in')),
    ('wi_job', ('==', 'Sin ingreso'), ('==', 'No income')),
    ('wi_job_r', ('^', 'Sin ingreso, '), ('^', 'With no income, ')),   # el spec da «With no income, …» para esta frase
    ('wi_job_zero', ('^', 'Sin ingreso y sin ahorro'), ('!in', 'salary')),
    ('wi_raise_pct', None, ('==', 'Increase (%)')),
    ('ct_debts2one_b', ('in', 'si te entra más'), ('in', 'if more comes in')),
    ('f_salary', None, ('==', 'Money in each month')),
]
D3_FUERA = ('te pagan', 'te paguen', 'Me sube el salario', 'Pierdo el trabajo', 'Sin salario', 'de tu salario', 'te sube el salario')


def cumple(v, c):
    if c is None: return True
    op, x = c
    return {'==': v == x, 'in': x in v, '!in': x not in v, '^': v.startswith(x)}[op]


async def p06(nueva, mo):
    """6l S, D3 / T «Palabras que sirven sin salario» (P3 A, «tu día de pago»; las ~15 frases de la lista, ES y EN). Se quedan «las horas de trabajo» y
    «Día de pago» en Ajustes. Mira el diccionario y, en pantalla, Hoy («Hasta tu día de pago»), Tu plata («qué hacer el día de pago», «El día de pago, apartá lo que puedas») y ¿Y si…?."""
    R = {}
    ctx, pg, errs = await abrir(nueva, 'es')
    D = await dic(pg)
    for k, ces, cen in D3:
        # mn_order_eb ya no se usa en la app (Tu plata muestra «Tu mes»): si el que construye lo quita del diccionario, no hay nada que mirar
        # v7.65 · 6n.11 f: wi_job_r salió (¿Y si…? «Sin ingreso» va en cajitas con wi_job_t); igual que mn_order_eb, si ya no está no hay nada que mirar
        R[f'ok_dic_{k}_es'] = k not in D['es'] if k in ('mn_order_eb', 'wi_job_r') and k not in D['es'] else cumple(D['es'][k], ces)
        R[f'ok_dic_{k}_en'] = k not in D['en'] if k in ('mn_order_eb', 'wi_job_r') and k not in D['en'] else cumple(D['en'][k], cen)
    R['ok_dic_ya_no_dice_te_pagan_en_lo_que_se_ve'] = not any(x in D['es'].get(k, '') for k in ('eb_until', 'ct_today3_t', 'ct_today3_b', 'mn_order_eb', 'sav_lead', 'sav_goal_nomo',
                                                              'focus_done_b', 'rem_pay_title', 'rem_hint', 'tip37', 'wi_raise', 'wi_job', 'wi_job_r', 'wi_job_zero', 'ct_debts2one_b') for x in D3_FUERA)
    # crítica: ninguna otra clave del diccionario conserva las palabras viejas (el spec dice «las ~15 frases de la lista», pero una frase olvidada también es un error).
    # Salen de la revisión las dos claves sin uso (6l U: `hero_free`, `hero_all_done`); `mn_order_eb` sí cuenta (cambia o se quita).
    viejas_es = ('hasta que te paguen', 'cuando te pagan', 'cuando te paguen', 'el día que te pagan', 'el mismo día que te pagan', 'hoy te pagan', 'me sube el salario',
                 'pierdo el trabajo', 'sin salario', 'si te sube el salario', 'de tu salario')
    viejas_en = ('when you get paid', 'i get a raise', 'i lose my job', 'with no salary', 'raise (%)', 'a raise or', 'take-home pay')
    olvidadas = [(l, k) for l, viejas in (('es', viejas_es), ('en', viejas_en)) for k, v in D[l].items() if k not in ('hero_free', 'hero_all_done') and any(x in v.lower() for x in viejas)]
    R['info_claves_con_palabras_viejas'] = olvidadas
    R['ok_ninguna_clave_conserva_las_palabras_viejas'] = not olvidadas
    R['ok_control_se_quedan_horas_de_trabajo_y_dia_de_pago'] = 'horas de trabajo' in D['es']['eb_hours'] and D['es']['f_payday'] == 'Día de pago'
    await ctx.close()
    for lang, W in (('es', 390), ('en', 320)):
        ctx, pg, errs = await abrir(nueva, lang, W=W)
        ds = [deuda('d1', 'Visa', 'card', 500000, 25000, 15, apr=30)]
        await estado_en(pg, ds, lang, budget=40000)
        h = (await hoy_texto(pg)).lower(); R[f'{lang}_hoy'] = h[:300]
        R[f'ok_{lang}_hoy_eyebrow'] = ('hasta tu día de pago' if lang == 'es' else 'until payday') in h and 'hasta que te paguen' not in h
        await ir(pg, 'savings'); m = (await txt(pg, '#view')).lower(); R[f'{lang}_tu_plata'] = m[:700]
        # v7.64 (spec 6m L32 4b-a): la frase larga de la meta del ahorro (sav_goal_nomo, «El día de pago, apartá lo que puedas.») ya no está en la tarjeta de Tu plata: sale en la hoja de la cajita «Siguiente paso» (#savNext)
        # v7.82 · spec 6w.7: la tarjeta del ahorro (con «Siguiente paso», #savNext) está en Progreso
        await ir(pg, 'progress')
        await pg.click('#savNext'); await pg.wait_for_timeout(500); sn = (await txt(pg, '#sheetBody')).lower(); R[f'{lang}_siguiente_paso'] = sn[:300]
        await pg.evaluate("()=>closeSheet(true)"); await pg.wait_for_timeout(350)
        # v7.70, spec 6q.8 4 A: la frase de arriba de Tu plata es «Lo que te queda y tu ahorro.»; v7.83 · spec 6z.1: «Lo que te queda este mes.»
        if lang == 'es':
            R['ok_es_tu_plata_dice_el_dia_de_pago'] = 'lo que te queda este mes.' in m and 'el día de pago, apartá lo que puedas' in sn and 'cuando te pagan' not in m + sn and 'cuando te paguen' not in m + sn
        else:
            R['ok_en_tu_plata_dice_on_payday'] = 'what you have left this month.' in m and 'on payday, set aside what you can' in sn and 'when you get paid' not in m + sn
        # el calendario (.ics) sale de remindersICS(): el título del evento del día de pago es «Día de pago» / «Payday» (T «Hoy te pagan → Día de pago»)
        ics = await pg.evaluate("()=>remindersICS()")
        sumarios = re.findall(r'SUMMARY:([^\r\n]+)', ics); R[f'{lang}_ics_sumarios'] = sumarios
        R[f'ok_{lang}_ics_titulo_del_dia_de_pago'] = ('Día de pago' if lang == 'es' else 'Payday') in sumarios and 'Hoy te pagan' not in ics
        await ir(pg, 'debts')
        ok = await pg.locator('#view [data-action=whatif]').count() > 0
        if ok:
            await pg.click('#view [data-action=whatif]'); await esperar(pg, 550)
        w = (await hoja(pg)).lower(); R[f'{lang}_y_si'] = w[:300]
        R[f'ok_{lang}_y_si_chips'] = ok and (('me entra más' in w and 'sin ingreso' in w) if lang == 'es' else ('more comes in' in w and 'no income' in w)) and 'salario' not in w and 'raise' not in w
        R[f'errores_{lang}'] = errs; await ctx.close()
    return R


# ------------------------------------------------------------------ p07 · D8: al agregar una deuda desde Deudas, lo de más se queda
async def p07(nueva, mo):
    """6l S, D8: «Al agregar una deuda desde Deudas, lo de más se queda. El pago al mes es el mayor entre el de antes y los pagos nuevos más lo de más, así
    que nunca baja (cumple K). Antes de guardar, la hoja dice «Tu pago al mes pasa a {amount}.» si cambia (inglés T4).» Visa con mínimo ₡50,000 y pago
    ₡80,000 (lo de más ₡30,000); se agrega un préstamo con cuota ₡20,000: pasa a ₡100,000 y lo de más queda en ₡30,000. La base deja ₡80,000 (lo de más ₡10,000).
    No toca el motor: solo cuánto se guarda como pago al mes."""
    R = {}
    for lang, frase, rot_mas in (('es', 'Tu pago al mes pasa a ₡100,000.', 'Lo de más'), ('en', 'Your monthly payment becomes ₡100,000.', 'On top')):
        ctx, pg, errs = await abrir(nueva, lang)
        await estado_en(pg, [deuda('d1', 'Visa', 'card', 1000000, 50000, 15, apr=30)], lang, salary=900000, payday=24, budget=80000)
        await nueva_deuda_deudas(pg)
        h0 = await hoja(pg)
        R[f'ok_control_{lang}_sin_cambio_todavia_no_dice_pasa_a'] = 'pasa a' not in h0 and 'becomes' not in h0
        await pg.click('#dType [data-v=loan]'); await pg.fill('#dName', 'Préstamo'); await pg.fill('#dBal', '500000'); await pg.fill('#dApr', '20')
        await pg.fill('#dMin', '20000'); await poner(pg, '#dDue', '10'); await esperar(pg, 350)
        h1 = await hoja(pg); R[f'{lang}_hoja_antes_de_guardar'] = h1
        R[f'ok_{lang}_hoja_dice_el_nuevo_pago'] = frase in h1
        await pg.click('#sheet [data-action=debt-save]'); await esperar(pg, 800); await cerrar_hoja(pg)
        R[f'info_{lang}_budget'] = await pg.evaluate("()=>S.budget")
        R[f'ok_{lang}_el_pago_al_mes_sube_a_100000'] = await pg.evaluate("()=>S.budget") == 100000
        pc = await plan_card(pg); R[f'{lang}_plan'] = pc['todo'][:260]
        R[f'ok_{lang}_lo_de_mas_se_queda_en_30000'] = bool(re.search(re.escape(rot_mas) + r'\s*₡30,000', pc['todo']))
        # crítica: una segunda deuda agregada seguido suma sobre la primera (110,000), lo de más sigue en 30,000 y el aviso dice el monto nuevo
        await nueva_deuda_deudas(pg)
        await pg.click('#dType [data-v=loan]'); await pg.fill('#dName', 'Préstamo 2'); await pg.fill('#dBal', '300000'); await pg.fill('#dApr', '20')
        await pg.fill('#dMin', '10000'); await poner(pg, '#dDue', '12'); await esperar(pg, 350)
        h2 = await hoja(pg); R[f'{lang}_hoja_segunda'] = h2
        R[f'ok_{lang}_segunda_deuda_el_aviso_dice_110000'] = ('Tu pago al mes pasa a ₡110,000.' if lang == 'es' else 'Your monthly payment becomes ₡110,000.') in h2
        await pg.click('#sheet [data-action=debt-save]'); await esperar(pg, 800); await cerrar_hoja(pg)
        R[f'ok_{lang}_segunda_deuda_pago_110000'] = await pg.evaluate("()=>S.budget") == 110000
        pc = await plan_card(pg); R[f'ok_{lang}_segunda_deuda_lo_de_mas_sigue_en_30000'] = bool(re.search(re.escape(rot_mas) + r'\s*₡30,000', pc['todo']))
        R[f'errores_{lang}'] = errs; await ctx.close()
        # control: una deuda con pago 0 no cambia el pago al mes: ni se guarda otro monto ni se avisa («si cambia»)
        ctx, pg, errs = await abrir(nueva, lang)
        await estado_en(pg, [deuda('d1', 'Visa', 'card', 1000000, 50000, 15, apr=30)], lang, salary=900000, payday=24, budget=80000)
        await nueva_deuda_deudas(pg)
        await pg.click('#dType [data-v=loan]'); await pg.fill('#dName', 'Sin pago'); await pg.fill('#dBal', '500000'); await pg.fill('#dApr', '20')
        await pg.fill('#dMin', '0'); await poner(pg, '#dDue', '10'); await esperar(pg, 350)
        h3 = await hoja(pg); R[f'ok_control_{lang}_pago_0_no_avisa'] = 'pasa a' not in h3 and 'becomes' not in h3
        await pg.click('#sheet [data-action=debt-save]'); await esperar(pg, 800)
        R[f'ok_control_{lang}_pago_0_el_pago_al_mes_no_cambia'] = await pg.evaluate("()=>S.budget") == 80000
        R[f'errores_{lang}_cero'] = errs; await ctx.close()
        # control: sin lo de más (pago al mes = pagos), el pago al mes acompaña a los pagos nuevos (la base ya lo hace) y lo de más queda en 0
        ctx, pg, errs = await abrir(nueva, lang)
        await estado_en(pg, [deuda('d1', 'Visa', 'card', 1000000, 50000, 15, apr=30)], lang, salary=900000, payday=24, budget=50000)
        await nueva_deuda_deudas(pg)
        await pg.click('#dType [data-v=loan]'); await pg.fill('#dName', 'Préstamo'); await pg.fill('#dBal', '500000'); await pg.fill('#dApr', '20')
        await pg.fill('#dMin', '20000'); await poner(pg, '#dDue', '10'); await esperar(pg, 350)
        await pg.click('#sheet [data-action=debt-save]'); await esperar(pg, 800); await cerrar_hoja(pg)
        R[f'ok_control_{lang}_sin_lo_de_mas_el_pago_es_70000'] = await pg.evaluate("()=>S.budget") == 70000
        R[f'errores_{lang}_sin_extra'] = errs; await ctx.close()
    return R


# ------------------------------------------------------------------ p08 · D7 frase: «última cuota este mes»
async def p08(nueva, mo):
    """6l S, D7 / T6: «Hoy: «Zapatos: última cuota este mes.»; los nombres van con «y»: «Zapatos y Ropa: últimas cuotas este mes.»» / EN: «{name}: last
    installment this month.» y «…: last installments this month.» La fila «Tus cuotas · {amount} al mes» NO entra (es de v7.59). La base dice «Este mes terminás 2: Zapatos, Ropa.»"""
    R = {}
    unas = {'es': ('Zapatos: última cuota este mes.', 'Zapatos y Ropa: últimas cuotas este mes.', 'Zapatos, Ropa y Sala: últimas cuotas este mes.'),
            'en': ('Zapatos: last installment this month.', None, None)}
    for lang in ('es', 'en'):
        ctx, pg, errs = await abrir(nueva, lang, W=390 if lang == 'es' else 320)
        base = [deuda('d1', 'Visa', 'card', 1000000, 50000, 15, apr=30)]
        for nombre, cuotas in (('una', [deuda('c1', 'Zapatos', 'cuotas', 30000, 30000, 25), deuda('c3', 'Sala', 'cuotas', 200000, 20000, 27)]),
                               ('dos', [deuda('c1', 'Zapatos', 'cuotas', 30000, 30000, 25), deuda('c2', 'Ropa', 'cuotas', 20000, 20000, 26), deuda('c3', 'Sala', 'cuotas', 200000, 20000, 27)]),
                               ('tres', [deuda('c1', 'Zapatos', 'cuotas', 30000, 30000, 25), deuda('c2', 'Ropa', 'cuotas', 20000, 20000, 26), deuda('c4', 'Sala', 'cuotas', 10000, 10000, 27)])):
            await estado_en(pg, base + cuotas, lang, budget=200000)
            await ir(pg, 'today'); c = await txt(pg, '#cuoCard'); R[f'{lang}_{nombre}'] = c
            if lang == 'es':
                esperada = {'una': unas['es'][0], 'dos': unas['es'][1], 'tres': unas['es'][2]}[nombre]
                R[f'ok_es_{nombre}'] = (bool(re.search(r'Zapatos(, | y )Ropa y Sala: últimas cuotas este mes\.', c)) if nombre == 'tres' else esperada in c) and 'Este mes terminás' not in c
            else:
                if nombre == 'una': R['ok_en_una'] = unas['en'][0] in c and 'This month you finish' not in c
                else:
                    R[f'ok_en_{nombre}'] = bool(re.search(r'Zapatos.*Ropa.*: last installments this month\.', c)) and ' and ' in c.split(':')[0] and 'This month you finish' not in c
        R[f'errores_{lang}'] = errs; await ctx.close()
    return R


# ------------------------------------------------------------------ p09 · D6 (Ajustes sin aviso al guardar, P7) y el cierre (4): atrás con un dato sin guardar
async def p09(nueva, mo):
    """6l S, D6: «Ajustes queda como la opción a (Q). Sin aviso al guardar (P7)»: guardar un dato en Ajustes no saca «Guardado.» / «Saved.» (control: ya pasa
    con la base). Y «Decidido en el cierre de v7.57» (4): «en Ajustes, el atrás del navegador o el gesto del iPhone con un dato sin guardar también pregunta
    «¿Salir sin guardar?»» (la base cierra la hoja sin preguntar). «Seguir aquí» la deja abierta con lo escrito; «Salir» la cierra sin guardar. Sin cambios, atrás cierra directo (control).
    v7.66 · spec 6o.2 b: el salario abre la hoja con cajitas; los campos salen con «Cambiar», y «Salir» vuelve a las cajitas (otro atrás cierra)."""
    R = {}
    ASK = "()=>({ask:document.getElementById('confirm').classList.contains('open'),txt:document.getElementById('confirmText').textContent,sheet:document.getElementById('sheet').classList.contains('open'),v:(document.getElementById('sSal')||{}).value,sal:S.salary})"
    for lang, pregunta, filaS in (('es', '¿Salir sin guardar?', 'Lo que te llega'), ('en', 'Leave without saving?', 'Money in each month')):   # v8 · spec 6v8.11 a: la fila en inglés dice «Money in each month» (antes «What comes in…»)
        W = 390 if lang == 'es' else 320
        ds = [deuda('d1', 'Visa', 'card', 500000, 25000, 15)]
        ctx, pg, errs = await abrir(nueva, lang, W=W)
        await estado_en(pg, ds, lang, salary=900000, payday=24, budget=25000)
        await abrir_ajustes(pg)
        R[f'ok_{lang}_abrio_la_fila'] = await tocar_fila_ajustes(pg, filaS)
        await pg.click('#sheet [data-action=ing-edit]'); await esperar(pg, 500)   # v7.66 · spec 6o.2 b: la fila abre las cajitas; «Cambiar» abre los campos
        await pg.fill('#sSal', '950000')
        await pg.go_back(); await esperar(pg, 800)
        pr = await pg.evaluate(ASK); R[f'{lang}_atras_sucio'] = pr
        R[f'ok_{lang}_atras_pregunta'] = pr['ask'] and pr['txt'] == pregunta and pr['sheet'] and pr['sal'] == 900000
        if pr['ask']:
            await pg.click('#confirmNo'); await esperar(pg, 600)
            pr2 = await pg.evaluate(ASK); R[f'{lang}_seguir'] = pr2
            R[f'ok_{lang}_seguir_aqui_la_deja_con_lo_escrito'] = (not pr2['ask']) and pr2['sheet'] and pr2['v'] == '950,000' and pr2['sal'] == 900000
            await pg.go_back(); await esperar(pg, 800)
            pr3 = await pg.evaluate(ASK)
            R[f'ok_{lang}_atras_otra_vez_pregunta_de_nuevo'] = pr3['ask'] and pr3['txt'] == pregunta
            if pr3['ask']:
                await pg.click('#confirmYes'); await esperar(pg, 700)
                pr4 = await pg.evaluate(ASK); R[f'{lang}_salir'] = pr4
                # v7.66 · spec 6o.2 b: «Atrás» de los campos vuelve a las cajitas (la hoja sigue abierta, sin guardar); otro atrás la cierra
                # v7.101 · spec 6ba.9 1 d: la hoja del ingreso es de filas (#ingRows), ya no de cajitas (#ingCajitas); «Atrás» vuelve a las filas
                caj = await pg.evaluate("()=>!!document.querySelector('#sheet #ingRows')")
                await pg.go_back(); await esperar(pg, 800)
                pr4b = await pg.evaluate(ASK); R[f'{lang}_salir_y_atras'] = pr4b
                R[f'ok_{lang}_salir_cierra_sin_guardar'] = (not pr4['ask']) and pr4['sheet'] and caj and pr4['sal'] == 900000 and (not pr4b['ask']) and (not pr4b['sheet']) and pr4b['sal'] == 900000
            else:
                R[f'ok_{lang}_salir_cierra_sin_guardar'] = False
        else:
            for k in ('seguir_aqui_la_deja_con_lo_escrito', 'atras_otra_vez_pregunta_de_nuevo', 'salir_cierra_sin_guardar'):
                R[f'ok_{lang}_{k}'] = False
        R[f'errores_{lang}'] = errs; await ctx.close()
        # control: sin cambios, atrás cierra directo
        ctx, pg, errs = await abrir(nueva, lang, W=W)
        await estado_en(pg, ds, lang, salary=900000, payday=24, budget=25000)
        await abrir_ajustes(pg); await tocar_fila_ajustes(pg, filaS)
        await pg.go_back(); await esperar(pg, 800)
        pr5 = await pg.evaluate("()=>({ask:document.getElementById('confirm').classList.contains('open'),sheet:document.getElementById('sheet').classList.contains('open')})")
        R[f'ok_control_{lang}_sin_cambios_atras_cierra_directo'] = (not pr5['ask']) and (not pr5['sheet'])
        R[f'errores_{lang}_sin_cambios'] = errs; await ctx.close()
        # crítica: el aviso no es solo del salario: otro campo de texto (el nombre) y la lista del día de pago también cuentan como «dato sin guardar»;
        # y un día de pago elegido igual al que ya había no es un cambio (la base no pregunta nada; v7.43: «las hojas guardan solo lo que cambiaste»)
        for nom, fila, campo, valor in (('nombre', 'Cómo te llamo' if lang == 'es' else 'What I call you', '#sName', 'Ana'),
                                        ('dia_de_pago', 'Día de pago' if lang == 'es' else 'Payday', '#sPay', '12'),
                                        ('dia_de_pago_igual', 'Día de pago' if lang == 'es' else 'Payday', '#sPay', '24')):
            ctx, pg, errs = await abrir(nueva, lang, W=W)
            await estado_en(pg, ds, lang, salary=900000, payday=24, budget=25000)
            await abrir_ajustes(pg); fila_ok = await tocar_fila_ajustes(pg, fila)
            await poner(pg, campo, valor)
            await pg.go_back(); await esperar(pg, 800)
            q = await pg.evaluate("()=>({ask:document.getElementById('confirm').classList.contains('open'),sheet:document.getElementById('sheet').classList.contains('open')})")
            R[f'{lang}_atras_{nom}'] = q
            if nom == 'dia_de_pago_igual':
                R[f'ok_control_{lang}_atras_{nom}_cierra_directo'] = fila_ok and (not q['ask']) and (not q['sheet'])
            else:
                R[f'ok_{lang}_atras_{nom}_pregunta'] = fila_ok and q['ask'] and q['sheet']
            R[f'errores_{lang}_{nom}'] = errs; await ctx.close()
        # control: guardar no saca «Guardado.»
        ctx, pg, errs = await abrir(nueva, lang, W=W)
        await estado_en(pg, ds, lang, salary=900000, payday=24, budget=25000)
        await abrir_ajustes(pg); await tocar_fila_ajustes(pg, filaS)
        await pg.click('#sheet [data-action=ing-edit]'); await esperar(pg, 500)   # v7.66 · 6o.2 b
        await pg.fill('#sSal', '950000'); await pg.click('[data-action=ing-save]'); await esperar(pg, 500)
        to = await pg.evaluate("()=>{const e=document.getElementById('toast');return e.classList.contains('on')?e.textContent:''}")
        R[f'{lang}_toast'] = to
        R[f'ok_control_{lang}_guardar_no_dice_guardado'] = not re.search(r'guardad|saved', to, re.I) and await pg.evaluate("()=>S.salary") == 950000
        R[f'errores_{lang}_guardar'] = errs; await ctx.close()
    return R


# ------------------------------------------------------------------ p10 · 11 / T7 / W4: «Es la más pequeña.»
async def p10(nueva, mo):
    """6l S, 11 (T7) y 6l U7 W4: «cuando lo de arriba no es claro (empate o tasa supuesta), no se dice «la que cobra más intereses»; el paso 4 dice «Es la más
    pequeña.»», con **2 o más** deudas (antes 3 o más). Con la base: «Es la más pequeña y también la que cobra más intereses.» Control: con la tasa de arriba clara
    (40 %, sin empate) sigue «y también la que cobra más intereses»."""
    R = {}
    ctx, pg, errs = await abrir(nueva, 'es')
    for k, E in (('dos', W4_DOS), ('tres', W4_TRES)):
        ok = await al_paso4_est(pg, E['L'], 'es', budget=E['bud'])
        t4 = await txt(pg, '.wiz'); R[f'es_{k}'] = t4
        R[f'ok_es_{k}_llego'] = ok
        R[f'ok_es_{k}_es_la_mas_pequena'] = 'Es la más pequeña.' in t4
        R[f'ok_es_{k}_sin_tambien_la_que_cobra_mas'] = 'y la que cobra más intereses' not in t4  # v7.65 (6n.9 g): sin «también»
    ok = await al_paso4_est(pg, W4_CLARA['L'], 'es', budget=W4_CLARA['bud'])
    t4 = await txt(pg, '.wiz'); R['es_clara'] = t4
    R['ok_control_tasa_clara_sigue_diciendo_la_que_cobra_mas'] = ok and 'Es la más pequeña y la que cobra más intereses.' in t4
    # crítica: W4 baja el mínimo a 2 deudas solo cuando la tasa de arriba NO es clara. La misma pareja de W4_DOS, con la tasa de la tarjeta dicha (no supuesta),
    # sigue diciendo «y también la que cobra más intereses» (así lo dice la base y la referencia); si no, «siempre 'Es la más pequeña.'» pasaría la prueba
    ok = await al_paso4_est(pg, W4_DOS_CLARA['L'], 'es', budget=W4_DOS_CLARA['bud'])
    t4 = await txt(pg, '.wiz'); R['es_dos_clara'] = t4
    R['ok_control_dos_con_tasa_clara_sigue_diciendo_la_que_cobra_mas'] = ok and 'Es la más pequeña y la que cobra más intereses.' in t4
    R['errores_es'] = errs; await ctx.close()
    ctx, pg, errs = await abrir(nueva, 'en')
    ok = await al_paso4_est(pg, W4_DOS_CLARA['L'], 'en', budget=W4_DOS_CLARA['bud'])
    t4 = await txt(pg, '.wiz'); R['en_dos_clara'] = t4
    R['ok_control_en_dos_con_tasa_clara_sigue_diciendo_the_one_that_charges_most'] = ok and 'It is the smallest and the one that charges the most interest.' in t4
    for k, E in (('dos', W4_DOS), ('tres', W4_TRES)):
        ok = await al_paso4_est(pg, E['L'], 'en', budget=E['bud'])
        t4 = await txt(pg, '.wiz'); R[f'en_{k}'] = t4
        R[f'ok_en_{k}_it_is_the_smallest'] = ok and 'It is the smallest.' in t4
        R[f'ok_en_{k}_sin_also_the_one'] = 'and the one that charges the most interest' not in t4
    R['errores_en'] = errs; await ctx.close()
    return R


# ------------------------------------------------------------------ p11 · W5: plan_aval_tie (v7.61: la frase se fue)
async def p11(nueva, mo):
    """6l U7 W5 (v7.61, spec cierre de v7.60, punto 9): `plan_aval_tie` («Primero {name}, una de las más caras ({apr}% al año).») se fue con las demás frases del porqué de Tu plan. Lo que W5
    cuidaba, que Tu plan nunca diga «la más cara… la que cobra más intereses» cuando la tasa de arriba empata o es supuesta, ahora se cumple porque Tu plan no explica el porqué: dice «Lo de más va a {name}.»
    y «Terminás todo en unos {n} meses.» (n del modelo independiente fechaquieta_ref). Las dos deudas al 36 % y una barata, con «La más cara primero»: «Lo de más va a Tarjeta A.» y los botones de orden siguen
    (los dos órdenes dan un plan distinto). Controles: la tasa de arriba supuesta, la más pequeña primero, el empate con el mismo orden (no sale nada del orden) y la tasa clara dicen lo mismo de siempre: a quién va lo de más."""
    R = {}
    ctx, pg, errs = await abrir(nueva, 'es')
    D = await dic(pg)
    R['ok_clave_plan_aval_tie_es'] = 'plan_aval_tie' not in D['es']   # v7.61 (spec cierre de v7.60, punto 9): antes: la clave decía «Primero {name}, una de las más caras ({apr}% al año).»
    R['ok_clave_plan_aval_tie_en'] = 'plan_aval_tie' not in D['en']   # v7.61 (spec cierre de v7.60, punto 9): antes: «First {name}, one of the most expensive ({apr}% a year).»
    await ctx.close()
    PROHIBIDO = r'una de las más caras|one of the most expensive|Primero [^,]+, la más cara|First [^,]+, the most expensive|la que cobra más|charges the most|la más pequeña|the smallest|Primero |First '
    for lang in ('es', 'en'):
        ctx, pg, errs = await abrir(nueva, lang)
        await estado_en(pg, W5, lang, salary=900000, payday=24, budget=185000, method='avalanche')
        pc = await plan_card(pg); par = pc['parrafos']; R[f'{lang}_avalancha'] = par
        l = await linea_orden(pg)
        R[f'ok_{lang}_plan_aval_tie'] = await orden_dice(pg, 'Tarjeta A', lang=lang) and not await pg.evaluate("document.querySelectorAll('#planCard [data-action=method]').length===0")
        R[f'ok_control_{lang}_sin_la_mas_cara_ni_la_que_cobra_mas'] = bool(l) and not re.search(PROHIBIDO, l)
        await estado_en(pg, W5_SUPUESTA, lang, salary=900000, payday=24, budget=185000, method='avalanche')
        await plan_card(pg); l2 = await linea_orden(pg); R[f'{lang}_supuesta'] = l2
        R[f'ok_control_{lang}_supuesta_sigue_first_only'] = await orden_dice(pg, 'Tarjeta A', lang=lang) and not re.search(PROHIBIDO, l2)
        await estado_en(pg, W5, lang, salary=900000, payday=24, budget=185000, method='snowball')
        pc3 = await plan_card(pg); l3 = await linea_orden(pg); R[f'{lang}_pequena'] = l3
        R[f'ok_control_{lang}_mas_pequena_primero_no_cambia'] = await orden_dice(pg, 'Tarjeta Chica', lang=lang) and not re.search(PROHIBIDO, l3)
        # crítica: lo que W5 NO toca. (a) Empate en la tasa más alta pero los dos órdenes coinciden (Tarjeta A es la más pequeña y empata con B): Tu plan no muestra nada del orden y dice a quién va lo de más;
        # (b) tasa de arriba clara y sin empate, con órdenes distintos: dice a quién va lo de más, sin «la más cara (36% al año)»
        await estado_en(pg, W5_MISMO_ORDEN, lang, salary=900000, payday=24, budget=200000, method='avalanche')
        pc4 = await plan_card(pg); l4 = await linea_orden(pg); R[f'{lang}_empate_mismo_orden'] = l4
        R[f'ok_control_{lang}_empate_con_el_mismo_orden_no_usa_plan_aval_tie'] = await orden_oculto(pg) and await orden_dice(pg, 'Tarjeta A', lang=lang) and not re.search(PROHIBIDO, pc4['todo'])
        await estado_en(pg, W5_CLARA, lang, salary=900000, payday=24, budget=200000, method='avalanche')
        pc5 = await plan_card(pg); l5 = await linea_orden(pg); R[f'{lang}_clara'] = l5
        R[f'ok_control_{lang}_tasa_clara_sigue_la_mas_cara'] = await orden_dice(pg, 'Tarjeta A', lang=lang) and not re.search(PROHIBIDO, l5)
        R[f'errores_{lang}'] = errs; await ctx.close()
    return R


# ------------------------------------------------------------------ p12 · W6: wz4_why_small_month
async def p12(nueva, mo):
    """6l U7 W6: «Paso 4, cuando la bola de nieve elige por los pagos de este mes una deuda que a la vista es más grande: `wz4_why_small_month`: «Con los pagos de
    este mes, es la más pequeña.» / «With this month's payments, it is the smallest.»» Préstamo de ₡2,400,000 con cuota de ₡500,000 contra tarjeta de ₡2,000,000: el
    paso 4 empieza por el préstamo y dice esa frase, no «Es la más pequeña…» a secas (la base: «Es la más pequeña: la ves en cero en 5 meses.»)."""
    R = {}
    ctx, pg, errs = await abrir(nueva, 'es')
    D = await dic(pg)
    R['ok_clave_es'] = D['es'].get('wz4_why_small_month') == 'Con los pagos de este mes, es la más pequeña.'
    R['ok_clave_en'] = D['en'].get('wz4_why_small_month') == "With this month's payments, it is the smallest."
    ok = await al_paso4_est(pg, W6['L'], 'es', budget=W6['bud'])
    t4 = await txt(pg, '.wiz'); R['es'] = t4
    R['ok_es_paso4_empieza_por_el_prestamo'] = ok and 'Prestamo Carro' in (await txt(pg, '.wiz h1'))
    R['ok_es_dice_con_los_pagos_de_este_mes'] = 'Con los pagos de este mes, es la más pequeña.' in t4
    R['ok_es_no_dice_es_la_mas_pequena_a_secas'] = 'Es la más pequeña' not in t4
    R['errores_es'] = errs; await ctx.close()
    ctx, pg, errs = await abrir(nueva, 'en')
    ok = await al_paso4_est(pg, W6['L'], 'en', budget=W6['bud'])
    t4 = await txt(pg, '.wiz'); R['en'] = t4
    R['ok_en_dice_with_this_months_payments'] = ok and "With this month's payments, it is the smallest." in t4
    R['ok_en_no_dice_it_is_the_smallest_a_secas'] = 'It is the smallest' not in t4
    R['errores_en'] = errs; await ctx.close()
    # crítica: control, cuando la más pequeña lo es a la vista (tarjeta ₡300,000 contra préstamo de ₡2,500,000) la frase de siempre no cambia, ni en ES ni en EN
    for lang, normal, nueva_f in (('es', 'Es la más pequeña: la ves en cero en', 'Con los pagos de este mes, es la más pequeña.'),
                                  ('en', 'It is the smallest: you see it at zero in', "With this month's payments, it is the smallest.")):
        ctx, pg, errs = await abrir(nueva, lang)
        L = [dict(n='Tarjeta A', t='card', b=300000, m=30000, apr=10), dict(n='Prestamo B', t='loan', b=2500000, m=60000, apr=30)]
        ok = await al_paso4_est(pg, L, lang, budget=100000)
        t4 = await txt(pg, '.wiz'); R[f'{lang}_normal'] = t4
        R[f'ok_control_{lang}_la_mas_pequena_a_la_vista_sigue_igual'] = ok and normal in t4 and nueva_f not in t4
        R[f'errores_{lang}_normal'] = errs; await ctx.close()
    return R


# ------------------------------------------------------------------ p13 · D5: paso 4 con dos botones del mismo tamaño
async def p13(nueva, mo):
    """6l S, D5 (T8) con el arreglo 3: «Paso 4: el título y su porqué, y dos botones del mismo tamaño que nombran cada camino. Un toque elige y pasa al paso 5, que
    abre con «Tu plan empieza por {name}». Al revisar, el botón lleno es el tuyo. Reemplaza «tocar selecciona, un botón» y la fila «Mejor empezar por…»». Arreglo 3: el
    paso 4 dice «Tu plan empieza por…» solo con el plan armado y ese mismo camino. Textos T8: «Por {name}» / «Start with {name}»; «Después, por {name}» / «Then {name}»
    (las dos empiezan por la misma); «Siempre por la más cara» / «Always the most expensive»; «Pasarme a la más pequeña» / «Switch to the smallest»."""
    R = {}
    D5 = D5_DIF
    for lang, W in (('es', 390), ('es', 320), ('en', 390), ('en', 320)):
        k = f'{lang}{W}'
        pre = 'Por ' if lang == 'es' else 'Start with '
        ctx, pg, errs = await abrir(nueva, lang, W=W)
        ok = await al_paso4_est(pg, D5['L'], lang, budget=D5['bud'])
        R[f'ok_{k}_llego_al_paso_4'] = ok
        bs = await botones_wiz(pg); R[f'{k}_botones'] = [(b['t'], b['w'], b['h']) for b in bs]
        esp = {pre + 'Tarjeta Chica', pre + 'Prestamo Grande'}
        dos = [b for b in bs if b['t'] in esp]
        R[f'ok_{k}_dos_botones_Por_nombre'] = {b['t'] for b in dos} == esp and len(dos) == 2
        R[f'ok_{k}_mismo_tamano'] = len(dos) == 2 and abs(dos[0]['w'] - dos[1]['w']) <= 1 and abs(dos[0]['h'] - dos[1]['h']) <= 1
        R[f'ok_{k}_dentro_de_la_pantalla'] = len(dos) == 2 and all(b['l'] >= 0 and b['r'] <= W for b in dos)
        viejos = ('Dale, por esa', 'Mejor empezar por', 'OK, that one', 'Rather start with')
        w4 = await txt(pg, '.wiz')
        R[f'ok_{k}_sin_dale_por_esa_ni_mejor_empezar_por'] = not any(v in w4 for v in viejos)
        R[f'ok_{k}_titulo_y_porque_siguen'] = len(await txt(pg, '.wiz h1')) > 0 and len(await txt(pg, '.wiz .wz-why')) > 0
        R[f'ok_control_{k}_primera_vez_no_dice_tu_plan_empieza_por'] = ('Tu plan empieza por' if lang == 'es' else 'Your plan starts with') not in await txt(pg, '.wiz h1')
        # un toque elige y pasa al paso 5, que abre con «Tu plan empieza por {name}»
        if W == 390:
            for cual, nombre, metodo in (('Prestamo Grande', 'Prestamo Grande', 'avalanche'), ('Tarjeta Chica', 'Tarjeta Chica', 'snowball')):
                ok = await al_paso4_est(pg, D5['L'], lang, budget=D5['bud'])
                tocado = await click_exacto(pg, '.wiz', pre + cual)
                paso = await paso_wiz(pg); t5 = await txt(pg, '.wiz')
                frase = ('Empezás por ' if lang == 'es' else 'You start with ') + nombre   # v7.60.2 · la cajita «Empezás por» (antes «Tu plan empieza por {name}»)
                R[f'{k}_{metodo}_paso5'] = t5[:200]
                R[f'ok_{k}_{metodo}_un_toque_pasa_al_paso_5'] = tocado and paso == 5
                R[f'ok_{k}_{metodo}_paso5_abre_con_tu_plan_empieza_por'] = frase in t5
                if await pg.locator('[data-action=wiz-finish]').count():
                    await pg.click('[data-action=wiz-finish]'); await esperar(pg, 900); await cerrar_recorrido(pg)
                R[f'ok_{k}_{metodo}_se_guarda_ese_camino'] = tocado and await pg.evaluate("()=>S.method") == metodo
        R[f'errores_{k}'] = errs; await ctx.close()
    # al revisar: el título dice «Tu plan empieza por…» y el botón lleno es el tuyo
    for lang in ('es', 'en'):
        pre = 'Por ' if lang == 'es' else 'Start with '
        frase = 'Tu plan empieza por ' if lang == 'es' else 'Your plan starts with '
        for metodo, nombre in (('avalanche', 'Prestamo Grande'), ('snowball', 'Tarjeta Chica')):
            ctx, pg, errs = await abrir(nueva, lang)
            await inyectar(pg, estado(deudas_est(D5['L']), planDone=True, budget=D5['bud'], method=metodo, lang=lang))
            await abrir_armar_plan(pg); ok = await wiz_hasta(pg, 4)
            h1 = await txt(pg, '.wiz h1'); bs = await botones_wiz(pg); cta = await color_cta(pg)
            llenos = [b['t'] for b in bs if b['t'] in (pre + 'Tarjeta Chica', pre + 'Prestamo Grande') and b['bg'] == cta]
            R[f'{lang}_revisar_{metodo}'] = [h1, llenos, [(b['t'], b['bg']) for b in bs]]
            R[f'ok_{lang}_revisar_{metodo}_titulo'] = ok and (frase + nombre) in h1
            R[f'ok_{lang}_revisar_{metodo}_boton_lleno_es_el_tuyo'] = llenos == [pre + nombre]
            R[f'errores_{lang}_{metodo}'] = errs; await ctx.close()
    return R


# ------------------------------------------------------------------ p14 · D5 (T8): los nombres de los botones en los otros dos casos
async def p14(nueva, mo):
    """6l S, D5 / T8: los rótulos de los dos botones según el caso. Las dos empiezan por la misma y se separan después de ella: «Después, por {name}» /
    «Then {name}», uno por camino; con los meses otra queda más pequeña: «Siempre por la más cara» / «Always the most expensive» y «Pasarme a la más pequeña» /
    «Switch to the smallest». Mismo tamaño en los dos casos."""
    R = {}
    casos = (('despues', W4_CLARA, {'es': {'Después, por Prestamo B', 'Después, por Prestamo C'}, 'en': {'Then Prestamo B', 'Then Prestamo C'}}),
             ('gen', W4_DOS, {'es': {'Siempre por la más cara', 'Pasarme a la más pequeña'}, 'en': {'Always the most expensive', 'Switch to the smallest'}}))
    for lang, W in (('es', 390), ('en', 320)):
        ctx, pg, errs = await abrir(nueva, lang, W=W)
        for k, E, esp in casos:
            ok = await al_paso4_est(pg, E['L'], lang, budget=E['bud'])
            bs = await botones_wiz(pg); R[f'{lang}_{k}'] = [(b['t'], b['w'], b['h']) for b in bs]
            dos = [b for b in bs if b['t'] in esp[lang]]
            R[f'ok_{lang}_{k}_rotulos'] = ok and {b['t'] for b in dos} == esp[lang]
            R[f'ok_{lang}_{k}_mismo_tamano'] = len(dos) == 2 and abs(dos[0]['w'] - dos[1]['w']) <= 1 and abs(dos[0]['h'] - dos[1]['h']) <= 1 and all(b['l'] >= 0 and b['r'] <= W for b in dos)
        # crítica: cada rótulo hace lo que dice (un rótulo con el camino cambiado pasaba la prueba de rótulos): «Después, por B» = la más pequeña sigue (bola de nieve);
        # «Después, por C» = la más cara sigue (avalancha); «Siempre por la más cara» = avalancha; «Pasarme a la más pequeña» = bola de nieve. Se toca, se termina y se mira S.method
        mapa = (('despues', W4_CLARA, {'es': 'Después, por Prestamo B', 'en': 'Then Prestamo B'}, 'snowball'), ('despues', W4_CLARA, {'es': 'Después, por Prestamo C', 'en': 'Then Prestamo C'}, 'avalanche'),
                ('gen', W4_DOS, {'es': 'Siempre por la más cara', 'en': 'Always the most expensive'}, 'avalanche'), ('gen', W4_DOS, {'es': 'Pasarme a la más pequeña', 'en': 'Switch to the smallest'}, 'snowball'))
        for k, E, rot, metodo in mapa:
            await al_paso4_est(pg, E['L'], lang, budget=E['bud'])
            tocado = await click_exacto(pg, '.wiz', rot[lang]); paso = await paso_wiz(pg)
            if await pg.locator('[data-action=wiz-finish]').count():
                await pg.click('[data-action=wiz-finish]'); await esperar(pg, 900); await cerrar_recorrido(pg)
            guardado = await pg.evaluate("()=>S.method"); R[f'{lang}_{k}_{metodo}_guardado'] = [tocado, paso, guardado]
            R[f'ok_{lang}_{k}_{rot[lang].replace(" ", "_")}_elige_{metodo}'] = bool(tocado) and paso == 5 and guardado == metodo
        R[f'errores_{lang}'] = errs; await ctx.close()
    return R


# ------------------------------------------------------------------ p15 · W8: «Más abajo» no tapa el título de Hoy pagado
async def p15(nueva, mo):
    """6l U7 W8: ««Más abajo» no tapa el título de la tarjeta de Hoy («Todo lo de este mes está pagado»), como ya no tapa los avisos de error. Lo demás del texto
    de la tarjeta se puede tapar (6l S, D2)». A 320 px, en español y en inglés (el título en inglés es otro), en una pantalla baja (la píldora cae sobre el título),
    durante toda la vida de la píldora (6,5 s): el rectángulo de la píldora no se cruza con el del título. Con la base se cruza en las dos lenguas (alto 470 y 480).
    Desde la v7.64 (6m.1 m, «Que se vaya», 19 oct) la píldora no sale en Hoy: esta parte pasa sin medir nada, y lo que distingue es el control de abajo."""
    R = {}
    for lang in ('es', 'en'):
        for H in (470, 480):
            k = f'{lang}{H}'
            ctx, pg, errs = await abrir(nueva, lang, W=320, H=H, reloj=RELOJ3)
            await estado_en(pg, [deuda('d1', 'Visa', 'card', 900000, 50000, 15, apr=30)], lang, payments=[pago('p1', 'd1', '2026-10-01', 50000)], salary=900000, payday=24, budget=50000)
            await ir(pg, 'today')
            t0 = await pg.evaluate("()=>{const e=document.querySelector('#view .focus-card .focus-title');return e?e.innerText:null}")
            R[f'{k}_titulo'] = t0
            R[f'ok_{k}_la_tarjeta_dice_todo_pagado'] = t0 == ('Todo lo de este mes está pagado' if lang == 'es' else 'Everything for this month is paid')
            cruces = vistas = 0
            for i in range(62):
                r = await pg.evaluate("""()=>{const c=document.getElementById('moreCue'),t=document.querySelector('#view .focus-card .focus-title');if(!c||!t)return null;
                  const a=c.getBoundingClientRect(),b=t.getBoundingClientRect(),cs=getComputedStyle(c);
                  const ve=!c.hidden&&cs.display!=='none'&&cs.visibility!=='hidden'&&+cs.opacity>=0.05&&a.width>0&&a.height>0&&a.bottom>0&&a.top<innerHeight;
                  const cruza=ve&&a.left<b.right&&a.right>b.left&&a.top<b.bottom&&a.bottom>b.top;return [ve,cruza]}""")
                if r:
                    vistas += 1 if r[0] else 0; cruces += 1 if r[1] else 0
                await pg.wait_for_timeout(110)
            R[f'info_{k}_muestras_con_la_pildora_visible'] = vistas
            R[f'{k}_muestras_que_se_cruzan'] = cruces
            R[f'ok_{k}_la_pildora_no_cruza_el_titulo'] = cruces == 0
            R[f'errores_{k}'] = errs; await ctx.close()
    # crítica: control contra «arreglar» escondiendo la píldora para siempre. En pantallas donde el título queda lejos de ella (alto 640 y 844, 320 de ancho) la píldora sigue saliendo:
    # en la base se ve en las 20 muestras, debajo del título (arriba) o sobre él sin tocarlo (abajo). Con «al menos 5» se deja espacio a quien la retrase un poco.
    # v7.64, 6m.1 m («Que se vaya», Wilmer, 19 oct, 21:31:00Z): en Hoy la píldora ya no sale nunca, así que lo de arriba pasa sin píldora. El control cambia:
    # (1) en Hoy, a 320×600, 320×640 (donde la v7.64 antes de 6m.1 m todavía la mostraba), 390×844 y 440×956, no sale; (2) la píldora sigue viva en Deudas
    # (390×664, el mismo estado más dos deudas para que la página siga abajo), para que «no sale» no sea «se rompió en todas partes».
    for W, H in ((320, 600), (320, 640), (390, 844), (440, 956)):
        ctx, pg, errs = await abrir(nueva, 'es', W=W, H=H, reloj=RELOJ3)
        await estado_en(pg, [deuda('d1', 'Visa', 'card', 900000, 50000, 15, apr=30)], 'es', payments=[pago('p1', 'd1', '2026-10-01', 50000)], salary=900000, payday=24, budget=50000)
        await ir(pg, 'today'); vistas = 0
        for i in range(20):
            if await pg.evaluate(VE15):
                vistas += 1
            await pg.wait_for_timeout(110)
        R[f'info_es{W}x{H}_hoy_vistas'] = vistas
        R[f'ok_control_es{W}x{H}_en_hoy_la_pildora_no_sale'] = vistas == 0
        R[f'errores_es{W}x{H}_control'] = errs; await ctx.close()
    ctx, pg, errs = await abrir(nueva, 'es', W=390, H=664, reloj=RELOJ3)
    await estado_en(pg, [deuda('d1', 'Visa', 'card', 900000, 50000, 15, apr=30), deuda('d2', 'Préstamo', 'loan', 1500000, 60000, 20, apr=20),
                         deuda('d3', 'Tarjeta BAC', 'card', 300000, 15000, 5, apr=36)], 'es', salary=900000, payday=24, budget=125000)
    await ir(pg, 'debts'); vistas = 0
    for i in range(20):
        if await pg.evaluate(VE15):
            vistas += 1
        await pg.wait_for_timeout(110)
    R['info_control_deudas_vistas'] = vistas
    # v7.66.2, spec 6r.2 (Wilmer, 26 oct, 09:13:09Z: «quiero que quitemos la opción de mas abajo»): la píldora ya no sale en ninguna pantalla, tampoco
    # en Deudas. Antes: ok_control_en_deudas_la_pildora_sigue_saliendo (vistas >= 5). El control ahora es que la página de Deudas sigue con botones abajo.
    R['ok_control_deudas_sigue_con_botones_abajo'] = await pg.evaluate("""()=>{const tb=document.querySelector('.tabs'),vb=innerHeight-(tb?tb.getBoundingClientRect().height:0);
      return document.documentElement.scrollHeight-(scrollY+innerHeight)>=24&&[...document.querySelectorAll('#view button,#view [data-action]')].some(e=>{const q=e.getBoundingClientRect();return q.width>0&&q.bottom>vb+1})}""")
    R['ok_en_deudas_la_pildora_tampoco_sale'] = vistas == 0
    R['errores_control_deudas'] = errs; await ctx.close()
    return R


VE15 = """()=>{const c=document.getElementById('moreCue');if(!c)return false;const a=c.getBoundingClientRect(),cs=getComputedStyle(c);
  return !c.hidden&&cs.display!=='none'&&cs.visibility!=='hidden'&&+cs.opacity>=0.05&&a.width>0&&a.height>0&&a.bottom>0&&a.top<innerHeight}"""


# ------------------------------------------------------------------ p16 · cierre de v7.57 (1): «de las que anotaste»
async def p16(nueva, mo):
    """«Decidido en el cierre de v7.57» (1): «paso 4: cuando «Faltan de anotar» se ve y es más pequeña o más cara, los textos dicen «de las que anotaste» (unos 14
    textos ES/EN, en v7.58), p. ej. «Es la más pequeña de las que anotaste: la ves en cero en {m}.»» Bienvenida de ₡600,000 con pago de ₡60,000; en Armá tu plan se anotan
    un préstamo de ₡150,000 y una tarjeta de ₡400,000: «Faltan de anotar» queda en ₡50,000 (más pequeña que las dos) y el paso 4 empieza por el préstamo. La base dice
    «Es la más pequeña: la ves en cero en 15 meses.» (falso: Faltan de anotar es más pequeña). El inglés no tiene texto aprobado: se pide que la frase lleve un
    complemento entre «smallest» y los dos puntos (ver LEEME). Y en el diccionario: al menos 10 textos con «de las que anotaste»."""
    R = {}
    ctx, pg, errs = await abrir(nueva, 'es')
    D = await dic(pg)
    con = [k for k, v in D['es'].items() if 'de las que anotaste' in v]
    R['info_claves_con_de_las_que_anotaste'] = con
    R['ok_diccionario_al_menos_10_textos'] = len(con) >= 10
    R['ok_diccionario_los_mismos_textos_estan_en_ingles'] = len(con) >= 10 and all(D['en'][k] != D['es'][k] for k in con)
    await ctx.close()
    DEU = [dict(tipo='loan', nombre='Prestamo Chico', saldo=150000, tasa=14, minimo=10000, dia=20), dict(tipo='card', nombre='Tarjeta Grande', saldo=400000, tasa=30, minimo=20000, dia=5)]
    for lang in ('es', 'en'):
        ctx, pg, errs = await abrir(nueva, lang)
        await bienvenida(pg, '600000', '60000', '900000', ingles=(lang == 'en'))
        await abrir_armar_plan(pg)
        for i, d in enumerate(DEU):
            await anotar_wiz(pg, d, ultima=i == len(DEU) - 1)
        ok = await wiz_hasta(pg, 4)
        w = await pg.evaluate("()=>wizAll().map(d=>[d.name,d.balance,!!d.onb])"); R[f'{lang}_wizAll'] = w
        t4 = await txt(pg, '.wiz'); R[f'{lang}_paso4'] = t4
        R[f'ok_{lang}_llego_con_faltan_de_anotar_mas_pequena'] = ok and any(x[2] and x[1] == 50000 for x in w)
        if lang == 'es':
            R['ok_es_dice_de_las_que_anotaste'] = 'Es la más pequeña de las que anotaste: la ves en cero en' in t4
            R['ok_es_ya_no_dice_es_la_mas_pequena_a_secas'] = 'Es la más pequeña:' not in t4
        else:
            R['ok_en_lleva_complemento_la_mas_pequena'] = bool(re.search(r'It is the smallest [^:.]+: you see it at zero in', t4))
            R['ok_en_ya_no_dice_it_is_the_smallest_a_secas'] = 'It is the smallest:' not in t4
        R[f'errores_{lang}'] = errs; await ctx.close()
    return R


# ------------------------------------------------------------------ p17 · cierre de v7.57 (2): plan_first_only tal cual (v7.61: la clave se fue)
async def p17(nueva, mo):
    """«Decidido en el cierre de v7.57» (2): `plan_first_only` aprobado tal cual («Primero {name}. Queda en cero en unos {months} meses.»). v7.61 (spec cierre de v7.60, punto 9): esa frase se fue con las demás
    del porqué de Tu plan. CONTROL convertido: la clave ya no está en el diccionario (ES ni EN), y Tu plan dice lo que sí calcula el motor: «Lo de más va a {name}.» (`plan_more_to`) y «Terminás todo en unos {n} meses.»
    (`plan_end_about`), con las etiquetas <strong> del diccionario solo en el nombre."""
    R = {}
    ctx, pg, errs = await abrir(nueva, 'es')
    D = await dic(pg)
    quita = lambda s: re.sub(r'</?strong>', '', s)
    R['ok_control_plan_first_only_es'] = 'plan_first_only' not in D['es'] and quita(D['es']['plan_more_to']) == 'Lo de más va a {name}.' and quita(D['es']['plan_end_about']) == 'Terminás todo en unos {n} meses.'
    R['ok_control_plan_first_only_en'] = 'plan_first_only' not in D['en'] and quita(D['en']['plan_more_to']) == 'What you add on top goes to {name}.' and quita(D['en']['plan_end_about']) == 'Everything is paid in about {n} months.'
    await ctx.close()
    return R


# ------------------------------------------------------------------ p18 · paridad ES/EN de los textos nuevos y de todo el diccionario
async def p18(nueva, mo):
    """6l U7, «Pruebas que tienen que poder fallar» 8: paridad ES/EN de `wz4_why_small_month` y, desde v7.61, de `plan_more_to` y `plan_end_about` (antes `plan_aval_tie`), con los mismos marcadores; y regla 7:
    el diccionario entero tiene las mismas claves en español y en inglés, con los mismos marcadores {…} en cada una; ninguna frase vacía."""
    R = {}
    ctx, pg, errs = await abrir(nueva, 'es')
    D = await dic(pg)
    marc = lambda s: sorted(re.findall(r'\{[a-zA-Z_0-9]+\}', s))
    # v7.61 (spec cierre de v7.60, punto 9): plan_aval_tie se fue; en su lugar la paridad de las dos claves nuevas de Tu plan (plan_more_to con {name}, plan_end_about con {n})
    for k in ('plan_more_to', 'plan_end_about', 'wz4_why_small_month'):
        R[f'ok_{k}_existe_en_los_dos'] = k in D['es'] and k in D['en']
        R[f'ok_{k}_mismos_marcadores'] = k in D['es'] and k in D['en'] and marc(D['es'][k]) == marc(D['en'][k])
    R['ok_plan_more_to_con_name'] = marc(D['es'].get('plan_more_to', '')) == ['{name}'] and marc(D['es'].get('plan_end_about', '')) == ['{n}']
    R['ok_plan_aval_tie_ya_no_existe'] = 'plan_aval_tie' not in D['es'] and 'plan_aval_tie' not in D['en']
    R['ok_mismas_claves'] = set(D['es']) == set(D['en'])
    R['info_claves_sin_par'] = sorted(set(D['es']) ^ set(D['en']))[:10]
    mal = [k for k in D['es'] if k in D['en'] and marc(D['es'][k]) != marc(D['en'][k])]
    R['info_marcadores_distintos'] = mal[:10]
    R['ok_mismos_marcadores_en_todo'] = not mal
    R['ok_nada_vacio'] = all(str(v).strip() for L in D.values() for v in L.values())
    R['errores'] = errs; await ctx.close()
    return R


# ------------------------------------------------------------------ p19 · caché
async def p19(nueva, mo):
    """Spec 6l U, «Caché: app/sw.js a homecoming-v7.58 en un commit propio al final» (regla 3 de CLAUDE.md): el service worker lleva el caché de esta versión."""
    R = {}
    ruta = os.path.join(os.path.dirname(os.path.abspath(os.environ['APP'])) if os.environ['APP'].endswith('.html') else os.path.abspath(os.environ['APP']), 'sw.js')
    s = open(ruta, encoding='utf-8').read()
    R['info_cache'] = re.findall(r'homecoming-v7\.\d+', s)
    # v7.101 (regla 3): el caché de la versión de hoy, leído como lo leen v760test s-01 y v760b: la constante CACHE de sw.js. Antes (v7.59) la regex aceptaba v7.58 o una posterior, pero solo con dos cifras ((58|59|[6-9]\d)): «v7.101» no la cumplía. Se sigue exigiendo que no quede el caché de antes de v7.58
    R['info_cache_const'] = re.findall(r"const CACHE='([^']+)'", s)
    # v7.114 (regla 3: cada versión sube el caché; commit fe399f0f «v7.114: caché homecoming-v7.114 y APP_V 7.114»): el caché de hoy es homecoming-v7.114 (antes, homecoming-v7.113)
    appv = re.search(r"const APP_V='([^']+)'", open(os.path.join(os.path.dirname(ruta), 'index.html'), encoding='utf-8').read()).group(1)
    R['ok_sw_cache_v7_58'] = R['info_cache_const'] == ['homecoming-v' + appv] and 'homecoming-v7.57' not in s
    from cache_hoy import CACHE_HOY
    R['ok_cache_nombre_fijo'] = R['info_cache_const'] == [CACHE_HOY]   # cache_hoy.py: el nombre de hoy, fijo
    return R


# ------------------------------------------------------------------ p20 · spec: W3 y W7
async def p20(nueva, mo):
    """6l U7 W3 y W7 (solo del spec): W3: en 6l R, «a 360 y 320 px el marco del recorrido puede dejar el total afuera» pasa a «en pantallas bajas (menos de unos 740 px
    de alto) el marco puede dejar afuera las últimas filas y el total». W7: en 6l S, D9 y «Detalles fijados al escribir las pruebas de v7.56», «un préstamo al 0 % cuenta
    como hoy» pasa a «un préstamo al 0 % es deuda sin intereses: si las demás son compras a cuotas, las horas de Hoy cuentan todo». Lee SPEC (o ../docs/ de la app, o el del
    repo principal). Es un caso de texto del spec, no de la app: no corre en WebKit."""
    R = {}
    cands = [os.environ.get('SPEC'), os.path.join(os.path.dirname(os.path.abspath(os.environ['APP'])), 'docs', 'HOMECOMING-v7-SPEC.md'), SPEC_DEFECTO]
    # crítica: el primero que exista Y traiga la sección (una carpeta docs/ de rama vieja, sin 6l, no tapa al spec bueno)
    ruta = next((c for c in cands if c and os.path.exists(c) and 'Detalles fijados al escribir las pruebas de v7.56' in open(c, encoding='utf-8').read()), None) \
        or next((c for c in cands if c and os.path.exists(c)), None)
    R['info_spec'] = ruta
    s = open(ruta, encoding='utf-8').read() if ruta else ''
    lineas = s.split('\n')
    l3 = next((l for l in lineas if l.startswith('- **Detalles fijados al escribir las pruebas (3 oct')), '')
    R['ok_w3_linea_encontrada'] = bool(l3)
    R['ok_w3_frase_vieja_fuera'] = bool(l3) and 'a 360 y 320 px el marco del recorrido puede dejar el total afuera' not in l3
    R['ok_w3_frase_nueva_dentro'] = 'en pantallas bajas (menos de unos 740 px de alto) el marco puede dejar afuera las últimas filas y el total' in l3
    l7 = next((l for l in lineas if l.startswith('- **Detalles fijados al escribir las pruebas de v7.56')), '')
    R['ok_w7_linea_encontrada'] = bool(l7)
    R['ok_w7_frase_vieja_fuera'] = bool(l7) and 'un préstamo al 0 % cuenta como hoy' not in l7
    R['ok_w7_frase_nueva_dentro'] = 'un préstamo al 0 % es deuda sin intereses: si las demás son compras a cuotas, las horas de Hoy cuentan todo' in l7   # la frase entera de W7
    d9 = [l for l in lineas if l.startswith('  - **D9 · el préstamo al 0 %.**')]
    R['ok_w7_d9_sin_reemplazar_pendiente'] = bool(d9) is False or 'Reemplazar «un préstamo al 0 % cuenta como hoy»' not in d9[0]
    return R


# ------------------------------------------------------------------ p21 · regla 6 de CLAUDE.md: el nombre de una deuda se escapa en los textos nuevos
async def p21(nueva, mo):
    """CLAUDE.md regla 6: «Todo texto que escribe el usuario se escapa con esc() antes de ir a pantalla como HTML». Los textos nuevos de v7.58 que llevan {name} (botones «Por {name}»
    y «Después, por {name}», «Tu plan empieza por {name}», «{name} debe {balance}.», «{names}: última cuota…», y desde v7.61 `plan_more_to` en lugar de `plan_aval_tie`) van a innerHTML. Con una deuda llamada
    «<u>…</u>» (el estado se escribe directo, como lo que llega de otro teléfono o de un archivo) no tiene que nacer ningún <u> en pantalla y el nombre se lee con sus signos."""
    R = {}
    U = lambda n: f'<u>{n}</u>'
    cuenta_u = lambda sel: pg.evaluate("(s)=>document.querySelectorAll(s+' u').length", sel)
    ctx, pg, errs = await abrir(nueva, 'es')
    L = [dict(n=U('Chica'), t='card', b=500000, m=30000, apr=20), dict(n=U('Grande'), t='loan', b=3000000, m=60000, apr=36)]
    ok = await al_paso4_est(pg, L, 'es', budget=140000)
    R['ok_paso4_llego'] = ok
    R['ok_paso4_botones_no_crean_u'] = await cuenta_u('.wiz') == 0
    bs = [b['t'] for b in await botones_wiz(pg)]; R['paso4_botones'] = bs
    R['ok_paso4_el_boton_lee_el_nombre_con_sus_signos'] = ('Por ' + U('Chica')) in bs and ('Por ' + U('Grande')) in bs
    tocado = await click_exacto(pg, '.wiz', 'Por ' + U('Chica')); t5 = await txt(pg, '.wiz'); R['paso5'] = t5[:200]
    R['ok_paso5_no_crea_u'] = tocado and await cuenta_u('.wiz') == 0
    R['ok_paso5_abre_con_tu_plan_empieza_por_el_nombre_literal'] = ('Empezás por ' + U('Chica')) in t5   # v7.60.2 · la cajita «Empezás por» (antes «Tu plan empieza por»)
    L3 = W4_CLARA['L']
    L3 = [dict(d, n=U(d['n'].split()[-1])) for d in L3]
    await al_paso4_est(pg, L3, 'es', budget=W4_CLARA['bud'])
    R['ok_despues_no_crea_u'] = await cuenta_u('.wiz') == 0
    bs = [b['t'] for b in await botones_wiz(pg)]; R['despues_botones'] = bs
    R['ok_despues_por_el_nombre_literal'] = any(t.startswith('Después, por ') and '<u>' in t for t in bs)
    R['errores_wiz'] = errs; await ctx.close()
    # «{name} debe {balance}.» en Ya pagué y en Anotar un pago extra; las dos hojas escapan el nombre
    ctx, pg, errs = await abrir(nueva, 'es')
    await estado_en(pg, [deuda('c1', U('Zapatos'), 'cuotas', 100000, 25000, 25)], 'es', budget=25000)
    await ir(pg, 'today'); await pg.click('#view [data-action=pay]'); await esperar(pg, 500)
    await pg.fill('#pTotal', '150000'); await esperar(pg, 250)
    R['pPrev'] = await txt(pg, '#pWarn'); R['ok_ya_pague_no_crea_u'] = await cuenta_u('#pWarn') == 0 and R['pPrev'] == U('Zapatos') + ' debe ₡100,000.'   # v7.65 · 6n.10 b: #pWarn
    await cerrar_hoja(pg)
    await ir(pg, 'today'); await anotar_extra(pg)   # v8 fila 26
    await pg.fill('#xAmt', '150000'); await esperar(pg, 250)
    R['xPrev'] = await txt(pg, '#xPrev'); R['ok_pago_extra_no_crea_u'] = await cuenta_u('#xPrev') == 0 and R['xPrev'] == U('Zapatos') + ' debe ₡100,000.'
    R['errores_hojas'] = errs; await ctx.close()
    # Hoy: «{names}: últimas cuotas este mes.»
    ctx, pg, errs = await abrir(nueva, 'es')
    await estado_en(pg, [deuda('d1', 'Visa', 'card', 1000000, 50000, 15, apr=30), deuda('c1', U('Zapatos'), 'cuotas', 30000, 30000, 25), deuda('c2', U('Ropa'), 'cuotas', 20000, 20000, 26)], 'es', budget=200000)
    await ir(pg, 'today'); c = await txt(pg, '#cuoCard'); R['cuoCard'] = c
    R['ok_hoy_cuotas_no_crea_u'] = await cuenta_u('#cuoCard') == 0 and U('Zapatos') in c and U('Ropa') in c and 'últimas cuotas este mes' in c
    R['errores_hoy'] = errs; await ctx.close()
    # Tu plan: # v7.61 (spec cierre de v7.60, punto 9): plan_aval_tie se fue; el nombre de la deuda a la que va lo de más sale en plan_more_to («Lo de más va a {name}.»), también con esc()
    ctx, pg, errs = await abrir(nueva, 'es')
    W5X = [dict(d, name=U(d['name'].split()[-1])) for d in W5]
    await estado_en(pg, W5X, 'es', salary=900000, payday=24, budget=185000, method='avalanche')
    pc = await plan_card(pg); R['plan'] = pc['parrafos'][2:3]
    # v8 · spec 6v8.1 fila 31: «Lo de más va a {name}.» sale de Deudas; el nombre de la que recibe lo de más va en su parada del camino
    # («{name} Este mes … mínimo ₡X + ₡Y»). Se exige: ninguna <u> creada en Deudas, y el nombre con HTML se lee tal cual en esa parada.
    camino = await pg.evaluate("()=>{const r=document.querySelector('#view .rc-ruta');return r?r.innerText.replace(/\\s+/g,' '):''}"); R['camino'] = camino[:300]
    R['ok_tu_plan_no_crea_u'] = await cuenta_u('#view') == 0 and bool(re.search(re.escape(U('A')) + r' Este mes [₡$][\d,]+ mínimo [₡$][\d,]+ \+ [₡$][\d,]+', camino))
    R['errores_plan'] = errs; await ctx.close()
    return R


# ------------------------------------------------------------------ p22 · regla 5 de CLAUDE.md: nada de lookbehind
async def p22(nueva, mo):
    """CLAUDE.md regla 5: «Nada de expresiones regulares con lookbehind `(?<` — rompen Safari viejo y tumban toda la app». Los textos y el código nuevos de v7.58 no
    pueden traer `(?<` en `index.html` ni en `sw.js` (la prueba lee los archivos; Chromium y WebKit nuevos sí lo entienden, así que ninguna otra prueba lo vería)."""
    R = {}
    carpeta = os.path.abspath(os.environ['APP']) if not os.environ['APP'].endswith('.html') else os.path.dirname(os.path.abspath(os.environ['APP']))
    for nombre in ('index.html', 'sw.js'):
        t = open(os.path.join(carpeta, nombre), encoding='utf-8').read()
        R[f'info_{nombre}_apariciones'] = t.count('(?<')
        R[f'ok_control_{nombre}_sin_lookbehind'] = '(?<' not in t
    return R


CASOS = [('p01_1_hoja_pago_al_mes_T1', p01, 'ambos'), ('p02_T5_dia_que_toca_pagar_sin_1_31', p02, 'ambos'),
         ('p03_9_ya_pague_cuotas_no_pasa_del_saldo_T2', p03, 'ambos'), ('p04_T2_pago_extra_una_sola_deuda', p04, 'ambos'),
         ('p05_D10_anotar_un_pago_extra', p05, 'ambos'), ('p06_D3_tu_dia_de_pago', p06, 'ambos'), ('p07_D8_lo_de_mas_se_queda', p07, 'ambos'),
         ('p08_D7_frase_ultima_cuota_este_mes', p08, 'ambos'), ('p09_D6_sin_guardado_y_cierre4_atras_pregunta', p09, 'ambos'),
         ('p10_11_T7_W4_es_la_mas_pequena', p10, 'ambos'), ('p11_W5_plan_aval_tie', p11, 'ambos'), ('p12_W6_con_los_pagos_de_este_mes', p12, 'ambos'),
         ('p13_D5_paso4_dos_botones_y_paso5', p13, 'ambos'), ('p14_D5_T8_rotulos_despues_y_siempre', p14, 'ambos'), ('p15_W8_mas_abajo_no_tapa_el_titulo', p15, 'ambos'),
         ('p16_cierre757_de_las_que_anotaste', p16, 'ambos'), ('p17_cierre757_plan_first_only_control', p17, 'chromium'),
         ('p18_paridad_es_en', p18, 'chromium'), ('p19_cache_v7_58', p19, 'chromium'), ('p20_W3_W7_spec', p20, 'chromium'),
         ('p21_regla6_nombres_con_html_en_los_textos_nuevos', p21, 'ambos'), ('p22_regla5_sin_lookbehind', p22, 'chromium')]


def main():
    solo = [x.strip().lower() for x in (os.environ.get('SOLO') or '').split(',') if x.strip()]
    motores = [os.environ['MOTOR']] if os.environ.get('MOTOR') else ['chromium', 'webkit']
    elegidos = [c for c in CASOS if not solo or any(c[0].lower().startswith(s) for s in solo)]
    assert elegidos, ('SOLO no coincide con ningún caso', solo, [c[0] for c in CASOS])
    TODO = []

    async def principal():
        async with async_playwright() as p:
            for mo in motores:
                b = await (p.chromium.launch(executable_path=CHROME) if mo == 'chromium' else p.webkit.launch())

                async def nueva(W=390, H=844, reloj=None, locale='es-CR', reducir=False, init=None, **kw):
                    ctx = await b.new_context(viewport={'width': W, 'height': H}, locale=locale, service_workers='block',
                                              reduced_motion='reduce' if reducir else 'no-preference', **kw)
                    ctx.set_default_timeout(10000); ctx.set_default_navigation_timeout(45000)
                    if init: await ctx.add_init_script(init)
                    pg = await ctx.new_page(); errs = []; vigilar(pg, errs)
                    if reloj: await pg.clock.install(time=reloj)
                    await pg.goto(APP); await esperar(pg, 700)
                    return ctx, pg, errs
                for nombre, fn, donde in elegidos:
                    if donde == 'chromium' and mo != 'chromium':
                        continue
                    t0 = time.time()
                    try:
                        R = await fn(nueva, mo)
                    except Exception as ex:
                        R = {'excepcion': (type(ex).__name__ + ': ' + str(ex).splitlines()[0] if str(ex) else type(ex).__name__)[:400],
                             'traza': [l.strip() for l in traceback.format_exc().splitlines() if 'v758test' in l][-3:]}
                    malos = sorted(k for k, v in R.items() if k.startswith('ok_') and not v)
                    if 'excepcion' in R: malos.append('excepcion')
                    errs = [x for k, v in R.items() if k.startswith('errores') for x in (v or [])]
                    if errs: malos.append('errores de consola')
                    R['_resultado'] = 'PASA' if not malos else 'FALLA: ' + ', '.join(malos)
                    TODO.append({'caso': nombre, 'motor': mo, 'segundos': round(time.time() - t0, 1), 'malos': malos, 'por_excepcion': 'excepcion' in R,
                                 'ok_total': sum(1 for k in R if k.startswith('ok_')), 'R': R})
                    print(json.dumps({'caso': nombre, 'motor': mo, 'app': FUENTE, **R}, ensure_ascii=False, indent=1)); sys.stdout.flush()
                    print('%s %s [%s] %.0f s%s' % ('pasa ' if not malos else 'FALLA', nombre, mo, time.time() - t0,
                                                    ('  ← ' + ', '.join(malos[:6]) + (' …' if len(malos) > 6 else '')) if malos else ''), file=sys.stderr, flush=True)
                await b.close()
    asyncio.run(principal())
    malas = [(c['caso'], c['motor']) for c in TODO if c['malos']]
    por_valor = [(c['caso'], c['motor']) for c in TODO if c['malos'] and not c['por_excepcion']]
    resumen = {'app': FUENTE, 'corridos': len(TODO), 'fallaron': ['%s [%s]' % x for x in malas], 'fallaron_por_valor': ['%s [%s]' % x for x in por_valor],
               'fallaron_por_excepcion': ['%s [%s]' % (c['caso'], c['motor']) for c in TODO if c['por_excepcion']]}
    print(json.dumps({'_resumen': resumen}, ensure_ascii=False, indent=1))
    assert not malas, 'v758test falla: ' + '; '.join('%s [%s]' % x for x in malas)


if __name__ == '__main__':
    main()
