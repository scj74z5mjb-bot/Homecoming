# Presupuesto PRO (spec 6k, app/presupuesto.html): prueba independiente de la matemática.
# El modelo de abajo está escrito desde el spec 6k, no copiado del JS. Cuentas con fracciones exactas.
# Compara con calc(), quincenas(), months() y splitLine() de la página (tolerancia 0,5 colones),
# revisa invariantes, 20 escenarios en pantalla (4 pestañas, sin NaN/Infinity/undefined) y el CSV descargado.
# 500 escenarios al azar (semilla fija) + 12 fijos con el resultado sacado a mano. Reloj fijo 2026-09-29. Usa assert.
#   python presupuestocheck.py            (PRES_N=50 python presupuestocheck.py para una corrida corta; PRES_OUT=carpeta para el detalle)
import os, json, random, math, re, csv, io, tempfile
from fractions import Fraction as F
from playwright.sync_api import sync_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
PAGINA = 'file://' + os.path.abspath(os.path.join(AQUI, '..', 'app', 'presupuesto.html'))
if not os.path.exists(PAGINA[7:]):
    print('SALTADO presupuestocheck: no hay app/presupuesto.html (se quitó de la beta, spec 6l U1)'); raise SystemExit(0)
_CR = '/opt/pw-browsers/chromium-1194/chrome-linux/chrome'
CHROME = os.environ.get('CHROME') or (_CR if os.path.exists(_CR) else None)
HOY = '2026-09-29T10:00:00-06:00'        # reloj fijo: los 6 meses van de octubre 2026 a marzo 2027
HOY_ANIO, HOY_MES = 2026, 9
N_AZAR = int(os.environ.get('PRES_N', '500'))
SEMILLA = 60929
TOL = 0.5                                  # colones; no se toca

GRUPOS = ['casa', 'comida', 'transporte', 'familia', 'deudas', 'ahorro']
TIPO = {'casa': 'gastos', 'comida': 'gastos', 'transporte': 'gastos', 'familia': 'gastos', 'deudas': 'deudas', 'ahorro': 'ahorro'}
MESES = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'setiembre', 'octubre', 'noviembre', 'diciembre']


# ---------------------------------------------------------------- modelo (spec 6k)
def redondeo(x):
    """Redondeo al entero más cercano, medios hacia arriba (lo que se ve en pantalla)."""
    return math.floor(F(x) + F(1, 2))


def al_mes(ing):
    """Spec 6k: al mes = quincena × 2 = semana × 52 ÷ 12, en colones enteros (redondeado) antes de sumar."""
    m = F(ing.get('monto') or 0)
    cada = ing.get('cada')
    if cada == 'quincena':
        return F(redondeo(m * 2))
    if cada == 'semana':
        return F(redondeo(m * 52 / 12))
    return F(redondeo(m))


def mitades(m):
    """Spec 6k: mitad y mitad en colones enteros: la primera hacia abajo, la segunda es el resto."""
    a = F(math.floor(F(m) / 2))
    return a, F(m) - a


def modelo(D):
    pareja = bool(D.get('pareja'))
    anual = sum((F(a.get('monto') or 0) for a in D.get('anuales', [])), F(0))
    apartado = sum((F(redondeo(F(a.get('monto') or 0) / 12)) for a in D.get('anuales', [])), F(0))   # fila automática: cada gasto ÷ 12 redondeado (como la app), grupo ahorro, de los dos, paga 1, mitad y mitad
    filas = [(g, dict(r, monto=redondeo(F(r.get('monto') or 0)))) for g in GRUPOS for r in D['g'][g]]
    if anual > 0:
        filas.append(('ahorro', {'nombre': 'Gastos del año (apartado)', 'monto': apartado, 'de': 0, 'paga': 1, 'q': 'm', 'auto': True}))

    entra = sum((al_mes(i) for i in D['ing']), F(0))
    tot = {'gastos': F(0), 'deudas': F(0), 'ahorro': F(0)}
    for g, r in filas:
        tot[TIPO[g]] += F(r.get('monto') or 0)
    sale = tot['gastos'] + tot['deudas'] + tot['ahorro']
    queda = entra - sale

    # quién pone qué: solo yo = todo es de la persona 1
    gana = [F(0), F(0)]
    for i in D['ing']:
        gana[1 if (pareja and i.get('quien') == 2) else 0] += al_mes(i)
    suyo, pago, compartido = [F(0), F(0)], [F(0), F(0)], F(0)
    for g, r in filas:
        m = F(r.get('monto') or 0)
        if not pareja:
            suyo[0] += m; pago[0] += m
        elif r.get('de') == 1:
            suyo[0] += m; pago[0] += m
        elif r.get('de') == 2:
            suyo[1] += m; pago[1] += m
        else:                                          # de los dos: lo paga de su cuenta quien diga «Lo paga»
            compartido += m
            pago[1 if r.get('paga') == 2 else 0] += m
    rep = D.get('reparto') or 'ingreso'
    if rep == 'otro':
        p = D.get('pct1')
        parte1 = F(min(100, max(0, 50 if p is None else p)), 100)
    elif rep == 'mitad' or gana[0] + gana[1] <= 0:
        parte1 = F(1, 2)
    else:
        parte1 = gana[0] / (gana[0] + gana[1])
    parte = [parte1, 1 - parte1]
    # la parte de cada uno de lo de los dos se redondea una sola vez (spec 6k, tanda 2): la primera al colón más cercano, la segunda es el resto.
    # Se imitan las operaciones en coma flotante de la página (mismo orden), para que un empate en ,5 caiga igual.
    if rep == 'otro':
        s1 = min(100, max(0, 50 if p is None else p)) / 100
    elif rep == 'mitad' or gana[0] + gana[1] <= 0:
        s1 = 0.5
    else:
        s1 = float(gana[0]) / float(gana[0] + gana[1])
    x = float(compartido) * s1
    p1 = math.floor(x) + (1 if x - math.floor(x) >= 0.5 else 0)       # Math.round de JavaScript
    part = [F(p1), compartido - p1]
    toca = [suyo[k] + part[k] for k in range(2)]
    dif = [pago[k] - toca[k] for k in range(2)]          # > 0: pagó de más; el otro le pasa eso
    le_queda = [gana[k] - toca[k] for k in range(2)]

    # quincenas: al mes cae entera en la quincena de su día (1–15 o 16–fin; sin día = 30); quincena y semana, mitad y mitad
    q = [{'in': F(0), 'out': F(0)}, {'in': F(0), 'out': F(0)}]
    for i in D['ing']:
        m = al_mes(i)
        if i.get('cada') in ('quincena', 'semana'):
            a, b = mitades(m); q[0]['in'] += a; q[1]['in'] += b
        else:
            q[0 if (i.get('dia') or 30) <= 15 else 1]['in'] += m
    for g, r in filas:
        m = F(r.get('monto') or 0)
        if r.get('q') == '1':
            q[0]['out'] += m
        elif r.get('q') == '2':
            q[1]['out'] += m
        else:
            a, b = mitades(m); q[0]['out'] += a; q[1]['out'] += b

    # próximos 6 meses desde el mes siguiente al reloj; aguinaldo en diciembre (el de la pareja solo si es en pareja)
    meses, sobre = [], F(D.get('sobreIni') or 0)
    ag = D.get('agui') or [0, 0]
    for k in range(1, 7):
        idx = HOY_MES - 1 + k
        mo, y = idx % 12 + 1, HOY_ANIO + idx // 12
        pagos = [a for a in D.get('anuales', []) if a.get('mes') == mo]
        paga_mes = sum((F(a.get('monto') or 0) for a in pagos), F(0))
        agui = F(ag[0] or 0) + (F(ag[1] or 0) if pareja else 0) if mo == 12 else F(0)
        sobre = sobre + apartado - paga_mes
        meses.append({'k': k, 'mo': mo, 'y': y, 'inn': entra + agui, 'out': sale, 'left': queda + agui, 'sobre': sobre,
                      'agui': agui, 'pago': paga_mes, 'nombres': [a.get('nombre') for a in pagos]})

    # porcentaje de lo que gana que pone cada uno para lo de los dos (spec 6k, reparto por porcentajes)
    pct_gana = [None if gana[k] <= 0 else redondeo(compartido * parte[k] / gana[k] * 100) for k in range(2)]
    if rep == 'ingreso' and gana[0] > 0 and gana[1] > 0:            # los dos ponen el mismo porcentaje: se dice uno solo
        pct_gana = [redondeo(compartido * 100 / (gana[0] + gana[1]))] * 2

    # Te sugiero: la primera regla que aplique, en el orden del spec 6k
    tiene_ahorro = any(g == 'ahorro' and not r.get('auto') and (r.get('monto') or 0) > 0 for g, r in filas)
    corta = [q[k]['in'] - q[k]['out'] < -TOL for k in range(2)]
    if queda < -TOL:
        regla = 'falta'
    elif any(m['sobre'] < -TOL for m in meses):
        regla = 'sobre'
    elif q[0]['in'] > 0 and q[1]['in'] > 0 and any(corta):
        regla = 'quincena'
    elif not tiene_ahorro:
        regla = 'ahorro'
    elif queda > TOL and tot['deudas'] > 0:
        regla = 'sobra'
    else:
        regla = 'preguntar'
    # lo mínimo más por mes para que el sobre no quede en rojo en ninguno de los 6 meses
    falta_sobre = max([F(0)] + [-m['sobre'] / m['k'] for m in meses])

    return {'pareja': pareja, 'entra': entra, 'gastos': tot['gastos'], 'deudas': tot['deudas'], 'ahorro': tot['ahorro'],
            'sale': sale, 'queda': queda, 'anual': anual, 'apartado': apartado, 'gana': gana, 'suyo': suyo, 'pago': pago,
            'compartido': compartido, 'parte': parte, 'part': part, 'toca': toca, 'dif': dif, 'le_queda': le_queda, 'q': q, 'meses': meses,
            'pct_gana': pct_gana, 'regla': regla, 'falta_sobre': falta_sobre, 'n_filas': len(filas), 'filas': filas}


# ---------------------------------------------------------------- escenarios
_n = [0]
def _id():
    _n[0] += 1
    return 't%d' % _n[0]

def ingreso(quien, monto, cada='mes', dia=30, nombre='Salario'):
    i = {'id': _id(), 'quien': quien, 'nombre': nombre, 'monto': monto, 'cada': cada}
    if dia is not None:
        i['dia'] = dia
    return i

def fila(nombre, monto, de=1, paga=1, q='m'):
    return {'id': _id(), 'nombre': nombre, 'monto': monto, 'de': de, 'paga': paga, 'q': q}

def anual(nombre, monto, mes):
    return {'id': _id(), 'nombre': nombre, 'monto': monto, 'mes': mes}

def hogar(pareja=False, n1='', n2='', ing=(), reparto='ingreso', pct1=50, anuales=(), sobreIni=0, agui=(0, 0), **g):
    return {'pareja': pareja, 'n1': n1, 'n2': n2, 'ing': list(ing), 'g': {k: list(g.get(k, [])) for k in GRUPOS},
            'reparto': reparto, 'pct1': pct1, 'anuales': list(anuales), 'sobreIni': sobreIni, 'agui': list(agui)}


FIJOS = [
    # F1 · Karla, sola, ₡540,000 el día 30. Alquiler 185,000 (1–15), súper 150,000 (mitad), tarjeta 38,000 (1–15), ahorro 20,000 (16–fin).
    # Regalos 60,000 en diciembre → apartado 60,000 ÷ 12 = 5,000. Aguinaldo 540,000.
    # Entra 540,000. Gastos 185,000+150,000 = 335,000 (62 %). Deudas 38,000 (7 %). Ahorro 20,000+5,000 = 25,000 (4,6 → 5 %). Queda 142,000.
    # Quincena 1: entra 0; sale 185,000+75,000+38,000+2,500 = 300,500. Quincena 2: entra 540,000; sale 75,000+20,000+2,500 = 97,500.
    # Sobre (empieza en 0, +5,000 por mes): oct 5,000 · nov 10,000 · dic 15,000−60,000 = −45,000 · ene −40,000 · feb −35,000 · mar −30,000.
    # Diciembre: entra 540,000+540,000 = 1,080,000; queda 142,000+540,000 = 682,000.
    # Te sugiero (orden del spec): no falta; el sobre queda en rojo en diciembre → «sobre». Lo mínimo: max(45,000÷3, 40,000÷4, …) = 15,000.
    dict(nombre='F1 Karla sola, mes el 30', D=hogar(n1='Karla', ing=[ingreso(1, 540000, 'mes', 30)],
         casa=[fila('Alquiler', 185000, q='1')], comida=[fila('Súper', 150000, q='m')], deudas=[fila('Tarjeta', 38000, q='1')],
         ahorro=[fila('Ahorro de emergencia', 20000, q='2')], anuales=[anual('Regalos', 60000, 12)], agui=(540000, 0)),
         mano=dict(entra=540000, gastos=335000, deudas=38000, ahorro=25000, queda=142000, pct=['62 %', '7 %', '5 %'],
                   q=[(0, 300500), (540000, 97500)], sobre=[5000, 10000, -45000, -40000, -35000, -30000],
                   dic_entra=1080000, dic_queda=682000, regla='sobre', sugerir=15000)),

    # F2 · El ejemplo de pareja de la página (Ana y Luis), cuenta completa a mano.
    # Entra: Ana 425,000 × 2 = 850,000; Luis 620,000 el 30 → 1,470,000.
    # Casa 350,000+28,000+12,000+32,000+15,000+12,000 = 449,000; comida 260,000+60,000 = 320,000; transporte 70,000+25,000 = 95,000;
    # familia 25,000+20,000 = 45,000 → gastos 909,000 (61,8 → 62 %). Deudas 45,000+150,000 = 195,000 (13,3 → 13 %).
    # Año: 60,000+15,000+180,000+120,000 = 375,000 → 31,250 al mes. Ahorro 40,000+20,000+31,250 = 91,250 (6,2 → 6 %). Queda 274,750.
    # Lo suyo: Ana 15,000+25,000+20,000+45,000 = 105,000; Luis 12,000+70,000+150,000 = 232,000. De los dos: 858,250.
    # Pagan de su cuenta: Ana 105,000+350,000+32,000+260,000+40,000+31,250 = 818,250; Luis 232,000+28,000+12,000+60,000+25,000+20,000 = 377,000.
    # Parte de Ana = 850,000 ÷ 1,470,000 = 85/147: 858,250×85/147 = 496,266.99 → ₡496,267 (una sola vez; Luis el resto, ₡361,983). Le toca: Ana 105,000 + 496,267 = 601,267; Luis 232,000 + 361,983 = 593,983.
    # Ana pagó 216,983 de más → «Luis le pasa ₡216,983 a Ana». Cada uno pone 858,250 ÷ 1,470,000 = 58,4 → 58 % de lo que gana.
    # Quincena 1: entra 425,000; sale 350,000+25,000+20,000+150,000 + (260,000+60,000+70,000+25,000+31,250)÷2 = 545,000+223,125 = 768,125.
    # Quincena 2: entra 425,000+620,000 = 1,045,000; sale 204,000+223,125 = 427,125.
    # Sobre (40,000 +31,250 por mes): oct 71,250 · nov 102,500 · dic −166,250 (marchamo y regalos 300,000) · ene −135,000 · feb −163,750 (útiles) · mar −132,500.
    # Diciembre: entra 1,470,000 + 850,000 + 620,000 = 2,940,000; queda 274,750 + 1,470,000 = 1,744,750.
    # Te sugiero (orden del spec): «sobre» antes que «quincena». Lo mínimo: max(166,250÷3, 135,000÷4, 163,750÷5, 132,500÷6) = 55,416.67 → 56,000.
    dict(nombre='F2 ejemplo Ana y Luis', D=None,
         mano=dict(entra=1470000, gastos=909000, deudas=195000, ahorro=91250, queda=274750, pct=['62 %', '13 %', '6 %'],
                   q=[(425000, 768125), (1045000, 427125)], sobre=[71250, 102500, -166250, -135000, -163750, -132500],
                   dic_entra=2940000, dic_queda=1744750, toca=[601267, 593983], pago=[818250, 377000],
                   split='Cada uno pone el 58 % de lo que gana para lo de los dos: Ana ₡496,267 y Luis ₡361,983.',
                   arreglo='Luis le pasa ₡216,983 a Ana cada mes.', regla='sobre', sugerir=56000)),

    # F3 · Josué, solo, ₡95,000 por semana → 95,000 × 52 ÷ 12 = 411,666.67 → 411,667 (colones enteros). Cuarto 90,000 (1–15), comida 180,000 (mitad), bus 36,000 (mitad),
    # mamá 40,000 (16–fin), fiado 25,000 (16–fin). Gastos 346,000 (84 %), deudas 25,000 (6 %), ahorro 0 (0 %). Queda 40,667.
    # Quincenas: entra 205,833 y 205,834 (la primera hacia abajo). Sale 90,000+90,000+18,000 = 198,000 y 90,000+18,000+40,000+25,000 = 173,000.
    # Sin gastos del año: el sobre queda en 0. Te sugiero: no hay ahorro → «ahorro».
    dict(nombre='F3 Josué por semana', D=hogar(n1='Josué', ing=[ingreso(1, 95000, 'semana', None)],
         casa=[fila('Cuarto', 90000, q='1')], comida=[fila('Comida', 180000, q='m')], transporte=[fila('Bus', 36000, q='m')],
         familia=[fila('Mamá', 40000, q='2')], deudas=[fila('Fiado', 25000, q='2')]),
         mano=dict(entra=411667, gastos=346000, deudas=25000, ahorro=0, queda=40667, pct=['84 %', '6 %', '0 %'],
                   q=[(205833, 198000), (205834, 173000)], sobre=[0] * 6, dic_entra=411667, dic_queda=40667, regla='ahorro')),

    # F4 · Manuel y Rosa, mitad y mitad; Rosa no tiene ingreso. Manuel 460,000 el 30.
    # Alquiler 200,000 de los dos, paga Manuel (1–15); celular de Rosa 5,000 (16–fin); súper 150,000 de los dos, paga Rosa (mitad); ahorro 10,000 de los dos, paga Manuel.
    # Gastos 355,000, deudas 0, ahorro 10,000, queda 95,000. De los dos 360,000 → a cada uno 180,000.
    # Le toca: Manuel 180,000; Rosa 5,000+180,000 = 185,000. Pagan: Manuel 210,000; Rosa 155,000 → «Rosa le pasa ₡30,000 a Manuel».
    # Manuel pone 180,000 ÷ 460,000 = 39 % de lo que gana; Rosa no gana (no hay porcentaje).
    # Quincena 1: entra 0, sale 200,000+75,000 = 275,000. Quincena 2: entra 460,000, sale 75,000+5,000+10,000 = 90,000.
    # Te sugiero: no falta, no hay sobre, la quincena no aplica (una sola entra), hay ahorro, no hay deudas → «preguntar».
    dict(nombre='F4 Manuel y Rosa, ella no gana', D=hogar(pareja=True, n1='Manuel', n2='Rosa', reparto='mitad', ing=[ingreso(1, 460000, 'mes', 30)],
         casa=[fila('Alquiler', 200000, 0, 1, '1'), fila('Celular de Rosa', 5000, 2, 2, '2')], comida=[fila('Súper', 150000, 0, 2, 'm')],
         ahorro=[fila('Ahorro', 10000, 0, 1, '2')]),
         mano=dict(entra=460000, gastos=355000, deudas=0, ahorro=10000, queda=95000, pct=['77 %', '0 %', '2 %'],
                   q=[(0, 275000), (460000, 90000)], sobre=[0] * 6, dic_entra=460000, dic_queda=95000,
                   toca=[180000, 185000], pago=[210000, 155000], arreglo='Rosa le pasa ₡30,000 a Manuel cada mes.', regla='preguntar')),

    # F5 · Daniela y Esteban, «Otro»: Daniela pone 70 %. Daniela 1,500,000 el 30; Esteban 250,000 por quincena (500,000). Entra 2,000,000.
    # Alquiler 450,000 de los dos, paga Daniela (1–15); súper 280,000 de los dos, paga Esteban (mitad); carro de Daniela 180,000 (16–fin); tarjeta de Esteban 40,000 (1–15).
    # Año: marchamo 220,000 ÷ 12 = 18,333.33 → 18,333; Riteve 24,000 ÷ 12 = 2,000 → apartado 20,333 (cada gasto redondeado). Sobre inicial 100,000. Aguinaldos 1,500,000 y 500,000.
    # Gastos 730,000, deudas 220,000, ahorro 20,333, queda 1,029,667. De los dos 750,333.
    # Le toca: Daniela 180,000 + 0,7 × 750,333 = 705,233.1; Esteban 40,000 + 0,3 × 750,333 = 265,099.9.
    # Pagan: Daniela 180,000+450,000+20,333 = 650,333; Esteban 40,000+280,000 = 320,000 → «Daniela le pasa ₡54,900 a Esteban».
    # Porcentaje de lo que gana: Daniela 525,233.1 ÷ 1,500,000 = 35 %; Esteban 225,099.9 ÷ 500,000 = 45 %.
    # Quincena 1: entra 250,000; sale 450,000+40,000+140,000+10,166 = 640,166. Quincena 2: entra 1,750,000; sale 180,000+140,000+10,167 = 330,167.
    # Sobre: oct 120,333 · nov 140,666 · dic −59,001 · ene −38,668 · feb −18,335 · mar −22,002.
    # Diciembre: entra 4,000,000; queda 3,029,667. Te sugiero (spec): «sobre»; lo mínimo 59,001 ÷ 3 = 19,667 → 20,000.
    dict(nombre='F5 Daniela y Esteban, otro 70 %', D=hogar(pareja=True, n1='Daniela', n2='Esteban', reparto='otro', pct1=70,
         ing=[ingreso(1, 1500000, 'mes', 30), ingreso(2, 250000, 'quincena', None)],
         casa=[fila('Alquiler', 450000, 0, 1, '1')], comida=[fila('Súper', 280000, 0, 2, 'm')],
         deudas=[fila('Carro', 180000, 1, 1, '2'), fila('Tarjeta', 40000, 2, 2, '1')],
         anuales=[anual('Marchamo', 220000, 12), anual('Riteve', 24000, 3)], sobreIni=100000, agui=(1500000, 500000)),
         mano=dict(entra=2000000, gastos=730000, deudas=220000, ahorro=20333, queda=1029667, pct=['37 %', '11 %', '1 %'],
                   q=[(250000, 640166), (1750000, 330167)], sobre=[120333, 140666, -59001, -38668, -18335, -22002],
                   dic_entra=4000000, dic_queda=3029667, toca=[705233, 265100], pago=[650333, 320000],
                   split='Daniela pone el 35 % de lo que gana y Esteban el 45 %: Daniela ₡525,233 y Esteban ₡225,100.',
                   arreglo='Daniela le pasa ₡54,900 a Esteban cada mes.', regla='sobre', sugerir=20000)),

    # F6 · Sola, ₡1,000,000 el día 5. Alquiler 300,000 (1–15), ahorro 50,000 (1–15). Seguro 200,000 en octubre y marchamo 600,000 en diciembre
    # → 16,667 + 50,000 = 66,667 al mes (cada gasto ÷ 12 redondeado). Gastos 300,000, ahorro 116,667, queda 583,333.
    # Quincena 1: entra 1,000,000; sale 300,000+50,000+33,333 = 383,333. Quincena 2: entra 0; sale 33,334.
    # Sobre: oct −133,333 · nov −66,666 · dic −599,999 · ene −533,332 · feb −466,665 · mar −399,998.
    # Te sugiero: «sobre». Para que ningún mes quede en rojo hacen falta max(133,333÷1, 66,666÷2, 599,999÷3, …) = 199,999.67 → 200,000 más por mes.
    # (Con solo 134,000 más, diciembre queda en −599,999 + 3 × 134,000 = −197,999.)
    dict(nombre='F6 sola, sobre con dos meses en rojo', D=hogar(n1='Lucía', ing=[ingreso(1, 1000000, 'mes', 5)],
         casa=[fila('Alquiler', 300000, q='1')], ahorro=[fila('Ahorro', 50000, q='1')],
         anuales=[anual('Seguro', 200000, 10), anual('Marchamo', 600000, 12)]),
         mano=dict(entra=1000000, gastos=300000, deudas=0, ahorro=116667, queda=583333, pct=['30 %', '0 %', '12 %'],
                   q=[(1000000, 383333), (0, 33334)], sobre=[-133333, -66666, -599999, -533332, -466665, -399998],
                   dic_entra=1000000, dic_queda=583333, regla='sobre', sugerir=200000)),

    # F7 · Empate de redondeo, «según lo que gana». Ana 1,100,000 y Luis 900,000 (los dos el 30). Un gasto de los dos: 1,010,000, paga Ana (1–15).
    # Parte de Ana 55 %: le toca 555,500; a Luis 454,500. Ana pagó todo → «Luis le pasa ₡454,500 a Ana».
    # Los dos ponen 1,010,000 ÷ 2,000,000 = 50,5 % de lo que gana → 51 % los dos (es el mismo porcentaje por construcción).
    # Quincena 1: entra 0, sale 1,010,000. Quincena 2: entra 2,000,000, sale 0. Te sugiero: no hay ahorro → «ahorro».
    dict(nombre='F7 empate 50,5 % según lo que gana', D=hogar(pareja=True, n1='Ana', n2='Luis', ing=[ingreso(1, 1100000, 'mes', 30), ingreso(2, 900000, 'mes', 30)],
         casa=[fila('Casa y servicios', 1010000, 0, 1, '1')]),
         mano=dict(entra=2000000, gastos=1010000, deudas=0, ahorro=0, queda=990000, pct=['51 %', '0 %', '0 %'],
                   q=[(0, 1010000), (2000000, 0)], sobre=[0] * 6, dic_entra=2000000, dic_queda=990000,
                   toca=[555500, 454500], pago=[1010000, 0],
                   split='Cada uno pone el 51 % de lo que gana para lo de los dos: Ana ₡555,500 y Luis ₡454,500.',
                   arreglo='Luis le pasa ₡454,500 a Ana cada mes.', regla='ahorro')),

    # F8 · Solo, falta plata. 100,000 el 15 (quincena 1). Cuarto 150,000 (16–fin). Queda −50,000; gastos 150 % de lo que entra.
    # Quincena 1: entra 100,000, sale 0. Quincena 2: entra 0, sale 150,000. Te sugiero: «falta», con 50,000.
    dict(nombre='F8 solo, falta plata', D=hogar(n1='Pablo', ing=[ingreso(1, 100000, 'mes', 15)], casa=[fila('Cuarto', 150000, q='2')],
         ahorro=[fila('Ahorro', 0, q='2')]),
         mano=dict(entra=100000, gastos=150000, deudas=0, ahorro=0, queda=-50000, pct=['150 %', '0 %', '0 %'],
                   q=[(100000, 0), (0, 150000)], sobre=[0] * 6, dic_entra=100000, dic_queda=-50000, regla='falta')),

    # F9 · Solo gastos del año y casi nada de ingreso. 10,000 el día 1. Un gasto del año de 1,200,000 en junio → 100,000 al mes.
    # Queda −90,000. Quincena 1: entra 10,000, sale 50,000. Quincena 2: entra 0, sale 50,000.
    # Sobre: 100,000 · 200,000 · … · 600,000 (junio queda fuera de los 6 meses). Te sugiero: «falta», con 90,000.
    dict(nombre='F9 solo gastos del año', D=hogar(ing=[ingreso(1, 10000, 'mes', 1)], anuales=[anual('Seguro', 1200000, 6)]),
         mano=dict(entra=10000, gastos=0, deudas=0, ahorro=100000, queda=-90000, pct=['0 %', '0 %', '1000 %'],
                   q=[(10000, 50000), (0, 50000)], sobre=[100000, 200000, 300000, 400000, 500000, 600000],
                   dic_entra=10000, dic_queda=-90000, regla='falta')),

    # F10 · «Otro» con 0 %: Sofía no pone nada de lo de los dos. Sofía 400,000 por semana → 1,733,333.33 → 1,733,333; Andrés 800,000 el 20.
    # Casa 600,000 de los dos, paga Andrés (mitad). Le toca: Sofía 0, Andrés 600,000; Andrés paga 600,000 → «Están a mano».
    # Porcentaje: Sofía 0 %, Andrés 600,000 ÷ 800,000 = 75 %. Entra 2,533,333; queda 1,933,333.
    # Quincena 1: entra 866,666, sale 300,000. Quincena 2: entra 866,667+800,000 = 1,666,667, sale 300,000. Te sugiero: «ahorro».
    dict(nombre='F10 otro 0 %, semana', D=hogar(pareja=True, n1='Sofía', n2='Andrés', reparto='otro', pct1=0,
         ing=[ingreso(1, 400000, 'semana', None), ingreso(2, 800000, 'mes', 20)], casa=[fila('Casa', 600000, 0, 2, 'm')]),
         mano=dict(entra=2533333, gastos=600000, deudas=0, ahorro=0, queda=1933333, pct=['24 %', '0 %', '0 %'],
                   q=[(866666, 300000), (1666667, 300000)], sobre=[0] * 6, dic_entra=2533333, dic_queda=1933333,
                   toca=[0, 600000], pago=[0, 600000],
                   split='Sofía pone el 0 % de lo que gana y Andrés el 75 %: Sofía ₡0 y Andrés ₡600,000.',
                   arreglo='Están a mano: cada uno paga lo que le toca.', regla='ahorro')),

    # F11 · «Solo yo» con restos de cuando era pareja: un ingreso de la persona 2 y filas «de la pareja» cuentan como mías.
    # 300,000 el 15 + 100,000 por semana (de la 2: 433,333) + 70,000 por semana (303,333) → entra 1,036,666 (cada ingreso en colones enteros).
    # «Luz; agua» 100,000 (1–15), «Súper "grande"» 50,000 (mitad). Gastos 150,000 (14,5 → 14 %); queda 886,666.
    # Quincena 1: entra 300,000 + 216,666 + 151,666 = 668,332, sale 125,000. Quincena 2: entra 216,667 + 151,667 = 368,334, sale 25,000.
    # Aguinaldos 300,000 y 999,999: solo cuenta el mío → diciembre entra 1,336,666, queda 1,186,666. Te sugiero: «ahorro».
    # CSV: la columna de ingresos suma 300,000 + 433,333 + 303,333 = 1,036,666 = «Entra».
    dict(nombre='F11 solo con restos de pareja y CSV con ; y comillas', D=hogar(n1='Mario', n2='Otra', reparto='mitad',
         ing=[ingreso(1, 300000, 'mes', 15), ingreso(2, 100000, 'semana', None), ingreso(1, 70000, 'semana', None, 'Extra')],
         casa=[fila('Luz; agua', 100000, 2, 2, '1')], comida=[fila('Súper "grande"', 50000, 0, 2, 'm')], agui=(300000, 999999)),
         mano=dict(entra=1036666, gastos=150000, deudas=0, ahorro=0, queda=886666, pct=['14 %', '0 %', '0 %'],
                   q=[(668332, 125000), (368334, 25000)], sobre=[0] * 6, dic_entra=1336666, dic_queda=1186666,
                   toca=[150000, 0], pago=[150000, 0], regla='ahorro')),

    # F12 · Sin ingreso y con un gasto: alquiler 100,000 (1–15). Queda −100,000; los porcentajes no se pueden sacar (—).
    # Te sugiero (spec): lo primero que aplica es «falta plata este mes» → «falta».
    dict(nombre='F12 sin ingreso, con un gasto', D=hogar(casa=[fila('Alquiler', 100000, q='1')]),
         mano=dict(entra=0, gastos=100000, deudas=0, ahorro=0, queda=-100000, pct=['—', '—', '—'],
                   q=[(0, 100000), (0, 0)], sobre=[0] * 6, dic_entra=0, dic_queda=-100000, regla='falta')),
]


NOMBRES = ['Ana', 'Luis', 'Karla', 'Marvin', 'Rosa', 'Manuel', 'Ivannia', 'José Pablo', 'María José', 'Nati', '']
CONCEPTOS = ['Alquiler', 'Luz', 'Agua', 'Internet', 'Súper', 'Feria', 'Gasolina', 'Bus', 'Uber', 'Mascota', 'Guardería', 'Colegio',
             'Tarjeta', 'Préstamo', 'Fiado', 'Ahorro', 'Vacaciones', 'Celular', 'Mamá', 'Farmacia', 'Luz; agua', 'Súper "grande"', 'Ñandú']

def monto_azar(r, tope=9_000_000):
    u = r.random()
    if u < .08:
        return 0
    if u < .70:
        return r.randint(1_000, 500_000)
    if u < .92:
        return r.randint(500_000, 3_000_000)
    return r.randint(3_000_000, tope)

def hogar_azar(r):
    pareja = r.random() < .55
    ing = []
    for _ in range(r.choice([0, 1, 1, 2, 2, 3, 4])):
        quien = r.choice([1, 2]) if pareja else (2 if r.random() < .1 else 1)
        ing.append(ingreso(quien, monto_azar(r), r.choice(['mes', 'quincena', 'semana']),
                           None if r.random() < .05 else r.randint(1, 31), r.choice(['Salario', 'Extra', 'Ventas'])))
    g = {}
    for k in GRUPOS:
        g[k] = []
        for _ in range(r.choice([0, 0, 1, 1, 2, 3, 4])):
            de = r.choice([0, 1, 2]) if pareja else (r.choice([0, 2]) if r.random() < .15 else 1)
            g[k].append(fila(r.choice(CONCEPTOS), monto_azar(r), de, r.choice([1, 2]), r.choice(['1', '2', 'm'])))
    anuales = [anual(r.choice(['Marchamo', 'Riteve', 'Útiles', 'Regalos', 'Seguro']), monto_azar(r, 3_000_000), r.randint(1, 12))
               for _ in range(r.choice([0, 0, 1, 2, 3, 5]))]
    reparto = r.choice(['ingreso', 'ingreso', 'mitad', 'otro'])
    pct1 = r.choice([0, 100, r.randint(0, 100), r.randint(0, 100)])
    return hogar(pareja=pareja, n1=r.choice(NOMBRES), n2=r.choice(NOMBRES), ing=ing, reparto=reparto, pct1=pct1, anuales=anuales,
                 sobreIni=0 if r.random() < .5 else r.randint(0, 2_000_000),
                 agui=(0 if r.random() < .4 else monto_azar(r), 0 if r.random() < .4 else monto_azar(r)), **g)


# ---------------------------------------------------------------- revisión
FALLAS = {}        # la página no da lo que dice el spec (tipo → {n, ejemplo con el escenario más pequeño})
HALLAZGOS = {}     # la regla o el texto contradicen el spec 6k (se cuentan y hacen fallar el assert)
OBS = {}           # cosas para mirar que el spec no decide (no hacen fallar)
MAXDIF = {}
CUENTA = {'comparaciones': 0}

def tamano(D):
    return len(D['ing']) + sum(len(D['g'][k]) for k in GRUPOS) + len(D['anuales'])

def _anotar(donde, clave, esc, detalle):
    e = donde.setdefault(clave, {'n': 0, 'ejemplo': None, '_t': 10 ** 9})
    e['n'] += 1
    t = tamano(esc['D'])
    if t < e['_t']:
        e['_t'] = t
        e['ejemplo'] = {'escenario': esc['nombre'], 'detalle': detalle, 'D': esc['D']}

def falla(clave, esc, detalle):
    _anotar(FALLAS, clave, esc, detalle)

def hallazgo(clave, esc, detalle):
    _anotar(HALLAZGOS, clave, esc, detalle)

def obs(clave, esc, detalle):
    _anotar(OBS, clave, esc, detalle)

def cerca(clave, esc, pagina, esperado, tol=TOL):
    CUENTA['comparaciones'] += 1
    try:
        d = abs(float(pagina) - float(esperado))
    except (TypeError, ValueError):
        d = float('nan')
    if d == d:
        MAXDIF[clave] = max(MAXDIF.get(clave, 0.0), d)
    if not d <= tol:            # NaN también falla
        falla(clave, esc, {'pagina': float(pagina) if isinstance(pagina, F) else pagina, 'esperado': float(esperado)})
        return False
    return True

def igual(clave, esc, pagina, esperado):
    CUENTA['comparaciones'] += 1
    if pagina != esperado:
        falla(clave, esc, {'pagina': pagina, 'esperado': esperado})
        return False
    return True

PLATA = r'−?₡\d{1,3}(?:,\d{3})*'
def plata(s):
    """'−₡1,234' → -1234. None si no hay monto."""
    m = re.search(r'(−?)₡(\d{1,3}(?:,\d{3})*)(?!\d)', s or '')
    if not m:
        return None
    v = int(m.group(2).replace(',', ''))
    return -v if m.group(1) else v

def pct_txt(x, base):
    return '—' if base <= 0 else '%d %%' % redondeo(F(x) / base * 100)

def quien(D, k):
    return (D['n1'] or 'Yo') if k == 0 else (D['n2'] or 'Pareja')

LEER = """d => { D = d; const C = calc(), Q = quincenas(), M = months();
  return {calc: {inc: C.inc, g: C.g, d: C.d, a: C.a, left: C.left, ing: C.ing, own: C.own, paid: C.paid, shared: C.shared,
                 share: C.share, part: C.part, due: C.due, diff: C.diff, nR: C.R.length},
          q: Q.map(x => ({inn: x.in, out: x.out})),
          months: M.map(m => ({k: m.k, mo: m.mo, y: m.y, inn: m.inn, out: m.out, left: m.left, sobre: m.sobre, agui: m.agui})),
          split: D.pareja ? splitLine(C) : null, coach: coach(), anual: yearTotal(), apartado: yearMonthly()}; }"""

REGLAS = [('falta', 'Este mes faltan '), ('sobre', 'En '), ('quincena', 'Del '), ('ahorro', 'Te sugiero empezar un ahorro'),
          ('sobra', 'Te quedan '), ('preguntar', 'Antes de abonar')]

def revisar_numeros(esc, P):
    """Compara lo que devuelve la página con el modelo, e invariantes que salen solo de la página."""
    D, M = esc['D'], modelo(esc['D'])
    C = P['calc']
    for k, v in [('entra', C['inc']), ('gastos', C['g']), ('deudas', C['d']), ('ahorro', C['a']), ('queda', C['left'])]:
        cerca('calc.' + k, esc, v, M[k])
    igual('calc.filas', esc, C['nR'], M['n_filas'])
    for i in range(2):
        cerca('reparto.gana', esc, C['ing'][i], M['gana'][i])
        cerca('reparto.suyo', esc, C['own'][i], M['suyo'][i])
        cerca('reparto.paga', esc, C['paid'][i], M['pago'][i])
        cerca('reparto.toca', esc, C['due'][i], M['toca'][i])
        cerca('reparto.pasa', esc, C['diff'][i], M['dif'][i])
        if M['pareja']:
            cerca('reparto.parte', esc, C['share'][i], M['parte'][i], 1e-9)
            igual('reparto.su_parte', esc, C['part'][i], M['part'][i])
    cerca('reparto.compartido', esc, C['shared'], M['compartido'])
    for i in range(2):
        cerca('quincena.entra', esc, P['q'][i]['inn'], M['q'][i]['in'])
        cerca('quincena.sale', esc, P['q'][i]['out'], M['q'][i]['out'])
    igual('meses.cuantos', esc, len(P['months']), 6)
    for pm, mm in zip(P['months'], M['meses']):
        igual('meses.mes', esc, (pm['k'], pm['mo'], pm['y']), (mm['k'], mm['mo'], mm['y']))
        for k in ['inn', 'out', 'left', 'sobre', 'agui']:
            cerca('meses.' + k, esc, pm[k], mm[k])
    cerca('calc.anual', esc, P['anual'], M['anual'])

    # invariantes con los números de la página
    cerca('inv.pagan_igual_toca', esc, C['paid'][0] + C['paid'][1], C['due'][0] + C['due'][1])
    cerca('inv.pagan_igual_sale', esc, C['paid'][0] + C['paid'][1], C['g'] + C['d'] + C['a'])
    cerca('inv.queda', esc, C['left'], C['inc'] - C['g'] - C['d'] - C['a'])
    cerca('inv.quincenas_entra', esc, P['q'][0]['inn'] + P['q'][1]['inn'], C['inc'])
    cerca('inv.quincenas_sale', esc, P['q'][0]['out'] + P['q'][1]['out'], C['g'] + C['d'] + C['a'])
    cerca('inv.le_queda', esc, (C['ing'][0] - C['due'][0]) + (C['ing'][1] - C['due'][1]), C['left'])
    igual('inv.partes_suman_lo_compartido', esc, C['part'][0] + C['part'][1], C['shared'])   # cada parte en colones enteros, sin ₡1 de más ni de menos
    igual('inv.partes_enteras', esc, all(float(x).is_integer() for x in C['part']), True)
    antes = D.get('sobreIni') or 0
    for pm in P['months']:
        pagos = sum(a['monto'] or 0 for a in D['anuales'] if a['mes'] == pm['mo'])
        cerca('inv.sobre', esc, pm['sobre'], antes + P['apartado'] - pagos)
        antes = pm['sobre']

    # splitLine: el porcentaje de lo que gana = lo compartido × parte ÷ lo que gana, redondeado
    if M['pareja']:
        s = P['split'] or ''
        for bad in ('NaN', 'Infinity', 'undefined'):
            if bad in s:
                falla('split.texto_roto', esc, s)
        m1 = re.match(r'^Cada uno pone el (\d+ %|—) de lo que gana para lo de los dos: (.+?) (' + PLATA + r') y (.+) (' + PLATA + r')\.$', s)
        m2 = re.match(r'^(.+?) pone el (\d+ %|—) de lo que gana y (.+?) el (\d+ %|—): (.+?) (' + PLATA + r') y (.+) (' + PLATA + r')\.$', s)
        if m1:
            pp, x, y = [m1.group(1)] * 2, m1.group(3), m1.group(5)
        elif m2:
            pp, x, y = [m2.group(2), m2.group(4)], m2.group(6), m2.group(8)
        else:
            falla('split.formato', esc, s)
            return M
        for i, p in enumerate(pp):
            esp = M['pct_gana'][i]
            if esp is None:
                if p == '—':
                    hallazgo('split.raya_cuando_uno_no_gana' if M['gana'][1 - i] > 0 else 'split.raya_cuando_nadie_gana', esc, s)
                continue
            igual('split.porcentaje', esc, p, '%d %%' % esp)
        cerca('split.monto', esc, plata(x), M['compartido'] * M['parte'][0])
        cerca('split.monto', esc, plata(y), M['compartido'] * M['parte'][1])
        if (D.get('reparto') or 'ingreso') == 'ingreso' and M['gana'][0] > 0 and M['gana'][1] > 0 and not m1:
            hallazgo('split.segun_lo_que_gana_dos_porcentajes', esc, s)

    # Te sugiero: la regla (orden del spec) y los montos que dice
    txt = P['coach'] or ''
    regla = next((k for k, pre in REGLAS if txt.startswith(pre)), None)
    if regla is None:
        falla('coach.texto', esc, txt)
        return M
    if regla != M['regla']:
        if M['regla'] == 'falta' and M['entra'] <= 0:
            hallazgo('coach.sin_ingreso_no_dice_que_falta', esc, txt)
        else:
            hallazgo('coach.orden:%s_en_vez_de_%s' % (regla, M['regla']), esc, txt)
    if regla == 'falta':
        m = re.match(r'^Este mes faltan (' + PLATA + r')\. Te sugiero revisar primero lo que no es fijo, empezando por «(.*)»\.$', txt)
        if not m:
            falla('coach.formato', esc, txt)
        else:
            cerca('coach.falta_monto', esc, plata(m.group(1)), -M['queda'])
            if not m.group(2).strip():
                hallazgo('coach.falta_sin_nombre', esc, txt)
    elif regla == 'sobre':
        m = re.match(r'^En (\w+) el sobre de los gastos del año queda en (' + PLATA + r') por (.*)\. Te sugiero apartar (' + PLATA + r') más cada mes desde ahora\.$', txt)
        if not m:
            falla('coach.formato', esc, txt)
        else:
            rojos = [mm for mm in M['meses'] if mm['sobre'] < -TOL]
            peor = None
            for mm in rojos:                                # el peor mes: el que pide más por mes (en empate, el primero)
                if peor is None or -mm['sobre'] / mm['k'] > -peor['sobre'] / peor['k']:
                    peor = mm
            if peor is None:
                falla('coach.sobre_sin_rojo', esc, txt)
            else:
                igual('coach.sobre_mes', esc, m.group(1), MESES[peor['mo'] - 1])
                cerca('coach.sobre_monto', esc, plata(m.group(2)), peor['sobre'])
                igual('coach.sobre_sugiere', esc, plata(m.group(4)), math.ceil(M['falta_sobre'] / 1000) * 1000)
                y = plata(m.group(4))
                rojo = [mm for mm in M['meses'] if mm['sobre'] + y * mm['k'] < -TOL]
                if rojo:
                    hallazgo('coach.sobre_sugerencia_no_alcanza', esc,
                             {'texto': txt, 'hace_falta_al_mes': float(M['falta_sobre']),
                              'sigue_en_rojo': [(MESES[mm['mo'] - 1], float(mm['sobre'] + y * mm['k'])) for mm in rojo]})
                if M['queda'] >= 0 and y > M['queda'] + TOL:
                    obs('coach.sobre_pide_mas_de_lo_que_queda', esc, {'texto': txt, 'queda': float(M['queda'])})
    elif regla == 'quincena':
        m = re.match(r'^Del (1 al 15|16 al fin de mes) faltan (' + PLATA + r'), aunque el mes cuadre\. Te sugiero guardar (' + PLATA + r') de la otra quincena para cubrirla\.$', txt)
        if not m:
            falla('coach.formato', esc, txt)
        else:
            i = 0 if m.group(1) == '1 al 15' else 1
            cerca('coach.quincena_monto', esc, plata(m.group(2)), M['q'][i]['out'] - M['q'][i]['in'])
            if not (M['q'][i]['in'] - M['q'][i]['out'] < -TOL and M['queda'] >= -TOL):
                falla('coach.quincena_regla', esc, txt)
            otra = M['q'][1 - i]
            cerca('coach.quincena_la_otra_alcanza', esc, min(0, otra['in'] - otra['out'] - plata(m.group(3))), 0)
    elif regla == 'sobra':
        m = re.match(r'^Te quedan (' + PLATA + r')\.', txt)
        cerca('coach.sobra_monto', esc, plata(m.group(1)) if m else None, M['queda'])
    return M


PROHIBIDO = ('NaN', 'Infinity', 'undefined')
ETIQ = {'casa': 'Casa', 'comida': 'Comida', 'transporte': 'Transporte', 'familia': 'Familia y salud', 'deudas': 'Deudas', 'ahorro': 'Ahorro'}

def revisar_pantalla(pg, esc, M):
    """Las 4 pestañas: nada roto en el texto, montos con coma de miles, y lo que se lee = el modelo."""
    D = esc['D']
    textos = {}
    for t in ['build', 'result', 'q', 'months']:
        textos[t] = pg.evaluate("t => { tab = t; render(); return document.body.innerText; }", t)
        for bad in PROHIBIDO:
            if bad in textos[t]:
                falla('pantalla.texto_roto', esc, {'pestana': t, 'palabra': bad})
        for tok in re.findall(r'₡[\d.,]*\d', textos[t]):
            if not re.fullmatch(r'₡\d{1,3}(?:,\d{3})*', tok):
                falla('pantalla.formato_monto', esc, {'pestana': t, 'monto': tok})
        # la pestaña deja lo que se ve en su sitio: se lee de una vez
        if t == 'build':
            tot = pg.evaluate("() => [...document.querySelectorAll('#view .grp-h')].filter(h => h.querySelector('.hint')).map(h => [h.querySelector('strong').textContent, h.querySelector('.hint').textContent])")
            esp = {ETIQ[g]: sum((F(r.get('monto') or 0) for gg, r in M['filas'] if gg == g), F(0)) for g in GRUPOS}
            igual('pantalla.grupos', esc, [x[0] for x in tot], [ETIQ[g] for g in GRUPOS])
            for nombre, v in tot:
                if nombre in esp:
                    cerca('pantalla.total_grupo', esc, plata(v), esp[nombre])
        elif t == 'result':
            R = pg.evaluate("""() => { const v = document.getElementById('view'), h = v.querySelector('.hero');
              const settle = [...v.querySelectorAll('section.card')].find(c => c.querySelector('h2') && c.querySelector('h2').textContent.startsWith('Lo que pagó'));
              return {etiqueta: h.querySelector('.hint').textContent, big: h.querySelector('.big').textContent,
                leyenda: [...h.querySelectorAll('.legend span')].map(s => s.textContent),
                filas: [...h.querySelectorAll('table.lines tr')].map(tr => tr.cells[tr.cells.length - 1].textContent),
                fuertes: [...v.querySelectorAll('p > strong')].map(s => s.textContent),
                personas: [...v.querySelectorAll('.pp .card')].map(c => [...c.querySelectorAll('tr')].map(tr => tr.cells[1].textContent)),
                arreglo: settle ? [...settle.querySelectorAll('tr')].map(tr => [tr.cells[0].querySelector('small').textContent, tr.cells[1].textContent]) : null}; }""")
            igual('pantalla.te_queda_o_falta', esc, R['etiqueta'], 'Te falta' if M['queda'] < 0 else 'Te queda')
            if R['etiqueta'] == 'Te falta' and plata(R['big']) == 0:
                hallazgo('pantalla.te_falta_cero', esc, R['big'])
            cerca('pantalla.numero_grande', esc, plata(R['big']), abs(M['queda']))
            esp_ley = ['Gastos ' + pct_txt(M['gastos'], M['entra']), 'Deudas ' + pct_txt(M['deudas'], M['entra']), 'Ahorro ' + pct_txt(M['ahorro'], M['entra'])]
            igual('pantalla.porcentajes', esc, R['leyenda'], esp_ley)
            for v, e in zip(R['filas'], [M['entra'], -M['gastos'], -M['deudas'], -M['ahorro'], M['queda']]):
                cerca('pantalla.lineas_del_mes', esc, plata(v), e)
            if M['pareja']:
                igual('pantalla.dos_frases', esc, len(R['fuertes']), 2)
                for i, filas in enumerate(R['personas']):
                    for v, e in zip(filas, [M['gana'][i], -M['suyo'][i], -M['part'][i], M['le_queda'][i]]):
                        cerca('pantalla.persona', esc, plata(v), e)
                for i, (small, v) in enumerate(R['arreglo'] or []):
                    m = re.match(r'^Paga de su cuenta (' + PLATA + r') · Le toca (' + PLATA + r')$', small)
                    if not m:
                        falla('pantalla.arreglo_formato', esc, small)
                        continue
                    cerca('pantalla.paga', esc, plata(m.group(1)), M['pago'][i])
                    cerca('pantalla.toca', esc, plata(m.group(2)), M['toca'][i])
                    cerca('pantalla.diferencia', esc, plata(v), M['dif'][i])
                if len(R['fuertes']) == 2:
                    x = abs(M['dif'][0])
                    a, b = quien(D, 0), quien(D, 1)
                    frase = R['fuertes'][1]
                    if x < 1:
                        ok = frase == 'Están a mano: cada uno paga lo que le toca.'
                    elif M['dif'][0] > 0:
                        ok = re.fullmatch(re.escape(b) + r' le pasa (' + PLATA + r') a ' + re.escape(a) + r' cada mes\.', frase)
                    else:
                        ok = re.fullmatch(re.escape(a) + r' le pasa (' + PLATA + r') a ' + re.escape(b) + r' cada mes\.', frase)
                    if not ok:
                        falla('pantalla.quien_le_pasa', esc, {'frase': frase, 'dif_persona_1': float(M['dif'][0])})
                    elif x >= 1:
                        cerca('pantalla.quien_le_pasa_monto', esc, plata(frase), x)
                    esc['_arreglo'] = frase
                    esc['_split_pantalla'] = R['fuertes'][0]
        elif t == 'q':
            Q = pg.evaluate("() => [...document.querySelectorAll('#view .grp table.lines')].map(t => [...t.rows].map(tr => tr.cells[1].textContent))")
            igual('pantalla.quincenas_cuantas', esc, len(Q), 2)
            for i, filas in enumerate(Q[:2]):
                q = M['q'][i]
                for v, e in zip(filas, [q['in'], -q['out'], q['in'] - q['out']]):
                    cerca('pantalla.quincena', esc, plata(v), e)
        else:
            T = pg.evaluate("() => ({filas: [...document.querySelectorAll('#view table.months tr')].slice(1).map(tr => [...tr.cells].map(td => td.textContent)), nota: document.querySelector('#view .note').textContent})")
            igual('pantalla.meses_cuantos', esc, len(T['filas']), 6)
            for fila_, mm in zip(T['filas'], M['meses']):
                igual('pantalla.mes_nombre', esc, fila_[0], MESES[mm['mo'] - 1][:3])
                for v, e in zip(fila_[1:], [mm['inn'], mm['left'], mm['sobre']]):
                    cerca('pantalla.seis_meses', esc, plata(v), e)
            cerca('pantalla.sale_igual', esc, plata(T['nota']), M['sale'])
    return textos


def revisar_csv(pg, esc, M, carpeta):
    """El CSV que baja: BOM, punto y coma, cada fila y el resumen cuadran con el modelo."""
    D = esc['D']
    pg.evaluate("() => { tab = 'result'; render(); }")
    # Chromium acepta como mucho 10 descargas por segundo en una misma pestaña y la siguiente la descarta sin evento ni error.
    # Los 20 escenarios con CSV se bajan en la misma pestaña, uno cada ~50 ms, y el 11.º (F11) se perdía: expect_download
    # esperaba los 15 s. Con 100 ms de respiro ya pasan todas; se dejan 250 de margen. No es un bug de csv().
    pg.wait_for_timeout(250)
    with pg.expect_download(timeout=15000) as dl:
        pg.click('[data-a=csv]', timeout=15000)
    d = dl.value
    igual('csv.nombre', esc, d.suggested_filename, 'presupuesto-%d-%02d.csv' % (HOY_ANIO, HOY_MES))
    ruta = os.path.join(carpeta, 'csv-%s.csv' % re.sub(r'\W+', '-', esc['nombre'])[:40])
    d.save_as(ruta)
    raw = open(ruta, 'rb').read()
    igual('csv.bom', esc, raw[:3], b'\xef\xbb\xbf')
    txt = raw.decode('utf-8')[1:]
    lineas = txt.split('\r\n')
    igual('csv.encabezado', esc, lineas[0], 'Grupo;Concepto;Monto al mes;Es de;Lo paga;Quincena')
    if '\n' in txt.replace('\r\n', ''):
        falla('csv.saltos', esc, 'hay saltos de línea sin \\r')
    filas = list(csv.reader(io.StringIO(txt, newline=''), delimiter=';'))
    datos = [f for f in filas[1:] if f]
    suma = {'Ingreso': F(0), 'gastos': F(0), 'deudas': F(0), 'ahorro': F(0)}
    grupos_csv, resumen, pareja_csv, conceptos = [], {}, {}, []
    inv = {v: k for k, v in ETIQ.items()}
    for f in datos:
        if f[0] == 'Ingreso':
            suma['Ingreso'] += int(f[2])
        elif f[0] in inv:
            suma[TIPO[inv[f[0]]]] += int(f[2])
            grupos_csv.append(f)
            conceptos.append(f[1])
        elif f[0] == 'Resumen':
            resumen[f[1]] = int(f[2])
        elif f[0] == 'Pareja':
            pareja_csv[f[1]] = int(f[2])
        else:
            falla('csv.fila_rara', esc, f)
    igual('csv.cuantas_filas', esc, len(grupos_csv), M['n_filas'])
    igual('csv.cuantos_ingresos', esc, sum(1 for f in datos if f[0] == 'Ingreso'), len(D['ing']))
    igual('csv.nombres', esc, conceptos, [r.get('nombre') for g, r in M['filas']])
    for k in ['gastos', 'deudas', 'ahorro']:
        cerca('csv.suma_' + k, esc, suma[k], M[k])
    cerca('csv.suma_ingresos', esc, suma['Ingreso'], M['entra'])
    cerca('csv.resumen', esc, resumen.get('Entra'), M['entra'])
    cerca('csv.resumen', esc, resumen.get('Gastos'), M['gastos'])
    cerca('csv.resumen', esc, resumen.get('Deudas'), M['deudas'])
    cerca('csv.resumen', esc, resumen.get('Ahorro'), M['ahorro'])
    cerca('csv.resumen', esc, resumen.get('Falta' if M['queda'] < 0 else 'Queda', resumen.get('Queda', resumen.get('Falta'))), M['queda'])
    cerca('csv.resumen', esc, resumen.get('Del 1 al 15 queda'), M['q'][0]['in'] - M['q'][0]['out'])
    cerca('csv.resumen', esc, resumen.get('Del 16 al fin queda'), M['q'][1]['in'] - M['q'][1]['out'])
    if M['pareja']:
        for i in range(2):
            n = quien(D, i)
            cerca('csv.pareja', esc, pareja_csv.get(n + ': paga de su cuenta'), M['pago'][i])
            cerca('csv.pareja', esc, pareja_csv.get(n + ': le toca'), M['toca'][i])
    else:
        es_de = {f[3] for f in grupos_csv}
        if es_de - {quien(D, 0)}:
            falla('csv.solo_es_de', esc, sorted(es_de))
    return {'filas': len(datos), 'suma_gastos': float(suma['gastos']), 'resumen': resumen}


def revisar_a_mano(esc, P, M):
    """Los fijos: la cuenta a mano contra la página y contra el modelo."""
    h = esc['mano']
    C = P['calc']
    for k, v in [('entra', C['inc']), ('gastos', C['g']), ('deudas', C['d']), ('ahorro', C['a']), ('queda', C['left'])]:
        cerca('mano.' + k, esc, v, h[k])
        cerca('mano_modelo.' + k, esc, M[k], h[k])
    for i, (ein, eout) in enumerate(h['q']):
        cerca('mano.quincena', esc, P['q'][i]['inn'], ein); cerca('mano.quincena', esc, P['q'][i]['out'], eout)
        cerca('mano_modelo.quincena', esc, M['q'][i]['in'], ein); cerca('mano_modelo.quincena', esc, M['q'][i]['out'], eout)
    for pm, mm, e in zip(P['months'], M['meses'], h['sobre']):
        cerca('mano.sobre', esc, pm['sobre'], e); cerca('mano_modelo.sobre', esc, mm['sobre'], e)
    dic = next(i for i, mm in enumerate(M['meses']) if mm['mo'] == 12)
    cerca('mano.diciembre', esc, P['months'][dic]['inn'], h['dic_entra']); cerca('mano.diciembre', esc, P['months'][dic]['left'], h['dic_queda'])
    cerca('mano_modelo.diciembre', esc, M['meses'][dic]['inn'], h['dic_entra']); cerca('mano_modelo.diciembre', esc, M['meses'][dic]['left'], h['dic_queda'])
    igual('mano_modelo.porcentajes', esc, [pct_txt(M[k], M['entra']) for k in ['gastos', 'deudas', 'ahorro']], h['pct'])
    for k in ['toca', 'pago']:
        for i, e in enumerate(h.get(k, [])):
            cerca('mano.' + k, esc, C['due' if k == 'toca' else 'paid'][i], e)
            cerca('mano_modelo.' + k, esc, M[k][i], e)
    if 'split' in h:
        CUENTA['comparaciones'] += 1
        if P['split'] != h['split']:
            hallazgo('mano.frase_del_reparto', esc, {'pagina': P['split'], 'a_mano': h['split']})
    if 'arreglo' in h:
        igual('mano.quien_le_pasa', esc, esc.get('_arreglo'), h['arreglo'])
    igual('mano_modelo.regla', esc, M['regla'], h['regla'])
    if 'sugerir' in h:
        igual('mano_modelo.sugerir', esc, math.ceil(M['falta_sobre'] / 1000) * 1000, h['sugerir'])


def main():
    carpeta = os.environ.get('PRES_OUT') or os.path.join(tempfile.gettempdir(), 'presupuestocheck')   # fuera del repo
    os.makedirs(carpeta, exist_ok=True)
    r = random.Random(SEMILLA)
    azar = [{'nombre': 'azar-%03d' % i, 'D': hogar_azar(r)} for i in range(N_AZAR)]
    fijos = [dict(f) for f in FIJOS]
    paso = max(1, N_AZAR // 8)
    con_pantalla = set(f['nombre'] for f in fijos) | set(azar[i]['nombre'] for i in range(0, N_AZAR, paso)[:8])
    errores = []
    salida = {'fijos': []}
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME)
        ctx = b.new_context(viewport={'width': 390, 'height': 900}, locale='es-CR', timezone_id='America/Costa_Rica', accept_downloads=True)
        pg = ctx.new_page()
        pg.set_default_timeout(20000)
        pg.on('pageerror', lambda e: errores.append(str(e)))
        pg.on('console', lambda m: errores.append(m.text) if m.type == 'error' else None)
        pg.clock.set_fixed_time(HOY)
        pg.goto(PAGINA)
        hoy = pg.evaluate("() => { const d = new Date(); return [d.getFullYear(), d.getMonth() + 1, d.getDate()]; }")
        assert hoy == [2026, 9, 29], hoy
        for f in fijos:
            if f['D'] is None:
                f['D'] = pg.evaluate("() => JSON.parse(JSON.stringify(example()))")
        # Spec 6k: «con ₡900,000 y ₡600,000 y ₡800,000 de la casa, 50/50 le deja el 55,6 % a uno y el 33,3 % al otro; por porcentaje, el 46,7 % a cada uno»
        # A mano: mitad → 400,000 cada uno → 500,000 ÷ 900,000 = 55,6 % y 200,000 ÷ 600,000 = 33,3 %.
        #         según lo que gana → 480,000 y 320,000 → 420,000 ÷ 900,000 = 46,7 % y 280,000 ÷ 600,000 = 46,7 %.
        for rep_, esp in [('mitad', [55.6, 33.3]), ('ingreso', [46.7, 46.7])]:
            esc = {'nombre': 'spec 6k ' + rep_, 'D': hogar(pareja=True, n1='A', n2='B', reparto=rep_, ing=[ingreso(1, 900000), ingreso(2, 600000)],
                                                          casa=[fila('Casa', 800000, 0, 1, '1')])}
            C = pg.evaluate(LEER, esc['D'])['calc']
            for i in range(2):
                igual('spec.ejemplo_porcentaje_que_queda', esc, round((C['ing'][i] - C['due'][i]) / C['ing'][i] * 100, 1), esp[i])
        for esc in fijos + azar:
            P = pg.evaluate(LEER, esc['D'])
            M = revisar_numeros(esc, P)
            if esc['nombre'] in con_pantalla:
                pg.evaluate("() => save()")
                revisar_pantalla(pg, esc, M)
                info = revisar_csv(pg, esc, M, carpeta)
                if 'mano' in esc:
                    revisar_a_mano(esc, P, M)
                    salida['fijos'].append({'escenario': esc['nombre'], 'entra': P['calc']['inc'], 'queda': P['calc']['left'],
                                            'quincenas': P['q'], 'sobre': [m['sobre'] for m in P['months']], 'reparto': P['split'],
                                            'quien_le_pasa': esc.get('_arreglo'), 'te_sugiero': P['coach'], 'csv_filas': info['filas']})
        b.close()

    for e in (FALLAS, HALLAZGOS, OBS):
        for v in e.values():
            v.pop('_t', None)
    salida.update({
        'escenarios': {'azar': N_AZAR, 'fijos': len(fijos), 'total': N_AZAR + len(fijos), 'con_pantalla_y_csv': len(con_pantalla), 'semilla': SEMILLA},
        'comparaciones': CUENTA['comparaciones'],
        'dif_maxima_colones': {k: round(v, 6) for k, v in sorted(MAXDIF.items()) if not k.startswith('reparto.parte')},
        'errores_consola': errores,
        'fallas': {k: v['n'] for k, v in sorted(FALLAS.items())},
        'hallazgos': {k: v['n'] for k, v in sorted(HALLAZGOS.items())},
        'observaciones': {k: v['n'] for k, v in sorted(OBS.items())},
        'ejemplos': {k: v['ejemplo'] for k, v in sorted(list(FALLAS.items()) + list(HALLAZGOS.items()) + list(OBS.items()))},
    })
    json.dump(salida, open(os.path.join(carpeta, 'resultado.json'), 'w'), ensure_ascii=False, indent=1, default=float)
    resumen = {k: salida[k] for k in ['escenarios', 'comparaciones', 'dif_maxima_colones', 'errores_consola', 'fallas', 'hallazgos', 'observaciones']}
    resumen['fijos'] = salida['fijos']
    resumen['ejemplos_minimos'] = {k: {'escenario': v['escenario'], 'detalle': v['detalle']} for k, v in salida['ejemplos'].items()}
    print(json.dumps(resumen, ensure_ascii=False, indent=1, default=float))
    print('Detalle con cada escenario mínimo en', os.path.join(carpeta, 'resultado.json'))
    assert not errores, 'errores de consola'
    assert not FALLAS, 'la matemática no cuadra: %s' % sorted(FALLAS)
    # lo que depende de una decisión de Wilmer (spec 6k, D1–D15) se lista aparte y no rompe la prueba; cualquier otro hallazgo sí
    PENDIENTE = {'coach.falta_sin_nombre': 'D2', 'coach.sin_ingreso_no_dice_que_falta': 'D7',
                 'split.raya_cuando_nadie_gana': 'D9', 'split.raya_cuando_uno_no_gana': 'D9'}
    pend = {k: (PENDIENTE[k], v['n']) for k, v in HALLAZGOS.items() if k in PENDIENTE}
    if pend:
        print('Pendientes de decisión de Wilmer (spec 6k):', json.dumps(pend, ensure_ascii=False))
    otros = sorted(k for k in HALLAZGOS if k not in PENDIENTE)
    assert not otros, 'contradice el spec 6k: %s' % otros
    print('OK: %d escenarios, %d comparaciones' % (N_AZAR + len(fijos), CUENTA['comparaciones']))


if __name__ == '__main__':
    main()
