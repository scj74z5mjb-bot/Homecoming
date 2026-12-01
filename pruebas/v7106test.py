"""v7106test.py · prueba de aceptación de la v7.106 (spec 6bf: P111 «Cuánto pagaste en intereses este año», P113 «Cuánto te ahorrás con tu plan
frente a pagar solo el mínimo», la fila «Intereses en 2026» de Progreso, su hoja, y tip37 de 6bf.4).

Regla 12: la escribió un agente que NO construyó la v7.106, desde el texto de 6bf.1–6bf.4. De la app se usa solo lo necesario para LLEGAR
(el estado en localStorage, Ajustes › «Datos de ejemplo», las pestañas, la fila de Progreso que se busca por su texto del spec, closeSheet) y
para LEER (#sheetBody, I18N para las frases que ya existían antes de la v7.106: tl_*, list_and, plan_end_about; el estado S tal como la app lo
guardó). Los números esperados salen de la referencia aparte `pruebas/v7106intereses_ref.py` (year_interest, plan_vs_minimum), NUNCA del código
de la app. Las frases nuevas (int_*, tip37) se comparan con el texto del spec copiado aquí, no con el diccionario de la app.

La base (6bf.2, «La base de los dos»): la app compara desde la base del mes de «Terminás todo en unos {n} meses»; la referencia, desde los
saldos de hoy. Sin pagos anotados este mes las dos bases son la misma, así que la comparación al colón se hace con estados SIN pagos de este mes
(los demás pagos sí: 2025, este año, futuros, deudas quitadas). Con un pago de este mes (caso «mes») se comprueba lo que el spec dice de esa base:
(a) los meses de «Con tu plan» = el {n} de «Terminás todo en unos {n} meses» en Deudas; (b) solo el mínimo ≥ tu plan; (c) el ahorro = la resta
de los dos números que se ven; y el total del año al colón contra la referencia.

Sigue el spec 6bf corregido por la Revisión xhigh (commit 1f756c84): el año como el historial (B3), «solo el mínimo» con `min` tal cual y
desde la base del mes con mínimos también este mes (A1, B1: anotar lo que pide el plan no cambia el ahorro), ₡0 con int_lab si hay pagos este
año sin intereses (A2), int_same solo con intereses y más de un mes por delante (B2). Con la base del mes armada a mano (MES_BASE: los saldos
con que empezó el mes; lo pagado de más y la plata extra no vuelven, F5 A y F3), «Solo el mínimo» también se compara al colón con pagos de
este mes, y «Con tu plan» cuando lo anotado es la parte del plan (o menos) con el interés que estima la app.

Desde la v7.108 sigue también 6bf.5 (spec 4544b351): int_note, int_never e int_never_n con el texto nuevo (C8, C3) y las claves int_guess e
int_guess_n (C5). Los números no cambian (C8: «Los números no cambian»). La línea de int_guess la mide su propia prueba (6bf.5, «la escribe otro»).

Desde la v7.111 sigue 6bf.6 (la hoja con menos texto, que reemplaza 6bf.3 y los textos de 6bf.5), 6bj (sin la llave HC_INTERESES) y 6cb
(Progreso «Y»: la tarjeta «Tus intereses», #intCard, en lugar de la fila «Intereses en {year}»). Lo que cambió aquí, cada cosa con su cita:
  · los textos y las claves de la tabla de 6bf.6; se van int_sec, int_slab, int_note e int_row (6bf.6 «Se van», 6cb «Reemplaza la fila»);
  · la hoja se abre desde #intCard por su puerta «Ver tus intereses ›» (data-action=intereses) y el total del año se lee en la tarjeta (6cb, 3);
  · int_save va ARRIBA del ahorro en grande (6bf.6, 3); int_same e int_never(_n) en negrita (6bf.6, 3);
  · «Terminás» con dos renglones se va: cada fila «Con tu plan» / «Solo el mínimo» lleva debajo del rótulo int_end con tlIn(meses) (6bf.6, 4);
  · la nota es int_from + espacio + int_def, con {month} = el mes de hoy («noviembre» / «November», reloj fijo 6 nov 2026) (6bf.6, 5);
    en «no termina» no sale ninguna nota (6bf.6, 5); int_guess va en su propia línea gris, también en «no termina» (6bf.6, 6);
  · la fila «Con tu plan te ahorrás» de la tarjeta = el ahorro de la hoja, y solo con ahorro > 0 (6cb, 3).
Los números no cambian (6bf.6: «Los números no cambian»): la referencia y las cuentas de abajo son las mismas.
Arreglo de la prueba (no del spec): desde 66af2682 los chequeos (a), (b), (c) y el año de los seis estados «mes» quedaron dentro del bucle de
VUELTA2 con el `mid` del último estado «mes»; vuelven a su bucle, uno por estado.

Lo que este archivo decide donde el spec no es explícito (va en el informe):
  · «hay intereses» de B2 = «Con tu plan» mayor que ₡0 (lo que se ve); «más de un mes por delante» = los meses de tu plan mayores que 1;
  · con ahorro ₡0 sin la frase (B2) no se pide la nota int_note («solo las filas»);
  · sin deudas con saldo: no hay sección del ahorro (6bf.3), aunque la referencia diga «mismo»;
  · el inglés de int_note se compara sin distinguir comillas rectas de tipográficas (“ ” ’ frente a " ');
  · 6cb no dice si la tarjeta «Tus intereses» sale sin deudas ni pagos (6bf.3 decía que la fila no; 6bf.6 reemplaza 6bf.3): sin deudas ni
    pagos solo se informa (info_vacio_tarjeta), no se juzga;
  · con ahorro ₡0 sin la frase (B2) tampoco se pide la nota int_from + int_def (como antes con int_note);
  · «en negrita» = font-weight 600 o más en el elemento más hondo que tiene la frase entera.

Casos (SOLO=id,id corre esos):
  ejemplo      «Datos de ejemplo» desde Ajustes, reloj 6 nov 2026: la fila de Progreso y la hoja con los números de la referencia (total, filas,
               tu plan, solo el mínimo, ahorro, meses con tlIn «en N años y M meses»); las filas suman el total; ahorro = resta de lo que se ve;
               el {n} de Deudas = los meses de tu plan. ES y EN
               v7.114 · 6bp.1 reglas 4 y 5: lo cargado es el ejemplo campo por campo menos `color`, y cada deuda tiene el color de su
               puesto en la lista (0, 1, 2); con una app anterior a la v7.114 (sw.js al lado del index.html) ninguna trae color
               v7.116 · 6bx.2 y 116-Q42: en inglés los nombres son los EN de la tabla de 6bx.2 (Card, Bank loan, Car), con las mismas
               cifras; falla con la v7.115 y con una app que deja los nombres en español en inglés
  referencia   los casos a mano de la referencia como estado de la app (con sus pagos de 2025, futuros y de deudas quitadas; mínimo de
               ₡25,000.01, tres pagos de ₡1,000.50, solo cuotas), al colón; y «mes»: seis estados con pagos de ESTE mes (la parte del plan,
               a medias, las tres partes, de más, plata extra, dos deudas) con (a) meses = {n} de Deudas, (b) mínimo ≥ plan, (c) ahorro =
               resta, el año al colón, «Solo el mínimo» al colón desde la base del mes y el ahorro del ejemplo quieto en ₡2,340,015 (B1)
  azar         150 estados al azar (semilla 71060; mínimos con céntimos que apenas pasan los intereses, préstamos al 0 % de turno, totales
               con céntimos), sin pagos de este mes, contra la referencia; los que no cuadran, con su estado
               Segunda vuelta (spec 74f25e06, A1-bis y B2-bis): R3 (interés del banco ₡9,500 contra ₡9,000 estimado) y R4 (₡9,001 prellenado),
               al colón y ahorro ₡0 con la frase; R1 (₡50,000 de más), propiedades; B2-bis con la Tarjeta pagada este mes: ₡240 y ₡240 sin frase
  azar-mes     160 estados al azar CON pagos de este mes (normales, del banco, a medias, de más, plata extra, a deudas quitadas; semilla 71062):
               el año al colón; el ahorro nunca negativo y es la resta; meses de tu plan = {n} de Deudas; la frase solo cuando va (B2-bis)
  bordes       no termina con una y con dos deudas (int_never, int_never_n con list_and), ahorro ₡0 (int_same), ₡0 sin la frase (todo termina
               este mes; préstamo al 0 %; B2), mínimo con céntimos sin ahorro negativo (A1), sin pagos este año (int_none, ₡0), pagos de este año
               sin intereses (₡0 con int_lab, A2), pago bajo los mínimos y plan que no termina (sin sección), sin saldo (sin sección), sin deudas
               ni pagos (desde 6cb: sin la fila vieja; la tarjeta solo se informa), solo una deuda quitada (fila y su nombre); desde 6bf.6:
               int_guess en su propia línea en «no termina» (sin nota) y con ahorro (después de la nota)
  tip37        6bf.4: tip37 en ES y EN con el texto exacto; el texto viejo (ES del spec, EN de la v7.105) en ningún lado; tip37_nf no está
  desborde     la hoja y Progreso a 320, 390 y 440, día y noche, ES y EN (tres estados: ejemplo, dos que no terminan con nombres largos, ₡0):
               scrollWidth ≤ clientWidth en el documento y en la hoja, nada fuera, ≥ 8 px entre rótulo y número en cada fila
  idioma       desde 6bf.6: las 14 claves int_* de la hoja en ES y EN con el texto de la tabla de 6bf.6; int_sec, int_slab, int_note e int_row
               no están; otra int_* solo si es un texto de la tarjeta de 6cb; ES y EN con las mismas claves (1:1)
  consola      sin errores de consola ni de página en todo lo que se corrió

Uso (desde pruebas/):
  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome MOTORES=chromium
  python v7106test.py                              (la app de ../app)
  V7106_HTML=/ruta/index.html python v7106test.py  (otra versión, por ejemplo la v7.105; o el primer argumento)
  SOLO=ejemplo,bordes python v7106test.py
  AZAR=40 python v7106test.py                      (menos estados al azar)
  FONTCONFIG_FILE=$PWD/letra-angosta.conf python v7106test.py
Imprime un JSON por caso (ok_* tienen que ser verdaderos; info_* es lo que se vio) y un resumen; termina con assert. Reloj fijo: 6 nov 2026,
12:00 en Costa Rica. Solo Chromium. No comprobado en iPhone (letra SF Pro) ni en WebKit.
"""
import asyncio, copy, json, math, os, random, re, sys, traceback

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import v7101test as T  # noqa: E402  (la armazón: servir la app, Sesion, __V)
from v7101test import ok, norm, hoja, cifra, async_playwright  # noqa: E402
import v7106intereses_ref as REF  # noqa: E402  (el oráculo; importarlo no corre sus pruebas)
# v7.111 · spec 6bj: «Se quita la llave HC_INTERESES: la fila y la hoja se ven para todos». La prueba ya no la prende (antes, 6bf.3, sí),
# así que también comprueba que se ve sin ella.

_h = os.environ.get('V7106_HTML') or (sys.argv[1] if len(sys.argv) > 1 else os.path.join(T.REPO, 'app', 'index.html'))
HTML = os.path.join(_h, 'index.html') if os.path.isdir(_h) else os.path.abspath(_h)
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]
N_AZAR = int(os.environ.get('AZAR', '150'))
N_AZAR_MES = int(os.environ.get('AZAR_MES', os.environ.get('AZAR', '160')))
HOY = '2026-11-06'
T.RELOJ = HOY + 'T12:00:00-06:00'


# ---------------------------------------------------------------- el color de cada deuda (v7.114, spec 6bp.1 reglas 4 y 5; 6bp.4.1 y 4)
# Desde la v7.114 la app le guarda `color` a cada deuda: al abrir, las que no lo traen lo toman «en el orden de la lista» (regla 5) y cada una
# toma «el primero que nadie usa» (regla 4; 12 colores, 6bp.4.1). Los estados de estas pruebas no traen color y tienen menos de 12 deudas, así
# que la deuda número i de la lista queda con el color i. Lo demás del estado se compara como antes, campo por campo, SIN `color`
# (sin_color), y el color se comprueba aparte (revisar_color). Mismo camino que ejemplotest.py (ba19d6f7).
def version_app(html):
    """El N de 'homecoming-v7.N' del sw.js que está al lado del index.html, o None si no se puede leer."""
    try:
        m = re.search(r"homecoming-v7\.(\d+)", open(os.path.join(os.path.dirname(html), 'sw.js'), encoding='utf-8').read())
        return int(m.group(1)) if m else None
    except OSError:
        return None


def sin_color(deudas):
    """Las deudas campo por campo, menos `color`."""
    return [{k: v for k, v in d.items() if k != 'color'} for d in deudas]


def revisar_color(deudas, version):
    """Lista de fallas (vacía = bien). Antes de la v7.114 ninguna deuda trae color; desde la v7.114 (o sin versión legible: se exige) la deuda
    número i tiene el color entero i."""
    cols = [d.get('color') for d in deudas]
    if version is not None and version < 114:
        return [] if all('color' not in d for d in deudas) else [f'app v7.{version}, anterior a la v7.114, y hay deudas con color: {cols}']
    assert len(deudas) <= 12, 'revisar_color espera a lo más 12 deudas (6bp.4.4: desde la 13.ª el color se repite)'
    return [f"la deuda {i} ({d.get('id')}) tiene color {d.get('color')!r}; tenía que ser el entero {i}"
            for i, d in enumerate(deudas) if type(d.get('color')) is not int or d['color'] != i]
REF.HOY = HOY
assert REF.HOY == HOY

# ---------------------------------------------------------------- textos del spec, copiados del spec, no de la app
# v7.111 · spec 6bf.6 (tabla «Clave | ES | EN», que reemplaza 6bf.3 y los textos de 6bf.5): int_h, int_end, int_guess, int_guess_n, int_never,
# int_never_n e int_same cambian; int_save, int_from e int_def son nuevas; int_lab, int_none, int_plan e int_min siguen como en 6bf.3
# («sin cambio»). Se van int_sec, int_slab, int_note (6bf.6 «Se van») e int_row (6cb, 3: la tarjeta «Reemplaza la fila "Intereses en 2026"»).
SPEC = {
    'es': {'int_h': 'Tus intereses', 'int_lab': 'en intereses este año, según tus pagos',  # 6v8.128 (K283, Wil 1 dic 22:31:25Z)
           'int_none': 'Todavía no anotaste pagos este año.',
           'int_save': 'Con tu plan te ahorrás en intereses',
           'int_plan': 'Con tu plan', 'int_min': 'Solo el mínimo', 'int_end': 'terminás {t}',
           'int_from': 'Desde el 1 de {month} hasta terminar.',
           'int_def': 'Solo el mínimo: cada deuda paga su mínimo de hoy, nada más.',
           'int_guess': 'La tasa de {name} la supusimos ({rate}% al año). Con la real, los números cambian.',
           'int_guess_n': 'Las tasas de {names} las supusimos. Con las reales, los números cambian.',
           'int_never': 'Con solo el mínimo, {name} no termina. Tu plan sí.',
           'int_never_n': 'Con solo el mínimo, {names} no terminan. Tu plan sí.',
           'int_same': 'Hoy pagás lo mismo que con solo el mínimo. Subí el pago y ahorrás.'},
    'en': {'int_h': 'Your interest', 'int_lab': 'in interest this year, based on your payments',  # 6v8.128 (K283)
           'int_none': "You haven't logged any payments this year yet.",
           'int_save': 'Interest your plan saves you',
           'int_plan': 'With your plan', 'int_min': 'Only the minimum', 'int_end': 'you finish {t}',
           'int_from': 'From {month} 1 until you finish.',
           'int_def': "Only the minimum: each debt pays today's minimum, nothing more.",
           'int_guess': 'We assumed the rate for {name} ({rate}% a year). With the real one, the numbers change.',
           'int_guess_n': 'We assumed the rates of {names}. With the real ones, the numbers change.',
           'int_never': 'With only the minimum, {name} never gets paid off. With your plan, it does.',
           'int_never_n': 'With only the minimum, {names} never get paid off. With your plan, they do.',
           'int_same': 'Right now you pay the same as the minimum only. Pay more and you save.'},
}
# 6bf.6: «{month}: el mes de la base del plan (el mes de hoy, fecha local con localISO()), con su nombre en el idioma de la app («noviembre» /
# «November»). Con reloj fijo en las pruebas.» El reloj de esta prueba es el 6 nov 2026.
MES_HOY = {'es': 'noviembre', 'en': 'November'}
# 6cb, 3 (textos de la tarjeta, «salieron en la foto que Wil eligió»): el rótulo, «pagaste este año», la fila del ahorro y la puerta
CARD = {'es': {'eyebrow': 'Tus intereses', 'paid': 'pagaste este año', 'saves': 'Con tu plan te ahorrás', 'see': 'Ver tus intereses'},
        'en': {'eyebrow': 'Your interest', 'paid': 'you paid this year', 'saves': 'Your plan saves you', 'see': 'See your interest'}}
# Lo que ya no tiene que estar (6bf.3 y 6bf.5; 6bf.6 «Se van»): sus textos, para que la hoja vieja no pase por la nueva
VIEJAS = {'es': ['Lo que te ahorrás con tu plan', 'menos en intereses que pagando solo el mínimo', 'Desde el inicio de este mes hasta terminar',
                 'Desde hoy hasta terminar', 'Intereses en 2026', 'Lo que pagaste en intereses'],
          'en': ['What your plan saves you', 'less interest than paying only the minimum', 'From the start of this month until you finish',
                 'From today until you finish', 'Interest in 2026', 'What you paid in interest']}
TIP37 = {'es': 'El día de pago, después de lo básico y tus deudas, apartá el ahorro antes de gastar en lo demás. Aunque sea poco.',
         'en': 'On payday, after the basics and your debts, set your savings aside before spending on anything else. Even a little.'}
TIP37_VIEJO_ES = 'Apartá el ahorro el día de pago, antes de gastar. Aunque sea poco.'    # «(antes: …)» de 6bf.4
V7105 = 'origin/proto/v7105'                                                          # de aquí sale el inglés viejo de tip37


def q(s):
    """Para comparar frases: espacios normales y comillas rectas."""
    return norm((s or '').replace('“', '"').replace('”', '"').replace('’', "'").replace('‘', "'"))


def sx(lang, k, **v):
    s = SPEC[lang][k]
    for a, b in v.items():
        s = s.replace('{' + a + '}', str(b))
    return q(s)


def nota(lang):
    """6bf.6, 5: «Nota gris: int_from + espacio + int_def», con {month} = el mes de hoy."""
    return sx(lang, 'int_from', month=MES_HOY[lang]) + ' ' + sx(lang, 'int_def')


def t_de(lang, sub):
    """6bf.6, 4: debajo del rótulo va int_end con tlIn(meses). Devuelve el {t} que se ve, o None si el renglón no es int_end."""
    pre, _, pos = SPEC[lang]['int_end'].partition('{t}')
    sub = q(sub)
    if not sub or not sub.startswith(q(pre)) or not sub.endswith(q(pos)):
        return None
    return q(sub[len(q(pre)):len(sub) - len(q(pos))] if q(pos) else sub[len(q(pre)):])


# ---------------------------------------------------------------- estados
def base(lang='es'):
    return {'lang': lang, 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': 'Ana', 'nameAsked': True, 'salary': 900000, 'hours': 173,
            'essentials': 400000, 'payday': 30, 'budget': 0, 'method': 'snowball', 'planDone': True, 'debts': [], 'payments': [],
            'fund': {'balance': 80000, 'monthly': 50000}, 'yearly': [], 'aguinaldo': 0, 'aguiYear': 2026, 'toured': True,
            'tips': {'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True},
            'pro': {'on': False, 'g': [], 'q': {'on': False, 'a': 0}}}


def de(c, lang='es'):
    """Un caso {debts, budget, method, payments} como estado de la app (cada deuda con onb:false, como las que anota la persona)."""
    e = base(lang)
    e['debts'] = [dict(d, onb=False) for d in copy.deepcopy(c['debts'])]
    e['payments'] = copy.deepcopy(c.get('payments', []))
    e['budget'] = c['budget']; e['method'] = c['method']
    return e


ESTADOS = {}


def estado(v='vacio', lang='es'):
    e = copy.deepcopy(ESTADOS[v]); e['lang'] = lang
    return e


T.estado = estado   # Sesion.pagina lo busca en el módulo al abrir cada página
ESTADOS['vacio'] = base()
CASOS_REF = {cid: c for cid, _, c in REF.CASOS}
D, P = REF.D, REF.P

# pagos de ESTE mes (6bf.2 «La base de los dos»): el saldo ya bajó con lo que fue a capital, como al anotar «Ya pagué»
EJ = REF.EJEMPLO


def ej_con(cambios, pagos):
    c = copy.deepcopy(EJ)
    for d in c['debts']:
        if d['id'] in cambios:
            d['balance'] = cambios[d['id']]
    c['payments'] += pagos
    return c


MES = {
    # Tarjeta: la parte justa de este mes (snowball: 520,000 − 165,000 − 215,000 = 140,000); interés 620,000 × 3 % = 18,600
    'mes_parte': ej_con({'d1': 620000 - (140000 - 18600)}, [P('m1', 'd1', '2026-11-05', 140000, 18600)]),
    # Préstamo del banco a medias: 100,000 de 165,000; interés 6,400,000 × 1.5 % = 96,000
    'mes_medias': ej_con({'d2': 6400000 - (100000 - 96000)}, [P('m2', 'd2', '2026-11-03', 100000, 96000)]),
    # Carro de más: 300,000 (su parte es 215,000); interés 88,166.67, póliza 18,000
    'mes_demas': ej_con({'d3': round(9200000 - (300000 - 88166.67 - 18000), 2)}, [P('m3', 'd3', '2026-11-02', 300000, 88166.67, 18000)]),
    # «Me cayó plata extra» este mes: ₡50,000 a la Tarjeta, ₡0 de intereses
    'mes_extra': ej_con({'d1': 570000}, [P('m4', 'd1', '2026-11-04', 50000, 0, extra=True)]),
    # dos deudas con el pago = los mínimos; la Tarjeta pagó su mínimo este mes (interés 60,000 × 3 % = 1,800)
    'mes_dos': {'debts': [D('t1', 'Tarjeta', 'card', 60000 - (15000 - 1800), 15000, 36), D('l1', 'Préstamo', 'loan', 900000, 30000, 18)],
                'budget': 45000, 'method': 'snowball', 'payments': [P('m5', 't1', '2026-11-01', 15000, 1800)]},
    # las tres partes que pide el plan este mes, con el interés que la app estima (Carro: 9,200,000 × 11.5 / 1200 = 88,166.67; póliza 18,000)
    'mes_todos': ej_con({'d1': 498600, 'd2': 6331000, 'd3': 9091166.67},
                        [P('m6', 'd1', '2026-11-05', 140000, 18600), P('m7', 'd2', '2026-11-05', 165000, 96000), P('m8', 'd3', '2026-11-05', 215000, 88166.67, 18000)]),
}


def ej_base(cambios):
    c = copy.deepcopy(EJ)
    for d in c['debts']:
        if d['id'] in cambios:
            d['balance'] = cambios[d['id']]
    return c


# B1 (6bf.2, «La base de los dos»): los dos desde la base del mes (Q.E: los saldos con que empezó el mes; lo pagado de más que la parte del mes
# y «Me cayó plata extra» cuentan como plata extra, F5 A y F3, y no vuelven). Con la base de cada estado, la referencia da «Solo el mínimo» (B) al
# colón; y «Con tu plan» (A) también cuando lo anotado este mes es la parte del plan (o menos) con el interés que estima la app (entonces el
# mes 1 del plan desde la base es el mismo). (base, A exacto, B exacto)
MES_BASE = {
    'mes_parte': (EJ, True, True),
    'mes_medias': (EJ, True, True),
    'mes_todos': (EJ, True, True),
    'mes_demas': (ej_base({'d3': 9200000 - 85000}), False, True),        # 85,000 de más que su parte (215,000): plata extra; el mes 1 del Carro abajo
    'mes_extra': (ej_base({'d1': 570000}), False, True),                 # la plata extra no vuelve a la base
    'mes_dos': (CASOS_REF['dos_deudas_minimos'], True, True),
}
# A1-bis (spec 74f25e06): el interés de este mes es el de tu plan en los dos lados, deuda por deuda (lo anotado más lo que falta). Donde el
# interés anotado no es saldo de la base × tasa ÷ 1200 (el Carro de «mes_demas»: anotado ₡88,166.67 sobre ₡9,200,000, base ₡9,115,000),
# «solo el mínimo» usa ese interés en su mes 1. En los demás «mes» el interés anotado ES el estimado sobre la base, así que no cambia nada.
MES1 = {'mes_demas': {'d3': 88166.67}}


def b_con_mes1(bc, mes1):
    """«Solo el mínimo» (B y sus meses) desde la base bc, con el interés del mes 1 de las deudas de mes1 dado (A1-bis)."""
    tot = 0; meses = 0
    for d in bc['debts']:
        if d['balance'] <= .005:
            continue
        if d['id'] in mes1:
            it = REF.cents(mes1[d['id']]); b1 = REF.cents(d['balance'] + it)
            pot = REF.cents(d['min'] - min(d['ins'], d['min'])); b1 = REF.cents(b1 - min(b1, pot))
            if b1 <= .005:
                tot += REF.to_c(it); meses = max(meses, 1); continue
            okk, n, I = REF.solo_minimo_una(dict(d, balance=b1), d['min'])
            assert okk
            tot += REF.to_c(it) + REF.to_c(I); meses = max(meses, 1 + n)
        else:
            okk, n, I = REF.solo_minimo_una(d, d['min'])
            assert okk
            tot += REF.to_c(I); meses = max(meses, n)
    return REF.show(tot), meses


QUIETO = {'mes_parte': 2340015, 'mes_medias': 2340015, 'mes_todos': 2340015}   # B1: anotar lo que pide el plan no cambia el ahorro del ejemplo

# Segunda vuelta de la Revisión (spec 74f25e06): A1-bis (el interés de este mes es el mismo en los dos lados, deuda por deuda) y B2-bis (la
# frase solo si tu plan dura más de un mes y tiene intereses después de este mes). R3 y R4: una tarjeta, pago al mes = su mínimo = lo que se
# anotó este mes; como la fila del mes quedó pagada, tu plan y «solo el mínimo» son el interés anotado más lo de la referencia desde el saldo
# de hoy (el mes que viene en adelante), y son iguales: ahorro ₡0 (nunca negativo) y la frase (dura más de un mes y tiene intereses después).
VUELTA2 = {
    # R3: el banco cobró ₡9,500 de interés; la app estimaba 300,000 × 3 % = ₡9,000
    'r3_banco': ({'debts': [D('t', 'Tarjeta', 'card', 300000 - (15000 - 9500), 15000, 36)], 'budget': 15000, 'method': 'snowball',
                  'payments': [P('q1', 't', '2026-11-03', 15000, 9500)]}, 'pagado'),
    # R4: 300,017 × 3 % = 9,000.51 → la app prellena ₡9,001 (Math.round)
    'r4_prellenado': ({'debts': [D('t', 'Tarjeta', 'card', 300017 - (15000 - 9001), 15000, 36)], 'budget': 15000, 'method': 'snowball',
                       'payments': [P('q2', 't', '2026-11-03', 15000, 9001)]}, 'pagado'),
    # R1: la parte de la Tarjeta (₡140,000) más ₡50,000 de más (F5 A)
    'r1_de_mas': (ej_con({'d1': 620000 - (190000 - 18600)}, [P('q3', 'd1', '2026-11-03', 190000, 18600)]), 'propiedades'),
    # B2-bis con el pago de este mes: la Tarjeta (₡8,000 + ₡240) pagada; lo demás al 0 %: ₡240 y ₡240, sin la frase
    'b2bis_pagada': ({'debts': [D('t', 'Tarjeta', 'card', 0, 10000, 36), D('a', 'Préstamo mamá', 'loan', 200000, 5000, 0)], 'budget': 15000,
                      'method': 'snowball', 'payments': [P('q4', 't', '2026-11-03', 8240, 240)]}, 'b2bis'),
}


def pagado(c):
    """Toda fila de este mes pagada con la parte del plan: tu plan = interés anotado este mes + el plan desde el saldo de hoy (el mes que viene en
    adelante); «solo el mínimo» = el mismo interés anotado (A1-bis) + cada deuda sola desde el saldo de hoy. Meses: 1 (este mes) + los de después."""
    ym = HOY[:7]
    rec = sum(REF.to_c(p['interest']) for p in c['payments'] if str(p['date']).startswith(ym) and not p.get('extra'))
    k = REF.plan_vs_minimum(c['debts'], c['budget'], c['method'])
    A = REF.show(rec + k['plan']['intereses_c']); B = REF.show(rec + k['minimo']['intereses_c'])
    return {'A': A, 'B': B, 'mA': k['plan']['meses'], 'mB': k['minimo']['meses'], 'despues': k['plan']['intereses_c'] > 0}


def azar_mes(n, seed=71062):
    """Estados al azar CON pagos de este mes (6 nov): normales (la cuota con el interés que prellena la app, o el del banco, distinto), a medias,
    de más, «Me cayó plata extra» y a deudas quitadas. Se arman desde la base del mes: el saldo de hoy es la base menos lo que fue a capital."""
    rnd = random.Random(seed); out = []
    for k in range(n):
        ds = []
        for j in range(rnd.randint(1, 4)):
            ty = rnd.choice(['card', 'card', 'loan', 'cuotas'])
            if ty == 'cuotas':
                cuota = rnd.randint(5, 40) * 1000; ds.append(D(f'c{j}', f'Cuotas {j}', 'cuotas', cuota * rnd.randint(1, 12), cuota)); continue
            b = rnd.randint(5, 2500) * 1000 + rnd.choice([0, 0, .75, 17])
            apr = rnd.choice([0, 18, 24, 36, 36.48, 45, round(rnd.uniform(1, 52), 2)])
            ins = rnd.choice([0, 0, 1500]) if ty == 'loan' else 0
            mn = max(ins + 1000, round(b * rnd.choice([.03, .05, .1]), -2) + rnd.choice([0, 0, .01]))
            if ty == 'card' and apr > 0 and rnd.random() < .3:
                mn = int(b * apr / 1200) + rnd.choice([1, 100, 1000, 5000]) + rnd.choice([0, .01])
            ds.append(D(f'd{j}', f'Deuda {j}', ty, b, mn, apr, ins))
            if rnd.random() < .15:
                ds.append(D(f'z{j}', f'Cero {j}', 'loan', rnd.randint(10, 200) * 1000, rnd.choice([500, 1000, 5000]), 0))
        bud = sum(REF.due_min(d) for d in ds) + rnd.choice([0, 0, 1000, 20000, 150000])
        ps = []
        for i, d in enumerate(ds):
            if rnd.random() < .45:
                continue
            kind = rnd.choice(['normal', 'normal', 'medias', 'demas', 'extra', 'banco'])
            est = 0 if d['type'] == 'cuotas' else math.floor(d['balance'] * d['apr'] / 1200 + .5)
            dm = REF.due_min(d)
            if kind == 'extra':
                tot = min(d['balance'], rnd.randint(1, 50) * 1000)
                ps.append(P(f'x{i}', d['id'], '2026-11-0' + str(rnd.randint(1, 6)), tot, 0, extra=True)); d['balance'] = round(d['balance'] - tot, 2); continue
            it = est if kind != 'banco' else max(0, est + rnd.choice([-500, -1, 1, 250, 500]))
            tot = {'normal': dm, 'banco': dm, 'medias': max(it + d['ins'] + 1, round(dm * rnd.uniform(.3, .9))), 'demas': dm + rnd.randint(1, 80) * 1000}[kind]
            tot = min(tot, math.floor(d['balance'] + it + d['ins']))       # nunca más de lo que se debe
            cap = tot - it - d['ins']
            if cap < 0:
                continue
            ps.append(P(f'm{i}', d['id'], '2026-11-0' + str(rnd.randint(1, 6)), tot, it, d['ins']))
            d['balance'] = round(max(0, d['balance'] - cap), 2)
        if rnd.random() < .25:                                            # un pago este mes a una deuda quitada
            ps.append(P('mq', 'dq', '2026-11-02', 20000, 3000, name='Quitada'))
        ps.append(P('old', ds[0]['id'], '2026-03-03', 12000.5, 2000.25))
        out.append({'debts': ds, 'budget': bud, 'method': rnd.choice(['snowball', 'avalanche']), 'payments': ps})
    return out
BORDES = {
    'never1': CASOS_REF['minimo_no_termina'],
    'never2': {'debts': [D('a', 'Tarjeta Davivienda', 'card', 1000000, 25000, 36), D('b', 'Tienda El Gallo', 'card', 500000, 15000, 48),
                         D('c', 'Préstamo', 'loan', 400000, 20000, 18)],
               'budget': 180000, 'method': 'avalanche', 'payments': [P('n1', 'a', '2026-10-08', 25000, 30000)]},
    'mismo': CASOS_REF['mismo_que_minimo'],
    'sin_intereses': {'debts': [D('c1', 'Cuotas tele', 'cuotas', 150000, 30000), D('t1', 'Tarjeta', 'card', 300000, 20000, 30)],
                      'budget': 60000, 'method': 'snowball',
                      'payments': [P('s1', 'c1', '2026-10-01', 30000, 0), P('s2', 't1', '2026-10-20', 50000, 0, extra=True),
                                   P('s3', 't1', '2025-12-20', 20000, 7000)]},
    'corto': CASOS_REF['pago_bajo_minimos'],
    'no_termina_plan': {'debts': [D('t1', 'Tarjeta BCR', 'card', 1000000, 25000, 36)], 'budget': 25000, 'method': 'snowball',
                        'payments': [P('u1', 't1', '2026-10-10', 25000, 30000)]},
    'sin_saldo': {'debts': [D('t1', 'Tarjeta', 'card', 0, 20000, 30), D('l1', 'Préstamo', 'loan', 0, 30000, 18)], 'budget': 50000, 'method': 'snowball',
                  'payments': [P('v1', 't1', '2026-09-10', 20000, 4200), P('v2', 'l1', '2026-10-10', 30000, 900)]},
    # B2: todo termina este mes (mínimos más grandes que lo que se debe): ahorro ₡0 con intereses, pero un solo mes: sin int_same
    'todo_este_mes': {'debts': [D('t1', 'Tarjeta', 'card', 30000, 31000, 36), D('l1', 'Préstamo', 'loan', 20000, 21000, 18)], 'budget': 60000,
                      'method': 'snowball', 'payments': []},
    # B2: un préstamo al 0 %: ₡0 y ₡0, sin int_same
    'cero': {'debts': [D('l1', 'Préstamo mamá', 'loan', 50000, 5000, 0)], 'budget': 5000, 'method': 'snowball', 'payments': []},
    # A1: mínimo con céntimos y un préstamo al 0 % de turno; el ahorro nunca negativo
    'minimo_centimos': CASOS_REF['minimo_centimos'],
    'solo_quitada': {'debts': [], 'budget': 0, 'method': 'snowball',
                     'payments': [P('w1', 'dx', '2026-03-02', 15000, 2500.40, name='Tarjeta vieja'), P('w2', 'dx', '2026-04-02', 15000, 2400.30, name='Tarjeta vieja')]},
}
# 6bf.6, 6: int_guess con una deuda «No la sé» (aprUnknown, el máximo legal 36.48 %), en «no termina» y con ahorro
GUESS_NAME = 'Tarjeta Davivienda'
BORDES['guess_never'] = {'debts': [D('a', GUESS_NAME, 'card', 1000000, 25000, 36.48, aprUnknown=True), D('c', 'Préstamo', 'loan', 400000, 20000, 18)],
                         'budget': 120000, 'method': 'avalanche', 'payments': [P('g1', 'a', '2026-10-08', 25000, 30000)]}
BORDES['guess_ahorro'] = {'debts': [D('a', GUESS_NAME, 'card', 300000, 15000, 36.48, aprUnknown=True), D('c', 'Préstamo', 'loan', 400000, 20000, 18)],
                          'budget': 80000, 'method': 'avalanche', 'payments': [P('g2', 'a', '2026-10-08', 15000, 9000)]}
LARGO = {'debts': [D('a', 'Préstamo de la Cooperativa de Ahorro y Crédito', 'loan', 3000000, 95000, 16, 12000),
                   D('b', 'Tarjeta Platino Internacional Davivienda', 'card', 1000000, 25000, 36),
                   D('c', 'Tienda de electrodomésticos del barrio', 'card', 500000, 15000, 48)],
         'budget': 350000, 'method': 'avalanche',
         'payments': [P('x1', 'a', '2026-10-15', 95000, 40000, 12000), P('x2', 'b', '2026-10-05', 25000, 30000),
                      P('x3', 'zz', '2026-02-05', 9000, 1234.56, name='Tarjeta vieja de la tienda que ya cerré')]}
for k, c in list(CASOS_REF.items()) + list(MES.items()) + list(BORDES.items()) + [('largo', LARGO)]:
    ESTADOS[k] = de(c)


def azar(n, seed=71060):
    """Estados al azar escritos aquí (no los de la referencia): 1 a 5 deudas (tarjetas, préstamos con póliza, cuotas, céntimos, alguna que
    debe menos que su mínimo), pago al mes de los mínimos a más, y pagos de 2025, de este año antes de noviembre, futuros y de deudas quitadas.
    Nunca un pago de noviembre de 2026 (ver la base de los dos)."""
    rnd = random.Random(seed); out = []
    fechas = ['2025-01-15', '2025-12-31', '2026-01-01', '2026-03-09', '2026-07-20', '2026-10-31', '2026-12-01', '2027-01-05']
    for k in range(n):
        ds = []
        for j in range(rnd.randint(1, 5)):
            ty = rnd.choice(['card', 'card', 'loan', 'cuotas'])
            if ty == 'cuotas':
                cuota = rnd.randint(5, 60) * 1000 + rnd.choice([0, 0, .5])
                ds.append(D(f'c{j}', f'Cuotas {j}', 'cuotas', cuota * rnd.randint(1, 24), cuota)); continue
            b = rnd.randint(20, 4000) * 1000 + rnd.choice([0, 0, .75, .5])
            apr = rnd.choice([0, 12, 18, 24, 30, 36.48, round(rnd.uniform(1, 52), 2)])
            ins = rnd.choice([0, 0, 1500, 3200.25]) if ty == 'loan' else 0
            mn = max(ins + 1000, round(b * rnd.choice([.015, .02, .03, .05, .1]), -2) + rnd.choice([0, 0, .45, .01]))
            if ty == 'card' and apr > 0 and rnd.random() < .25:           # A1: un mínimo con céntimos que apenas pasa los intereses
                mn = int(b * apr / 1200) + rnd.choice([1, 100, 1000, 5000]) + .01
            if rnd.random() < .12:
                b = rnd.randint(2, 9) * 1000; mn = max(mn, b + ins + 500)
            if rnd.random() < .05:
                b = 0
            ds.append(D(f'd{j}', f'Deuda {j}', ty, b, mn, apr, ins))
            if rnd.random() < .15:                                        # A1: un préstamo al 0 % de turno, con mínimo chico
                ds.append(D(f'z{j}', f'Cero {j}', 'loan', rnd.randint(10, 200) * 1000, rnd.choice([500, 1000, 2500]), 0))
        bud = sum(REF.due_min(d) for d in ds) + rnd.choice([0, 0, 1000, 15000.5, 60000, 250000, 800000])
        if rnd.random() < .06:
            bud = max(0, bud - rnd.choice([500, 20000]))        # bajo los mínimos
        ps = []
        for i in range(rnd.randint(0, 7)):
            if ds and rnd.random() < .8:
                d = rnd.choice(ds); did, nm = d['id'], None
                it = 0 if d['type'] == 'cuotas' else round(rnd.uniform(0, 90000), rnd.choice([0, 2]))
                pol = d.get('ins', 0)                                     # la póliza del préstamo: no son intereses
            else:
                did, nm = 'q' + str(rnd.randint(1, 2)), 'Quitada ' + str(rnd.randint(1, 2))
                it = round(rnd.uniform(0, 20000), rnd.choice([0, 2])); pol = rnd.choice([0, 0, 2500])
            p = P(f'p{i}', did, rnd.choice(fechas), round(it + pol + rnd.uniform(1000, 60000), rnd.choice([0, 0, 2])), it, pol)   # B3: céntimos en el total
            if nm:
                p['name'] = nm
            if rnd.random() < .1:
                p['extra'] = True; p['interest'] = 0; p['ins'] = 0
            ps.append(p)
        out.append({'debts': ds, 'budget': bud, 'method': rnd.choice(['snowball', 'avalanche']), 'payments': ps})
    return out


# ---------------------------------------------------------------- lo esperado (de la referencia)
def esperado(c):
    y = REF.year_interest(c['payments'], c['debts'], HOY)
    filas = [(f['name'], f['muestra']) for f in y['filas']]
    e = {'total': y['total'], 'filas': filas, 'none': y['sin_pagos_este_anio'], 'sec': None}
    if any(d['balance'] > .005 for d in c['debts']):
        k = REF.plan_vs_minimum(c['debts'], c['budget'], c['method'])
        if k['caso'] == 'sin_comparacion_plan':
            e['sec'] = None
        elif k['caso'] == 'minimo_no_termina':
            e['sec'] = {'tipo': 'never', 'names': k['minimo']['no_termina']}
        else:
            e['sec'] = {'tipo': k['caso'], 'plan': k['plan']['intereses'], 'min': k['minimo']['intereses'], 'ahorro': k['ahorro'],
                        'mA': cal(k['plan']['meses']), 'mB': cal(k['minimo']['meses']), 'frase': bool(k.get('frase_mismo'))}
    return e


# ---------------------------------------------------------------- lo que se lee en la página
LEER = r"""(sec)=>{const N=__V.N,B=document.getElementById('sheetBody');if(!B)return null;
 const vis=e=>{const r=e.getBoundingClientRect();return r.width>0.5&&r.height>0.5&&getComputedStyle(e).visibility!=='hidden';};
 const own=e=>{const c=e.cloneNode(true);c.querySelectorAll('small').forEach(s=>s.remove());return N(c.textContent);};
 /* v7.111 · 6bf.6, 3: la sección del ahorro no tiene título; empieza en int_save (ahorro > 0), en int_same o en int_never(_n) (por su
    comienzo, antes de {name}); sin ninguna de las tres (ahorro ₡0 sin la frase, B2) empieza en la fila int_plan. sec: {eq,pre,plan} */
 if(typeof sec==='string')sec={eq:[sec],pre:[],plan:null};
 let S=null,desde=false;for(const e of B.querySelectorAll('*')){if(!vis(e))continue;const t=N(e.innerText);if(sec.eq.includes(t)||sec.pre.some(p=>t.startsWith(p)))S=e;}
 if(!S&&sec.plan){for(const r of B.querySelectorAll('.runway')){if(vis(r)&&r.firstElementChild&&own(r.firstElementChild)===sec.plan){S=r;desde=true;break;}}}
 const after=e=>!!S&&(e===S&&desde||!!(S.compareDocumentPosition(e)&Node.DOCUMENT_POSITION_FOLLOWING)&&!S.contains(e));
 const bigs=[...B.querySelectorAll('.big')].filter(vis).map(b=>({t:N(b.innerText),next:b.nextElementSibling?N(b.nextElementSibling.innerText):'',
   prev:b.previousElementSibling?N(b.previousElementSibling.innerText):'',after:after(b)}));
 const runs=[...B.querySelectorAll('.runway')].filter(vis).map(r=>{
   const ls=[...r.querySelectorAll(':scope > *')].filter(x=>x.children.length>=2&&x!==r.firstElementChild);
   if(ls.length>=2)return {end:true,lab:N(r.firstElementChild.innerText),lines:ls.map(l=>[N(l.firstElementChild.innerText),N(l.lastElementChild.innerText)]),after:after(r)};
   const sm=r.firstElementChild.querySelector('small');
   return {end:false,lab:own(r.firstElementChild),sub:sm&&vis(sm)?N(sm.innerText):'',val:N(r.lastElementChild.innerText),after:after(r)};});
 const h3=B.querySelector('h3');
 /* 6bf.6, 3 y 6: negrita y «su propia línea»: para cada texto, el elemento más hondo que lo tiene entero (peso y si es un elemento solo) */
 const hondo={};for(const e of B.querySelectorAll('*')){if(!vis(e))continue;const t=N(e.innerText);if(t.length<12)continue;hondo[t]={fw:parseInt(getComputedStyle(e).fontWeight),tag:e.tagName};}
 const orden=[...B.querySelectorAll('*')].filter(vis).map(e=>N(e.innerText)).filter(t=>t.length>=12);
 return {title:h3?N(h3.innerText):'',sec:!!S,bigs,runs,ps:[...B.querySelectorAll('p')].filter(vis).map(p=>N(p.innerText)),text:N(B.innerText),hondo,orden};}"""

# v7.111 · spec 6cb, 3: la tarjeta «Tus intereses» (#intCard) reemplaza la fila «Intereses en {year}»: rótulo, el total del año en grande,
# «pagaste este año», la fila «Con tu plan te ahorrás» (solo con ahorro > 0) y la puerta «Ver tus intereses ›» que abre la hoja de 6bf.6.
# Se lee: el total (el monto en grande), la fila del ahorro por su rótulo del spec y la puerta (data-action=intereses).
FILA_PROG = r"""(sv)=>{const N=__V.N,c=document.getElementById('intCard');if(!c)return null;const r=c.getBoundingClientRect();if(r.width<1||r.height<1)return null;
  const vis=e=>{const q=e.getBoundingClientRect();return q.width>0.5&&q.height>0.5&&getComputedStyle(e).visibility!=='hidden';};
  const big=[...c.querySelectorAll('.big')].filter(vis)[0];let ahorro=null;
  for(const e of c.querySelectorAll('*')){if(!vis(e)||e.children.length<2)continue;const k=[...e.children];if(N(k[0].innerText)===sv){ahorro=N(k[k.length-1].innerText);}}
  const d=c.querySelector('[data-action=intereses]');
  return {t:N(c.innerText),val:big?N(big.innerText):null,ahorro,puerta:d&&vis(d)?N(d.innerText):null};}"""
ABRIR = r"""(see)=>{const N=__V.N,c=document.getElementById('intCard');if(!c)return false;const d=c.querySelector('[data-action=intereses]');
  if(!d||!N(d.innerText).startsWith(see))return false;d.click();return true;}"""
HAY_TEXTO = r"""(s)=>__V.N(document.getElementById('view').innerText).includes(s)"""


async def cargar(pg, e):
    """Otro estado en la misma página: localStorage y recargar (el reloj fijo sigue)."""
    await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}")
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [T.KEY, json.dumps(e, ensure_ascii=False)])
    await pg.reload()
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await pg.wait_for_timeout(250)
    sk = pg.locator('#tourSkip')
    if await sk.count() and await sk.first.is_visible():
        await sk.first.click(); await pg.wait_for_timeout(200)


async def ir(pg, tab):
    await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}"); await pg.wait_for_timeout(100)
    await pg.click(f'.tabs [data-tab={tab}]'); await pg.wait_for_timeout(350)


async def estado_app(pg):
    return await pg.evaluate("()=>JSON.parse(JSON.stringify({debts:S.debts,budget:S.budget,method:S.method,payments:S.payments,lang:S.lang}))")


async def dic(pg, lang):
    return await pg.evaluate("(l)=>JSON.parse(JSON.stringify(I18N[l]))", lang)


def cal(m):
    """v7.113 · spec 6bl.3 (Wilmer, 10 nov 02:20:32Z): «terminás en …» cuenta meses de calendario = los meses del plan − 1 (este mes es 0). La referencia
    (v7106intereses_ref.py) sigue contando los meses del plan; aquí se pasa a los de calendario antes de compararlo con lo que se ve."""
    return max(0, m - 1)


def tl_in(Dc, n):
    """«en N años y M meses», con las frases tl_* del diccionario (existen desde la v7.82), como dice 6bf.3 («tlIn, como "Tu lista"»)."""
    if not (isinstance(n, int) and n > 0):
        return norm(Dc['tl_now'])
    y, m = divmod(n, 12)
    Y = (Dc['tl_y1'] if y == 1 else Dc['tl_y']).replace('{n}', str(y)) if y else ''
    M = (Dc['tl_m1'] if m == 1 else Dc['tl_m']).replace('{n}', str(m)) if m else ''
    tm = Dc['tl_and'].replace('{y}', Y).replace('{m}', M) if Y and M else (Y or M)
    return norm(Dc['tl_in'].replace('{time}', tm))


def y_lista(Dc, names):
    if len(names) < 2:
        return names[0] if names else ''
    return Dc['list_and'].replace('{a}', ', '.join(names[:-1])).replace('{b}', names[-1])


async def n_deudas(pg, Dc):
    """El {n} de «Terminás todo en unos {n} meses» en la pestaña Deudas (None si la frase no está)."""
    await ir(pg, 'debts')
    txt = norm(await pg.evaluate("()=>document.getElementById('view').innerText"))
    pat = re.escape(norm(re.sub(r'<[^>]*>', '', Dc['plan_end_about']))).replace(re.escape('{n}'), r'(\d+)')
    m = re.search(pat, txt)
    return int(m.group(1)) if m else None


def sec_de(lang):
    """Dónde empieza la sección del ahorro (6bf.6, 3): int_save, int_same, el comienzo de int_never / int_never_n, o la fila int_plan."""
    pre = [q(SPEC[lang][k].split('{')[0]) for k in ('int_never', 'int_never_n')]
    return {'eq': [sx(lang, 'int_save'), sx(lang, 'int_same')], 'pre': sorted(set(pre)), 'plan': sx(lang, 'int_plan')}


async def mirar(pg, lang, Dc, deudas_n=True):
    """Progreso (la fila), la hoja abierta desde la fila, y el {n} de Deudas."""
    out = {}
    if deudas_n:
        out['n_deudas'] = await n_deudas(pg, Dc)
    await ir(pg, 'progress')
    # 6cb, 3: la tarjeta #intCard y su puerta «Ver tus intereses ›»; 6bf.6, 3: la sección del ahorro empieza en int_save
    out['fila'] = await pg.evaluate(FILA_PROG, q(CARD[lang]['saves']))
    out['hoja'] = None
    if out['fila']:
        if await pg.evaluate(ABRIR, q(CARD[lang]['see'])):
            await pg.wait_for_timeout(450)
            if await pg.evaluate("()=>__V.abierta()"):
                out['hoja'] = await pg.evaluate(LEER, sec_de(lang))
    return out


def comparar(e, vi, lang, Dc, con_n=True):
    """Lista de lo que no cuadra entre lo esperado (referencia) y lo visto. Vacía = cuadra al colón."""
    mal = []
    f = vi['fila']; h = vi['hoja']
    if f is None:
        return ['sin la tarjeta #intCard en Progreso (6cb, 3)']
    if cifra(f['val']) != e['total']:
        mal.append(('tarjeta_total', f['val'], e['total']))
    if not f['puerta'] or not f['puerta'].startswith(q(CARD[lang]['see'])):
        mal.append(('tarjeta_sin_puerta', f['puerta']))                 # 6cb, 3: «al final "Ver tus intereses ›"»
    if h is None:
        return mal + ['la hoja no abre desde «Ver tus intereses ›» (6cb, 3)']
    if h['title'] != sx(lang, 'int_h'):
        mal.append(('titulo', h['title'], sx(lang, 'int_h')))
    viejas = [v for v in VIEJAS[lang] if q(v) in q(h['text'])]
    if viejas:
        mal.append(('textos_que_se_fueron', viejas))                    # 6bf.6 «Se van»
    top = [b for b in h['bigs'] if not b['after']]
    if not top:
        return mal + ['sin el total del año en grande']
    if cifra(top[0]['t']) != e['total']:
        mal.append(('total_anio', top[0]['t'], e['total']))
    lab = sx(lang, 'int_none' if e['none'] else 'int_lab')
    if lab not in (q(top[0]['next']), q(top[0]['prev'])):
        mal.append(('etiqueta_anio', top[0]['prev'], top[0]['next'], lab))
    fy = [(r['lab'], cifra(r['val'])) for r in h['runs'] if not r['after'] and not r['end']]
    if fy != e['filas']:
        mal.append(('filas_anio', fy, e['filas']))
    if fy and sum(v or 0 for _, v in fy) != cifra(top[0]['t']):
        mal.append(('filas_no_suman', fy, top[0]['t']))
    s = e['sec']
    # 6cb, 3: la fila «Con tu plan te ahorrás» de la tarjeta, «solo con ahorro > 0», con el ahorro de la hoja
    if s and s['tipo'] == 'ahorro' and s['ahorro'] > 0:
        if cifra(f['ahorro']) != s['ahorro']:
            mal.append(('tarjeta_ahorro', f['ahorro'], s['ahorro']))
    elif f['ahorro'] is not None:
        mal.append(('tarjeta_ahorro_que_no_va', f['ahorro'], s and s['tipo']))
    nt = nota(lang)
    hay_nota = nt in q(h['text'])
    pedazos = [x for x in (sx(lang, 'int_from', month=MES_HOY[lang]), sx(lang, 'int_def')) if x in q(h['text'])]
    if s is None:
        if h['sec'] or sx(lang, 'int_save') in q(h['text']) or pedazos:
            mal.append(('seccion_que_no_va', h['text'][-200:]))
        return mal
    if not h['sec']:
        return mal + [('sin_seccion', s['tipo'], h['text'][-200:])]
    sb = [b for b in h['bigs'] if b['after']]
    cmp_ = [r for r in h['runs'] if r['after']]
    negrita = lambda fr: (h.get('hondo') or {}).get(fr, {}).get('fw', 0) >= 600
    if s['tipo'] == 'never':
        names = s['names']
        frase = sx(lang, 'int_never', name=names[0]) if len(names) == 1 else sx(lang, 'int_never_n', names=y_lista(Dc, names))
        if frase not in q(h['text']):
            mal.append(('frase_no_termina', frase, h['text'][-260:]))
        elif not negrita(frase):
            mal.append(('no_termina_sin_negrita', (h.get('hondo') or {}).get(frase)))     # 6bf.6, 3: «en negrita»
        if sb or any(r['lab'] in (sx(lang, 'int_plan'), sx(lang, 'int_min')) for r in cmp_ if not r['end']):
            mal.append(('no_termina_con_numeros', sb, cmp_))
        if pedazos:
            mal.append(('no_termina_con_nota', pedazos))                  # 6bf.6, 5: «En el caso "no termina" no sale ninguna nota»
        return mal
    if s['tipo'] == 'mismo':
        # B2: la frase solo con intereses y más de un mes por delante; si no, solo las filas (sin frase ni número grande)
        if s['frase'] and sx(lang, 'int_same') not in q(h['text']):
            mal.append(('sin_int_same', h['text'][-260:]))
        elif s['frase'] and not negrita(sx(lang, 'int_same')):
            mal.append(('int_same_sin_negrita', (h.get('hondo') or {}).get(sx(lang, 'int_same'))))   # 6bf.6, 3
        if not s['frase'] and sx(lang, 'int_same') in q(h['text']):
            mal.append(('int_same_que_no_va', s['plan'], s['mA'], h['text'][-260:]))
        if sb:
            mal.append(('ahorro_0_en_grande', sb))
    else:
        if not sb or cifra(sb[0]['t']) != s['ahorro']:
            mal.append(('ahorro', sb[0]['t'] if sb else None, s['ahorro']))
        elif q(sb[0]['prev']) != sx(lang, 'int_save'):
            mal.append(('int_save_no_esta_arriba', sb[0]))                # 6bf.6, 3: «int_save arriba, el ahorro en grande»
    rp = [r for r in cmp_ if not r['end'] and r['lab'] == sx(lang, 'int_plan')]
    rm = [r for r in cmp_ if not r['end'] and r['lab'] == sx(lang, 'int_min')]
    vp = cifra(rp[0]['val']) if rp else None; vm = cifra(rm[0]['val']) if rm else None
    if vp != s['plan']:
        mal.append(('con_tu_plan', rp[0]['val'] if rp else None, s['plan']))
    if vm != s['min']:
        mal.append(('solo_el_minimo', rm[0]['val'] if rm else None, s['min']))
    if vp is not None and vm is not None and vm < vp:
        mal.append(('ahorro_negativo', vm - vp))
    if vp is not None and vm is not None:
        ah = cifra(sb[0]['t']) if sb else 0
        if ah != vm - vp:
            mal.append(('ahorro_no_es_la_resta', ah, vm, vp))
    # 6bf.6, 4: «debajo del rótulo, en gris chico, int_end con tlIn(meses)»; el bloque «Terminás» de dos renglones se va
    if any(r['end'] for r in h['runs']):
        mal.append(('bloque_terminas_que_se_fue', [r for r in h['runs'] if r['end']]))
    vistos = [rp[0]['sub'] if rp else None, rm[0]['sub'] if rm else None]
    esp = [sx(lang, 'int_end', t=tl_in(Dc, s['mA'])), sx(lang, 'int_end', t=tl_in(Dc, s['mB']))]
    if [q(x) for x in vistos] != esp:
        mal.append(('terminas_bajo_el_rotulo', vistos, esp))
    if (s['tipo'] != 'mismo' or s['frase']) and not hay_nota:
        mal.append(('sin_nota', nt, h['text'][-200:]))                    # 6bf.6, 5: int_from + espacio + int_def
    if con_n and vi.get('n_deudas') is not None and vi['n_deudas'] != s['mA']:
        mal.append(('n_de_deudas_distinto', vi['n_deudas'], s['mA']))
    return mal


# v7.116 · spec 6bx.2 (P130) y 116-Q42 (Wil, 14 nov): en inglés el ejemplo trae los nombres EN de la tabla de 6bx.2, que se toman al cargar;
# ni el id ni las cifras cambian (116-Q51 c: se pone al día la prueba, no la app). Los tres de `sample()`, escritos aquí desde la tabla del spec
NOMBRES_EN = {'Tarjeta': 'Card', 'Préstamo del banco': 'Bank loan', 'Carro': 'Car'}


def ej_de(lang):
    c = copy.deepcopy(EJ)
    if lang == 'en':
        for d in c['debts']:
            d['name'] = NOMBRES_EN[d['name']]
    return c


# ---------------------------------------------------------------- casos
async def c_ejemplo(S, R):
    for lang in ('es', 'en'):
        EJL = ej_de(lang)
        pg = await S.pagina('vacio', lang=lang, caso='ejemplo')
        Dc = await dic(pg, lang)
        await pg.evaluate("()=>document.querySelector('[data-action=settings]').click()"); await pg.wait_for_timeout(450)
        await pg.evaluate("()=>{const b=document.querySelector('[data-action=more]');if(b)b.click()}"); await pg.wait_for_timeout(450)   # Ajustes › Más
        hecho = await pg.evaluate("()=>{const b=document.querySelector('[data-action=demo-load][data-k=base]');if(!b)return false;b.click();return true}")
        await pg.wait_for_timeout(350)
        if await pg.evaluate("()=>!!document.querySelector('#confirm.open')"):
            await pg.click('#confirmYes'); await pg.wait_for_timeout(450)
        st = await estado_app(pg)
        # v7.114 · 6bp.1: lo guardado es el ejemplo campo por campo, menos `color` (el ejemplo no lo trae); el color va en su propia clave
        ok(R, f'cargado_desde_ajustes_{lang}', hecho and dict({k: st[k] for k in ('budget', 'method', 'payments')}, debts=sin_color(st['debts'])) == EJL,
           {'boton': hecho, 'debts': [(d['name'], d['balance']) for d in st['debts']], 'n_pagos': len(st['payments'])})
        f_color = revisar_color(st['debts'], version_app(HTML))
        ok(R, f'color_de_cada_deuda_por_orden_{lang}', not f_color,
           {'version_app': version_app(HTML), 'colores': [d.get('color') for d in st['debts']], 'fallas': f_color})
        e = esperado(EJL)
        ok(R, f'referencia_es_la_del_spec_{lang}', e['total'] == 331949 and [v for _, v in e['filas']] == [47705, 195044, 89200], e)
        vi = await mirar(pg, lang, Dc)
        mal = comparar(e, vi, lang, Dc)
        ok(R, f'numeros_de_la_referencia_{lang}', not mal, {'mal': mal, 'visto': vi})
        ok(R, f'n_de_deudas_igual_meses_tu_plan_{lang}', vi.get('n_deudas') == e['sec']['mA'], {'n_deudas': vi.get('n_deudas'), 'ref': e['sec']['mA']})
        R[f'info_visto_{lang}'] = {'fila': vi['fila'], 'esperado': e}


async def _uno(pg, c, lang, Dc, con_n=True):
    e0 = de(c, lang)
    await cargar(pg, e0)
    st = await estado_app(pg)
    cambio = any(st[k] != e0[k] for k in ('debts', 'budget', 'method', 'payments'))
    e = esperado({k: st[k] for k in ('debts', 'budget', 'method', 'payments')})   # la referencia con el estado tal como la app lo guardó
    vi = await mirar(pg, lang, Dc, deudas_n=con_n)
    return e, vi, comparar(e, vi, lang, Dc, con_n), cambio, st


def seccion(h, lang):
    cmp_ = [r for r in h['runs'] if r['after']]
    rp = next((cifra(r['val']) for r in cmp_ if not r['end'] and r['lab'] == sx(lang, 'int_plan')), None)
    rm = next((cifra(r['val']) for r in cmp_ if not r['end'] and r['lab'] == sx(lang, 'int_min')), None)
    sb = [b for b in h['bigs'] if b['after']]
    # 6bf.6, 4: los meses van debajo de cada rótulo (int_end con tlIn); linea = {rótulo: el tlIn que se ve}
    linea = {r['lab']: t_de(lang, r.get('sub')) for r in cmp_ if not r['end'] and r['lab'] in (sx(lang, 'int_plan'), sx(lang, 'int_min'))}
    return rp, rm, sb, linea, sx(lang, 'int_same') in q(h['text'])


def meses_de(Dc, texto):
    for n in range(0, 1500):
        if tl_in(Dc, n) == texto:
            return n
    return None


def propiedades(vi, lang, Dc, c):
    """Lo que tiene que cumplirse con cualquier pago de este mes (6bf.2, A1-bis y B2-bis), sin saber los números: el ahorro nunca negativo y
    es la resta de lo que se ve; los meses de tu plan = {n} de Deudas; la frase de «lo mismo» solo con ahorro ₡0, tu plan de más de un mes y
    con intereses después de este mes. «Intereses después de este mes» se sabe sin la app en dos casos: SÍ si una deuda con tasa debe hoy más que
    todo el pago al mes (no termina este mes); NO si ninguna deuda con tasa debe algo hoy. Si no, la frase no se juzga (se cuenta aparte)."""
    h = vi['hoja']; mal = []; juzgada = True
    if not h or not h['sec']:
        return mal, juzgada
    rp, rm, sb, linea, frase = seccion(h, lang)
    if rp is None or rm is None:
        return mal, juzgada                                                # «no termina»: sin números
    if rm < rp:
        mal.append(('ahorro_negativo', rp, rm))
    if rm > rp and not (sb and cifra(sb[0]['t']) == rm - rp):
        mal.append(('ahorro_no_es_la_resta', rp, rm, sb[0]['t'] if sb else None))
    if rm == rp and sb:
        mal.append(('ahorro_0_en_grande', sb[0]['t']))
    mA = meses_de(Dc, linea.get(sx(lang, 'int_plan')))
    if vi.get('n_deudas') is not None and mA != vi['n_deudas']:
        mal.append(('meses_no_son_los_de_deudas', mA, vi['n_deudas']))
    con_tasa = [d for d in c['debts'] if d['apr'] > 0 and d['type'] != 'cuotas']
    if rm != rp or (mA is not None and mA <= 0) or not any(d['balance'] > .005 for d in con_tasa):
        debe = False
    elif any(d['balance'] > c['budget'] for d in con_tasa):
        debe = True
    else:
        debe = None; juzgada = False
    if debe is True and not frase:
        mal.append(('falta_int_same', rp, rm, mA))
    if (debe is False or rm != rp) and frase:
        mal.append(('int_same_que_no_va', rp, rm, mA))
    return mal, juzgada


async def c_referencia(S, R):
    for lang in ('es', 'en'):
        pg = await S.pagina('vacio', lang=lang, caso='referencia')
        Dc = await dic(pg, lang)
        for cid, _, c in REF.CASOS:
            e, vi, mal, cambio, _ = await _uno(pg, c, lang, Dc)
            ok(R, f'{cid}_{lang}', not mal, {'mal': mal, 'esperado': e, 'fila': vi['fila']})
            if cambio:
                R[f'info_{cid}_{lang}_la_app_cambio_el_estado'] = True
        # «mes»: un pago de ESTE mes; la base es la del mes (6bf.2), así que se mira lo que el spec dice de esa base
        for mid, c in MES.items():
            await cargar(pg, de(c, lang))
            st = await estado_app(pg)
            y = REF.year_interest(st['payments'], st['debts'], HOY)
            vi = await mirar(pg, lang, Dc)
            h = vi['hoja'] or {'runs': [], 'bigs': [], 'sec': False, 'text': ''}
            rp, rm, sb, linea, _ = seccion(h, lang)                     # 6bf.6, 4: los meses bajo cada rótulo
            info = {'n_deudas': vi.get('n_deudas'), 'plan': rp, 'min': rm, 'ahorro': sb[0]['t'] if sb else None, 'terminas': linea, 'fila': vi['fila']}
            bc, exA, exB = MES_BASE[mid]
            k = REF.plan_vs_minimum(bc['debts'], bc['budget'], bc['method'])
            info['ref_base'] = {'A': k['plan']['intereses'], 'mA': k['plan']['meses'], 'B': k['minimo']['intereses'], 'mB': k['minimo']['meses']}
            if mid in MES1:
                info['ref_base']['B'], info['ref_base']['mB'] = b_con_mes1(bc, MES1[mid])
                k = copy.deepcopy(k); k['minimo']['intereses'], k['minimo']['meses'] = info['ref_base']['B'], info['ref_base']['mB']
            if exA:
                ok(R, f'{mid}_A_al_colon_{lang}', rp == k['plan']['intereses'] and linea.get(sx(lang, 'int_plan')) == tl_in(Dc, cal(k['plan']['meses'])), info)
            if exB:
                ok(R, f'{mid}_B_al_colon_{lang}', rm == k['minimo']['intereses'] and linea.get(sx(lang, 'int_min')) == tl_in(Dc, cal(k['minimo']['meses'])), info)
            if mid in QUIETO:
                ok(R, f'{mid}_ahorro_quieto_{lang}', sb and cifra(sb[0]['t']) == QUIETO[mid], info)
            # (devueltos a este bucle: desde 66af2682 corrían en el de VUELTA2 con el `mid` del último estado «mes»)
            ok(R, f'{mid}_anio_{lang}', vi['fila'] and cifra(vi['fila']['val']) == y['total'] and h['bigs'] and cifra(h['bigs'][0]['t']) == y['total'],
               {'ref': y['total'], **info})
            ok(R, f'{mid}_a_meses_{lang}', vi.get('n_deudas') is not None and linea.get(sx(lang, 'int_plan')) == tl_in(Dc, vi['n_deudas']), info)
            ok(R, f'{mid}_b_minimo_mayor_o_igual_{lang}', rp is not None and rm is not None and rm >= rp, info)
            ok(R, f'{mid}_c_ahorro_es_la_resta_{lang}', rp is not None and rm is not None and (
                (rm - rp > 0 and sb and cifra(sb[0]['t']) == rm - rp) or (rm == rp and not sb)), info)
            R[f'info_{mid}_{lang}'] = info
        # segunda vuelta de la Revisión: R3, R4, R1 y B2-bis con el pago de este mes
        for vid, (c, modo) in VUELTA2.items():
            await cargar(pg, de(c, lang))
            vi = await mirar(pg, lang, Dc)
            h = vi['hoja'] or {'runs': [], 'bigs': [], 'sec': False, 'text': ''}
            rp, rm, sb, linea, frase = seccion(h, lang)
            mal, _ = propiedades(vi, lang, Dc, c)
            info = {'plan': rp, 'min': rm, 'ahorro': sb[0]['t'] if sb else None, 'frase': frase, 'terminas': linea, 'n_deudas': vi.get('n_deudas'), 'mal': mal}
            y = REF.year_interest(c['payments'], c['debts'], HOY)
            ok(R, f'{vid}_anio_{lang}', vi['fila'] and cifra(vi['fila']['val']) == y['total'], {'ref': y['total'], 'fila': vi['fila']})
            ok(R, f'{vid}_propiedades_{lang}', h['sec'] and rp is not None and not mal, info)
            if modo == 'pagado':
                e = pagado(c); info['esperado'] = e
                ok(R, f'{vid}_al_colon_{lang}', rp == e['A'] and rm == e['B'] and linea.get(sx(lang, 'int_plan')) == tl_in(Dc, e['mA'])
                   and linea.get(sx(lang, 'int_min')) == tl_in(Dc, e['mB']), info)
                ok(R, f'{vid}_ahorro_0_con_frase_{lang}', e['A'] == e['B'] and e['despues'] and rp == rm and not sb and frase, info)
            elif modo == 'b2bis':
                ok(R, f'{vid}_240_y_240_sin_frase_{lang}', rp == 240 and rm == 240 and not sb and not frase and (vi.get('n_deudas') or 0) > 1, info)
            R[f'info_{vid}_{lang}'] = info


async def c_azar(S, R):
    pg = await S.pagina('vacio', lang='es', caso='azar')
    Dc = await dic(pg, 'es')
    malos, tipos, cambiados = [], {}, 0
    for i, c in enumerate(azar(N_AZAR)):
        try:
            e, vi, mal, cambio, st = await _uno(pg, c, 'es', Dc)
        except Exception as ex:
            malos.append({'i': i, 'excepcion': str(ex)[:200], 'estado': c}); continue
        tipos[(e['sec'] or {'tipo': 'sin_seccion'})['tipo']] = tipos.get((e['sec'] or {'tipo': 'sin_seccion'})['tipo'], 0) + 1
        cambiados += 1 if cambio else 0
        if mal:
            malos.append({'i': i, 'mal': mal, 'estado': {k: st[k] for k in ('debts', 'budget', 'method', 'payments')}})
    R['info_tipos'] = tipos; R['info_estados'] = N_AZAR; R['info_la_app_cambio_el_estado'] = cambiados
    clases = {}
    for m in malos:
        for k in sorted({(x[0] if isinstance(x, (list, tuple)) else str(x)[:40]) for x in m.get('mal', [])} or {'excepcion'}):
            clases.setdefault(k, []).append(m)
    R['info_clases'] = {k: len(v) for k, v in clases.items()}
    # la etiqueta del año (int_none con pagos de este año sin intereses) va aparte de los números, para que una no tape a la otra
    num = [m for m in malos if any((x[0] if isinstance(x, (list, tuple)) else 'x') != 'etiqueta_anio' for x in m.get('mal', ['x']))]
    eti = [m for m in malos if m not in num]
    ok(R, 'numeros_cuadran_al_colon', not num, {'cuantos': len(num), 'primeros': num[:4]})
    ok(R, 'etiqueta_del_anio', not eti, {'cuantos': len(eti), 'primeros': eti[:2]})
    ok(R, 'hay_de_cada_tipo', all(tipos.get(k, 0) > 0 for k in ('ahorro', 'never', 'sin_seccion')) or N_AZAR < 60, tipos)


async def c_azar_mes(S, R):
    pg = await S.pagina('vacio', lang='es', caso='azar-mes')
    Dc = await dic(pg, 'es')
    malos, n_sec, n_cero, no_juzgadas, anio_mal = [], 0, 0, 0, []
    for i, c in enumerate(azar_mes(N_AZAR_MES)):
        try:
            await cargar(pg, de(c, 'es'))
            st = await estado_app(pg)
            vi = await mirar(pg, 'es', Dc)
        except Exception as ex:
            malos.append({'i': i, 'excepcion': str(ex)[:200], 'estado': c}); continue
        y = REF.year_interest(st['payments'], st['debts'], HOY)
        if not vi['fila'] or cifra(vi['fila']['val']) != y['total']:
            anio_mal.append({'i': i, 'fila': vi['fila'], 'ref': y['total']})
        mal, juz = propiedades(vi, 'es', Dc, st)
        h = vi['hoja'] or {}
        if h.get('sec'):
            n_sec += 1
            rp, rm, _, _, _ = seccion(h, 'es')
            n_cero += 1 if rp is not None and rp == rm else 0
        no_juzgadas += 0 if juz else 1
        if mal:
            malos.append({'i': i, 'mal': mal, 'estado': {k: st[k] for k in ('debts', 'budget', 'method', 'payments')}})
    R['info_estados'] = N_AZAR_MES; R['info_con_seccion'] = n_sec; R['info_ahorro_0'] = n_cero; R['info_frase_sin_juzgar'] = no_juzgadas
    ok(R, 'ahorro_nunca_negativo_y_frase_cuando_va', not malos, {'cuantos': len(malos), 'primeros': malos[:4]})
    ok(R, 'anio_al_colon', not anio_mal, anio_mal[:4])
    ok(R, 'hay_secciones', n_sec >= N_AZAR_MES // 3, n_sec)


async def c_bordes(S, R):
    for lang in ('es', 'en'):
        pg = await S.pagina('vacio', lang=lang, caso='bordes')
        Dc = await dic(pg, lang)
        for bid, c in BORDES.items():
            e, vi, mal, _, _ = await _uno(pg, c, lang, Dc)
            h = vi['hoja'] or {'text': '', 'bigs': [], 'sec': False}
            extra = []
            if bid == 'never1':
                extra.append(e['sec'] and e['sec']['tipo'] == 'never' and len(e['sec']['names']) == 1)
                extra.append(sx(lang, 'int_never', name='Tarjeta Davivienda') in q(h['text']))
            elif bid == 'never2':
                extra.append(e['sec'] and e['sec']['tipo'] == 'never' and e['sec']['names'] == ['Tarjeta Davivienda', 'Tienda El Gallo'])
                extra.append(sx(lang, 'int_never_n', names=y_lista(Dc, ['Tarjeta Davivienda', 'Tienda El Gallo'])) in q(h['text']))
            elif bid == 'mismo':
                extra.append(e['sec'] and e['sec']['tipo'] == 'mismo' and sx(lang, 'int_same') in q(h['text']))
                extra.append(e['none'] and vi['fila'] and cifra(vi['fila']['val']) == 0 and sx(lang, 'int_none') in q(h['text']))
            elif bid == 'sin_intereses':
                extra.append(not e['none'] and e['total'] == 0 and vi['fila'] and cifra(vi['fila']['val']) == 0)
                extra.append(sx(lang, 'int_lab') in q(h['text']) and sx(lang, 'int_none') not in q(h['text']))
            elif bid in ('corto', 'no_termina_plan', 'sin_saldo'):
                # 6bf.6: sin sección del ahorro, ni int_save ni la nota (int_from, int_def)
                extra.append(e['sec'] is None and vi['fila'] is not None and vi['hoja'] is not None and sx(lang, 'int_save') not in q(h['text'])
                             and sx(lang, 'int_def') not in q(h['text']))
            elif bid in ('todo_este_mes', 'cero'):
                extra.append(e['sec'] and e['sec']['tipo'] == 'mismo' and not e['sec']['frase'] and sx(lang, 'int_same') not in q(h['text'])
                             and not [b for b in h['bigs'] if b['after']] and sx(lang, 'int_plan') in q(h['text']))
            elif bid == 'minimo_centimos':
                vis_ = [b for b in h['bigs'] if b['after']]
                extra.append(e['sec'] and e['sec']['ahorro'] is not None and e['sec']['ahorro'] >= 0 and (not vis_ or cifra(vis_[0]['t']) >= 0))
            elif bid == 'solo_quitada':
                extra.append(vi['fila'] is not None and cifra(vi['fila']['val']) == e['total'] == 4900 and 'Tarjeta vieja' in h['text'])
            elif bid in ('guess_never', 'guess_ahorro'):
                # 6bf.6, 6: «Si hay tasas supuestas (aprAssumed), en su propia línea gris: int_guess. Sale también en "no termina".»
                # «su propia línea» = un elemento cuyo texto es la frase sola; con nota, va después de ella (5, después 6)
                g = sx(lang, 'int_guess', name=GUESS_NAME, rate='36.48')
                sola = g in (h.get('hondo') or {})
                orden = h.get('orden') or []
                despues = (bid == 'guess_never') or (nota(lang) in orden and g in orden and orden.index(nota(lang)) < orden.index(g))
                extra.append(sola and despues)
                if bid == 'guess_never':
                    extra.append(e['sec'] and e['sec']['tipo'] == 'never' and nota(lang) not in q(h['text']))
                else:
                    extra.append(e['sec'] and e['sec']['tipo'] == 'ahorro')
            ok(R, f'{bid}_{lang}', not mal and all(extra), {'mal': mal, 'extra': extra, 'esperado': e, 'fila': vi['fila'], 'texto': h['text'][-300:]})
        # sin deudas y sin pagos: 6cb no dice si la tarjeta sale (6bf.3 decía que la fila no, y 6bf.6 reemplaza 6bf.3): solo se informa.
        # La fila vieja «Intereses en {year}» no está en ningún caso (6cb, 3: «Reemplaza la fila»).
        await cargar(pg, base(lang)); await ir(pg, 'progress')
        R[f'info_vacio_tarjeta_{lang}'] = await pg.evaluate(FILA_PROG, q(CARD[lang]['saves']))
        vieja = {'es': 'Intereses en', 'en': 'Interest in'}[lang]
        ok(R, f'vacio_sin_fila_vieja_{lang}', not await pg.evaluate(HAY_TEXTO, vieja + ' ' + HOY[:4]))
        # control: el detector de la tarjeta sí la ve con datos (que «sin tarjeta» no sea por no saber buscar), y la fila vieja tampoco está
        await cargar(pg, de(BORDES['mismo'], lang)); await ir(pg, 'progress')
        ok(R, f'control_detector_ve_la_tarjeta_{lang}', await pg.evaluate(FILA_PROG, q(CARD[lang]['saves'])) is not None
           and not await pg.evaluate(HAY_TEXTO, vieja + ' ' + HOY[:4]))


async def c_tip37(S, R):
    import subprocess
    src = open(HTML, encoding='utf-8').read()
    viejo_en = None
    try:
        v5 = subprocess.run(['git', '-C', T.REPO, 'show', V7105 + ':app/index.html'], capture_output=True, check=True).stdout.decode('utf-8')
        todos = re.findall(r'tip37:"([^"]*)"', v5)
        ok(R, 'v7105_trae_el_viejo_del_spec', todos and todos[0] == TIP37_VIEJO_ES, todos)
        viejo_en = todos[1] if len(todos) > 1 else None
    except Exception as ex:
        R['info_sin_v7105'] = str(ex)[:200]
    pg = await S.pagina('vacio', caso='tip37')
    a = await pg.evaluate("()=>({es:I18N.es.tip37,en:I18N.en.tip37,nf:('tip37_nf' in I18N.es)||('tip37_nf' in I18N.en)})")
    ok(R, 'es_exacto', a['es'] == TIP37['es'], a['es'])
    ok(R, 'en_exacto', a['en'] == TIP37['en'], a['en'])
    ok(R, 'viejo_es_en_ningun_lado', TIP37_VIEJO_ES not in src)
    ok(R, 'viejo_en_en_ningun_lado', viejo_en is not None and viejo_en not in src, viejo_en)
    ok(R, 'tip37_nf_no_esta_en_el_diccionario', not a['nf'])


GAPS = r"""(lab)=>{const N=__V.N,out=[];
 const rects=el=>{const o=[];if(!el)return o;const w=document.createTreeWalker(el,NodeFilter.SHOW_TEXT);let n;while((n=w.nextNode())){if(!n.textContent.trim())continue;
   const g=document.createRange();g.selectNodeContents(n);for(const r of g.getClientRects())if(r.width>0.5)o.push({l:r.left,r:r.right,t:r.top,b:r.bottom});}return o;};
 const par=(a,b,que)=>{const A=rects(a),Bb=rects(b);let g=null;for(const x of A)for(const y of Bb){if(Math.min(x.b,y.b)-Math.max(x.t,y.t)>2){const d=y.l-x.r;g=g==null?d:Math.min(g,d);}}
   const R=Bb.length?Math.max(...Bb.map(y=>y.r)):null,L=A.length?Math.min(...A.map(x=>x.l)):null;out.push({que,lab:N(a?a.innerText:'').slice(0,40),val:N(b?b.innerText:''),gap:g,valR:R,labL:L,mismaLinea:g!=null});};
 const B=document.getElementById('sheetBody');
 if(lab===null){for(const r of B.querySelectorAll('.runway')){const ls=[...r.querySelectorAll(':scope > *')].filter(x=>x.children.length>=2&&x!==r.firstElementChild);
   if(ls.length>=2)ls.forEach(l=>par(l.firstElementChild,l.lastElementChild,'terminas'));else par(r.firstElementChild,r.lastElementChild,'fila');}}
 else{/* 6cb, 3: la tarjeta #intCard (rótulo y monto de cada fila de dos) en vez de la fila «Intereses en {year}» */
   const c=document.getElementById('intCard');if(c){for(const e of c.querySelectorAll('*')){const k=e.children;if(k.length>=2&&k.length<=3&&!e.querySelector('.big')&&N(k[0].innerText)&&N(k[k.length-1].innerText)&&e.getBoundingClientRect().width>0.5)par(k[0],k[k.length-1],'progreso');}
     const cr=c.getBoundingClientRect();out.card={l:cr.left,r:cr.right};}}
 return {filas:out,card:out.card||null,W:innerWidth,dsw:document.documentElement.scrollWidth,dcw:document.documentElement.clientWidth};}"""


async def c_desborde(S, R):
    for W, H in ((320, 568), (390, 844), (440, 956)):
        for tema in ('light', 'dark'):
            for lang in ('es', 'en'):
                tg = f'{W}_{tema}_{lang}'
                pg = await S.pagina('vacio', W=W, H=H, tema=tema, lang=lang, caso='desborde')
                malos = []
                for sid in ('ejemplo', 'largo', 'never2', 'mismo'):
                    e = de(EJ if sid == 'ejemplo' else LARGO if sid == 'largo' else BORDES[sid], lang); e['theme'] = tema
                    await cargar(pg, e); await ir(pg, 'progress')
                    g = await pg.evaluate(GAPS, 'card')                   # 6cb, 3: la tarjeta #intCard
                    if not g['card'] or g['card']['r'] > g['W'] + .5 or g['card']['l'] < -.5:
                        malos.append({'estado': sid, 'sin_tarjeta_o_fuera': g['card']})
                    for f in g['filas']:
                        if (f['gap'] is not None and f['gap'] < 8) or (f['valR'] is not None and f['valR'] > g['W'] + .5):
                            malos.append({'estado': sid, 'progreso': f})
                    if g['dsw'] > g['dcw'] + .5:
                        malos.append({'estado': sid, 'progreso_scroll': [g['dsw'], g['dcw']]})
                    if not await pg.evaluate(ABRIR, q(CARD[lang]['see'])):
                        malos.append({'estado': sid, 'no_abre': True}); continue
                    await pg.wait_for_timeout(450)
                    if not await pg.evaluate("()=>__V.abierta()"):
                        malos.append({'estado': sid, 'no_abre': True}); continue
                    d = await pg.evaluate("()=>__V.desborde()")
                    g = await pg.evaluate(GAPS, None)
                    if d['sw'] > d['cw'] + .5 or d['bsw'] > d['bcw'] + .5 or d['out'] or g['dsw'] > g['dcw'] + .5:
                        malos.append({'estado': sid, 'hoja': d, 'doc': [g['dsw'], g['dcw']]})
                    for f in g['filas']:
                        if (f['gap'] is not None and f['gap'] < 8) or (f['valR'] is not None and f['valR'] > g['W'] + .5):
                            malos.append({'estado': sid, 'fila': f})
                    # filas del año + Con tu plan y Solo el mínimo (6bf.6, 4: el bloque «Terminás» de dos renglones se va)
                    if len(g['filas']) < {'ejemplo': 5, 'largo': 3, 'never2': 1, 'mismo': 2}[sid]:
                        malos.append({'estado': sid, 'pocas_filas': g['filas']})
                    R.setdefault('info_gap_minimo', {})[tg] = min([f['gap'] for f in g['filas'] if f['gap'] is not None] or [None]) if g['filas'] else None
                ok(R, tg, not malos, malos[:6])
                await S.cerrar()


# v7.111 · spec 6bf.6: las 14 claves int_* de la hoja (la tabla y las que siguen «sin cambio»); se van int_sec, int_slab, int_note (6bf.6
# «Se van») e int_row (6cb, 3). Otras int_* solo pueden ser las de la tarjeta de 6cb, 3 (el spec no les da nombre: se juzgan por su texto).
CLAVES = ['int_h', 'int_lab', 'int_none', 'int_save', 'int_plan', 'int_min', 'int_end', 'int_from', 'int_def', 'int_never', 'int_never_n', 'int_same',
          'int_guess', 'int_guess_n']
SE_VAN = ['int_sec', 'int_slab', 'int_note', 'int_row']
# spec 6v8.95 punto 3: clave nueva de la v8 (no es de la tarjeta de 6cb, 3)
ONB95 = {'int_guess_onb': {'es': 'La tasa de tu total la supusimos ({rate}% al año). Con la real, los números cambian.',
                           'en': 'We assumed the rate for your total ({rate}% a year). With the real one, the numbers change.'}}


async def c_idioma(S, R):
    pg = await S.pagina('vacio', caso='idioma')
    a = await pg.evaluate("()=>JSON.parse(JSON.stringify({es:I18N.es,en:I18N.en}))")
    ok(R, 'es_en_mismas_claves', set(a['es']) == set(a['en']), {'solo_es': sorted(set(a['es']) - set(a['en']))[:10], 'solo_en': sorted(set(a['en']) - set(a['es']))[:10]})
    ies = sorted(k for k in a['es'] if k.startswith('int_')); ien = sorted(k for k in a['en'] if k.startswith('int_'))
    ok(R, 'int_las_14_de_6bf6_en_los_dos', all(k in ies and k in ien for k in CLAVES), {'faltan_es': [k for k in CLAVES if k not in ies], 'faltan_en': [k for k in CLAVES if k not in ien]})
    ok(R, 'se_van_int_sec_slab_note_row', not [k for k in SE_VAN if k in a['es'] or k in a['en']], [k for k in SE_VAN if k in a['es'] or k in a['en']])
    otras = [k for k in ies if k not in CLAVES and k not in ONB95]
    # spec 6v8.95 punto 3 (Wil 29 nov 07:05:33Z, «tu total», B035): int_guess_onb, la frase de la tasa supuesta con solo la deuda de la bienvenida
    ok(R, 'int_guess_onb_de_6v8_95', all(q(a[l].get('int_guess_onb')) == q(ONB95['int_guess_onb'][l]) for l in ('es', 'en')),
       (a['es'].get('int_guess_onb'), a['en'].get('int_guess_onb')))
    tarjeta = {l: {q(v) for v in CARD[l].values()} for l in ('es', 'en')}
    ok(R, 'otras_int_son_las_de_la_tarjeta_6cb', ies == ien and all(q(a[l][k]) in tarjeta[l] for k in otras for l in ('es', 'en')),
       {k: (a['es'].get(k), a['en'].get(k)) for k in otras})
    for l in ('es', 'en'):
        dif = [(k, a[l].get(k), SPEC[l][k]) for k in CLAVES if q(a[l].get(k)) != q(SPEC[l][k])]
        ok(R, f'textos_del_spec_{l}', not dif, dif)
        R[f'info_comillas_tipograficas_{l}'] = [k for k in CLAVES if a[l].get(k) is not None and a[l].get(k) != SPEC[l][k] and q(a[l].get(k)) == q(SPEC[l][k])]
        # 6cb, 3: los cuatro textos de la tarjeta están en el diccionario (alguna clave los tiene)
        vals = {q(v) for v in a[l].values() if isinstance(v, str)}
        ok(R, f'textos_de_la_tarjeta_{l}', all(q(v) in vals for v in CARD[l].values()), [v for v in CARD[l].values() if q(v) not in vals])


CASOS = [('ejemplo', c_ejemplo), ('referencia', c_referencia), ('azar', c_azar), ('azar-mes', c_azar_mes), ('bordes', c_bordes), ('tip37', c_tip37), ('desborde', c_desborde),
         ('idioma', c_idioma), ('consola', None)]


async def main():
    assert os.path.isfile(HTML), HTML
    base_url = T.servir_html(HTML)
    resumen, fallan = {}, []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=T.CHROME) if T.CHROME else await p.chromium.launch()
        S = T.Sesion(b, base_url, base_url)
        try:
            for nom, fn in CASOS:
                if SOLO and nom not in SOLO:
                    continue
                R = {'caso': nom}
                if fn is None:
                    ok(R, 'sin_errores', not T.ERRS, T.ERRS[:8])
                else:
                    n0 = len(T.ERRS)
                    try:
                        await fn(S, R)
                    except Exception as ex:
                        R['ok_sin_excepcion'] = False; R['excepcion'] = (type(ex).__name__ + ': ' + str(ex))[:400]; R['traza'] = traceback.format_exc()[-800:]
                    await S.cerrar()
                    if len(T.ERRS) > n0:
                        R['errores_consola'] = [e[1:] for e in T.ERRS[n0:n0 + 5]]
                pasa = all(v for k, v in R.items() if k.startswith('ok_')) and any(k.startswith('ok_') for k in R)
                R['pasa'] = pasa
                print(json.dumps(R, ensure_ascii=False, default=str)); sys.stdout.flush()
                resumen[nom] = 'pasa' if pasa else 'falla'
                if not pasa:
                    fallan.append(nom)
        finally:
            await S.cerrar(); await b.close()
    print(json.dumps({'resumen': 'v7106test', 'html': HTML, 'motor': os.environ.get('MOTORES', 'chromium'), 'letra': T.LETRA, 'reloj': T.RELOJ,
                      'azar': N_AZAR, 'casos': resumen, 'fallan': fallan}, ensure_ascii=False))
    assert resumen and not fallan, f'fallan: {fallan}'


if __name__ == '__main__':
    asyncio.run(main())
