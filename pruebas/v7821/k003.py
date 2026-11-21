"""k003.py · v7.82.1, spec 6y.1 (K003 A): «Tus deudas» en «Tu mes» es la suma de «Pagos de este mes». Usa assert.

Escrita por un agente que NO construye (regla 12), desde el texto de 6y.1 y las tablas «Medido» de la Revisión del 30 oct
(/mnt/project-files/revision/k002-k003-revision-2026-10-30.md, columna A). No se leyó app/index.html para decidir lo esperado; de la app solo se
usan las funciones expuestas que ya usaba la sonda de Revisión (S, monthPayments, monthParts, simulate, planEndQ) y lo que ya existía para llegar
a cada pantalla. Datos inventados.

Reloj fijo: 2 oct 2026, 10:00 (Costa Rica). Salario ₡900,000, lo básico ₡400,000, sin ahorro ni gastos del año, día de pago el 30: lo que te
queda = 500,000 − la parte de deudas. Los pagos se anotan como una persona: Hoy › «Ya pagué» (el monto que propone o uno escrito, el interés
que propone) y, si la app pregunta, «Sí, era todo» o «No, me falta pagar».

Se lee la pantalla: «Tu mes» en Tu plata (las filas «Tus deudas» y «Lo que te queda») y Hoy (la cajita «Hasta tu día de pago», que dice lo que
te queda; regla 10: total = Hoy). En cada caso se compara también con la copia congelada de la v7.82 (BASE_DIR) lo que 6y.1 dice que NO cambia:
`monthPayments()` (la lista «Pagos de este mes», sus montos, partes, marcas y restos), `simulate` y `planEndQ` («Terminás»), el texto de Deudas
(«Terminás todo en …» y «Lo de más va a …») y el texto de la hoja «Pagos de este mes».

Casos (SOLO=k3_b_marca corre uno; varios con comas):
  Último mes: Tarjeta A ₡10,000 (36 %, vence el 5) y Préstamo B ₡20,000 (20 %, el 15); pago al mes ₡100,000; la lista pide ₡10,300 + ₡20,334.
  (v7.109 · spec 6bh.3, K064: «Una deuda que termina este mes: su parte nunca baja de lo que falta para terminarla, redondeado hacia arriba al
  colón»; «si no hay [otra que reciba lo de más y no termine], el total sube». B termina con 20,000 + 20,000 × 20 ÷ 1200 = ₡20,333.33 → ₡20,334;
  A, ₡10,300 exactos; las dos terminan, así que nadie da el colón: T = ₡30,634 y lo que te queda 500,000 − 30,634 = ₡469,366. Antes de la
  v7.109: ₡20,333, ₡30,633 y ₡469,367. Lo que cambia frente a la v7.82 se aplica a la copia congelada con ajuste_6bh3, ver abajo.)
   k3_sin_pagos           «Por pagar −₡30,634»; lo que te queda ₡469,366
   k3_a_pagada            «Pagado ✓ −₡10,300» y «Por pagar −₡20,334»; ₡469,366
   k3_b_a_medias          A pagada y B con ₡10,000 («No, me falta pagar»): «Pagado ✓ −₡20,300» y «Por pagar −₡10,334» (6bh.3, pago a medias:
                          máx(20,334 − 10,000, ⌈20,333.33 − 10,000⌉) = ₡10,334); ₡469,366
   k3_b_marca             A pagada y B con ₡15,000 y «Sí, era todo»: «Pagadas este mes ✓ −₡25,300» con ✓; ₡474,700 (el resto de B es
                          20,334 − 15,000 = ₡5,334: D' = 10,300 + 20,334 − 5,334 = ₡25,300, igual que antes)
   k3_las_dos             las dos pagadas (B con lo que trae «Ya pagué», ₡20,334): «Pagadas este mes ✓ −₡30,634» con ✓; ₡469,366
  Solo cuotas: Tele en cuotas (₡20,000 al mes, quedan 6, el 10); pago al mes ₡100,000.
   k3_solo_cuotas         «Por pagar −₡20,000»; ₡480,000
   k3_solo_cuotas_pagada  «Pagadas este mes ✓ −₡20,000» con ✓; ₡480,000
   k3_tarjeta_y_cuotas    Tarjeta A ₡5,000 (36 %, mín. ₡2,000) y la Tele: «Por pagar −₡25,150»; ₡474,850
  PRO:
   k3_pro_quincena        el último mes con B el 20 y «Por quincena» (la primera ₡450,000): deudas de la segunda mitad ₡20,334 (no ₡89,700;
                          6bh.3, antes ₡20,333), de la primera ₡10,300; «Queda» ₡239,700 y ₡229,666, que suman lo que te queda (₡469,366)
  Los tres casos raros (A: «Tus deudas» resta lo que pide la lista y lo que te queda baja a eso):
   k3_cubierto            pago de antes del plan (₡95,000, «Todas mis deudas», el 1) en modo «cubierto»; Tarjeta A ₡200,000 y Tele ₡60,000 en
                          cuotas de ₡10,000: «Pagado ✓ −₡95,000» y «Por pagar −₡10,000»; ₡395,000
   k3_cubierto_tele_pagada  lo mismo con la cuota de la Tele pagada: «Pagadas este mes ✓ −₡105,000» con ✓; ₡395,000
   k3_quitada_grande      una deuda quitada («Visa vieja») con ₡95,000 pagados el 1; Tarjeta A ₡200,000 y Préstamo B ₡300,000:
                          «Pagado ✓ −₡95,000» y «Por pagar −₡25,000»; ₡380,000
   k3_corto               pago al mes ₡100,000 con mínimos de ₡120,000: «Por pagar −₡120,000»; ₡380,000
  Controles (no cambian con 6y.1; pasan con la v7.82 y con la v7.82.1; k3c_sobrepago ya no es control desde la v7.94, ver abajo):
   k3c_normal             mes normal: «Por pagar −₡100,000»; ₡400,000
   k3c_sobrepago          mes normal, A pagada con ₡20,000 de más (su parte es ₡85,000, paga ₡105,000):
                          v7.94 · spec 6ak.1 reemplaza 6y.1: D = máx(85,000, 105,000) + 15,000 = 120,000, «Pagado ✓ −₡105,000» y «Por pagar −₡15,000»; ₡380,000
                          (antes, 6y.1: «Pagadas 1 de 2 −₡100,000»; ₡400,000; con la v7.92 falla por esas dos filas y por lo que te queda)
  La regla en estados al azar:
   k3_regla_azar          240 estados (semilla 7821) con deudas con saldo: monthParts().debt = Σ máx(plan, lo pagado este mes) − Σ rest de las filas con all
                          (v7.94 · spec 6ak.1 reemplaza 6y.1; antes Σ plan − Σ rest) (dentro de ₡1);
                          la suma de las filas «Tus deudas» de «Tu mes» en pantalla es esa parte (dentro de ₡1); Hoy = el total de «Tu mes»; y
                          monthPayments(), simulate y planEndQ son iguales a los de la copia congelada. (v7.109 · spec 6bh.3, K064, cambió el
                          reparto del mes: «La parte que se muestra de cada deuda nunca es menor que c redondeado hacia arriba al colón», la que
                          termina pide lo que falta hacia arriba y «Faltan» usa c; 55 de los 240 estados piden otra cosa que la v7.82. Desde
                          entonces simulate se compara con la v7.82 (el motor no cambió) y monthPayments() y planEndQ, que usa esa lista, con la
                          copia de la v7.111, que ya tiene 6bh.3. planEndQ cambió con 6bh.3 en 3 estados (57, 135 y 201, desde 7d6c79de): una
                          cuota de ₡33,333.33 pide ₡33,334 este mes y «Terminás» cae un mes antes, en el mismo mes que dice simulate. Copia:
                          BASE6BH_DIR, o app/index.html y app/sw.js del commit BASE6BH_REV, 2a312312, sacados con git. Y lo que se mueve frente
                          a la v7.82 queda dentro de lo que dice 6bh.3: las mismas filas en el mismo orden y Σ partes sube de ₡0 a ₡1 por fila,
                          «como mucho ₡1 por deuda»; nunca baja.) Además ~12 % de los estados no tienen
                          deudas con saldo: ahí la parte de deudas es la de la copia congelada (R6 a, no cambia) y la fila «Tus deudas», si se
                          ve, lleva el ✓ (6y.1: «El ✓ sale siempre que la fila se vea»).

Dudas (el spec no lo dice; se eligió lo más razonable):
  1. «El recibo» ya no existe (6l T6 opción A lo quitó): Hoy se lee en la cajita «Hasta tu día de pago» (#untilCard), que dice lo que te queda.
     «Por día» no se mide aparte.
  2. «B a medias»: la tabla de la Revisión da solo «Por pagar −₡10,333»; la fila «Pagado ✓ −₡20,300» se exige porque no cambia (es la misma en
     la v7.82: 10,300 + 10,000).
  3. La quincena: el modelo de 6q (la mitad de lo básico en cada quincena, las deudas que vencen hasta el 15 en la primera) se copia de
     pruebas/v7703/t09-quincena.py. Lo que pide 6y.1 es solo dB = ₡20,333 (Revisión: «Quincena del PRO, segunda mitad ₡20,333»); se lee de la
     hoja que abre «Primera» (Sale − lo básico de esa mitad).
  4. En la regla al azar, «con deudas con saldo» = alguna deuda con saldo ≥ ₡1000 (los estados no traen saldos entre ₡0 y ₡1, que son de
     K002). La tolerancia de ₡1 es por el redondeo de cada parte (regla 10: «cada una redondeada como money()»). Los estados se ponen con
     S=…; tab='savings'; render(true) (sin recargar), y 40 de ellos se abren además con una carga nueva de la página para comprobar que da lo mismo.
  5. Comparar con la copia congelada exige que la app y la copia anoten los pagos igual; los ids de los pagos no se comparan.

Uso (desde pruebas/):
  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome MOTORES=chromium MOTOR=chromium
  APP_DIR=/ruta/a/app python v7821/k003.py      (sin APP_DIR: ../app; BASE_DIR: la copia congelada, por omisión /tmp/claude-0/s7821-base/app)
"""
import asyncio, copy, json, os, random, shutil, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _k as K  # noqa: E402
from _k import deuda, estado, pago  # noqa: E402

R = lambda x: int(x + 0.5) if x >= 0 else -int(-x + 0.5)


def U(b_due=15, **k):
    return estado([deuda('a', 'Tarjeta A', 'card', 10000, 5000, 5, apr=36), deuda('b', 'Préstamo B', 'loan', 20000, 5000, b_due, apr=20)], [], **k)


def TELE():
    return deuda('t', 'Tele', 'cuotas', 120000, 20000, 10)


def NORMAL():
    return estado([deuda('a', 'Tarjeta A', 'card', 200000, 10000, 5, apr=36), deuda('b', 'Préstamo B', 'loan', 300000, 15000, 15, apr=20)], [])


def CUBIERTO():
    e = estado([deuda('a', 'Tarjeta A', 'card', 200000, 10000, 5, apr=36), deuda('t', 'Tele', 'cuotas', 60000, 10000, 10)], [])
    pp = pago('pre1', 'onb1', '2026-10-01', 95000); pp['pre'] = 1; pp['name'] = 'Todas mis deudas'
    e['payments'] = [pp]
    return e


def QUITADA():
    e = NORMAL(); g = pago('g1', 'z', '2026-10-01', 95000); g['name'] = 'Visa vieja'; e['payments'] = [g]
    return e


# (estado, pagos [(nombre de la hoja, monto o None, era_todo)], filas «Tus deudas» esperadas [(texto, con ✓)], lo que te queda)
CASOS = {
    # v7.109 · spec 6bh.3: B pide ⌈20,333.33⌉ = ₡20,334 y T sube a ₡30,634 (antes 30,633 / 20,333 / 10,333 y 469,367)
    'k3_sin_pagos': (U(), [], [('Por pagar −₡30,634', False)], 469366),
    'k3_a_pagada': (U(), [('Tarjeta A', None, None)], [('Pagado ✓ −₡10,300', True), ('Por pagar −₡20,334', False)], 469366),
    'k3_b_a_medias': (U(), [('Tarjeta A', None, None), ('Préstamo B', 10000, False)], [('Pagado ✓ −₡20,300', True), ('Por pagar −₡10,334', False)], 469366),
    'k3_b_marca': (U(), [('Tarjeta A', None, None), ('Préstamo B', 15000, True)], [('Pagadas ✓ −₡25,300', True)], 474700),   # v7.116 · 6bw.4 (opción 13): «Pagadas ✓»
    'k3_las_dos': (U(), [('Tarjeta A', None, None), ('Préstamo B', None, None)], [('Pagadas ✓ −₡30,634', True)], 469366),   # v7.116 · 6bw.4 (opción 13): «Pagadas ✓»
    'k3_solo_cuotas': (estado([TELE()]), [], [('Por pagar −₡20,000', False)], 480000),
    'k3_solo_cuotas_pagada': (estado([TELE()]), [('Tele', None, None)], [('Pagadas ✓ −₡20,000', True)], 480000),   # v7.116 · 6bw.4 (opción 13): «Pagadas ✓»
    'k3_tarjeta_y_cuotas': (estado([deuda('a', 'Tarjeta A', 'card', 5000, 2000, 5, apr=36), TELE()]), [], [('Por pagar −₡25,150', False)], 474850),
    'k3_cubierto': (CUBIERTO(), [], [('Pagado ✓ −₡95,000', True), ('Por pagar −₡10,000', False)], 395000),
    'k3_cubierto_tele_pagada': (CUBIERTO(), [('Tele', None, None)], [('Pagadas ✓ −₡105,000', True)], 395000),   # v7.116 · 6bw.4 (opción 13): «Pagadas ✓»
    'k3_quitada_grande': (QUITADA(), [], [('Pagado ✓ −₡95,000', True), ('Por pagar −₡25,000', False)], 380000),
    'k3_corto': (estado([deuda('a', 'Tarjeta A', 'card', 500000, 60000, 5, apr=36), deuda('b', 'Préstamo B', 'loan', 500000, 60000, 15, apr=20)]), [],
                 [('Por pagar −₡120,000', False)], 380000),
    'k3c_normal': (NORMAL(), [], [('Por pagar −₡100,000', False)], 400000),
    # v7.94 · spec 6ak.1 reemplaza 6y.1: lo pagado de más a una deuda baja «Lo que te queda» (antes: [('Pagadas 1 de 2 −₡100,000', None)] y 400000)
    'k3c_sobrepago': (NORMAL(), [('Tarjeta A', 105000, None)], [('Pagado ✓ −₡105,000', True), ('Por pagar −₡15,000', False)], 380000),
}


# v7.109 · spec 6bh.3 (K064): la copia congelada es la v7.82, de antes de 6bh.3. En los casos del último mes (U()) Préstamo B termina con
# ₡20,333.33 y 6bh.3 lo hace pedir ⌈20,333.33⌉ = ₡20,334 («su parte nunca baja de lo que falta para terminarla, redondeado hacia arriba al
# colón»; las dos terminan, nadie da el colón y el total sube). La v7.82 pedía ₡20,333. ajuste_6bh3 suma ese colón, y nada más, en lo que
# sale de la parte de B en la copia congelada: su parte (plan), lo que falta (₡20,333 o, a medias con ₡10,000, ₡10,333), lo pagado cuando
# se paga lo que trae «Ya pagué» (₡20,333) y el resto de la marca (₡20,333 − 15,000 = ₡5,333); y lo mismo en el texto de la lista. Después la
# comparación sigue exacta. Si en un caso U() no hay nada que ajustar, la comparación falla (ajuste_6bh3_hecho).
CASOS_U = ('k3_sin_pagos', 'k3_a_pagada', 'k3_b_a_medias', 'k3_b_marca', 'k3_las_dos')
COLON_6BH3 = {20333: 20334, 10333: 10334, 5333: 5334}


def ajuste_6bh3(vieja, k, o):
    if k not in CASOS_U:
        return vieja
    v = copy.deepcopy(vieja)
    hecho = []
    for x in v['mp']:
        if x['id'] == 'b':
            for c in ('plan', 'amount', 'paidTotal', 'rest'):
                if x.get(c) in COLON_6BH3:
                    hecho.append((c, x[c])); x[c] = COLON_6BH3[x[c]]
    for a_, b_ in (('₡20,333', '₡20,334'), ('₡10,333', '₡10,334')):
        if a_ in (v.get('lista_txt') or ''):
            hecho.append(('lista', a_)); v['lista_txt'] = v['lista_txt'].replace(a_, b_)
    o['info_ajuste_6bh3'] = hecho
    if not any(c == 'plan' for c, _ in hecho):
        v['ajuste_6bh3_hecho'] = False   # la copia no pedía ₡20,333 a B: algo cambió y la comparación tiene que fallar
    return v


def _a_calendario(d, sh=0):
    """v7.113 · spec 6bl.3: «Terminás todo en unos {n} meses.» de la v7.82 (n = meses del plan) → lo que dice la v7.113 con N = n − 1 + sh. sh = 1 solo en el caso
    de la cuota de la Tele pagada este mes (el arreglo de antes, `planEnd`, que corre la fecha un mes con una compra a cuotas ya pagada: F2, «Se va el arreglo de hoy
    …» no aplica donde la base no se sabe): ahí la fecha corre un mes y N = n."""
    import re as _re
    if not d or not d.get('termina_txt'):
        return d
    m = _re.fullmatch(r'Terminás todo en (?:unos )?(\d+) mes(?:es)?\.', d['termina_txt'])
    if not m:
        return d
    n = int(m.group(1)) - 1 + sh
    txt = 'Terminás todo este mes.' if n == 0 else 'Terminás todo en 1 mes.' if n == 1 else f'Terminás todo en unos {n} meses.'
    return dict(d, termina_txt=txt, meses=None if n == 0 else n)


async def preparar(b, est, pagos, url):
    ctx, pg, errs = await K.nueva(b, copy.deepcopy(est), url=url)
    hechos = [await K.pagar_ui(pg, nm, monto, todo) for (nm, monto, todo) in pagos]
    return ctx, pg, errs, hechos


async def lo_que_no_cambia(pg):
    f = await pg.evaluate(K.FIRMA_JS)
    f['deudas_txt'] = await K.plan_deudas(pg)
    f['lista_txt'] = await K.lista_del_mes(pg)
    return f


def caso_tabla(k):
    est, pagos, filas_esp, queda_esp = CASOS[k]

    async def fn(b):
        o = {}
        ctx, pg, errs, hechos = await preparar(b, est, pagos, K.URL_APP)
        o['pagos'] = hechos
        tm = await K.tu_mes(pg); h = await K.hoy(pg)
        o['tu_mes_deudas'] = tm['deudas']; o['tu_mes_deudas_ok'] = tm['deudas_ok']; o['tu_mes_total'] = tm['total']; o['hoy'] = h['hasta']
        o['esperado'] = {'filas': filas_esp, 'queda': queda_esp}
        o['info_parte_deudas'] = await pg.evaluate("()=>monthParts().debt")
        nueva = await lo_que_no_cambia(pg)
        o['errores'] = errs
        await ctx.close()
        ok_pre = all(x['hoja_es_de_la_deuda'] for x in hechos)
        ok_filas = tm['deudas'] == [t for t, _ in filas_esp]
        ok_marcas = all(esp is None or got == esp for (_, esp), got in zip(filas_esp, tm['deudas_ok'])) and len(tm['deudas_ok']) == len(filas_esp)
        ok_queda = tm['queda'] == queda_esp
        ok_hoy = h['queda'] == queda_esp
        # lo que no cambia, contra la copia congelada
        if K.URL_BASE:
            ctx, pg, errs_b, _ = await preparar(b, est, pagos, K.URL_BASE)
            vieja = ajuste_6bh3(await lo_que_no_cambia(pg), k, o)
            await ctx.close()
            # v7.101 · spec 6ba.7: «Pagos de este mes» empieza con un titular nuevo («Por pagar ₡… Pagaste ₡…», con su barra); se quita de forma explícita y el resto (las filas, desde #payList) se compara igual con la v7.82. El titular se comprueba aparte: «Por pagar» = la suma de las filas sin pagar y «Pagaste» = la suma de lo pagado (filas con ✓ y lo que falta de las pagadas a medias, tal como las cuenta la v7.82)
            ok_titular = True
            lt = nueva.get('lista_txt') or ''
            if lt:
                import re as _re
                mt = _re.match(r'^Por pagar (₡[\d,]+) Pagaste (₡[\d,]+) (.*)$', lt)
                n_ = lambda x: int(_re.sub(r'[^0-9]', '', x))
                if mt:
                    resto = mt.group(3)
                    filas = vieja['lista_txt']
                    por = sum(n_(m) for m in _re.findall(r'(₡[\d,]+) Por pagar', filas))
                    pagado = sum(n_(m) for m in _re.findall(r'(₡[\d,]+) ✓', filas))
                    # pagada a medias («No, me falta pagar»): lo que falta (la fila dice «Faltan ₡…») cuenta en «Por pagar» y lo que se anotó, que la lista de la v7.82 ya no muestra, en «Pagaste»
                    por += sum(n_(f_) for f_ in _re.findall(r'Faltan (₡[\d,]+)', filas))
                    pagado += sum(int(mo_) for (_, mo_, todo_) in pagos if todo_ is False and mo_)
                    ok_titular = n_(mt.group(1)) == por and n_(mt.group(2)) == pagado
                    o['titular'] = {'por_pagar': mt.group(1), 'pagaste': mt.group(2), 'esperado': [por, pagado]}
                    nueva = dict(nueva, lista_txt=resto)
                else:
                    ok_titular = False
                    o['titular'] = 'la lista no empieza con «Por pagar ₡… Pagaste ₡…»: ' + lt[:80]
            # v7.113 · spec 6bl.3: «Terminás todo» de Deudas ya cuenta meses de calendario (N = meses del plan − 1; opción A con 0 y 1); la copia congelada de la v7.82
            # cuenta los del plan. Es el único cambio que se permite en la frase: se pasa a calendario antes de comparar; lo demás tiene que seguir igual.
            vieja = dict(vieja, deudas_txt=_a_calendario(vieja.get('deudas_txt'), 1 if k == 'k3_cubierto_tele_pagada' else 0))
            dif = {x: {'app': nueva.get(x), 'v782': vieja.get(x)} for x in set(nueva) | set(vieja) if nueva.get(x) != vieja.get(x)}
            o['no_cambia_diferencias'] = dif
            ok_igual = not dif and ok_titular
        else:
            o['no_cambia_diferencias'] = 'sin copia congelada (BASE_DIR)'; ok_igual = False
        o['info_deudas'] = nueva['deudas_txt']
        o['oks'] = {'preparado': ok_pre, 'filas_tus_deudas': ok_filas, 'marcas_ok': ok_marcas, 'lo_que_te_queda': ok_queda, 'hoy_igual': ok_hoy,
                    'lista_y_motor_sin_cambio': ok_igual}
        o['ok'] = all(o['oks'].values())
        return o
    return fn


async def k3_pro_quincena(b):
    est = U(b_due=20, pro={'on': True, 'g': [], 'q': {'on': True, 'a': 450000}})
    ctx, pg, errs = await K.nueva(b, copy.deepcopy(est))
    o = {}
    tm = await K.tu_mes(pg)
    caj, hoja = await K.quincena(pg)
    o['tu_mes_deudas'] = tm['deudas']; o['tu_mes_total'] = tm['total']; o['cajitas'] = caj; o['hoja'] = hoja
    o['info_app'] = await pg.evaluate("()=>{try{const q=proQuin();return q?{dA:q.dA,dB:q.dB}:null}catch(e){return 'ERR '+e.message}}")
    o['errores'] = errs
    await ctx.close()
    # 6q (como v7703/t09): a1 = 450,000, a2 = 450,000; lo básico 200,000 y 200,000; sin ahorro ni gastos del año.
    dA_esp, dB_esp = 10300, 20334   # v7.109 · spec 6bh.3: B termina con ₡20,333.33 y pide ₡20,334 (antes 20,333)
    q1, q2 = 450000 - 200000 - dA_esp, 450000 - 200000 - dB_esp
    o['esperado'] = {'dA': dA_esp, 'dB': dB_esp, 'queda1': q1, 'queda2': q2}
    vis = [K.dinero(x) for x in caj]
    h1, h2 = (hoja or [None, None]) + [None] * (2 - len(hoja or []))
    sale = [abs(K.dinero((h or {}).get('sale')) or 0) if h else None for h in (h1, h2)]
    dA = sale[0] - 200000 if sale[0] is not None else None
    dB = sale[1] - 200000 if sale[1] is not None else None
    o['deudas_por_mitad_vistas'] = [dA, dB]
    o['oks'] = {'segunda_mitad_20334': dB == dB_esp, 'primera_mitad_10300': dA == dA_esp, 'cajitas_queda': vis == [q1, q2],
                'mitades_suman_lo_que_te_queda': sum(v or 0 for v in vis) == tm['queda'] == 469366,
                'tu_mes': tm['deudas'] == ['Por pagar −₡30,634']}
    o['ok'] = all(o['oks'].values())
    return o


# ---------------------------------------------------------------- la regla en estados al azar
def estado_azar(r, i):
    tipos = ['card', 'loan', 'cuotas']
    nombres = ['Tarjeta A', 'Préstamo B', 'Visa C', 'Tele D', 'Tienda E']
    n = r.choice([1, 1, 2, 2, 3, 4])
    debts = []
    modo = r.choice(['ultimo', 'cuotas', 'normal', 'corto', 'mezcla'])
    for j in range(n):
        ty = 'cuotas' if modo == 'cuotas' else r.choice(tipos)
        if ty == 'cuotas':
            cuota = r.choice([5000, 10000, 15000, 20000, 33333.33])
            bal = round(cuota * r.randint(1, 12), 2)
            d = deuda(f'd{j}', nombres[j], ty, bal, cuota, r.randint(1, 28))
        else:
            if modo == 'ultimo':
                bal = r.choice([r.randint(1000, 40000), round(r.uniform(1000, 30000), 2)])
            else:
                bal = r.choice([r.randint(1000, 60000), r.randint(60000, 900000), round(r.uniform(5000, 400000), 2)])
            mn = max(1000, R(bal * r.choice([0.03, 0.05, 0.1])))
            d = deuda(f'd{j}', nombres[j], ty, bal, mn, r.randint(1, 28), apr=r.choice([12, 20, 24, 36, 45]))
        if r.random() < 0.15 and n > 1:
            d['balance'] = 0
        debts.append(d)
    sin_saldo = r.random() < 0.12
    if sin_saldo:
        for d in debts:
            d['balance'] = 0
    elif not any(d['balance'] >= 1000 for d in debts):
        debts[0]['balance'] = 25000
    mins = sum(d['min'] for d in debts if d['balance'] > 0) or sum(d['min'] for d in debts)
    if modo == 'corto':
        budget = max(1000, R(mins * r.choice([0.5, 0.8])))
    else:
        budget = r.choice([R(mins), R(mins * 1.3), R(mins * 3), 100000, 250000])
    pagos = []
    for j, d in enumerate(debts):
        if r.random() < 0.3:
            pagos.append(pago(f's{i}_{j}', d['id'], '2026-09-' + str(r.randint(10, 28)).zfill(2), d['min'], R(d['min'] * 0.3)))
        if r.random() < 0.55:
            frac = r.choice([0.3, 0.5, 0.75, 1, 1, 1.2, 2])
            tot = max(500, R(max(d['min'], 1000) * frac))
            p = pago(f'p{i}_{j}', d['id'], '2026-10-' + str(r.randint(1, 20)).zfill(2), tot, 0 if d['type'] == 'cuotas' else R(min(tot * 0.4, d['balance'] * d['apr'] / 1200)))
            if frac < 1 and r.random() < 0.5:
                p['all'] = 1
            pagos.append(p)
    if r.random() < 0.12:
        g = pago(f'g{i}', 'zz', '2026-10-0' + str(r.randint(1, 9)), r.choice([20000, 95000])); g['name'] = 'Visa vieja'; pagos.append(g)
    if r.random() < 0.08:
        pp = pago(f'pre{i}', 'onb1', '2026-10-01', r.choice([50000, 95000])); pp['pre'] = 1; pp['name'] = 'Todas mis deudas'; pagos.append(pp)
    pagos.sort(key=lambda p: p['date'])
    return estado(debts, pagos, budget=budget, method=r.choice(['snowball', 'avalanche']), payday=r.choice([30, 15, 1, 25, 31]),
                  fund={'balance': 0, 'monthly': r.choice([0, 0, 20000])}, yearly=[])


RELOJ_AZAR = '2026-10-20T10:00:00-06:00'
BASE6BH_REV = os.environ.get('BASE6BH_REV') or '2a312312'   # v7.111: la última versión antes de esta, ya con 6bh.3 (v7.109)


def copia_6bh():
    """La copia con la que se compara monthPayments() en la regla al azar: BASE6BH_DIR o, sin eso, la app que se prueba con index.html y
    sw.js del commit BASE6BH_REV (git show). None si no se puede armar (y la comparación falla)."""
    if os.environ.get('BASE6BH_DIR'):
        d = os.path.abspath(os.environ['BASE6BH_DIR'])
        return d if os.path.isfile(os.path.join(d, 'index.html')) else None
    raiz = os.path.abspath(os.path.join(K.AQUI, '..', '..'))
    d = os.path.join(tempfile.mkdtemp(prefix='k003-6bh-'), 'app')
    try:
        shutil.copytree(K.APP_DIR, d)
        for f in ('index.html', 'sw.js'):
            out = subprocess.run(['git', '-C', raiz, 'show', BASE6BH_REV + ':app/' + f], capture_output=True, check=True).stdout
            open(os.path.join(d, f), 'wb').write(out)
    except Exception:  # noqa: BLE001
        return None
    return d
REGLA_JS = "(st)=>{S=JSON.parse(st);tab='savings';render(true);" + K.N_JS + r"""
 const r2=x=>Math.round((+x||0)*100)/100;
 const mp=monthPayments();
 /* v7.94 · spec 6ak.1 reemplaza 6y.1: Σ máx(plan, lo pagado este mes sin «extra», redondeado) − Σ rest; lo pagado = paidTotal en las filas pagadas y part (lo ya pagado) en las pendientes. Antes: Σ plan − Σ rest */
 const suma=mp.reduce((a,x)=>a+Math.max(+x.plan||0,Math.round(+x.paidTotal||0),Math.round(+x.part||0)),0)-mp.filter(x=>x.all).reduce((a,x)=>a+(+x.rest||0),0);
 const p=monthParts();
 const filas=[...document.querySelectorAll('#payOrder .row-btn')].filter(b=>{const nm=b.querySelector('.name');return nm&&/^(Tus deudas|Your debts)$/.test(n([...nm.childNodes].filter(x=>x.nodeType===3).map(x=>x.textContent).join('')))}).map(b=>({m:n((b.querySelector('.amt')||{}).textContent),ok:b.classList.contains('ok')}));
 const tot=document.querySelector('#mnTot');
 let sim=null,fin=null;try{const P=simulate(S.debts,S.budget,S.method);sim={months:P.months};const e=planEndQ(S.debts,S.budget,S.method,P,monthPayments());fin={m:e.m,q:e.q}}catch(e){sim='ERR '+e.message}
 return {debt:p.debt,suma:r2(suma),filas,total:tot?n(tot.textContent):null,
   mp:mp.map(x=>({id:x.d.id,amount:r2(x.amount),paid:!!x.paid,plan:r2(x.plan),all:!!x.all,rest:x.rest==null?null:r2(x.rest)})),sim,fin}}"""


async def k3_regla_azar(b):
    r = random.Random(7821)
    estados = [estado_azar(r, i) for i in range(240)]
    o = {'estados': len(estados)}
    ctx, pg, errs = await K.nueva(b, copy.deepcopy(estados[0]), reloj=RELOJ_AZAR)
    base = None
    if K.URL_BASE:
        bctx, base, berrs = await K.nueva(b, copy.deepcopy(estados[0]), url=K.URL_BASE, reloj=RELOJ_AZAR)
    d6 = copia_6bh()
    o['info_copia_6bh'] = {'carpeta': d6, 'rev': None if os.environ.get('BASE6BH_DIR') else BASE6BH_REV}
    b6 = None
    if d6:
        b6ctx, b6, b6errs = await K.nueva(b, copy.deepcopy(estados[0]), url=K.servir(d6), reloj=RELOJ_AZAR)
    malos_6bh, malos_cota, distintos_v782, fin_distinto_v782 = [], [], [], []
    malos_regla, malos_pantalla, malos_igual, malos_hoy, ejemplos = [], [], [], [], []
    malos_sin_ok, malos_sin_igual, n_sin = [], [], 0
    for i, e in enumerate(estados):
        st = json.dumps(e)
        a = await pg.evaluate(REGLA_JS, st)
        con_saldo = any(d['balance'] >= 1 for d in e['debts'])
        if con_saldo and not (a['debt'] is not None and abs(a['debt'] - a['suma']) <= 1):
            malos_regla.append(i)
            if len(ejemplos) < 5:
                ejemplos.append({'i': i, 'debt': a['debt'], 'suma_maxplanpagado_menos_rest': a['suma'], 'filas': a['filas'], 'mp': a['mp']})
        vistas = sum(abs(K.dinero(x['m']) or 0) for x in a['filas'])
        if con_saldo and not abs(vistas - a['suma']) <= 1:
            malos_pantalla.append(i)
        if not con_saldo:
            n_sin += 1
            # sin deudas con saldo: la parte de deudas no cambia (R6 a) y, si la fila se ve, lleva el ✓
            if not all(x['ok'] for x in a['filas']):
                malos_sin_ok.append(i)
        if base is not None:
            v = await base.evaluate(REGLA_JS, st)
            if not con_saldo and a['debt'] != v['debt']:
                malos_sin_igual.append(i)
            # v7.109 · 6bh.3: simulate no cambia frente a la v7.82; monthPayments() y planEndQ sí pueden (ver arriba)
            if a['sim'] != v['sim']:
                malos_igual.append(i)
                if len(ejemplos) < 8:
                    ejemplos.append({'i': i, 'no_cambia': {'app': a['sim'], 'v782': v['sim']}})
            if a['fin'] != v['fin']:
                fin_distinto_v782.append(i)
            if a['mp'] != v['mp']:
                distintos_v782.append(i)
                dsum = sum(x['plan'] for x in a['mp']) - sum(x['plan'] for x in v['mp'])
                if [x['id'] for x in a['mp']] != [x['id'] for x in v['mp']] or not (-1e-6 <= dsum <= len(a['mp']) + 1e-6):
                    malos_cota.append({'i': i, 'suba_de_las_partes': dsum, 'app': a['mp'], 'v782': v['mp']})
        if b6 is not None:
            v6 = await b6.evaluate(REGLA_JS, st)
            if (a['mp'], a['fin']) != (v6['mp'], v6['fin']):
                malos_6bh.append(i)
                if len(ejemplos) < 10:
                    ejemplos.append({'i': i, 'mp_no_cambia': {'app': [a['mp'], a['fin']], 'copia_6bh': [v6['mp'], v6['fin']]}})
    # 40 estados con carga nueva de la página: Hoy = total de «Tu mes» y la regla igual que sin recargar
    for i in range(0, 240, 6):
        await pg.goto(K.URL_APP + '/manifest.webmanifest')
        await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [K.KEY, json.dumps(estados[i])])
        await pg.goto(K.URL_APP + '/index.html'); await K.esperar(pg, 700)
        await K.cerrar_avisos(pg)
        tm = await K.tu_mes(pg); h = await K.hoy(pg)
        d = await pg.evaluate("()=>{const mp=monthPayments();return {debt:monthParts().debt,suma:mp.reduce((a,x)=>a+Math.max(+x.plan||0,Math.round(+x.paidTotal||0),Math.round(+x.part||0)),0)-mp.filter(x=>x.all).reduce((a,x)=>a+(+x.rest||0),0)}}")  # v7.94 · spec 6ak.1 reemplaza 6y.1: máx(plan, lo pagado)
        con_saldo = any(x['balance'] >= 1 for x in estados[i]['debts'])
        if tm['queda'] != h['queda'] or (con_saldo and abs(d['debt'] - d['suma']) > 1):
            malos_hoy.append({'i': i, 'tu_mes': tm['total'], 'hoy': h['hasta'], 'debt': d['debt'], 'suma': d['suma']})
    o['errores'] = errs + (berrs if base is not None else [])
    await ctx.close()
    if base is not None:
        await bctx.close()
    if b6 is not None:
        o['errores'] += b6errs
        await b6ctx.close()
    o['fallan_mp_copia_6bh'] = malos_6bh if b6 is not None else 'sin copia'; o['fallan_cota_6bh3_frente_a_v782'] = malos_cota[:6]
    o['info_mp_distinto_de_v782'] = {'n': len(distintos_v782), 'estados': distintos_v782, 'termina_distinto': fin_distinto_v782}
    o['fallan_regla'] = malos_regla; o['fallan_pantalla'] = malos_pantalla; o['fallan_no_cambia'] = malos_igual if base is not None else 'sin copia'
    o['fallan_recargando'] = malos_hoy[:6]; o['ejemplos'] = ejemplos
    o['estados_sin_deudas_con_saldo'] = n_sin; o['fallan_sin_saldo_ok'] = malos_sin_ok; o['fallan_sin_saldo_igual_v782'] = malos_sin_igual
    o['oks'] = {'regla': not malos_regla, 'pantalla': not malos_pantalla, 'motor_sin_cambio': base is not None and not malos_igual,
                'lista_y_termina_igual_a_la_copia_6bh': b6 is not None and not malos_6bh, 'cambio_frente_a_v782_dentro_de_6bh3': base is not None and not malos_cota,
                'recargando_hoy_igual_y_regla': not malos_hoy, 'sin_saldo_con_ok': not malos_sin_ok,
                'sin_saldo_parte_igual_v782': base is not None and not malos_sin_igual, 'control_hay_estados_sin_saldo': n_sin >= 10}
    o['ok'] = all(o['oks'].values())
    return o


def todos():
    c = [(k, caso_tabla(k)) for k in CASOS]
    c.insert(8, ('k3_pro_quincena', k3_pro_quincena))
    c.append(('k3_regla_azar', k3_regla_azar))
    return c


if __name__ == '__main__':
    asyncio.run(K.correr(todos(), 'k003'))
