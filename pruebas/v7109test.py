"""v7109test.py · spec 6bh.4: la prueba de varios meses seguidos de K038 (D), K064 y K065.

Regla 12: la escribí yo, que no construí la v7.109, desde el texto de 6bh.4. La referencia aparte es `ref6bh.py` (solo del spec).

Qué hace:
  · Arma V7109_N estados al azar (semilla V7109_SEMILLA): tarjetas, préstamos con y sin póliza, compras a cuotas; céntimos en saldo,
    mínimo, cuota y póliza (uno de cada 5 estados sin ningún céntimo); bola de nieve y avalancha; ES y EN; PRO con quincena; día de
    pago 1, 15, 28, 30 y 31; ahorro al mes.
  · Cada estado vive V7109_MESES meses seguidos (6). Cada mes el reloj va a un día (1, 15, 28 o el último) y la persona abre
    «Pagos de este mes», elige cada fila pendiente y toca «Ya pagué» con lo que trae la hoja; a veces paga a medias, de más, el
    monto exacto del banco (el mínimo con céntimos), nada, o contesta «Sí, era todo». A veces anota «Me cayó plata extra», quita una
    deuda con pagos del mes, o llega de otro teléfono un pago con fecha futura de este mes o del mes que viene, o un pago de la
    bienvenida. Todo por la interfaz (clics en la hoja), salvo lo que llega de otro teléfono, que se escribe en lo guardado.
  · Antes y después de pagar, lee lo que se ve (innerText): Hoy, Tu plata (arriba, «Por día», la quincena, Tu mes), la hoja
    «Pagos de este mes», la hoja «Por día», la de la quincena y el historial de cada deuda. Ningún número sale de una función de la
    app; las funciones solo abren pantallas y hojas, como un toque.

Lo que mide (6bh.4, puntos 1 a 6):
  1. p1_falta_banco: ninguna fila pendiente pide menos que c − lo pagado (hacia arriba), y p1_ok_banco: ninguna sale ✓ con menos
     de c pagado (al céntimo). c sale de la referencia; lo pagado, de lo guardado. Sin las filas «Sí, era todo» ni las deudas que ya
     quedaron en ₡0 (ver ref6bh R5).
  2. Cada cifra en dos pantallas, al colón: p2_tumes_hoja (Tu mes «Pagado», «Por pagar», «Pagadas este mes» y la fila sola contra
     «Pagaste» y «Por pagar» de la hoja), p2_hoy_fila y p2_yapague_fila (Hoy y lo que trae «Ya pagué» contra la primera fila
     pendiente), p2_queda (arriba, total de Tu mes, cajita de Hoy y la hoja «Por día»), p2_pordia (cajita contra hoja), p2_quincena
     (cajita contra hoja), p2_historial (deuda con un solo pago en el mes: su historial contra su fila).
  3. p3_cuenta («Te llega» menos las filas de Tu mes = «Lo que te queda»), p3_hoja_T (las filas de la hoja suman T: «Pagaste» +
     «Por pagar» = «Tus deudas» de Tu mes) y p3_porpagar (la suma de lo que falta en las pendientes = «Por pagar»).
  4. p4_saldos: cada saldo guardado es el de la referencia al céntimo, con los mismos pagos, mes tras mes; p4_pedido: lo que la app
     pide al empezar el mes contra lo que reparte el motor de la referencia (al céntimo), menos de ₡1 en cada deuda que no recibe lo
     de más y menos de ₡1 por deuda en la que lo recibe (ref6bh R8); se imprime el máximo de cada mes, para ver que no crece.
  5. azar18 (₡613.50 con fecha futura): «Pagado» de Tu mes = «Pagaste» = ₡47,724; contra la base, «Pagado» +₡614 y «Por pagar»
     −₡614, y nada más cambia (texto de Hoy, Deudas, Tu plata, Progreso y de las hojas, con esos dos números tapados).
     Al día con la v7.114 (spec 6bq.5b 7: «las pruebas viejas que buscan lo quitado se actualizan citando esta regla»; Revisión final
     P3). La base sigue siendo la v7.108 y las cifras son las mismas (₡47,724; +₡614 y −₡614). Lo que cambia es cómo se comparan Hoy y
     Deudas, que la v7.114 cambió a propósito:
       · Hoy (6bq.5b 2, M2): a la base se le quitan las cajitas «Ahorro de emergencia» y «Se va primero» / «Tu camino» (en este estado,
         «Cuánto del camino llevás»); la app nueva NO puede traerlas. A la nueva se le aparta la tarjeta «¿Ya pagaste?» (6bo.1), que la
         base no tiene; sus montos tienen que ser los de las filas sin pagar de «Pagos de este mes» (6bo.3 regla 5). Todo lo demás de
         Hoy, renglón por renglón, igual que la base.
       · Deudas (6bq.5b 1, M1): «Tus deudas» es la lista. En la base era el carrusel. De cada deuda se compara lo que las dos traen:
         nombre, saldo y «toca pagar el N», en el mismo orden; la nueva NO puede traer «% pagado» ni «Ver todas en lista» / «Ver de a
         una». Todo lo demás de Deudas (antes de «Tus deudas» y desde «+ Agregar una deuda»), renglón por renglón, igual que la base.
       · El porcentaje del camino (6bl.2: igual al de la base o uno menos) se lee en Progreso, donde sigue (6bq.5b 2: «las cifras
         quitadas siguen en Progreso»), y el de la base en Progreso tiene que ser el que la base decía en Hoy.
       · v7.116 · spec 6bz.2: en «Tus deudas», la deuda cuya fila de «Pagos de este mes» está ✓ con «pagado el …» dice eso mismo en vez de
         «toca pagar el N» (y la base, «toca pagar el N»); las demás, «toca pagar el N». Lo demás de cada deuda se compara igual (deudas_6bz).
     Medido el 11 nov con 138b78d0: pasa. Falla con la v7.113 (eb7fd82d: Hoy trae las dos cajitas y Deudas el carrusel), con la v7.108
     como app nueva (₡47,110) y con un mutante de la v7.114 que suma ₡1 al saldo de cada fila de «Tus deudas».
     K340 (2 dic; revision/2026-12-02-k315/INFORME.md): la v8 cambió Hoy, Deudas, Tu plata y la hoja «Pagos de este mes» con regla
     escrita (6v8.1 filas 1, 26, 31, 35 y 38; 6bq.5b; 6bo.1; 6bz.2; 6v8.36; 6v8.45; 6v8.76; 6v8.86) y la comparación de texto fallaba
     siempre ahí, así que no veía un cambio de cifra. Esas cuatro se miden ahora con v7109_pantallas.py (la medición de cifras_p5.py de
     la Revisión, con sus listas para azar18): montos y renglones contra la base, cada cambio con su regla, y las cifras nuevas calculadas
     aparte (porcentajes de Tu plata, la franja, cada fila de Deudas, «Debés en total» y el aviso). Ya no cuentan tab_today ni
     tab_debts_sin_tus_deudas; lo demás de comparar_hoy_deudas sigue. Medido el 2 dic en 809b3acb (V7109_N=0): pasa, 0 marcas. Falla con
     el saldo de Deudas +₡1 (20 marcas), con el porcentaje floor(100·m/I) (2) y con la v7.108 como app nueva (18).
  6. e124 (mínimo de ₡67,089.25 que solo paga su mínimo) pide ₡67,090 en la fila y en «Ya pagué»; el ejemplo de 6bd.3 (₡200.50
     con ₡50.50 pagado) pide ₡150. Más uno de K065: lo de este mes pagado solo con fecha futura (B1 de la Revisión K038).
  0. p0_pago_se_anota: tocar «Anotar el pago» con lo que pide la app, con lo exacto del banco, o con un monto cuyo interés y póliza
     (los que puso la hoja) suman ese monto o menos, anota el pago. Si no, la persona no puede pagar lo que se le pide. Los demás
     rechazos (pago a medias menor que la póliza) se imprimen en info_pago_no_se_anota.
     v7.116 · spec 6bu.17 y 116-Q25: un monto de menos de ₡1 (que no es el saldo exacto de una deuda de menos de ₡1) NO se anota:
     p0b_menos_de_un_colon_no_se_anota (sale con «banco» cuando lo del mes ya está pagado: lo que cobra el banco queda en ₡0.01).
  0b. nadie_queda_debiendo (la condición de Wilmer para aprobar la regla, 6 nov; hace fallar): cada mes de cada estado, quien paga
     justo lo que pide la fila en «Ya pagué» (o, después de un pago a medias y «No» a «¿Pagaste todo?», justo lo que dice «Faltan»)
     (a) le paga a esa deuda este mes por lo menos c, al céntimo, y (b) si el motor la deja en cero este mes, queda en ₡0.00. Si la
     app no deja anotar lo que pide, lo pagado no llega a c y falla. En el JSON: filas revisadas, cuántas fallan y el peor caso.
     Casos fijos (nadie_queda_debiendo_fijos): solo cuotas con céntimos (la última, ₡4,999.40), todas terminan este mes, una que
     termina con mínimo de ₡500.01 y saldo de ₡1,001 (sin pago y con ₡200.60 a medias), e124b a medias, termina_colon, e124, e124b.
  4b. arrastre_queda_en_cero (hace fallar desde la corrección de 6bh.3 en 8d6e0ab8): una deuda que el motor deja en cero este mes,
     sin pagos todavía, pagada con lo que trae «Ya pagué», queda en ₡0. Si no, sobra un saldo que vuelve el mes siguiente (la
     condición de Wilmer, 6 nov 13:14:19Z, «números inconclusos que luego se arrastren»).
  Casos fijos de 8d6e0ab8 (6bh.2 y 6bh.3), todos hacen fallar:
     c8d_termina_colon: d1 termina con lo de más; las cuotas con céntimos piden un colón; la fila de d1 pide ₡50,000, el colón sale
       de d2 (₡29,999), y pagar lo que pide deja d1 en ₡0.
     c588_banco_exacto_falta_1 y c588_banco_sin_centimos_falta_1 (texto final de 6bh.3, 588077e1): en e124, pagar ₡67,089.25 o
       ₡67,089 en la fila de ₡67,090 deja «Faltan ₡1». Las dos _b son lo mismo con el préstamo en ₡1,000,000.
     c6bh3b_* (7abce4bf, la última cuota con céntimos): «Ya pagué» acepta ₡5,073 sobre ₡5,072.38, guarda ₡0.62 en `red` (no
       interés) y deja ₡0; el historial dice ₡5,073 sin intereses; P111 («Intereses en {año}», con window.HC_INTERESES) da ₡0;
       «Deshacer» deja ₡5,072.38 exacto.
     c8d_yapague_mes_siguiente: con un pago del mes que viene, la fila pide ₡30,900; pagarlo anota ₡900 de interés y deja ₡0.
  Lo que la Revisión xhigh de la v7.109 halló y la prueba no veía (cada uno falla con 04aee1bf):
     A1 · modo corto: el pago al azar a una deuda quitada que deja el pago del mes bajo los mínimos (`serie.corto`), y
       nadie_queda_debiendo también fuera del reparto de la referencia (c y lo que debe con REF.cobro), también con pagos de antes
       este mes; casos fijos a1_corto_quitada (₡12,737.50 a medias: pide ₡12,738) y a1_corto_614 (bienvenida sin deuda y ₡613.50 con
       fecha futura: pide ₡53,616).
     M1 · m1_pregunta_sin_faltar: cada vez que sale «¿Pagaste todo?» y se contesta «No», la fila no puede quedar ✓; en la corrida,
       lo exacto del banco y después lo que trae «Ya pagué» (`serie.banco_y_resto`); caso fijo m1_banco_y_resto.
     M2 · m2_quincena_mitad1_filas y _mitad2_: con la quincena, lo de deudas de cada mitad («Sale» menos el «Sale» del mismo estado
       sin deudas) = la suma de sus filas por su día de pago, contadas como T; caso fijo m2_quincena_c_quin.
     M3 · m3_camino_red: con `red`, «Cuánto del camino llevás» = «Bajó la deuda» del historial (₡5,073).
     M5 (segunda vuelta) · M2 también con filas «Sí, era todo» y las que terminaron (cuentan lo pagado); caso fijo m5_quincena_todo.
     B4 (segunda vuelta) · b4_caja_baja_vs_historial y b4_caja_horas_vs_historial: la cajita de «Ya pagué» (lo que baja y las horas)
       = la fila de ese pago en el historial, con el redondeo; caso fijo b4_caja_red (₡1,000 sobre ₡999.40: ₡1,000 y 1 h).
     B1 · b1_tasa0_red: tarjeta al 0 % que termina con céntimos: `red`, no interés; historial «intereses ₡0»; P111 ₡0.
  Cada fila, T, «Pagaste», «Por pagar» y Tu mes contra la referencia (ref_*) hacen fallar (desde la Revisión: una pareja que falla
  no puede salir como «pasa»). Solo informativo, en `informativo` y fuera de «pasa»: el interés que trae «Ya pagué» contra la regla
  (8e.4 y la línea del spec «el interés que falta es el que trae «Ya pagué»», con la base de 6l U2 y 6bh.2; la persona puede
  cambiarlo y la app redondea al colón: N2 de la Revisión). En `medidas`, sin hacer fallar, la diferencia más grande
  de lo que se ve contra lo exacto del motor (al céntimo), en todos los meses: fila_vs_parte_exacta (filas sin pagos), T_vs_suma_exacta
  (T de Tu mes contra la suma de máx(parte exacta, lo pagado)) y queda_vs_exacto («Lo que te queda» contra te llega − lo básico −
  esa suma − el ahorro). En `serie`, cuántas veces pagar lo que pide la app abrió «¿Pagaste todo?» (con daf0c08b tendría que dar 0; ref6bh R12).
  Contra la base (V7109_BASE_HTML, por defecto la v7.108 = origin/proto/v7108): en el mismo estado y el mismo reloj, la diferencia
  más grande de cada cifra que se ve (vs_base).

Uso (desde pruebas/):
  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  python v7109test.py                         (../app/index.html)
  V7109_HTML=/ruta/index.html V7109_N=200 V7109_MESES=6 V7109_SEMILLA=7109 python v7109test.py
  V7109_K287=1 (K287 prendido, 6v8.129: antes de cada p4_saldos la referencia suma a cada deuda lo que cambió la suma de sus notas S.k287.n[].a, al céntimo;
    así p4_saldos pide saldo = pagos según ref6bh + notas de K287 de esa deuda; k287_notas cuenta las sumas). Por defecto corre con window.__k287=false
    (6v8.129 punto 7) y k287_sin_notas pide que no haya ninguna nota. V7109_K287_SIN=1 con V7109_K287=1 no suma las notas: p4_saldos tiene que fallar.
  V7109_XOTRO=0 (no contesta «¿De dónde salió esta plata?» antes de anotar la plata extra; extra_se_anota falla; K233, H1 de Revisión 2, 6v8.78 punto 2)
  V7109_ESPERA=0.8 (segundos antes de «Anotar el pago», «¿Pagaste todo?» y la plata extra; K233, 6v8.19 reglas 2 y 3; 0 no espera y falla en la v8)
  V7109_BASE_HTML=/ruta/base.html (o V7109_BASE=0 para no comparar)   V7109_SOLO=k (solo el estado k; V7109_DEPURA=1 imprime cada mes)   FONTCONFIG_FILE=$PWD/letra-angosta.conf (la otra letra)
JSON de resumen al final y assert. No comprobado en el iPhone ni en WebKit.
"""
import asyncio, copy, functools, json, math, os, random, re, shutil, socket, subprocess, sys, tempfile, threading, time
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.async_api import async_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import ref6bh as REF
import v7109_pantallas as PANT5   # K340: el punto 5 en las cuatro pantallas que la v8 cambió

REPO = os.path.abspath(os.path.join(AQUI, '..'))
_h = os.environ.get('V7109_HTML') or os.path.join(REPO, 'app', 'index.html')
HTML = os.path.join(_h, 'index.html') if os.path.isdir(_h) else os.path.abspath(_h)
_CH = '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
CHROME = os.environ.get('CHROME') or (_CH if os.path.exists(_CH) else None)
KEY = 'homecoming.v7.proto'
N = int(os.environ.get('V7109_N', '200'))
MESES = int(os.environ.get('V7109_MESES', '6'))
SEMILLA = int(os.environ.get('V7109_SEMILLA', '7109'))
BASE = os.environ.get('V7109_BASE', '1') != '0'
ESTRICTO = os.environ.get('V7109_ESTRICTO') == '1'   # ya no cambia nada: ref_* hacen fallar siempre
ERRS, TMP = [], []
ESPERA = float(os.environ.get('V7109_ESPERA', '0.8'))   # K233 · 6v8.19 reglas 2 y 3: la app no acepta el mismo botón de guardar ni «¿Pagaste todo?» antes de 700 ms


async def ev_espera(pg, js, arg=None):
    """K233 (Revisión 3, 1 dic): espera como una persona antes de «Anotar el pago», de contestar «¿Pagaste todo?» y de la plata extra; V7109_ESPERA=0 no espera (falla)"""
    await asyncio.sleep(ESPERA)
    return await pg.evaluate(js, arg)


def servir(html_bytes):
    d = tempfile.mkdtemp(prefix='v7109-'); TMP.append(d)
    app = os.path.join(REPO, 'app')
    for n in os.listdir(app):
        if n != 'index.html':
            os.symlink(os.path.join(app, n), os.path.join(d, n))
    open(os.path.join(d, 'index.html'), 'wb').write(html_bytes)

    class H(SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    s = socket.socket(); s.bind(('127.0.0.1', 0)); port = s.getsockname()[1]; s.close()
    srv = ThreadingHTTPServer(('127.0.0.1', port), functools.partial(H, directory=d))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return f'http://127.0.0.1:{port}'


def base_html():
    b = os.environ.get('V7109_BASE_HTML')
    if b:
        return open(b, 'rb').read(), b
    return subprocess.run(['git', '-C', REPO, 'show', 'origin/proto/v7108:app/index.html'], capture_output=True, check=True).stdout, 'origin/proto/v7108'


# ---------------------------------------------------------------- estados
def deuda(i, nm, tp, b, mn, due, apr=0, **k):
    d = {'id': i, 'onb': False, 'name': nm, 'type': tp, 'balance': b, 'apr': 0 if tp == 'cuotas' else apr, 'min': mn, 'due': due, 'ins': 0}
    d.update(k); return d


def pago(i, debt, date, total, **k):
    p = {'id': i, 'debt': debt, 'date': date, 'total': total, 'interest': 0, 'ins': 0}; p.update(k); return p


def estado(debts, pays, budget, **k):
    e = {'lang': 'es', 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': 'Ana', 'nameAsked': True, 'salary': 900000, 'hours': 173,
         'essentials': 400000, 'payday': 30, 'budget': budget, 'method': 'snowball', 'planDone': True, 'debts': debts,
         'fund': {'balance': 80000, 'monthly': 50000}, 'yearly': [], 'payments': pays, 'toured': True,
         'tips': {'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True}, 'pro': {'on': False, 'g': [], 'q': {'on': False, 'a': 0}}}
    e.update(k); return e


FRAC = [.5, .49, .51, .25, .75, .33, .67, .99, .01, .4, .6, .45, .55, .05, .95, .3, .7]


def cen(rng, v, p, con):
    if con and rng.random() < p:
        return round(v + (rng.choice(FRAC) if rng.random() < .6 else rng.randint(1, 99) / 100), 2)
    return float(v)


def al_azar(rng, k):
    con = k % 5 != 4
    debts = []
    for i in range(rng.randint(1, 4)):
        tp = rng.choice(['card', 'card', 'loan', 'cuotas', 'cuotas'])
        due = rng.randint(1, 28) if rng.random() < .9 else rng.randint(29, 31)
        if tp == 'card':
            bal = cen(rng, rng.randint(20000, 900000), .6, con)
            d = deuda(f'd{i+1}', f'Tarjeta {i+1}', 'card', bal, cen(rng, rng.randint(5000, max(6000, int(bal * .08))), .55, con), due, rng.choice([36, 42, 48, 51.51, 30.11, 24]))
        elif tp == 'loan':
            ins = cen(rng, rng.randint(1500, 25000), .7, con) if rng.random() < .55 else 0
            q = cen(rng, rng.randint(15000, 300000), .7, con)
            d = deuda(f'd{i+1}', f'Préstamo {i+1}', 'loan', cen(rng, rng.randint(200000, 12000000), .75, con), round(q + ins, 2), due, rng.choice([8.5, 12, 15, 18, 24]), ins=ins)
        else:
            q = cen(rng, rng.randint(3000, 60000), .5, con); n = rng.randint(1, 18)
            d = deuda(f'd{i+1}', f'Cuotas {i+1}', 'cuotas', round(q * n, 2), q, due, n=n)
        debts.append(d)
    mins = sum(math.ceil(d['min'] - 1e-9) for d in debts)
    budget = mins + rng.choice([0, 0, rng.randint(1, 30) * 1000, rng.randint(1, 9999), rng.randint(1, 120) * 1000])
    if con and rng.random() < .3:
        budget = round(budget + rng.choice([.5, .4, .6, .25, .75]), 2)
    pro = rng.random() < .35
    ym0 = rng.choice(['2026-10', '2026-11', '2027-01', '2026-12'])
    st = estado(debts, [], budget, lang='en' if rng.random() < .25 else 'es',
                salary=rng.choice([450000, 900000, 1250000] + ([652317.48, 1250000.5] if con else [])),
                essentials=rng.choice([200000, 300000, 400000] + ([350000.75] if con else [])) if rng.random() < .93 else 0,
                payday=rng.choice([1, 15, 28, 30, 31]), method=rng.choice(['snowball', 'avalanche']),
                fund={'balance': rng.choice([0, 80000]), 'monthly': rng.choice([0, 12500, 25000] + ([33333.33] if con else []))},
                pro={'on': pro, 'g': [], 'q': {'on': pro and rng.random() < .6, 'a': rng.choice([300000, 400000] + ([225000.5] if con else []))}})
    # un pago del mes anterior a veces (no cuenta este mes)
    y, m = int(ym0[:4]), int(ym0[5:7])
    prev = f'{y}-{m-1:02d}' if m > 1 else f'{y-1}-12'
    for d in debts:
        if rng.random() < .15:
            st['payments'].append(pago(f'pv{d["id"]}', d['id'], f'{prev}-{rng.randint(1, 28):02d}', math.ceil(d['min'])))
    return st, ym0, con


def mes_mas(ym, k):
    y, m = int(ym[:4]), int(ym[5:7]) + k
    y += (m - 1) // 12; m = (m - 1) % 12 + 1
    return f'{y}-{m:02d}'


def ultimo(ym):
    y, m = int(ym[:4]), int(ym[5:7])
    import calendar
    return calendar.monthrange(y, m)[1]


# ---------------------------------------------------------------- casos fijos (6bh.4 puntos 5 y 6)
def fijos():
    import v7104igual as V   # el generador de la Revisión 2 de la v7.104; azar18 es su estado 18 con la semilla 7104
    rng = random.Random(7104)
    for i in range(19):
        dia = V.DIAS[i % len(V.DIAS)]; con = (i % 4) != 3
        st = V.azar(rng, dia, con)
    az18 = (st, dia)
    tar = lambda: deuda('t', 'Tarjeta', 'card', 300000, 25000, 15, 42)
    spec = estado([tar(), deuda('a', 'Celular', 'cuotas', 1000, 100.50, 5, n=10), deuda('b', 'Tele', 'cuotas', 2000, 200.50, 10, n=10)],
                  [pago('p1', 'a', '2026-10-05', 100.50), pago('p2', 'b', '2026-10-06', 50.50)], 25302)
    # e124 de la Revisión K038 (estado sintético): préstamo con cuota de ₡67,089.25 (con póliza ₡11,408.45) sin pagar este mes
    e124 = estado([deuda('d1', 'Préstamo 1', 'loan', 11418665.55, 67089.25, 31, 24, ins=11408.45),
                   deuda('d2', 'Tarjeta 2', 'card', 1440399, 52995.5, 13, 48), deuda('d3', 'Tarjeta 3', 'card', 466220.5, 5682, 1, 51.51)],
                  [pago('t8zm27v', 'd2', '2026-10-11', 52996, interest=52996)], 139766.75, salary=380000, payday=31,
                  fund={'balance': 0, 'monthly': 25000}, pro={'on': False, 'g': [], 'q': {'on': True, 'a': 225000.5}})
    # K065 / B1 de la Revisión K038: lo único pagado este mes tiene fecha futura (llegó de otro teléfono)
    fut = estado([tar(), deuda('a', 'Celular', 'cuotas', 6140, 614, 20, n=10)], [pago('p1', 't', '2026-10-30', 10000)], 25614)
    fut['debts'][0]['balance'] = 290000
    # 6bh.3 (8d6e0ab8): la deuda que termina este mes no presta el colón. d1 termina con lo de más (₡45,000, la de más lo de más);
    # las cuotas de ₡19,695.67 y ₡49,149.32 piden un colón más que su parte hacia abajo; el colón sale de d2, que no termina.
    term = estado([deuda('d1', 'Tarjeta 1', 'card', 50000, 5000, 20, 0), deuda('d2', 'Tarjeta 2', 'card', 500000, 10000, 20, 0),
                   deuda('d3', 'Cuotas 3', 'cuotas', 59087.01, 19695.67, 20, n=3), deuda('d4', 'Cuotas 4', 'cuotas', 245746.60, 49149.32, 20, n=5)],
                  [], 148845.37)
    # 6bh.2 (8d6e0ab8): «Ya pagué» con un pago del mes que viene (llegó de otro teléfono; el saldo ya bajó de ₡41,000 a ₡30,000)
    sig = estado([deuda('t', 'Tarjeta', 'card', 30000, 5000, 15, 36)], [pago('p1', 't', '2026-11-05', 11000)], 60000)
    e124b = copy.deepcopy(e124); e124b['debts'][0]['balance'] = 1000000
    # nadie_queda_debiendo: solo compras a cuotas con céntimos (nadie da el colón; d3 es la última cuota, ₡4,999.40)
    cuo = estado([deuda('c1', 'Cuotas 1', 'cuotas', 30001.20, 10000.40, 20, n=3), deuda('c2', 'Cuotas 2', 'cuotas', 37503.75, 7500.75, 20, n=5),
                  deuda('c3', 'Cuotas 3', 'cuotas', 4999.40, 4999.40, 20, n=1)], [], 22502)
    # todas terminan este mes (sin interés: lo que debe es el saldo)
    tod = estado([deuda('t1', 'Tarjeta 1', 'card', 20000.30, 5000, 20, 0), deuda('t2', 'Tarjeta 2', 'card', 10000.40, 3000.25, 20, 0),
                  deuda('t3', 'Cuotas 3', 'cuotas', 2500.60, 2500.60, 20, n=1)], [], 35000)
    # termina con lo de más, mínimo con céntimos (u = ₡0.99) y saldo sin céntimos: «Faltan» al pie de la letra pide ₡1,000 de ₡1,001
    tu = estado([deuda('t', 'Tarjeta', 'card', 1001, 500.01, 20, 0), deuda('g', 'Tarjeta grande', 'card', 400000, 20000, 20, 0)], [], 21501)
    # 6bh.3 b (7abce4bf): la última cuota con céntimos (₡5,072.38) y una tarjeta sin pagos
    red = estado([deuda('q', 'Celular', 'cuotas', 5072.38, 5072.38, 20, n=1), deuda('k', 'Tarjeta', 'card', 200000, 10000, 20, 36)], [], 21073)
    def base(debts, budget, payments=(), **k):
        return estado(debts, list(payments), budget, **{'fund': {'balance': 0, 'monthly': 0}, **k})
    # A1 · modo corto, estado 1 de la Revisión (c_short2): un pago de ₡30,000 a una deuda quitada deja el pago del mes bajo el mínimo
    short2 = base(budget=40000, debts=[deuda('A', 'Tarjeta A', 'card', 300000, 25475, 20, 0)],
                  payments=[pago('b1', 'B', '2026-10-03', 30000, name='Tarjeta B')])
    # A1 · estado 2 de la Revisión (c_d51_pay): bienvenida sin deuda y ₡613.50 con fecha futura en una cuota de ₡54,229
    d51 = estado([deuda('d1', 'loan 1', 'loan', 189347.4, 256603.49, 7, 18, ins=13583), deuda('d2', 'cuotas 2', 'cuotas', 541676.5, 54229, 19, n=10),
                  deuda('d3', 'card 3', 'card', 3677.02, 750, 21, 42)],
                 [pago('fu510', 'd2', '2026-10-19', 613.5), pago('pre51_0', 'onb0', '2026-10-01', 40977.75, pre=1, name='Todas mis deudas')], 261750.4,
                 salary=450000, essentials=350000.75, payday=15, fund={'balance': 80000, 'monthly': 12500},
                 pro={'on': False, 'g': [], 'q': {'on': False, 'a': 225000.5}})
    # M1 (c_ask) y M2 (c_quin): el préstamo de ₡67,089.25 con póliza que lleva lo de más
    L = lambda: deuda('L', 'Préstamo', 'loan', 1000000, 67089.25, 5, 24, ins=11408.45)
    ask = base(budget=120000, debts=[L(), deuda('C', 'Tarjeta', 'card', 3000000, 15000, 20, 36)])
    quin = base(budget=100000, debts=[L(), deuda('C', 'Tarjeta', 'card', 300000, 15000, 20, 36)], pro={'on': True, 'g': [], 'q': {'on': True, 'a': 400000}})
    # B1 (c_cero): tarjeta al 0 % que termina con céntimos
    cero = base(budget=20000, debts=[deuda('z', 'Tarjeta tasa 0', 'card', 700.4, 500, 20, 0), deuda('k', 'Tarjeta', 'card', 300000, 15000, 25, 36)])
    # M5 (c_quin_all2 de la segunda vuelta): ₡80,000 a L con «Sí, era todo», quincena prendida
    all2 = base(budget=120000, debts=[L(), deuda('C', 'Tarjeta', 'card', 3000000, 15000, 20, 36)], pro={'on': True, 'g': [], 'q': {'on': True, 'a': 400000}})
    # B4 (c_horas): última cuota de ₡999.40, ₡1,000 la hora
    hor = base(budget=11000, debts=[deuda('q', 'Celular', 'cuotas', 999.4, 999.4, 20, n=1), deuda('k', 'Tarjeta', 'card', 200000, 10000, 25, 0)],
               payments=[pago('p0', 'k', '2026-09-05', 7000)], salary=173000, essentials=50000)
    return {'m5_all2': (all2, '2026-10-06'), 'b4_horas': (hor, '2026-10-10'), 'a1_short2': (short2, '2026-10-05'), 'a1_d51': (d51, '2026-10-01'), 'm1_ask': (ask, '2026-10-06'), 'm2_quin': (quin, '2026-10-06'),
            'b1_cero': (cero, '2026-10-10'), 'cuota_red': (red, '2026-10-10'), 'nq_solo_cuotas': (cuo, '2026-10-10'), 'nq_todas_terminan': (tod, '2026-10-10'), 'nq_termina_u': (tu, '2026-10-10'),
            'nq_termina_u_parcial': (copy.deepcopy(tu), '2026-10-10'), 'nq_e124b_parcial': (copy.deepcopy(e124b), '2026-10-24'),
            'e124b': (e124b, '2026-10-24'), 'azar18': az18, 'spec6bd3': (spec, '2026-10-28'), 'e124': (e124, '2026-10-24'), 'futuro_solo': (fut, '2026-10-28'),
            'termina_colon': (term, '2026-10-10'), 'yapague_mes_siguiente': (sig, '2026-10-28')}


# ---------------------------------------------------------------- lo que se lee en la página
SEMBRAR = "(()=>{let s=7109;Math.random=()=>{s=(s*1103515245+12345)%2147483648;return s/2147483648;};})()"
# Math.random fijo, pero con otra semilla en cada carga: si no, uid() repite los ids de los pagos de un mes a otro
SEMBRAR_N = "(s0)=>{let s=s0%2147483647+1;Math.random=()=>{s=(s*1103515245+12345)%2147483648;return s/2147483648;};}"
_CARGAS = [0]
CARGAR = r"""([key,json])=>{try{closeSheet(true)}catch(e){};localStorage.clear();localStorage.setItem(key,json);load();tab='today';render(true);return 1;}"""
GUARDADO = "k=>localStorage.getItem(k)"

LEER = r"""()=>{
 const N=s=>(s||'').replace(/[   ]/g,' ').replace(/[ \t]+/g,' ').replace(/\n+/g,'\n').trim();
 const cerrar=()=>{try{closeSheet(true)}catch(e){}};
 const hoja=()=>{const s=document.getElementById('sheet');return sheetOpen()&&s?N(s.innerText):null;};
 const L=I18N[S.lang]||I18N.es;
 const o={tabs:{},lab:{paid:L.yv_row_paid,toPay:L.mp_to_pay,done:L.mn_o_debts_done,debts:L.mn_o_debts,pa:L.pa_paid,short:L.mn_short,left:L.mn_left_eb}};
 for(const tb of ['today','debts','savings','progress']){cerrar();tab=tb;render(true);o.tabs[tb]=N(document.getElementById('view').innerText);}
 cerrar();tab='savings';render(true);
 o.tm=[...document.querySelectorAll('#payOrder .row-btn')].map(b=>{const nm=b.querySelector('.name'),sm=nm&&nm.querySelector('small');
   const lab=N([...(nm?nm.childNodes:[])].filter(n=>!(n.nodeType===1&&n.tagName==='SMALL')).map(n=>n.textContent).join(''));
   return {lab,sm:sm?N(sm.innerText):'',amt:N((b.querySelector('.amt')||{}).innerText),ok:b.classList.contains('ok')};});
 const tot=document.querySelector('#mnTot');o.tot=tot?{lab:N(tot.querySelector('.name').innerText),amt:N(tot.querySelector('.amt').innerText)}:null;
 const mc=document.querySelector('#moneyCard');o.top=mc?{eb:N((mc.querySelector('.eyebrow')||{}).innerText),big:mc.querySelector('.big')?N(mc.querySelector('.big').innerText):null}:null;
 const dy=document.querySelector('#mnDay .num');o.day=dy?N(dy.innerText):null;
 const q=document.querySelector('#pfQNow .num');o.quin=q?N(q.innerText):null;o.quinEb=q?N(document.querySelector('#pfQNow .eyebrow').innerText):null;
 cerrar();tab='today';render(true);
 const fc=document.querySelector('#view .focus-card');
 o.hoy={big:fc&&fc.querySelector('.big')?N(fc.querySelector('.big').innerText):null,
   pay:(b=>b?{id:b.getAttribute('data-id'),a:b.getAttribute('data-amount')}:null)(fc&&fc.querySelector('[data-action=pay]'))};
 o.until=(e=>e?N(e.innerText):null)(document.querySelector('#untilCard .num'));
 cerrar();try{shMonth();}catch(e){o.monthErr=e.message;}
 if(sheetOpen()&&document.getElementById('mpHero')){const h=document.getElementById('mpHero');
   o.month={lab:N((h.querySelector('.mx-lab')||{}).innerText),big:N((h.querySelector('.big')||{}).innerText),hint:N((h.querySelector('.hint')||{}).innerText),
     rows:[...document.querySelectorAll('#payList .mp-row')].map(r=>({id:r.getAttribute('data-id'),done:r.classList.contains('done'),amt:N(r.querySelector('.mp-r .amt').innerText),sm:N(r.querySelector('.mp-r small').innerText),txt:N(r.innerText)})), /* v7.116 · 6bz.2: txt, la fila entera (trae «pagado el …» si está pagada) */
     pay:(b=>b?{id:b.getAttribute('data-id'),a:b.getAttribute('data-amount')}:null)(document.getElementById('mpPay')),text:hoja()};
   const b=document.getElementById('mpPay');if(b){b.click();const f=document.getElementById('pTotal');o.yapague=f?{id:b.getAttribute('data-id'),v:f.value}:null;}}
 cerrar();try{shPerDay();o.perday=hoja();}catch(e){o.perday=null;}
 o.qsheet=null;if(o.quin!=null){cerrar();try{shQuin();o.qsheet=hoja();}catch(e){}}
 o.hist={};const ym=localISO().slice(0,7);
 for(const d of S.debts){const ps=S.payments.filter(p=>p.debt===d.id&&p.date.startsWith(ym));if(ps.length!==1)continue;
   cerrar();try{shHist(d.id);}catch(e){continue;}if(!sheetOpen())continue;const sh=document.getElementById('sheet');
   o.hist[d.id]={extra:!!ps[0].extra,day:+ps[0].date.slice(8,10),year:ps[0].date.slice(0,4),rows:[...sh.querySelectorAll('.row-btn')].filter(r=>r.querySelector('.amt')).map(r=>{const a=r.querySelector('.amt').cloneNode(true),s=a.querySelector('small');if(s)s.remove();const nm=r.querySelector('.name').cloneNode(true),sm=nm.querySelector('small');if(sm)sm.remove();return {fecha:N(nm.textContent),amt:N(a.textContent)};})};}
 o.texts={};for(const k of ['month','perday','qsheet'])o.texts[k]=k==='month'?(o.month||{}).text||null:o[k];
 cerrar();tab='today';render(true);
 return o;}"""

PAGAR = r"""([id,acc,f,banco])=>{try{closeSheet(true)}catch(e){};shMonth();
 const pk=document.querySelector('#payList [data-action=mp-pick][data-id="'+id+'"]');if(!pk||pk.disabled)return {skip:'fila'};pk.click();
 const b=document.getElementById('mpPay');if(!b||b.getAttribute('data-id')!==id)return {skip:'boton'};const prop=+b.getAttribute('data-amount');b.click();
 const t=document.getElementById('pTotal');if(!t)return {skip:'hoja'};const v0=t.value;let v=null;
 if(acc==='parcial')v=Math.max(1,Math.round(prop*f*100)/100);else if(acc==='mas')v=Math.round((prop+Math.max(1,prop*f))*100)/100;else if(acc==='banco')v=banco;
 if(v!=null){t.value=String(v);t.dispatchEvent(new Event('input',{bubbles:true}));}
 const pi=document.getElementById('pInt'),ps=document.getElementById('pIns');
 const yb=document.getElementById('ypB'),yh=document.getElementById('ypH');const caja={baja:yb?yb.innerText.replace(/\s+/g,' ').trim():null,horas:yh?yh.innerText.replace(/\s+/g,' ').trim():null};
 const c=document.querySelector('[data-action="pay-confirm"]');c.click();
 const pa=document.querySelectorAll('[data-action="pay-all"]');
 const sh=document.getElementById('sheet');
 return {prop,v0,v,caja,int:pi?pi.value:null,ins:ps?ps.value:null,pregunta:pa.length>0,abierta:sheetOpen(),txt:sheetOpen()&&sh&&!pa.length?sh.innerText.replace(/\s+/g,' ').slice(0,240):null};}"""

TODO = r"""(si)=>{const pa=document.querySelectorAll('[data-action="pay-all"]');if(!pa.length)return 0;(si?pa[0]:pa[1]).click();return 1;}"""

EXTRA = r"""([f,otro])=>{try{closeSheet(true)}catch(e){};if(!S.debts.some(d=>d.balance>.005))return null;shExtra();const x=document.getElementById('xAmt');if(!x)return null;
 const d=S.debts.find(z=>z.id===document.getElementById('xDebt').value);const b=d?d.balance:0;const v=Math.max(1,Math.round(b*f*100)/100);const n0=S.payments.filter(p=>p.extra).length;
 x.value=String(v);x.dispatchEvent(new Event('input',{bubbles:true}));
 if(otro){const o=document.querySelector('#xFromSeg [data-v=otro]');if(o)o.click();}
 const bt=document.getElementById('xBtn');if(bt&&!bt.disabled)bt.click();try{closeSheet(true)}catch(e){};return {v,b,n0,n1:S.payments.filter(p=>p.extra).length};}"""
# K233 (Revisión 2, 1 dic, H1; 6v8.78 punto 2): en la v8 la hoja pregunta «¿De dónde salió esta plata?» y sin contestar no guarda. La prueba toca
# «De otro lado» (el monto entero, como antes). V7109_XOTRO=0 no la toca: extra_se_anota tiene que fallar.
XOTRO = os.environ.get('V7109_XOTRO', '1') != '0'
# K233 (2 dic): el modelo de saldos de esta prueba (ref6bh, p4_saldos) no sabe de 6v8.129 (K287: el día 1 se suma al saldo el interés que el pago no cubrió).
# Por defecto corre con window.__k287=false (6v8.129 punto 7, «solo pruebas»); con V7109_K287=1, p4_saldos pide los saldos con las notas de K287 sumadas (sumar_notas).
# V7109_K287=1 lo deja prendido: p4_saldos falla (N=10: 73 de 346 sin contestar la plata extra; N=40: 108).
K287 = os.environ.get('V7109_K287', '0') == '1'
K287_SIN = os.environ.get('V7109_K287_SIN') == '1'   # control: K287 prendido sin sumar las notas a la referencia


def notas287(S):
    """Suma de las notas de K287 por deuda (6v8.129: cada nota es lo que la app sumó al saldo el día 1)."""
    n = {}
    for x in ((S.get('k287') or {}).get('n') or []):
        n[x['d']] = n.get(x['d'], 0.0) + float(x.get('a') or 0)
    return n


def sumar_notas(refbal, visto, S, P, ej, serie):
    """Lo que cambió la suma de notas de cada deuda desde la última lectura entra a la referencia, al céntimo."""
    N = notas287(S)
    if not K287:
        P.cumple('k287_sin_notas', not N, sum(N.values()), ej); return
    for i in refbal:
        dlt = REF.cents(N.get(i, 0.0) - visto.get(i, 0.0))
        if abs(dlt) >= .005:
            serie['k287_notas'] += 1; serie['k287_monto'] = REF.cents(serie['k287_monto'] + dlt)
            if not K287_SIN:
                refbal[i] = REF.cents(max(0.0, refbal[i] + dlt))
        visto[i] = N.get(i, 0.0)


# ---------------------------------------------------------------- números de lo que se ve
_MON = re.compile(r'([−-]?)\s*₡\s?([\d,]+(?:\.\d+)?)')


def mon(s):
    """El primer monto con ₡ del texto, con signo; None si no hay."""
    if s is None: return None
    m = _MON.search(s)
    if not m: return None
    v = float(m.group(2).replace(',', ''))
    return -v if m.group(1) else v


def mons(s):
    return [(-1 if g[0] else 1) * float(g[1].replace(',', '')) for g in _MON.findall(s or '')]


def hoja_mes(V):
    """«Pagaste» y «Por pagar» de la hoja, por sus rótulos."""
    M = V.get('month')
    if not M: return None, None
    lab, pa = V['lab']['toPay'], V['lab']['pa']
    big = mon(M['big']); hint = mon(M['hint'])
    if M['lab'] == lab:
        return (hint if hint is not None else 0), big
    if M['lab'] == pa:
        return big, (hint if hint is not None else 0)
    return None, None


def tus_deudas(V):
    """Las filas «Tus deudas» de Tu mes: lista de (tipo, monto)."""
    L = V['lab']
    rs = [r for r in V['tm'] if r['lab'] == L['debts']]
    out = []
    for r in rs:
        a = mon(r['amt']); a = -a if a is not None and a < 0 else a
        if len(rs) == 2:
            out.append(('pagado' if r['sm'] == L['paid'] else 'por_pagar' if r['sm'] == L['toPay'] else '?' + r['sm'], a))
        else:
            out.append(('pagadas' if r['sm'] == L['done'] else 'una', a))
    return out


def cifras(V):
    """Cada cifra que se ve, con un nombre, para comparar contra la base."""
    C = {}
    td = dict(tus_deudas(V))
    for k, v in td.items(): C['tumes_' + k] = v
    pg, pp = hoja_mes(V)
    C['hoja_pagaste'] = pg; C['hoja_porpagar'] = pp
    for r in (V.get('month') or {}).get('rows', []):
        C['fila_' + r['id']] = mon(r['amt'])
    C['hoy'] = mon((V['hoy'] or {}).get('big')); C['hoy_yapague'] = float(V['hoy']['pay']['a']) if V['hoy'].get('pay') else None
    C['queda_arriba'] = mon((V.get('top') or {}).get('big')); C['queda_tumes'] = mon((V.get('tot') or {}).get('amt')); C['queda_hoy'] = mon(V.get('until'))
    C['pordia'] = mon(V.get('day')); C['quincena'] = mon(V.get('quin'))
    return C


MED = {}
NQC = {}
INFO = None   # Par de lo que solo se imprime (se crea abajo)


def medir(nom, dif, ej):
    """Solo mide (no hace fallar): la diferencia más grande de una cifra contra lo exacto, con su ejemplo."""
    e = MED.setdefault(nom, {'n': 0, 'max': 0.0, 'ej': None})
    e['n'] += 1
    if dif > e['max'] + 1e-9:
        e['max'] = round(dif, 2); e['ej'] = ej


class Par:
    def __init__(self):
        self.d = {}

    def ver(self, nom, a, b, ej, tol=0.0):
        """a y b tienen que ser iguales (con tolerancia tol); guarda cuántas veces no y la diferencia más grande en colones."""
        e = self.d.setdefault(nom, {'n': 0, 'fallan': 0, 'max_dif': 0.0, 'ej': None})
        e['n'] += 1
        if a is None or b is None:
            if a is None and b is None: return True
            e['fallan'] += 1
            if e['ej'] is None: e['ej'] = {**ej, 'app': a, 'otra': b}
            return False
        dif = abs(a - b)
        if dif > e['max_dif'] + 1e-9 and dif > tol + 1e-6:
            e['ej_max'] = {**ej, 'app': a, 'otra': b}
        e['max_dif'] = round(max(e['max_dif'], dif), 2)
        if dif > tol + 1e-6:
            e['fallan'] += 1
            if e['ej'] is None: e['ej'] = {**ej, 'app': a, 'otra': b}
            return False
        return True

    def cumple(self, nom, ok, dif, ej):
        e = self.d.setdefault(nom, {'n': 0, 'fallan': 0, 'max_dif': 0.0, 'ej': None})
        e['n'] += 1
        if not ok and dif > e['max_dif'] + 1e-9:
            e['ej_max'] = ej
        e['max_dif'] = round(max(e['max_dif'], dif), 2)
        if not ok:
            e['fallan'] += 1
            if e['ej'] is None: e['ej'] = ej
            elif len(e.setdefault('otros', [])) < 5: e['otros'].append(ej)
        return ok


INFO = Par()


def revisar(P, V, S, hoy, ej, rf):
    """Puntos 1, 2 y 3 en una lectura. rf: la referencia del mismo estado."""
    L = V['lab']
    M = V.get('month')
    pg, pp = hoja_mes(V)
    td = tus_deudas(V)
    live = any(d['balance'] > 0.005 for d in S['debts'])
    rows = M['rows'] if M else []
    fil = {f['id']: f for f in rf['filas']}
    # --- 1
    if rf['modelo']:
        for r in rows:
            f = fil.get(r['id'])
            if not f or f['estado'] in ('todo', 'fin', 'quitada'): continue
            pend = up_need = REF.up(f['c'] - f['p'])
            if r['done']:
                P.cumple('p1_ok_banco', f['p'] >= f['c'] - 0.005, max(0.0, f['c'] - f['p']), {**ej, 'deuda': r['id'], 'c': f['c'], 'pagado': f['p'], 'fila': r['amt']})
            else:
                a = mon(r['amt'])
                P.cumple('p1_falta_banco', a is not None and a >= up_need, max(0.0, up_need - (a or 0)), {**ej, 'deuda': r['id'], 'c': f['c'], 'pagado': f['p'], 'pide': a, 'falta_banco': up_need})
    # --- 2
    if M and live:
        if len(td) == 2:
            P.ver('p2_tumes_pagado_vs_hoja', td[0][1], pg, ej); P.ver('p2_tumes_porpagar_vs_hoja', td[1][1], pp, ej)
        elif len(td) == 1 and td[0][0] == 'pagadas':
            P.ver('p2_tumes_pagadas_vs_hoja', td[0][1], pg, ej); P.ver('p2_tumes_pagadas_hoja_cero', 0, pp, ej)
        elif len(td) == 1:
            P.ver('p2_tumes_una_vs_hoja_porpagar', td[0][1], pp, ej); P.ver('p2_tumes_una_hoja_pagaste_cero', 0, pg, ej)
        pend = [r for r in rows if not r['done']]
        for r in pend:
            if mon(r['sm']) is not None:
                P.ver('p2_faltan_fila', mon(r['sm']), mon(r['amt']), {**ej, 'deuda': r['id']})
        if pend and V['hoy'].get('pay'):
            P.ver('p2_hoy_fila', mon(V['hoy']['big']), mon(pend[0]['amt']), ej)
            P.ver('p2_hoy_yapague_fila', float(V['hoy']['pay']['a']), mon(pend[0]['amt']), ej)
            P.cumple('p2_hoy_deuda_fila', V['hoy']['pay']['id'] == pend[0]['id'], 0, {**ej, 'hoy': V['hoy']['pay']['id'], 'fila': pend[0]['id']})
        if pend and V.get('yapague'):
            v = V['yapague']['v'].replace(',', '')
            P.ver('p2_yapague_fila', float(v) if v else None, mon(pend[0]['amt']), ej)
    if V.get('top') and V['top'].get('big') is not None and V.get('tot'):
        sg = -1 if V['top']['eb'] == L['short'] else 1
        sg2 = -1 if V['tot']['lab'] == L['short'] else 1
        P.ver('p2_queda_arriba_tumes', sg * mon(V['top']['big']), sg2 * mon(V['tot']['amt']), ej)
        if V.get('until') is not None:
            P.ver('p2_queda_arriba_hoy', abs(mon(V['top']['big'])), abs(mon(V['until'])), ej)
        if V.get('perday'):
            m = [abs(x) for x in mons(V['perday'])]
            P.cumple('p2_queda_hoja_pordia', abs(mon(V['top']['big'])) in m, 0, {**ej, 'arriba': V['top']['big'], 'hoja': V['perday']})
    if V.get('day') is not None and V.get('perday'):
        P.ver('p2_pordia_cajita_hoja', mon(V['day']), (mons(V['perday']) or [None])[0], ej)
    if V.get('quin') is not None:
        qs = V.get('qsheet') or ''
        # la quincena de hoy: su «Queda» en la hoja (la primera mitad o la segunda, según el rótulo de la cajita)
        m = mons(qs)
        # la cajita es el «Queda» de la quincena de hoy en la hoja; en la segunda quincena puede ser lo que queda de las dos juntas
        # (lo que faltó en la primera se arrastra): se acepta cualquiera de las dos lecturas
        qd = [x for x in m if x is not None]
        posibles = set(qd) | ({qd[2] + qd[5]} if len(qd) >= 6 else set())
        P.cumple('p2_quincena_cajita_hoja', mon(V['quin']) in posibles, 0, {**ej, 'cajita': V['quin'], 'hoja': qs[:300]})
    for did, h in (V.get('hist') or {}).items():
        if h['extra'] or not h['rows']: continue
        r = next((r for r in rows if r['id'] == did), None)
        # la fila del historial con la fecha de ese pago (el día y el año en el texto de la fecha; la fecha va en letras)
        hr = [x for x in h['rows'] if re.search(r'(?<!\d)%d(?!\d)' % h['day'], x['fecha']) and h['year'] in x['fecha']]
        att = any(p.get('pre') and p.get('to') == did and p['date'][:7] == hoy[:7] for p in S['payments'])   # «¿A qué deuda fue?» suma a la fila
        # otro pago de esa deuda con el mismo día y el mismo año en otro mes (la fecha va en letras): no se sabe cuál es la fila
        att = att or any(p['debt'] == did and p['date'][:7] != hoy[:7] and int(p['date'][8:10]) == h['day'] and p['date'][:4] == h['year'] for p in S['payments'])
        if r and r['done'] and len(hr) >= 1 and not att:
            P.ver('p2_historial_fila', mon(hr[0]['amt']), mon(r['amt']), {**ej, 'deuda': did, 'hist': hr[0]})
    # --- 3
    if V.get('tot') and V['tm']:
        inc = mon(V['tm'][0]['amt'])
        sal = sum(-mon(r['amt']) for r in V['tm'][1:] if mon(r['amt']) is not None and mon(r['amt']) < 0)
        sg2 = -1 if V['tot']['lab'] == L['short'] else 1
        P.ver('p3_tellega_menos_filas', inc - sal, sg2 * mon(V['tot']['amt']), ej)
    if M and live and td:
        T = sum(a for _, a in td)
        P.ver('p3_hoja_suma_T', (pg or 0) + (pp or 0), T, ej)
        P.ver('p3_porpagar_suma_filas', sum(mon(r['amt']) for r in rows if not r['done']), pp, ej)
    # --- medidas (se imprimen): lo que se ve contra lo exacto del motor, al céntimo
    if rf['modelo'] and M and live:
        for r in rows:
            f = fil.get(r['id'])
            if f and f['estado'] == 'pendiente' and f['p'] == 0 and not r['done'] and mon(r['amt']) is not None:
                medir('fila_vs_parte_exacta', abs(mon(r['amt']) - f['a']), {**ej, 'deuda': r['id'], 'fila': mon(r['amt']), 'exacta': f['a'], 'c': f['c'], 'lo_de_mas': f['x']})
        Tx = sum(max(f['a'], f['p']) if f['estado'] in ('pendiente', 'pagada') else f['p'] for f in rf['filas'])
        if td:
            medir('T_vs_suma_exacta', abs(sum(a for _, a in td) - Tx), {**ej, 'T': sum(a for _, a in td), 'exacta': round(Tx, 2)})
        if V.get('tot'):
            sg2 = -1 if V['tot']['lab'] == L['short'] else 1
            qx = (S.get('salary') or 0) - (S.get('essentials') or 0) - Tx - ((S.get('fund') or {}).get('monthly') or 0)
            medir('queda_vs_exacto', abs(sg2 * mon(V['tot']['amt']) - qx), {**ej, 'queda': sg2 * mon(V['tot']['amt']), 'exacto': round(qx, 2)})
    # --- contra la referencia (se imprime)
    if rf['modelo'] and M:
        for r in rows:
            f = fil.get(r['id'])
            P.ver('ref_fila_monto', mon(r['amt']), f['muestra'] if f else None, {**ej, 'deuda': r['id'], 'ref': f})
            if f: P.cumple('ref_fila_estado', r['done'] == f['ok'], 0, {**ej, 'deuda': r['id'], 'app_ok': r['done'], 'ref': f})
        P.cumple('ref_mismas_filas', sorted(r['id'] for r in rows) == sorted(fil), 0, {**ej, 'app': [r['id'] for r in rows], 'ref': list(fil)})
        P.ver('ref_hoja_pagaste', pg, rf['pagaste'], ej); P.ver('ref_hoja_porpagar', pp, rf['por_pagar'], ej)
        if td and live: P.ver('ref_T', sum(a for _, a in td), rf['T'], ej)   # sin deudas con saldo, Tu mes cuenta desde el día de pago (6l R)
        tm = REF.tu_mes(S, hoy, rf)
        if tm['deudas'] is not None:
            P.cumple('ref_tumes_filas', [round(a) for _, a in td] == [a for _, a in tm['deudas']], 0, {**ej, 'app': td, 'ref': tm['deudas']})
        if V.get('tot'):
            sg2 = -1 if V['tot']['lab'] == L['short'] else 1
            P.ver('ref_queda', sg2 * mon(V['tot']['amt']), tm['queda'], ej)


# ---------------------------------------------------------------- la corrida
async def abrir(br, url, nm, st, dia):
    ctx = await br.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica',
                               reduced_motion='reduce', locale='es-CR')
    await ctx.add_init_script(SEMBRAR)
    if not K287:
        await ctx.add_init_script('window.__k287=false')
    pg = await ctx.new_page()
    pg.on('pageerror', lambda e, nm=nm: ERRS.append((nm, 'pageerror: ' + str(e)[:200])))
    pg.on('console', lambda m, nm=nm: ERRS.append((nm, 'console: ' + m.text[:200])) if m.type == 'error' and '404' not in m.text and 'favicon' not in m.text else None)
    await pg.clock.set_fixed_time(dia + 'T10:00:00-06:00')
    await pg.goto(url + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>localStorage.setItem(k,v)", [KEY, json.dumps(st)])
    await pg.goto(url + '/index.html')
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await pg.wait_for_timeout(500)
    return pg


async def cargar_leer(pg, st, dia, semilla=None):
    """Carga el estado con el reloj del día y lee. La misma semilla en la nueva y en la base, otra en cada carga."""
    if semilla is None:
        _CARGAS[0] += 1; semilla = 7109 * 1000 + _CARGAS[0]
    await pg.clock.set_fixed_time(dia + 'T10:00:00-06:00')
    await pg.evaluate(SEMBRAR_N, semilla)
    await pg.evaluate(CARGAR, [KEY, json.dumps(st, ensure_ascii=False)])
    await pg.evaluate(SEMBRAR_N, semilla + 500000)
    return await pg.evaluate(LEER)


def comparar_base(B, V, Vb, ej):
    a, b = cifras(V), cifras(Vb)
    for k in set(a) | set(b):
        e = B.setdefault(k, {'n': 0, 'cambian': 0, 'max_dif': 0.0, 'ej': None})
        e['n'] += 1
        x, y = a.get(k), b.get(k)
        if x == y: continue
        e['cambian'] += 1
        if x is not None and y is not None:
            if abs(x - y) > e['max_dif']:
                e['max_dif'] = round(abs(x - y), 2); e['ej'] = {**ej, 'nueva': x, 'base': y}
        elif e['ej'] is None:
            e['ej'] = {**ej, 'nueva': x, 'base': y}


def aplicar_nuevos(refbal, antes, despues, P, ej):
    """Saldos de la referencia: cada pago nuevo (por id) baja el saldo de su deuda (F1, 6y.2)."""
    viejos = {p['id'] for p in antes['payments']}
    for p in despues['payments']:
        if p['id'] in viejos or p['debt'] not in refbal: continue
        refbal[p['debt']] = REF.saldo_tras_pago(refbal[p['debt']], p)


FILA = r"""(id)=>{try{closeSheet(true)}catch(e){};shMonth();const r=document.querySelector('#payList .mp-row[data-id="'+id+'"]');
 const o=r?{done:r.classList.contains('done'),amt:r.querySelector('.mp-r .amt').innerText.trim(),sm:r.querySelector('.mp-r small').innerText.trim()}:null;
 try{closeSheet(true)}catch(e){};return o;}"""


HIST = r"""(id)=>{try{closeSheet(true)}catch(e){};shHist(id);const sh=document.getElementById('sheet');
 const o=[...sh.querySelectorAll('.row-btn')].filter(r=>r.querySelector('.amt')).map(r=>r.innerText.replace(/\s+/g,' ').trim());try{closeSheet(true)}catch(e){};return o;}"""


def horas(t):
    m = re.findall(r'(\d[\d,]*)\s*h\b', t or '')
    return float(m[-1].replace(',', '')) if m else None


async def ver_caja(pg, P, R, did, Sy, dia, ej):
    """B4 (Revisión, segunda vuelta; 6bh.3 b f27d7026): lo que baja la deuda y las horas en la cajita de «Ya pagué» = lo que el
    historial muestra de ese pago, con el redondeo. Solo si es el único pago de esa deuda con ese día y año."""
    caja = R.get('caja') or {}
    if not caja.get('baja') or mon(caja['baja']) is None: return
    mismos = [p for p in Sy['payments'] if p['debt'] == did and p['date'][8:10] == dia[8:10] and p['date'][:4] == dia[:4]]
    if len(mismos) != 1 or mismos[0]['date'] != dia: return
    filas = [h for h in await pg.evaluate(HIST, did) if re.search(r'(?<!\d)%d(?!\d)' % int(dia[8:10]), h.split('₡')[0]) and dia[:4] in h.split('₡')[0]]
    if len(filas) != 1: return
    P.ver('b4_caja_baja_vs_historial', mon(caja['baja']), mon(filas[0]), {**ej, 'deuda': did, 'caja': caja, 'historial': filas[0], 'pago': mismos[0]})
    P.ver('b4_caja_horas_vs_historial', horas(caja.get('horas')), horas(filas[0]), {**ej, 'deuda': did, 'caja': caja, 'historial': filas[0]})


async def contestar(pg, P, R, did, si, ej, serie):
    """Contesta «¿Pagaste todo?» si salió y cierra la hoja. M1 (Revisión xhigh): si con «No, me falta pagar» la fila queda ✓, la
    pregunta no tenía que salir (la fila ya no pedía nada)."""
    if R.get('pregunta'):
        if ej.get('acc') == 'propuesto':
            serie['pregunta_con_lo_propuesto'] += 1
            if len(serie['pregunta_ej']) < 3: serie['pregunta_ej'].append({**ej, 'deuda': did, 'pide': R.get('prop')})
        await ev_espera(pg, TODO, si)
        if not si:
            f = await pg.evaluate(FILA, did)
            P.cumple('m1_pregunta_sin_faltar', not (f and f['done']), 0, {**ej, 'deuda': did, 'pagado': R.get('v') or R.get('v0'), 'fila_despues': f})
        R['pregunta'] = False
    elif R.get('abierta'):
        await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}")


def mitades(qs):
    """Lo que sale en cada mitad de la hoja «Por quincena» (Entra, Sale, Queda de cada una); None si la hoja trae otras filas."""
    m = mons(qs)
    return (-m[1], -m[4]) if len(m) == 6 and m[1] <= 0 and m[4] <= 0 else None


async def ver_quincena(pg, P, V, S, dia, rf, ej, serie):
    """M2 (Revisión xhigh): con la quincena prendida, lo de deudas de cada mitad = la suma de sus filas (las que tocan del 1 al 15 y
    del 16 al fin de mes, por su día de pago), contadas como T (ref6bh R6). Lo de deudas de una mitad = su «Sale» menos el «Sale» del
    mismo estado sin deudas ni pagos (lo básico, el ahorro y los gastos no dependen de las deudas)."""
    if not V.get('qsheet') or not rf['modelo'] or any(f['estado'] == 'quitada' for f in rf['filas']):
        return
    con = mitades(V['qsheet'])
    if con is None: return
    Sn = copy.deepcopy(S); Sn['debts'] = []; Sn['payments'] = []
    Vn = await cargar_leer(pg, Sn, dia)
    # la página vuelve al estado de verdad (lo que sigue lee y paga sobre ella)
    _CARGAS[0] += 1
    await pg.evaluate(SEMBRAR_N, 7109 * 1000 + _CARGAS[0])
    await pg.evaluate(CARGAR, [KEY, json.dumps(S, ensure_ascii=False)])
    await pg.evaluate(SEMBRAR_N, 7109 * 1000 + _CARGAS[0] + 500000)
    sin = mitades(Vn.get('qsheet'))
    if sin is None: return
    due = {d['id']: d.get('due') or 1 for d in S['debts']}
    h1 = sum(f['cuenta'] for f in rf['filas'] if due.get(f['id'], 1) <= 15)
    h2 = sum(f['cuenta'] for f in rf['filas'] if due.get(f['id'], 1) > 15)
    serie['m2_lecturas'] += 1
    if any(f['estado'] == 'todo' and due.get(f['id'], 1) <= 15 for f in rf['filas']): serie['m5_lecturas_todo'] = serie.get('m5_lecturas_todo', 0) + 1
    P.ver('m2_quincena_mitad1_filas', round(con[0] - sin[0], 2), h1, {**ej, 'sale': con[0], 'sale_sin_deudas': sin[0]})
    P.ver('m2_quincena_mitad2_filas', round(con[1] - sin[1], 2), h2, {**ej, 'sale': con[1], 'sale_sin_deudas': sin[1]})


def nadie_queda_debiendo(P, f0, Sy, did, ym, ej):
    """La condición de Wilmer (6 nov): quien paga justo lo que pide la app en cada fila (y después de un pago a medias, justo lo que
    dice «Faltan») (a) le paga a esa deuda este mes por lo menos lo que cobra el banco (c, al céntimo) y (b) si el motor la deja en
    cero este mes, no queda debiendo nada (saldo ₡0.00). f0: la fila de la referencia al empezar el mes, sin pagos todavía."""
    pag = round(sum(p['total'] for p in Sy['payments'] if not p.get('extra') and str(p['date'])[:7] == ym
                    and ((p['debt'] == did and not p.get('pre')) or (p.get('pre') and p.get('to') == did))), 2)
    d = next((z for z in Sy['debts'] if z['id'] == did), None)
    saldo = d['balance'] if d else 0.0
    corto = max(0.0, round(f0['c'] - pag, 2))
    queda = saldo if f0['limpia'] else 0.0
    ok = corto <= 0.005 and queda <= 0
    if not ok:
        # la causa, para separar lo que ya se sabe (la última cuota con céntimos, esperando a Wilmer) de lo demás
        causa = ('ultima_cuota_con_centimos_no_se_anota' if pag == 0 and d and d.get('type') == 'cuotas' and f0['limpia'] and f0['r'] > d['balance']
                 else 'no_se_anota' if pag == 0 else 'paga_menos_que_c' if corto > 0.005 else 'queda_saldo')
        NQC[causa] = NQC.get(causa, 0) + 1
    P.cumple('nadie_queda_debiendo', ok, max(corto, queda), {**ej, 'deuda': did, 'c': f0['c'], 'pagado_este_mes': pag, 'motor_la_deja_en_cero': f0['limpia'],
                                                              'debe_al_empezar': f0['debe'], 'saldo_despues': saldo, 'parte': f0['r'], 'lo_de_mas': f0['x']})
    return ok


def ver_saldos(P, refbal, S, ej):
    for d in S['debts']:
        if d['id'] in refbal:
            P.ver('p4_saldos', d['balance'], refbal[d['id']], {**ej, 'deuda': d['id']}, tol=0.004)


async def un_estado(pg, pgb, P, B, st, ym0, k, rng, serie):
    refbal = {d['id']: d['balance'] for d in st['debts']}
    visto = dict(notas287(st))   # K287: el saldo de partida ya trae las notas que tenga
    pol = rng.choice(['1', '15', '28', 'ult', 'azar'])
    maxp = []
    for m in range(MESES):
        ym = mes_mas(ym0, m)
        u = ultimo(ym)
        p_ = pol if pol != 'azar' else rng.choice(['1', '15', '28', 'ult'])
        day = {'1': 1, '15': 15, '28': 28, 'ult': u}[p_]
        dia = f'{ym}-{day:02d}'
        ej = {'estado': k, 'mes': m, 'dia': dia}
        # lo que llega de otro teléfono o de un archivo
        live = [d for d in st['debts'] if d['balance'] > 0.005]
        if live and day < u and rng.random() < .12:
            d = rng.choice(live); t = round(rng.choice([math.ceil(d['min']), rng.randint(100, 30000) + rng.choice([0, .5, .4])]), 2)
            kk = min(t, d['balance'])
            st['payments'].append(pago(f'fu{k}_{m}', d['id'], f'{ym}-{rng.randint(day + 1, u):02d}', t, interest=round(t - kk, 2)))
            d['balance'] = round(max(0, d['balance'] - kk), 2); d['balance'] = 0 if d['balance'] < 1 else d['balance']
            refbal[d['id']] = d['balance']; visto[d['id']] = notas287(st).get(d['id'], 0.0)
        if live and rng.random() < .05:
            d = rng.choice(live); t = round(rng.randint(500, 20000) + rng.choice([0, .5]), 2); kk = min(t, d['balance'])
            st['payments'].append(pago(f'fn{k}_{m}', d['id'], f'{mes_mas(ym, 1)}-{rng.randint(1, 28):02d}', t, interest=round(t - kk, 2)))
            d['balance'] = round(max(0, d['balance'] - kk), 2); d['balance'] = 0 if d['balance'] < 1 else d['balance']
            refbal[d['id']] = d['balance']; visto[d['id']] = notas287(st).get(d['id'], 0.0)
        if rng.random() < .03:
            p = pago(f'pre{k}_{m}', 'onb0', f'{ym}-{rng.randint(1, day):02d}', round(rng.randint(1000, 40000) + rng.choice([0, .5]), 2), pre=1, name='Todas mis deudas')
            ids = [d['id'] for d in st['debts'] if d['type'] != 'cuotas']
            if ids and rng.random() < .5: p['to'] = rng.choice(ids)
            st['payments'].append(p)
        if live and rng.random() < .06:
            mins = sum(math.ceil(d['min'] - 1e-9) for d in live)
            de_mas = (st.get('budget') or 0) - mins
            t = round(max(500, de_mas + rng.randint(1, 15000)) + rng.choice([0, .5, .25]), 2)
            st['payments'].append(pago(f'gq{k}_{m}', f'zq{k}_{m}', f'{ym}-{rng.randint(1, day):02d}', t, name='Deuda quitada'))
            serie['corto'] += 1
        # antes de pagar
        V = await cargar_leer(pg, st, dia)
        S = json.loads(await pg.evaluate(GUARDADO, KEY))
        rf = REF.reparto(S, dia)
        revisar(P, V, S, dia, {**ej, 'cuando': 'antes'}, rf)
        await ver_quincena(pg, P, V, S, dia, rf, {**ej, 'cuando': 'antes'}, serie)
        sumar_notas(refbal, visto, S, P, {**ej, 'cuando': 'antes'}, serie)
        ver_saldos(P, refbal, S, {**ej, 'cuando': 'antes'})
        if BASE:
            comparar_base(B, V, await cargar_leer(pgb, S, dia), {**ej, 'cuando': 'antes'})
        # punto 4: lo que pide la app al empezar el mes contra lo que reparte el motor (filas sin pagos todavía)
        mx = 0.0
        if rf['modelo'] and V.get('month'):
            fil = {f['id']: f for f in rf['filas']}
            nfil = len([f for f in rf['filas'] if f['estado'] != 'quitada'])
            for r in V['month']['rows']:
                f = fil.get(r['id'])
                if not f or f['estado'] == 'quitada' or f['p'] > 0 or r['done']: continue
                pide = mon(r['amt']); dif = abs(pide - f['a'])
                lim = nfil if f['x'] > 0.005 else 1
                mx = max(mx, dif)
                P.cumple('p4_pedido_vs_motor', dif < lim, dif, {**ej, 'deuda': r['id'], 'pide': pide, 'motor': f['a'], 'c': f['c'], 'lo_de_mas': f['x']})
        maxp.append(round(mx, 2))
        # pagar
        S0 = S
        if V.get('month'):
            for r in [r for r in V['month']['rows'] if not r['done']]:
                d = next((x for x in S['debts'] if x['id'] == r['id']), None)
                if not d: continue
                x = rng.random()
                acc = 'propuesto' if x < .60 else 'parcial' if x < .68 else 'parcial_faltan' if x < .76 else 'mas' if x < .80 else 'banco' if x < .88 else 'nada'
                if acc == 'nada': continue
                Sx = json.loads(await pg.evaluate(GUARDADO, KEY))
                dd = next((z for z in Sx['debts'] if z['id'] == r['id']), None)
                if acc == 'mas' and dd and dd['type'] == 'cuotas': acc = 'propuesto'
                if acc == 'banco' and dd:
                    ya = sum(p['total'] for p in Sx['payments'] if p['debt'] == dd['id'] and not p.get('extra') and p['date'].startswith(ym))
                    # lo que cobra el banco: c de la referencia (con la última cuota, su saldo), menos lo ya pagado
                    fb = next((f for f in rf['filas'] if f['id'] == dd['id']), None)
                    banco = round(max(0.01, (fb['c'] if fb else dd['min']) - ya), 2)
                else:
                    banco = None
                a1 = 'parcial' if acc == 'parcial_faltan' else acc
                R = await ev_espera(pg, PAGAR, [r['id'], a1, rng.uniform(.1, .9) if a1 == 'parcial' else rng.uniform(.01, .3), banco])
                resto = acc == 'parcial_faltan' or (acc == 'banco' and rng.random() < .6)
                await contestar(pg, P, R, r['id'], False if (resto or acc == 'propuesto') else rng.random() < .4, {**ej, 'acc': acc, 'paso': 1}, serie)
                if resto:
                    # después, justo lo que trae «Ya pagué» (a medias y el resto; lo exacto del banco y el resto: M1)
                    if acc == 'banco': serie['banco_y_resto'] += 1
                    R = await ev_espera(pg, PAGAR, [r['id'], 'propuesto', 0, None])
                    if R.get('skip'):
                        R = {}
                    else:
                        await contestar(pg, P, R, r['id'], False, {**ej, 'acc': acc, 'paso': 2}, serie)
                serie['pagos'] += 1
                Sy = json.loads(await pg.evaluate(GUARDADO, KEY))
                nuevos = [p for p in Sy['payments'] if p['id'] not in {q['id'] for q in Sx['payments']}]
                # tocar «Anotar el pago» con un monto que la hoja aceptó tiene que anotarlo (si no, la persona no puede pagar)
                # cuenta para el punto 0: lo que pide la app, lo exacto del banco, y cualquier monto cuyo interés y póliza (los que puso
                # la hoja) suman ese monto o menos (la hoja dice «no pueden ser más que el pago» sin que lo sean)
                mt = R.get('v') if R.get('v') is not None else float(str(R.get('v0') or 0).replace(',', ''))
                ip = sum(float(str(z).replace(',', '') or 0) for z in (R.get('int'), R.get('ins')) if z not in (None, ''))
                nom0 = 'p0_pago_se_anota' if acc in ('propuesto', 'banco', 'parcial_faltan') or ip <= mt + 0.005 else 'info_pago_no_se_anota'
                # v7.116 · spec 6bu.17 (Wil, «Sí, mínimo ₡1») y 116-Q25: un monto mayor que 0 y menor que ₡1 no se anota (sale ob_err), salvo que sea
                # justo el saldo de una deuda de menos de ₡1. Pasa con «banco» cuando lo de este mes ya está pagado (banco = ₡0.01): ahí no anotar es lo correcto
                menos1 = 0 < mt < 1 and not (dd and abs(mt - dd['balance']) < 0.005)
                if menos1: nom0 = 'p0b_menos_de_un_colon_no_se_anota'
                if not nuevos and nom0 == 'p0_pago_se_anota':
                    ins0 = float(str(R.get('ins') or 0).replace(',', '') or 0)
                    tipo = ('saldo_menor_que_lo_pedido' if re.search(r'debe ₡|owes ₡', R.get('txt') or '') else 'poliza_mayor_que_el_monto' if ins0 > mt + 0.005
                            else 'interes_mas_poliza_igual_al_monto' if abs(ip - mt) < 0.01 else 'otro')
                    serie['p0_tipos'][tipo] = serie['p0_tipos'].get(tipo, 0) + 1
                if len(nuevos) == 1 and not R.get('pregunta'):
                    await ver_caja(pg, P, R, r['id'], Sy, dia, {**ej, 'acc': acc})
                P.cumple(nom0, (not nuevos) if menos1 else bool(nuevos), 0, {**ej, 'deuda': r['id'], 'acc': acc, 'monto': mt, 'int': R.get('int'), 'ins': R.get('ins'), 'hoja': R.get('txt')})
                # números que se arrastran: pagar lo que pide la app en una deuda que el motor deja en cero este mes no la deja en ₡0
                fr = next((f for f in rf['filas'] if f['id'] == r['id']), None)
                dy = next((z for z in Sy['debts'] if z['id'] == r['id']), None)
                # nadie_queda_debiendo: también en modo corto y con la bienvenida (fuera del reparto de la referencia: c y lo que debe
                # salen de REF.cobro); también con pagos de antes este mes (fecha futura de este mes, a medias)
                if (acc in ('propuesto', 'parcial_faltan') or (acc == 'banco' and resto)) and not R.get('skip') and dd:
                    todo_ = any(p.get('all') == 1 and p['debt'] == dd['id'] and p['date'][:7] == ym for p in Sx['payments'])
                    if rf['modelo'] and fr and fr['estado'] == 'pendiente':
                        f0 = fr
                    elif not rf['modelo'] and not todo_:
                        d0 = next((z for z in S['debts'] if z['id'] == dd['id']), dd)
                        co = REF.cobro(S, d0, ym)
                        f0 = {**co, 'limpia': co['B'] > 0.005 and co['c'] >= co['debe'] - 0.005, 'r': None, 'x': None}
                    else:
                        f0 = None
                    if f0 is not None:
                        nadie_queda_debiendo(P, f0, Sy, r['id'], ym, {**ej, 'acc': acc, 'pide': R.get('prop'), 'modelo': rf['modelo'], 'motivo': rf['motivo']})
                if acc == 'propuesto' and rf['modelo'] and fr and fr['limpia'] and fr['p'] == 0 and dy and nuevos:
                    P.cumple('arrastre_queda_en_cero', dy['balance'] == 0, dy['balance'], {**ej, 'deuda': r['id'], 'motor': fr['a'], 'debe': fr['debe'], 'pide': R.get('prop'), 'pagado': nuevos[0]['total'], 'queda': dy['balance']})
                if acc == 'propuesto' and nuevos and dd:
                    ii, pol_ = REF.interes_sugerido(Sx, dd, nuevos[0]['total'], dia)
                    INFO.ver('info_interes_yapague', nuevos[0]['interest'], ii, {**ej, 'deuda': dd['id'], 'total': nuevos[0]['total']}, tol=0.004)
            if rng.random() < .07:
                xr = await ev_espera(pg, EXTRA, [rng.uniform(.02, .4), XOTRO])
                if xr:
                    serie['extras_intentos'] += 1; serie['extras'] += xr['n1'] > xr['n0']
                    if xr['b'] >= xr['v']:
                        P.cumple('extra_se_anota', xr['n1'] == xr['n0'] + 1, abs(xr['n1'] - xr['n0'] - 1), {**ej, 'monto': xr['v'], 'saldo': xr['b']})
        await pg.wait_for_timeout(30)
        S = json.loads(await pg.evaluate(GUARDADO, KEY))
        aplicar_nuevos(refbal, S0, S, P, ej)
        # quitar una deuda con pagos de este mes (como en Deudas; los pagos quedan con su nombre)
        if len(S['debts']) > 1 and rng.random() < .05:
            cand = [d for d in S['debts'] if any(p['debt'] == d['id'] and not p.get('extra') and p['date'].startswith(ym) for p in S['payments'])]
            if cand:
                o = rng.choice(cand)
                for p in S['payments']:
                    if p['debt'] == o['id'] and not p.get('name'): p['name'] = o['name']
                S['debts'] = [d for d in S['debts'] if d['id'] != o['id']]
                refbal.pop(o['id'], None); serie['quitadas'] += 1
        # después de pagar
        V = await cargar_leer(pg, S, dia)
        S = json.loads(await pg.evaluate(GUARDADO, KEY))
        rf = REF.reparto(S, dia)
        revisar(P, V, S, dia, {**ej, 'cuando': 'despues'}, rf)
        await ver_quincena(pg, P, V, S, dia, rf, {**ej, 'cuando': 'despues'}, serie)
        sumar_notas(refbal, visto, S, P, {**ej, 'cuando': 'despues'}, serie)
        ver_saldos(P, refbal, S, {**ej, 'cuando': 'despues'})
        if BASE:
            comparar_base(B, V, await cargar_leer(pgb, S, dia), {**ej, 'cuando': 'despues'})
        if not rf['modelo']: serie['fuera_modelo'] += 1
        if os.environ.get('V7109_DEPURA'):
            print('DEPURA', json.dumps({'mes': m, 'dia': dia, 'refbal': refbal, 'saldos': {d['id']: d['balance'] for d in S['debts']},
                  'pagos': [p for p in S['payments'] if p['date'][:7] == ym], 'filas': (V.get('month') or {}).get('rows'), 'ref': rf['filas']}, ensure_ascii=False))
        serie['lecturas'] += 2
        st = S
    return maxp


CAMINO = re.compile(r'((?:Cuánto del camino llevás|How far you have come)\s*)(\d+)%')


def camino_pct(s):
    m = CAMINO.search(s or '')
    return int(m.group(2)) if m else None


def tapar(s, nums):
    for n in nums:
        s = s.replace(f'₡{n:,.0f}', '₡[x]')
    # v7.113 · spec 6bl.2: «Cuánto del camino llevás» se redondea hacia abajo (la v7.108 al más cercano): ese número se tapa aquí y
    # se comprueba aparte (camino_pct: con la v7.113 es igual al de la base o uno menos; nunca más)
    return CAMINO.sub(r'\1[%]', s)


# ---------------------------------------------------------------- punto 5 al día con la v7.114 (spec 6bq.5b 1, 2 y 7)
CAJITAS_QUITADAS = ('Ahorro de emergencia', 'Emergency fund', 'Se va primero', 'Goes first', 'Cuánto del camino llevás', 'How far you have come')
YP_TITULO = re.compile(r'^(¿Ya pagaste|Did you pay)')
YP_BOTONES = ('Sí', 'Recordame', 'Todavía no', 'Yes', 'Remind me', 'Not yet')
PCT_PAGADO = re.compile(r'^\d+% (pagado|paid)$')
TOCA = re.compile(r'(toca pagar el \d+|due on the \d+\w*|pagado el \d+(?: \w+\.)?|paid on (?:the \d+\w*|\w+ \d+))$')
# v7.116 · spec 6bz.2: con la fila del mes de esa deuda pagada, la fila de Deudas dice paidOn(fecha) («pagado el 5», «pagado el 28 oct.»,
# «paid on the 5th», «paid on Oct 28») en vez de «toca pagar el {día}»; «la misma condición y la misma fecha» que «Cuánto va a cada deuda este mes»
PAGADO_6BZ = re.compile(r'^(pagado el \d+(?: \w+\.)?|paid on (?:the \d+\w*|\w+ \d+))$')
PAGADO_EN_FILA = re.compile(r'(?:^| )(pagado el \d+(?: [a-z]+\.)?|paid on (?:the \d+(?:st|nd|rd|th)|[A-Z][a-z]+ \d+))(?= |$)')
SOLO_TOCA = re.compile(r'^(toca pagar el \d+|due on the \d+\w*)$')
VISTAS = ('Ver todas en lista', 'Ver de a una', 'See all as a list', 'See one at a time')


def _renglones(s):
    return [x.strip() for x in (s or '').split('\n') if x.strip()]


def hoy_sin_cajitas(L):
    """Hoy sin las cajitas que 6bq.5b 2 quitó. Una cajita va de su título al «›» que la cierra. Devuelve (renglones, títulos quitados)."""
    out, quitadas, k = [], [], 0
    while k < len(L):
        if L[k] in CAJITAS_QUITADAS:
            j = k
            while j < len(L) and L[j] != '›' and j - k < 4: j += 1
            quitadas.append(L[k:j + 1]); k = j + 1
        else:
            out.append(L[k]); k += 1
    return out, quitadas


def hoy_sin_ya_pagaste(L):
    """Hoy sin la tarjeta «¿Ya pagaste?» (6bo.1): del título al último de sus botones. Devuelve (renglones, la tarjeta)."""
    ks = [k for k, x in enumerate(L) if YP_TITULO.match(x)]
    if not ks: return L, []
    k = j = ks[0]
    fin = None
    while j < len(L) and j - k < 40:
        if L[j] in YP_BOTONES: fin = j
        elif fin is not None: break
        j += 1
    if fin is None: return L, []
    return L[:k] + L[fin + 1:], L[k:fin + 1]


def tus_deudas_lista(L):
    """(antes, deudas, después) de Deudas. deudas: [(nombre, saldo, «toca pagar el N»)] de «Tus deudas», sea carrusel (base) o lista (v7.114).
    Los renglones de la sección que no son de eso van en `otros`."""
    a = 'Tus deudas' if 'Tus deudas' in L else 'Your debts'
    z = [k for k, x in enumerate(L) if x.startswith('+ ')]
    if a not in L or not z: return None
    i, j = L.index(a), z[0]
    sec, deudas, otros, cur = L[i + 1:j], [], [], None
    for x in sec:
        if x == '›': continue
        if PCT_PAGADO.match(x) or x in VISTAS: otros.append(x); continue
        m = TOCA.search(x)
        if m and cur: cur['toca'] = m.group(1)
        elif x[:1] in '₡$' and cur: cur['saldo'] = x
        else:
            cur = {'nombre': x, 'saldo': None, 'toca': None}; deudas.append(cur)
    return L[:i + 1], [(d['nombre'], d['saldo'], d['toca']) for d in deudas], L[j:], otros


def deudas_6bz(nueva, base, V, debts):
    """v7.116 · spec 6bz.2. Para cada deuda de «Tus deudas» de la app nueva: si su fila de «Pagos de este mes» está ✓ y dice paidOn (6bt.2),
    la fila de Deudas tiene que decir exactamente eso (y la base, de antes de 6bz, «toca pagar el N»); si no, «toca pagar el N». Devuelve
    (la lista nueva con lo de 6bz cambiado por lo que dice la base, para compararla igual que antes; lo que falla; las filas de 6bz)."""
    ids = {d['name']: d['id'] for d in debts}
    filas = {r['id']: r for r in ((V.get('month') or {}).get('rows') or [])}
    out, malos, hechas = [], [], []
    for k, (nm, sal, toca) in enumerate(nueva):
        r = filas.get(ids.get(nm))
        m = PAGADO_EN_FILA.search(((r or {}).get('txt') or '').replace('\n', ' ')) if r and r['done'] else None
        esp = m.group(1) if m else None
        tb = base[k][2] if k < len(base) else None
        if esp:
            hechas.append({'deuda': nm, 'fila_deudas': toca, 'pagos_del_mes': esp, 'base': tb})
            if toca != esp or not SOLO_TOCA.match(tb or ''):
                malos.append({'deuda': nm, 'fila_deudas': toca, 'tenia_que_decir': esp, 'base': tb})
            out.append((nm, sal, tb))
        else:
            if not SOLO_TOCA.match(toca or ''):
                malos.append({'deuda': nm, 'fila_deudas': toca, 'tenia_que_decir': 'toca pagar el …', 'fila_pagos_del_mes': r})
            out.append((nm, sal, toca))
    return out, malos, hechas


def comparar_hoy_deudas(V, Vb, nums, debts=()):
    """Lo que cambia en Hoy y Deudas contra la base además de lo que 6bq.5b 1 y 2 y 6bo.1 mandan. Devuelve (lista de lo que falla, información)."""
    otros, info = [], {}
    T = lambda L: [tapar(x, nums) for x in L]
    # --- Hoy
    hn, hb = _renglones(V['tabs'].get('today')), _renglones(Vb['tabs'].get('today'))
    hb2, quit_b = hoy_sin_cajitas(hb)
    _, quit_n = hoy_sin_cajitas(hn)
    hn2, tarjeta = hoy_sin_ya_pagaste(hn)
    info['hoy_base_cajitas_apartadas'] = quit_b; info['hoy_ya_pagaste'] = tarjeta
    if quit_n: otros.append('hoy_trae_una_cajita_que_6bq5b2_quito')
    if len(quit_b) != 2: otros.append('hoy_base_sin_las_dos_cajitas')            # el montaje: la base tiene que traer las dos que se apartan
    if T(hn2) != T(hb2):
        otros.append('tab_today'); info['dif_today'] = [x for x in T(hn2) if x not in T(hb2)][:6] + ['···'] + [x for x in T(hb2) if x not in T(hn2)][:6]
    if tarjeta:
        montos = sorted(x for x in tarjeta if x[:1] in '₡$')
        filas = sorted(r['amt'] for r in ((V.get('month') or {}).get('rows') or []) if not r['done'])
        info['ya_pagaste_montos'] = {'tarjeta': montos, 'filas_sin_pagar': filas}
        if montos != filas: otros.append('ya_pagaste_montos')
    # --- Deudas
    dn, db = tus_deudas_lista(_renglones(V['tabs'].get('debts'))), tus_deudas_lista(_renglones(Vb['tabs'].get('debts')))
    if not dn or not db:
        otros.append('tab_debts_sin_tus_deudas')
    else:
        info['deudas'] = {'nueva': dn[1], 'base': db[1]}
        if dn[3]: otros.append('deudas_trae_algo_que_6bq5b1_quito'); info['deudas_de_mas'] = dn[3]
        # v7.116 · 6bz.2: «pagado el …» donde la fila del mes está pagada (y en ningún otro lado); lo demás de cada deuda, igual que la base
        n6, m6, h6 = deudas_6bz(dn[1], db[1], V, debts)
        info['deudas_6bz'] = h6
        if m6: otros.append('deudas_6bz'); info['deudas_6bz_mal'] = m6
        if not h6: otros.append('deudas_6bz_sin_ninguna_pagada')   # el montaje: en azar18 hay filas del mes pagadas; si no, 6bz no se mide
        if not dn[1] or n6 != db[1] or any(None in d for d in n6): otros.append('tab_debts_tus_deudas')
        if T(dn[0]) != T(db[0]) or T(dn[2]) != T(db[2]):
            otros.append('tab_debts'); info['dif_debts'] = [x for x in T(dn[0] + dn[2]) if x not in T(db[0] + db[2])][:6] + ['···'] + [x for x in T(db[0] + db[2]) if x not in T(dn[0] + dn[2])][:6]
    return otros, info


async def nq_fijo(pg, P, nom, st, dia, parcial=None):
    """nadie_queda_debiendo en un caso fijo: paga cada fila pendiente con lo que pide (con `parcial`, primero ese monto, «No» a
    «¿Pagaste todo?» y después lo que dice «Faltan»), y revisa cada deuda."""
    await cargar_leer(pg, st, dia)
    S = json.loads(await pg.evaluate(GUARDADO, KEY)); ym = dia[:7]
    rf = REF.reparto(S, dia); fil = {f['id']: f for f in rf['filas']}
    pedido = {}
    for f in rf['filas']:
        if f['estado'] != 'pendiente': continue
        if parcial and f['id'] in parcial:
            Rp = await ev_espera(pg, PAGAR, [f['id'], 'banco', 0, parcial[f['id']]])
            await contestar(pg, P, Rp, f['id'], False, {'estado': nom, 'mes': 0, 'dia': dia, 'acc': 'parcial'}, SERIE)
        Rp = await ev_espera(pg, PAGAR, [f['id'], 'propuesto', 0, None])
        await contestar(pg, P, Rp, f['id'], False, {'estado': nom, 'mes': 0, 'dia': dia, 'acc': 'propuesto'}, SERIE)
        pedido[f['id']] = Rp.get('prop') if not Rp.get('skip') else Rp.get('skip')
    Sy = json.loads(await pg.evaluate(GUARDADO, KEY))
    res = {}
    for did in pedido:
        ok = nadie_queda_debiendo(P, fil[did], Sy, did, ym, {'estado': nom, 'mes': 0, 'dia': dia, 'parcial': (parcial or {}).get(did)})
        d = next((z for z in Sy['debts'] if z['id'] == did), {})
        res[did] = {'ok': ok, 'pide': pedido[did], 'c': fil[did]['c'], 'termina': fil[did]['limpia'], 'saldo_despues': d.get('balance'),
                    'pagado': round(sum(p['total'] for p in Sy['payments'] if p['debt'] == did and str(p['date'])[:7] == ym), 2)}
    return {'ok': all(x['ok'] for x in res.values()) and bool(res), 'filas': res, 'ref_sin_colon': rf['sin_colon'], 'modelo': rf['modelo'], 'motivo': rf['motivo']}


SERIE = {'pregunta_con_lo_propuesto': 0, 'pregunta_ej': [], 'm2_lecturas': 0}


async def leer_hoja(pg, js):
    return await pg.evaluate("()=>{try{closeSheet(true)}catch(e){};" + js + ";const s=document.getElementById('sheet');const t=sheetOpen()&&s?s.innerText.replace(/\\s+/g,' '):null;try{closeSheet(true)}catch(e){};return t;}")


async def fijos_revision(pg, P, R, F):
    """Los hallazgos de la Revisión xhigh de la v7.109 que la prueba no veía (A1, M1, M2, M3, B1). Cada uno falla con 04aee1bf."""
    NQ = R['nadie_queda_debiendo_fijos']
    # A1 · modo corto con una deuda quitada: ₡12,737.50 a medias; la fila tiene que pedir ₡12,738 y, pagado eso, el banco recibe ₡25,475
    st, dia = F['a1_short2']
    await cargar_leer(pg, st, dia)
    Rp = await ev_espera(pg, PAGAR, ['A', 'banco', 0, 12737.5]); await contestar(pg, P, Rp, 'A', False, {'estado': 'a1_short2', 'acc': 'parcial'}, SERIE)
    f1 = await pg.evaluate(FILA, 'A')
    R['a1_corto_quitada'] = {'ok': NQ['a1_short2']['ok'] and bool(f1) and mon(f1['amt']) == 12738, 'fila_tras_12737_50': f1, 'nadie': NQ['a1_short2']}
    # A1 · el patrón de los ₡613.50 (bienvenida sin deuda): la cuota pide ₡53,616 y, pagado eso, la tienda recibe ₡54,229
    st, dia = F['a1_d51']
    V = await cargar_leer(pg, st, dia)
    f2 = next((r for r in (V.get('month') or {}).get('rows', []) if r['id'] == 'd2'), None)
    R['a1_corto_614'] = {'ok': NQ['a1_d51']['ok'] and bool(f2) and mon(f2['amt']) == 53616, 'fila_d2': f2, 'nadie': NQ['a1_d51']}
    # M1 · lo exacto del banco (₡67,089.25) y después lo que trae «Ya pagué»: no sale «¿Pagaste todo?» y la fila queda ✓
    st, dia = F['m1_ask']
    await cargar_leer(pg, st, dia)
    Rp = await ev_espera(pg, PAGAR, ['L', 'banco', 0, 67089.25]); p1 = bool(Rp.get('pregunta')); await contestar(pg, P, Rp, 'L', False, {'estado': 'm1_ask', 'acc': 'banco'}, SERIE)
    fa = await pg.evaluate(FILA, 'L')
    Rp = await ev_espera(pg, PAGAR, ['L', 'propuesto', 0, None]); p2 = bool(Rp.get('pregunta')); pide2 = Rp.get('prop')
    await contestar(pg, P, Rp, 'L', False, {'estado': 'm1_ask', 'acc': 'propuesto'}, SERIE)
    fb = await pg.evaluate(FILA, 'L')
    R['m1_banco_y_resto'] = {'ok': not p1 and not p2 and bool(fa) and mon(fa['amt']) == 37911 and pide2 == 37911 and bool(fb) and fb['done'],
                             'pregunta_1': p1, 'fila_tras_banco': fa, 'pide_2': pide2, 'pregunta_2': p2, 'fila_final': fb}
    # M2 · c_quin: lo exacto del banco en L (vence el 5); la primera mitad lleva lo pagado + Faltan de L, la segunda la fila de C
    st, dia = F['m2_quin']
    await cargar_leer(pg, st, dia)
    Rp = await ev_espera(pg, PAGAR, ['L', 'banco', 0, 67089.25]); await contestar(pg, P, Rp, 'L', False, {'estado': 'm2_quin', 'acc': 'banco'}, SERIE)
    S2 = json.loads(await pg.evaluate(GUARDADO, KEY))
    V = await cargar_leer(pg, S2, dia); S2 = json.loads(await pg.evaluate(GUARDADO, KEY)); rf = REF.reparto(S2, dia)
    antes = {k: dict(v) for k, v in P.d.items() if k.startswith('m2_')}
    await ver_quincena(pg, P, V, S2, dia, rf, {'estado': 'm2_quin', 'mes': 0, 'dia': dia}, SERIE)
    m2 = {k: P.d[k]['fallan'] - antes.get(k, {'fallan': 0})['fallan'] for k in ('m2_quincena_mitad1_filas', 'm2_quincena_mitad2_filas') if k in P.d}
    R['m2_quincena_c_quin'] = {'ok': len(m2) == 2 and not any(m2.values()), 'fallan': m2, 'hoja': V.get('qsheet'), 'filas': (V.get('month') or {}).get('rows'),
                               'ref': {f['id']: f['cuenta'] for f in rf['filas']}}
    # M5 · c_quin_all2: ₡80,000 a L con «Sí, era todo»; la primera mitad cuenta lo pagado (₡80,000), no la parte (₡105,000)
    st, dia = F['m5_all2']
    await cargar_leer(pg, st, dia)
    Rp = await ev_espera(pg, PAGAR, ['L', 'banco', 0, 80000]); preg5 = bool(Rp.get('pregunta'))
    await contestar(pg, P, Rp, 'L', True, {'estado': 'm5_all2', 'acc': 'parcial'}, SERIE)
    S2 = json.loads(await pg.evaluate(GUARDADO, KEY))
    V = await cargar_leer(pg, S2, dia); S2 = json.loads(await pg.evaluate(GUARDADO, KEY)); rf = REF.reparto(S2, dia)
    antes = {k: dict(v) for k, v in P.d.items() if k.startswith('m2_')}
    await ver_quincena(pg, P, V, S2, dia, rf, {'estado': 'm5_all2', 'mes': 0, 'dia': dia}, SERIE)
    m5 = {k: P.d[k]['fallan'] - antes.get(k, {'fallan': 0})['fallan'] for k in ('m2_quincena_mitad1_filas', 'm2_quincena_mitad2_filas') if k in P.d}
    R['m5_quincena_todo'] = {'ok': preg5 and len(m5) == 2 and not any(m5.values()) and any(f['estado'] == 'todo' for f in rf['filas']),
                             'fallan': m5, 'hoja': V.get('qsheet'), 'ref': {f['id']: (f['estado'], f['cuenta']) for f in rf['filas']}}
    # B4 · c_horas: la cajita de «Ya pagué» con ₡1,000 sobre ₡999.40 dice lo que después dice el historial (₡1,000 y 1 h)
    st, dia = F['b4_horas']
    await cargar_leer(pg, st, dia)
    antes = {k: dict(v) for k, v in P.d.items() if k.startswith('b4_')}
    Rp = await ev_espera(pg, PAGAR, ['q', 'propuesto', 0, None]); await contestar(pg, P, Rp, 'q', False, {'estado': 'b4', 'acc': 'propuesto'}, SERIE)
    S2 = json.loads(await pg.evaluate(GUARDADO, KEY))
    await ver_caja(pg, P, Rp, 'q', S2, dia, {'estado': 'b4_horas', 'mes': 0, 'dia': dia})
    b4 = {k: (P.d[k]['n'] - antes.get(k, {'n': 0})['n'], P.d[k]['fallan'] - antes.get(k, {'fallan': 0})['fallan']) for k in ('b4_caja_baja_vs_historial', 'b4_caja_horas_vs_historial') if k in P.d}
    R['b4_caja_red'] = {'ok': len(b4) == 2 and all(n == 1 and f == 0 for n, f in b4.values()) and mon((Rp.get('caja') or {}).get('baja')) == 1000,
                        'n_fallan': b4, 'caja': Rp.get('caja'), 'historial': await pg.evaluate(HIST, 'q')}
    # M3 · con `red`, «Cuánto del camino llevás» = «Bajó la deuda» del historial (₡5,073)
    st, dia = F['cuota_red']
    await cargar_leer(pg, st, dia)
    Rp = await ev_espera(pg, PAGAR, ['q', 'propuesto', 0, None]); await contestar(pg, P, Rp, 'q', False, {'estado': 'm3', 'acc': 'propuesto'}, SERIE)
    S2 = json.loads(await pg.evaluate(GUARDADO, KEY)); await cargar_leer(pg, S2, dia)
    cam = await leer_hoja(pg, "tab='progress';render(true);const L=I18N[S.lang]||I18N.es;const e=[...document.querySelectorAll('#view *')].find(x=>x.children.length===0&&x.textContent.trim()===L.eb_way);const b=e&&(e.closest('[data-action]')||e.closest('button')||e.parentElement);if(b)b.click()")
    his = await leer_hoja(pg, "shHist('q')")
    mc = re.search(r'₡([\d,]+)\s*(?:pagados|paid)', cam or ''); mh = re.search(r'(?:Bajó la deuda|Lowered the debt)\s*₡([\d,]+)', his or '')
    vc = float(mc.group(1).replace(',', '')) if mc else None; vh = float(mh.group(1).replace(',', '')) if mh else None
    R['m3_camino_red'] = {'ok': vc is not None and vc == vh == 5073, 'camino': vc, 'historial': vh, 'hoja_camino': (cam or '')[:200]}
    # B1 · tarjeta al 0 % que termina con céntimos: paga lo que pide (₡701), `red` y no interés, historial «intereses ₡0», P111 ₡0
    st, dia = F['b1_cero']
    await cargar_leer(pg, st, dia)
    Rp = await ev_espera(pg, PAGAR, ['z', 'propuesto', 0, None]); await contestar(pg, P, Rp, 'z', False, {'estado': 'b1', 'acc': 'propuesto'}, SERIE)
    S2 = json.loads(await pg.evaluate(GUARDADO, KEY)); await cargar_leer(pg, S2, dia)
    pz = [p for p in S2['payments'] if p['debt'] == 'z']
    his = await leer_hoja(pg, "shHist('z')")
    # v7.111 · spec 6cb, 3: la fila «Intereses en {año}» se va; la hoja se abre desde «Ver tus intereses ›» de la tarjeta #intCard (y 6bj quita la llave)
    p111 = await pg.evaluate("""()=>{try{closeSheet(true)}catch(e){};window.HC_INTERESES=true;tab='progress';render(true);
      const L=I18N[S.lang]||I18N.es,pre=(L.int_row||'').split('{')[0].trim();
      const b=document.querySelector('#intCard [data-action=intereses]')||[...document.querySelectorAll('#view button,#view [data-action],#view .row-btn')].find(x=>pre&&x.innerText.trim().startsWith(pre));
      if(!b)return null;b.click();const sh=document.getElementById('sheet');const t=sheetOpen()&&sh?sh.innerText.replace(/\\s+/g,' '):null;
      try{closeSheet(true)}catch(e){};window.HC_INTERESES=false;tab='today';render(true);return t;}""")
    ints = [float(x.replace(',', '')) for x in re.findall(r'(?:[Ii]ntereses|[Ii]nterest)\s*₡([\d,]+)', his or '')]
    R['b1_tasa0_red'] = {'ok': len(pz) == 1 and (pz[0].get('interest') or 0) == 0 and (pz[0].get('red') or 0) > 0 and bool(ints) and all(x == 0 for x in ints)
                               and p111 is not None and mon(p111) == 0, 'pago': pz, 'intereses_historial': ints, 'p111': (p111 or '')[:160]}


async def fijos_correr(pg, pgb, P, R):
    F = fijos()
    NQ = {}
    for nom, par in (('a1_short2', {'A': 12737.5}), ('a1_d51', None), ('nq_solo_cuotas', None), ('nq_todas_terminan', None), ('nq_termina_u', None), ('nq_termina_u_parcial', {'t': 200.60}),
                     ('nq_e124b_parcial', {'d1': 30000.40, 'd3': 5000.55}), ('termina_colon', None), ('e124', None), ('e124b', None)):
        st, dia = F[nom]
        NQ[nom] = await nq_fijo(pg, P, nom, st, dia, par)
    R['nadie_queda_debiendo_fijos'] = NQ
    await fijos_revision(pg, P, R, F)
    # 5 · azar18
    st, dia = F['azar18']
    V = await cargar_leer(pg, st, dia, 1)
    S = json.loads(await pg.evaluate(GUARDADO, KEY))
    revisar(P, V, S, dia, {'estado': 'azar18', 'mes': 0, 'dia': dia}, REF.reparto(S, dia))
    td = dict(tus_deudas(V)); pgs, pps = hoja_mes(V)
    f5 = {'tumes_pagado': td.get('pagado'), 'hoja_pagaste': pgs, 'tumes_por_pagar': td.get('por_pagar'), 'hoja_por_pagar': pps}
    ok5 = td.get('pagado') == 47724 and pgs == 47724
    if pgb is not None:
        Vb = await cargar_leer(pgb, st, dia, 1)
        tb = dict(tus_deudas(Vb))
        f5['base_pagado'] = tb.get('pagado'); f5['base_por_pagar'] = tb.get('por_pagar')
        ok5 = ok5 and tb.get('pagado') is not None and td.get('pagado') - tb['pagado'] == 614 and tb.get('por_pagar') - td.get('por_pagar', 0) == 614
        # nada más cambia: los textos con esos dos números tapados
        otros = []
        nums = [x for x in (td.get('pagado'), td.get('por_pagar'), tb.get('pagado'), tb.get('por_pagar')) if x is not None]
        for t in V['tabs']:
            if t == 'progress': continue   # v7.111 · spec 6cb: Progreso «Y2» cambia contra la v7.108 por su lado (las cifras de abajo sí se comparan)
            if t in ('today', 'debts'): continue   # v7.114 · spec 6bq.5b 1, 2 y 7: se comparan abajo, con lo que M1 y M2 quitaron apartado
            if t in PANT5.PANT: continue   # K340: Tu plata se mide abajo (v7109_pantallas.py)
            if tapar(V['tabs'][t], nums) != tapar(Vb['tabs'][t], nums): otros.append('tab_' + t)
        o2, i2 = comparar_hoy_deudas(V, Vb, nums, S.get('debts') or [])
        # K340: el texto entero de Hoy y la falta de «Tus deudas» (6v8.1 fila 31 la quita) ya no se comparan así: lo mide v7109_pantallas.py
        otros += [x for x in o2 if x not in ('tab_today', 'tab_debts_sin_tus_deudas')]; f5['hoy_y_deudas'] = i2
        for t in V['texts']:
            if t in PANT5.PANT: continue   # K340: la hoja «Pagos de este mes» se mide abajo
            if tapar(V['texts'][t] or '', nums) != tapar(Vb['texts'][t] or '', nums): otros.append('hoja_' + t)
        # K340 (2 dic; revision/2026-12-02-k315/INFORME.md): Hoy, Deudas, Tu plata y la hoja del mes, renglón por renglón y monto por monto
        # contra la base, con la regla de cada cambio, y las cifras nuevas calculadas aparte. Falla con el saldo de Deudas +₡1 y con el
        # porcentaje de Tu plata con floor(100·m/I) (los dos mutantes del informe)
        m5, i5 = PANT5.medir(V, Vb, nums, S, int(dia[-2:]), td.get('pagado'), td.get('por_pagar'))
        f5['pantallas_k340'] = {'malos': m5, **i5}
        if m5: otros.append('pantallas_k340')
        ca, cb = cifras(V), cifras(Vb)
        for c in set(ca) | set(cb):
            if c in ('tumes_pagado', 'tumes_por_pagar'): continue
            if ca.get(c) != cb.get(c): otros.append(c)
        # 6bl.2: hacia abajo del exacto, la base redondea al más cercano: igual o uno menos. v7.114 · 6bq.5b 2 y 7: Hoy ya no trae
        # «Tu camino»; el porcentaje se lee en Progreso, donde sigue, y el de la base en Progreso es el que la base decía en Hoy
        pa, pb, pbh = camino_pct(V['tabs'].get('progress')), camino_pct(Vb['tabs'].get('progress')), camino_pct(Vb['tabs'].get('today'))
        f5['camino_pct'] = {'ahora': pa, 'base': pb, 'base_en_hoy': pbh, 'donde': 'Progreso'}
        if pa is None or pb is None or not (0 <= pb - pa <= 1): otros.append('camino_pct')
        if pbh is not None and pbh != pb: otros.append('camino_pct_base_hoy_y_progreso')
        f5['cambia_algo_mas'] = otros
        ok5 = ok5 and not otros
    R['p5_azar18'] = {'ok': ok5, **f5}
    # 6 · e124 y el ejemplo de 6bd.3
    st, dia = F['e124']
    V = await cargar_leer(pg, st, dia)
    S = json.loads(await pg.evaluate(GUARDADO, KEY))
    revisar(P, V, S, dia, {'estado': 'e124', 'mes': 0, 'dia': dia}, REF.reparto(S, dia))
    r = next((r for r in (V.get('month') or {}).get('rows', []) if r['id'] == 'd1'), None)
    yp = None
    if r:
        await pg.evaluate("()=>{try{closeSheet(true)}catch(e){};shMonth();}")
        yp = await pg.evaluate(PAGAR.replace("const c=document.querySelector('[data-action=\"pay-confirm\"]');c.click();", ''), ['d1', 'propuesto', 0, None])
        await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}")
    ref = next(f for f in REF.reparto(S, dia)['filas'] if f['id'] == 'd1')
    R['p6_e124'] = {'ok': bool(r) and mon(r['amt']) == 67090 and yp is not None and float(yp['v0'].replace(',', '')) == 67090,
                    'fila': r and r['amt'], 'ya_pague': yp and yp.get('v0'), 'ref': ref['muestra']}
    st, dia = F['spec6bd3']
    V = await cargar_leer(pg, st, dia)
    S = json.loads(await pg.evaluate(GUARDADO, KEY))
    revisar(P, V, S, dia, {'estado': 'spec6bd3', 'mes': 0, 'dia': dia}, REF.reparto(S, dia))
    r = next((r for r in (V.get('month') or {}).get('rows', []) if r['id'] == 'b'), None)
    ref = next(f for f in REF.reparto(S, dia)['filas'] if f['id'] == 'b')
    R['p6_spec6bd3'] = {'ok': bool(r) and mon(r['amt']) == 150 and not r['done'], 'fila': r and r['amt'], 'ref': ref['muestra']}
    # K065 · solo fecha futura
    st, dia = F['futuro_solo']
    V = await cargar_leer(pg, st, dia)
    S = json.loads(await pg.evaluate(GUARDADO, KEY))
    revisar(P, V, S, dia, {'estado': 'futuro_solo', 'mes': 0, 'dia': dia}, REF.reparto(S, dia))
    td = tus_deudas(V); pgs, pps = hoja_mes(V)
    R['k065_futuro_solo'] = {'ok': len(td) == 2 and td[0][1] == pgs and td[1][1] == pps, 'tumes': td, 'hoja': [pgs, pps]}
    # 6bh.3 · la deuda que termina este mes no presta el colón (pide ₡50,000, el colón sale de d2) y pagar eso la deja en ₡0
    st, dia = F['termina_colon']
    V = await cargar_leer(pg, st, dia)
    S = json.loads(await pg.evaluate(GUARDADO, KEY))
    rf = REF.reparto(S, dia)
    revisar(P, V, S, dia, {'estado': 'termina_colon', 'mes': 0, 'dia': dia}, rf)
    fl = {r['id']: mon(r['amt']) for r in (V.get('month') or {}).get('rows', [])}
    Rp = await ev_espera(pg, PAGAR, ['d1', 'propuesto', 0, None])
    if Rp.get('pregunta'): await ev_espera(pg, TODO, False)
    S2 = json.loads(await pg.evaluate(GUARDADO, KEY))
    b1 = next((d['balance'] for d in S2['debts'] if d['id'] == 'd1'), None)
    R['c8d_termina_colon'] = {'ok': fl.get('d1') == 50000 and fl.get('d2') == 29999 and Rp.get('prop') == 50000 and b1 == 0,
                              'filas': fl, 'pide': Rp.get('prop'), 'saldo_d1_despues': b1,
                              'ref': {f['id']: f['muestra'] for f in rf['filas']}, 'ref_sin_colon': rf['sin_colon']}
    # 6bh.3 (texto final, 588077e1) · pagar lo exacto del banco (₡67,089.25 en la fila de ₡67,090 de e124) deja «Faltan ₡1»; ₡67,089 también
    for nom, cas, monto, quiere in (('c588_banco_exacto_falta_1', 'e124', 67089.25, False), ('c588_banco_sin_centimos_falta_1', 'e124', 67089, False),
                                    ('c588_banco_exacto_falta_1_b', 'e124b', 67089.25, False), ('c588_banco_sin_centimos_falta_1_b', 'e124b', 67089, False)):
        st, dia = F[cas]
        await cargar_leer(pg, st, dia)
        Rp = await ev_espera(pg, PAGAR, ['d1', 'banco', 0, monto])
        if Rp.get('pregunta'): await ev_espera(pg, TODO, False)
        S2 = json.loads(await pg.evaluate(GUARDADO, KEY))
        V = await cargar_leer(pg, S2, dia)
        S2 = json.loads(await pg.evaluate(GUARDADO, KEY))
        revisar(P, V, S2, dia, {'estado': nom, 'mes': 0, 'dia': dia}, REF.reparto(S2, dia))
        r = next((r for r in (V.get('month') or {}).get('rows', []) if r['id'] == 'd1'), None)
        ok = bool(r) and (r['done'] if quiere else (not r['done'] and mon(r['amt']) == 1))
        R[nom] = {'ok': ok, 'caso': cas, 'pagado': monto, 'se_anoto': len(S2['payments']) > len(st['payments']), 'pregunta': Rp.get('pregunta'), 'hoja_abierta': Rp.get('txt'), 'fila': r, 'ref': next((f['muestra'], f['ok']) for f in REF.reparto(S2, dia)['filas'] if f['id'] == 'd1')}
    # 6bh.3 b · la última cuota con céntimos: «Ya pagué» acepta ₡5,073 sobre ₡5,072.38, guarda ₡0.62 en `red` (no interés), la deuda
    # queda en ₡0; el historial dice ₡5,073 sin intereses; «Intereses en {año}» (P111) no sube; «Deshacer» vuelve a ₡5,072.38 exacto
    st, dia = F['cuota_red']
    V = await cargar_leer(pg, st, dia)
    S = json.loads(await pg.evaluate(GUARDADO, KEY))
    revisar(P, V, S, dia, {'estado': 'cuota_red', 'mes': 0, 'dia': dia}, REF.reparto(S, dia))
    fila = next((r['amt'] for r in (V.get('month') or {}).get('rows', []) if r['id'] == 'q'), None)
    Rp = await ev_espera(pg, PAGAR, ['q', 'propuesto', 0, None])
    if Rp.get('pregunta'): await ev_espera(pg, TODO, False)
    S2 = json.loads(await pg.evaluate(GUARDADO, KEY))
    pq = [p for p in S2['payments'] if p['debt'] == 'q']
    bq = next((d['balance'] for d in S2['debts'] if d['id'] == 'q'), None)
    # el historial de la deuda: la fila del pago, todo lo que dice
    hist = await pg.evaluate("""()=>{try{closeSheet(true)}catch(e){};shHist('q');const sh=document.getElementById('sheet');
      return [...sh.querySelectorAll('.row-btn')].filter(r=>r.querySelector('.amt')).map(r=>r.innerText.replace(/\\s+/g,' '));}""")
    # P111, por la interfaz: Progreso con la fila «Intereses en {año}» (escondida sin window.HC_INTERESES), tocarla y leer la hoja
    # v7.111 · spec 6cb, 3: la fila se va; el total del año está en la tarjeta #intCard (su primer monto) y la hoja abre con «Ver tus intereses ›»
    p111 = await pg.evaluate("""()=>{try{closeSheet(true)}catch(e){};window.HC_INTERESES=true;tab='progress';render(true);
      const L=I18N[S.lang]||I18N.es,pre=(L.int_row||'').split('{')[0].trim(),c=document.getElementById('intCard');
      const b=c?c.querySelector('[data-action=intereses]'):[...document.querySelectorAll('#view button,#view [data-action],#view .row-btn')].find(x=>pre&&x.innerText.trim().startsWith(pre));
      const tot=c?[...c.querySelectorAll('*')].find(e=>e.children.length===0&&/₡/.test(e.innerText)):null;
      if(!b)return {sin_fila:true,pre};const fila=(tot||b).innerText.replace(/\\s+/g,' ');b.click();const sh=document.getElementById('sheet');const t=sheetOpen()&&sh?sh.innerText.replace(/\\s+/g,' '):null;
      try{closeSheet(true)}catch(e){};window.HC_INTERESES=false;tab='today';render(true);return {fila,hoja:t};}""")
    # «Deshacer»: pagar otra vez desde el mismo estado y tocar el botón que sale después de anotar
    await cargar_leer(pg, st, dia)
    Rp2 = await ev_espera(pg, PAGAR, ['q', 'propuesto', 0, None])
    if Rp2.get('pregunta'): await ev_espera(pg, TODO, False)
    # Progreso › «Deshacer el último pago» y la confirmación
    des = await pg.evaluate("""()=>{try{closeSheet(true)}catch(e){};tab='progress';render(true);const L=I18N[S.lang]||I18N.es;
      /* v7.111 · spec 6cb: «Deshacer el último pago» pasa al final de la hoja «Historial de pagos» (shPays); antes, en la tarjeta de Progreso */
      let u=document.querySelector('#view [data-action="undo-pay"]');if(!u){const h=document.querySelector('#view [data-action="pays"]');if(h){h.click();u=document.querySelector('#sheetBody [data-action="undo-pay"]');}}
      if(!u)return null;u.click();
      const sh=document.getElementById('sheet'),txt=sh?sh.innerText.replace(/\\s+/g,' '):'';
      const b=[...document.querySelectorAll('#sheet button,#sheet [data-action],.confirm button,[role=dialog] button')].find(x=>x.innerText.trim()===L.undo);
      if(!b)return {pregunta:txt.slice(0,200),boton:null};const bt=b.innerText.trim();b.click();try{closeSheet(true)}catch(e){};tab='today';render(true);return {pregunta:txt.slice(0,200),boton:bt};}""")
    S3 = json.loads(await pg.evaluate(GUARDADO, KEY))
    bq3 = next((d['balance'] for d in S3['debts'] if d['id'] == 'q'), None)
    p111_num = mons((p111 or {}).get('fila')) + [mon((p111 or {}).get('hoja'))]   # la fila de Progreso y el total grande de la hoja
    hfila = [h for h in hist if '5,073' in h]
    R['c6bh3b_cuota_red'] = {
        'ok': mon(fila) == 5073 and len(pq) == 1 and pq[0]['total'] == 5073 and (pq[0].get('interest') or 0) == 0 and abs((pq[0].get('red') or 0) - 0.62) < 0.005 and bq == 0,
        'fila': fila, 'pago': pq, 'saldo_despues': bq}
    R['c6bh3b_historial_sin_interes'] = {'ok': len(hfila) == 1 and all(x in (5073, 0) for x in mons(hfila[0])), 'filas': hist}
    R['c6bh3b_p111_cero'] = {'ok': bool(p111) and not p111.get('sin_fila') and len(p111_num) >= 2 and all(x == 0 for x in p111_num), 'p111': p111}
    R['c6bh3b_deshacer_exacto'] = {'ok': bool(des and des.get('boton')) and bq3 == 5072.38 and not any(p['debt'] == 'q' for p in S3['payments']), 'boton': des, 'saldo': bq3,
                                   'pagos_q': [p for p in S3['payments'] if p['debt'] == 'q']}
    # 6bh.2 · «Ya pagué» con un pago del mes que viene: la fila pide ₡30,900; pagarlo anota ₡900 de interés y deja ₡0
    st, dia = F['yapague_mes_siguiente']
    V = await cargar_leer(pg, st, dia)
    S = json.loads(await pg.evaluate(GUARDADO, KEY))
    revisar(P, V, S, dia, {'estado': 'yapague_mes_siguiente', 'mes': 0, 'dia': dia}, REF.reparto(S, dia))
    r = next((r for r in (V.get('month') or {}).get('rows', []) if r['id'] == 't'), None)
    Rp = await ev_espera(pg, PAGAR, ['t', 'propuesto', 0, None])
    if Rp.get('pregunta'): await ev_espera(pg, TODO, False)
    S2 = json.loads(await pg.evaluate(GUARDADO, KEY))
    nv = [p for p in S2['payments'] if p['id'] != 'p1']
    bt = next((d['balance'] for d in S2['debts'] if d['id'] == 't'), None)
    R['c8d_yapague_mes_siguiente'] = {'ok': bool(r) and mon(r['amt']) == 30900 and len(nv) == 1 and nv[0]['interest'] == 900 and bt == 0,
                                      'fila': r and r['amt'], 'interes': Rp.get('int'), 'pago': nv[:1], 'saldo_despues': bt,
                                      'ref_interes': REF.interes_sugerido(S, S['debts'][0], 30900, dia)[0]}


async def main():
    t0 = time.time()
    nuevo = open(HTML, 'rb').read()
    vb, vbn = base_html() if BASE else (None, None)
    rng = random.Random(SEMILLA)
    P, B = Par(), {}
    R = {'resumen': 'v7109test', 'html': HTML, 'base': vbn, 'semilla': SEMILLA, 'n': N, 'meses': MESES}
    serie = {'pagos': 0, 'extras': 0, 'extras_intentos': 0, 'k287_notas': 0, 'k287_monto': 0.0, 'quitadas': 0, 'lecturas': 0, 'fuera_modelo': 0, 'pregunta_con_lo_propuesto': 0, 'pregunta_ej': [], 'p0_tipos': {}, 'corto': 0, 'banco_y_resto': 0, 'm2_lecturas': 0}
    maxs = []
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=CHROME)
        st0 = estado([], [], 0)
        pg = await abrir(br, servir(nuevo), 'nueva', st0, '2026-10-15')
        pgb = await abrir(br, servir(vb), 'base', st0, '2026-10-15') if BASE else None
        await fijos_correr(pg, pgb, P, R)
        solo = os.environ.get('V7109_SOLO')
        for k in range(N):
            if solo is not None and str(k) != solo: continue
            rng = random.Random(SEMILLA * 100003 + k)
            st, ym0, con = al_azar(rng, k)
            try:
                maxs.append(await un_estado(pg, pgb, P, B, st, ym0, k, rng, serie))
            except Exception as ex:
                ERRS.append(('prueba', f'estado {k}: {str(ex)[:300]}'))
        await br.close()
    for d in TMP: shutil.rmtree(d, True)
    R['serie'] = serie
    R['p4_max_pedido_por_mes'] = [max((m[i] for m in maxs if len(m) > i), default=0) for i in range(MESES)]
    R['pares'] = P.d
    R['vs_base'] = B
    R['medidas'] = MED
    nq = P.d.get('nadie_queda_debiendo', {'n': 0, 'fallan': 0, 'max_dif': 0})
    R['nadie_queda_debiendo'] = {'filas_revisadas': nq['n'], 'fallan': nq['fallan'], 'peor_dif_colones': nq['max_dif'],
                                 'fallan_por_causa': NQC, 'peor': nq.get('ej_max') or nq.get('ej'), 'primera': nq.get('ej'), 'otras': nq.get('otros', []),
                                 'casos_fijos': {k: v['ok'] for k, v in R['nadie_queda_debiendo_fijos'].items()}}
    R['errores'] = ERRS[:10]
    puntos = {
        '0': ['p0_pago_se_anota', 'p0b_menos_de_un_colon_no_se_anota', 'nadie_queda_debiendo', 'm1_pregunta_sin_faltar', 'm2_quincena_mitad1_filas', 'm2_quincena_mitad2_filas',
              'b4_caja_baja_vs_historial', 'b4_caja_horas_vs_historial'],
        'ref': [k for k in P.d if k.startswith('ref_')],
        '1': ['p1_falta_banco', 'p1_ok_banco'],
        '2': [k for k in P.d if k.startswith('p2_')],
        '3': [k for k in P.d if k.startswith('p3_')],
        '4': ['p4_saldos', 'p4_pedido_vs_motor', 'arrastre_queda_en_cero'],
    }
    R['puntos'] = {k: {n: P.d[n]['fallan'] for n in v if n in P.d} for k, v in puntos.items()}
    R['puntos']['5'] = R['p5_azar18']['ok']
    R['puntos']['6'] = R['p6_e124']['ok'] and R['p6_spec6bd3']['ok']
    R['puntos']['k065'] = R['k065_futuro_solo']['ok']
    nuevos = ('c6bh3b_cuota_red', 'c6bh3b_historial_sin_interes', 'c6bh3b_p111_cero', 'c6bh3b_deshacer_exacto', 'c8d_termina_colon',
              'c588_banco_exacto_falta_1', 'c588_banco_sin_centimos_falta_1', 'c588_banco_exacto_falta_1_b', 'c588_banco_sin_centimos_falta_1_b',
              'c8d_yapague_mes_siguiente', 'a1_corto_quitada', 'a1_corto_614', 'm1_banco_y_resto', 'm2_quincena_c_quin', 'm3_camino_red', 'b1_tasa0_red',
              'm5_quincena_todo', 'b4_caja_red')
    for c in nuevos: R['puntos'][c] = R[c]['ok']
    ok = all(P.d.get(n, {'fallan': 0})['fallan'] == 0 for v in puntos.values() for n in v) and R['puntos']['5'] and R['puntos']['6'] and R['puntos']['k065']
    ok = ok and all(R['puntos'][c] for c in nuevos)
    ok = ok and all(P.d[n]['n'] > 0 for n in ('p1_falta_banco', 'p1_ok_banco', 'p4_saldos', 'p4_pedido_vs_motor', 'p2_tumes_pagado_vs_hoja', 'p2_hoy_fila') if True) if N >= 20 else ok
    ref_fallan = {k: v['fallan'] for k, v in P.d.items() if k.startswith('ref_')}
    R['ref_fallan'] = ref_fallan
    R['informativo'] = {'nota': 'no hace fallar ni cuenta para «pasa»: el interés que trae «Ya pagué» contra 8e.4/1431 con la base de 6l U2 y 6bh.2 (la persona puede cambiarlo; ver N2 de la Revisión)',
                        **INFO.d}
    R['arrastre'] = P.d.get('arrastre_queda_en_cero')
    if ESTRICTO:
        ok = ok and not any(ref_fallan.values())
    ok = ok and not ERRS
    R['pasa'] = ok
    R['segundos'] = round(time.time() - t0)
    print(json.dumps(R, ensure_ascii=False, indent=1))
    assert ok, 'v7109test falla: ' + json.dumps(R['puntos'], ensure_ascii=False)


if __name__ == '__main__':
    asyncio.run(main())
