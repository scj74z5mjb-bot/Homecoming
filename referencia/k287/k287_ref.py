"""Referencia independiente de K287 · spec 6v8.129 en 05a837fd (rama claude/project-thread-lni42k), versión 3.

El día 1 (o el primer día que se abre la app en un mes nuevo), cada deuda con al menos un pago normal en el mes que
terminó suma a su saldo el interés que lo pagado no cubrió, más la póliza que faltó (`pi + pf`).

Escrita SOLO desde el spec, sin abrir app/index.html, v8/js ni las pruebas del Constructor. Cada regla cita su sección:
  · 6v8.129 puntos 1 a 5 y 8 (K287), con H2 y H7 aprobados por Wil (2 dic 03:42:14Z), H3 (punto 3, votado 05:35:50Z;
    3 a aprobado 06:30:34Z) y H8 (punto 4, votado 05:35:20Z).
  · F1 · «La base del mes» y F1 · «El capital de un pago» (aclaraciones del 14 oct).
  · 8e.4 (la póliza que falta), 6by.2 (N2), 6v8.126 punto 3 (K281), 6v8.121 punto 10 (`estInterest`).
Lo que no cubre y los huecos que el spec deja están en LEEME.md. Donde el spec no decide, la referencia NO elige:
marca el caso (`por` = 'hueco_…') y el generador de casos al azar no lo produce.

Uso:
  python3 k287_ref.py            casos fijos (assert) y casos-k287.json (N=200, SEMILLA=287)
  N=500 SEMILLA=7 python3 k287_ref.py --salida otro.json
Solo biblioteca estándar. Montos con Decimal; ningún float entra en una cuenta.
"""
import json
import os
import random
import sys
from decimal import Decimal as D, ROUND_HALF_UP, ROUND_HALF_DOWN, ROUND_CEILING

CENT = D('0.01')
MEDIO_CENT = D('0.005')
MESES_ES = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre',
            'noviembre', 'diciembre']
MESES_EN = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October',
            'November', 'December']


def d(x):
    return x if isinstance(x, D) else D(str(x))


def es_empate(x, paso):
    """H1: el valor exacto cae justo en la mitad de un paso de redondeo. Ahí la app (números de coma flotante)
    puede redondear para cualquiera de los dos lados sin error; la referencia da los dos valores."""
    return (d(x) / paso) % 1 == D('0.5')


def redondear(x, paso, modo=ROUND_HALF_UP):
    return d(x).quantize(paso, rounding=modo)


def mes_de(fecha):
    return fecha[:7]


def mes_siguiente(m):
    a, n = int(m[:4]), int(m[5:7])
    return f'{a + (n == 12)}-{1 if n == 12 else n + 1:02d}'


def meses_entre(desde, hasta_excl):
    m = desde
    while m < hasta_excl:
        yield m
        m = mes_siguiente(m)


def capital(p):
    """F1 (14 oct): el capital de un pago es su total menos el interés y la póliza, y nunca baja de 0."""
    return max(D(0), d(p['total']) - d(p.get('interes', 0)) - d(p.get('poliza', 0)))


def cuenta_del_mes(saldo_fin, pagos_normales, deuda, mes, ultimo_saldo_a_mano=None, modo=ROUND_HALF_UP):
    """6v8.129 punto 1 para una deuda y un mes M terminado. `modo` solo cambia la mitad exacta (H1).

    saldo_fin: el saldo guardado al terminar M. pagos_normales: los de «Ya pagué» de M a esa deuda (no extra).
    """
    moneda = deuda.get('moneda', 'CRC')
    tasa = d(deuda['apr'])
    r = {'deuda': deuda['id'], 'mes': mes, 'suma': '0', 'por': None}
    if not pagos_normales:
        r['por'] = 'sin_pagos'  # punto 1 (voto 2 dic 00:50Z) y punto 2
        return r
    cap = sum((capital(p) for p in pagos_normales), D(0))
    f1 = d(saldo_fin) + cap  # F1
    exacto = f1 * tasa / D(1200)
    interes_f1 = redondear(exacto, CENT, modo)  # 6by.2 y 6v8.126 punto 3: «en céntimos»
    est = redondear(exacto, CENT if moneda == 'USD' else D(1), modo)  # 6v8.121 punto 10
    anot_int = sum((d(p.get('interes', 0)) for p in pagos_normales), D(0))
    anot_pol = sum((d(p.get('poliza', 0)) for p in pagos_normales), D(0))
    pi = max(D(0), interes_f1 - anot_int)  # 6by.2, 8e.1 B
    pf = max(D(0), d(deuda.get('poliza', 0)) - anot_pol)  # 8e.4
    pagado = sum((d(p['total']) - d(p.get('poliza', 0)) for p in pagos_normales), D(0))  # 6v8.126 punto 3
    k281 = pagado < est - MEDIO_CENT  # lo pagado no llega al interés de la hoja
    n2 = cap <= MEDIO_CENT and d(saldo_fin) > MEDIO_CENT  # 6by.2
    r.update({'f1': str(f1), 'interes_f1': str(interes_f1), 'est_hoja': str(est), 'anotado_interes': str(anot_int),
              'anotado_poliza': str(anot_pol), 'pagado_sin_poliza': str(pagado), 'capital': str(cap), 'pi': str(pi),
              'pf': str(pf), 'k281': k281, 'n2': n2,
              'empate': es_empate(exacto, CENT) or (moneda != 'USD' and es_empate(exacto, D(1)))})
    if pi + pf < 1:  # ₡1 o US$1
        r['por'] = 'menos_de_1'
        return r
    if not k281:
        # Punto 1: «Si lo pagado cubrió el interés del mes (llega al de la hoja «Ya pagué»), no se suma nada.»
        # Pero el mismo punto dice que vale en el caso N2 de 6by.2, que suma la póliza que falta aunque el interés
        # quede cubierto. Con N2 y póliza que falta, el spec se contradice (hueco HA del LEEME): no se elige.
        r['por'] = 'hueco_n2_poliza' if (n2 and pf >= 1) else 'cubrio'
        return r
    if ultimo_saldo_a_mano is not None:
        # Punto 3 con H3. ultimo_saldo_a_mano = (día, hora o None) del último saldo escrito a mano en M.
        dia_s, hora_s = ultimo_saldo_a_mano
        ultimo_pago = max(p['fecha'] for p in pagos_normales)
        if dia_s > ultimo_pago:
            r['por'] = 'saldo_a_mano'  # punto 3 y 3 a: un día posterior, gana lo escrito
            return r
        if dia_s == ultimo_pago:
            # 3 a: el mismo día, la hora desempata contra la hora en que se anotó el último pago de esa fecha (el
            # más tardío). 3 b: si el saldo o un pago de esa fecha no tiene hora, la regla del día: gana lo escrito.
            de_ese_dia = [p for p in pagos_normales if p['fecha'] == ultimo_pago]
            if hora_s is None or any(p.get('anot') is None for p in de_ese_dia):
                r['por'] = 'saldo_a_mano_sin_hora'
                return r
            if (dia_s, hora_s) > max(p['anot'] for p in de_ese_dia):
                r['por'] = 'saldo_a_mano_despues'  # escrito después del pago: gana lo escrito
                return r
            # escrito antes del pago: se suma (el caso de la tarjeta del voto)
        # Un día anterior al último pago: el punto 3 no frena (antes era el caso H4 de esta referencia).
    r['suma'] = str(pi + pf)  # en céntimos, sin redondear
    r['por'] = 'suma'
    return r


def texto_monto(x, moneda):
    """8 e: «+₡10,606». H5: el spec no dice la mitad ni los dólares; se da a la unidad, y la prueba no lo compara
    en una mitad exacta."""
    return ('+₡' if moneda == 'CRC' else '+$') + f'{int(redondear(x, D(1))):,}'


def correr(caso, modo=ROUND_HALF_UP):
    """Eventos en orden de fecha (con la misma fecha, en el orden de la lista):
      alta {deuda, saldo}            la deuda entra con ese saldo (b0 = saldo)
      abrir {}                       se abre (o se recarga) la app: corren los cierres pendientes y se toma una foto
      pago {id, deuda, total, interes, poliza}   «Ya pagué» con la fecha del evento
      pago_atrasado {…, para}        «Ya pagué» con fecha `para`, de un mes ya cerrado (8 d)
      deshacer {id}                  se deshace un pago normal (8 d)
      extra {deuda, total}           «Me cayó plata extra»
      saldo {deuda, valor, hora?}    el saldo escrito a mano (solo si cambia el número; b0 se mueve lo mismo)
    Pagos y saldos pueden llevar `hora` (HH:MM, 3 d); sin ella, la regla del día (3 b).
    La app también cierra al primer evento de un día nuevo (punto 2): todo evento pasa con la app abierta.
    """
    deudas = {x['id']: dict(x) for x in caso['deudas']}
    saldo, b0 = {}, {}
    pagos = []
    extras = []  # «Me cayó plata extra»: no cuentan en el punto 1, sí al rearmar el saldo de 8 d
    notas = {}  # (deuda, mes) -> {'monto', 'dia'}
    a_mano = {}
    filas, fotos, huecos = [], [], []
    desde = caso.get('desde')
    cerrado_hasta = None
    dia = None

    def normales(k, m):
        return [p for p in pagos if p['deuda'] == k and mes_de(p['fecha']) == m]

    def ultimo_a_mano(k, m):
        fs = [f for f in a_mano.get(k, []) if mes_de(f[0]) == m]
        return max(fs, key=lambda f: (f[0], f[1] or '')) if fs else None

    def se_cierra(k):
        x = deudas[k]
        return k in saldo and not x.get('cuotas') and not x.get('bienvenida') and not x.get('quitada')

    def anotar(r):
        if r['por'].startswith('hueco'):
            huecos.append({'deuda': r['deuda'], 'mes': r['mes'], 'hueco': r['por']})

    def cerrar(hoy):
        nonlocal cerrado_hasta
        for m in meses_entre(cerrado_hasta, mes_de(hoy)):
            for k in deudas:
                if not se_cierra(k):
                    continue
                r = cuenta_del_mes(saldo[k], normales(k, m), deudas[k], m, ultimo_a_mano(k, m), modo)
                anotar(r)
                if r['por'] == 'suma':
                    a = d(r['suma'])
                    saldo[k] += a
                    b0[k] += a  # punto 4
                    notas[(k, m)] = {'monto': a, 'dia': hoy}
                    filas.append(fila(k, m, a, hoy, d(r['pf'])))
            cerrado_hasta = mes_siguiente(m)

    def fila(k, m, a, hoy, pf):
        x = deudas[k]
        n = int(m[5:7]) - 1
        ins = pf >= MEDIO_CENT  # punto 5 (H6 cubierto, directora 2 dic 04:28Z): «_ins» solo si se sumó póliza que faltó
        return {'deuda': k, 'mes': m, 'fecha': hoy, 'monto': str(a), 'texto_monto': texto_monto(a, x.get('moneda', 'CRC')),
                'clave': 'dh_row_k287_ins' if ins else 'dh_row_k287',
                'month_es': MESES_ES[n], 'month_en': MESES_EN[n]}

    def rehacer(k, m0, hoy):
        """8 d con H7: se rehace M0 y, en orden, cada mes cerrado después."""
        if not se_cierra(k) or m0 < desde or m0 >= cerrado_hasta:
            return
        for m in meses_entre(m0, cerrado_hasta):
            # Punto 4 y 8 d: «si la persona escribió el saldo a mano después del día 1, no se toca». El día 1 es el del
            # cierre de M (3 c: la suma pasa al abrir, antes de que se pueda escribir un saldo ese día). H8 (voto de
            # Wil 05:35:20Z): el pago deshecho igual devuelve su capital (ya hecho arriba) y la nota no se toca.
            if any(f[0] >= mes_siguiente(m) + '-01' for f in a_mano.get(k, [])):
                continue
            # 8 d: «más el capital de los pagos de los meses siguientes (sin adelantos…)». Dice «los pagos», no «los
            # pagos normales» del punto 1: entra «Me cayó plata extra», que baja el saldo por todo su monto. Corrección
            # de esta referencia del 2 dic: la primera versión contaba solo los normales (ver LEEME, «Lo que corregí»).
            despues = sum((capital(p) for p in pagos if p['deuda'] == k and mes_de(p['fecha']) > m), D(0)) + \
                sum((d(x['total']) for x in extras if x['deuda'] == k and mes_de(x['fecha']) > m), D(0))
            sumas = sum((n_['monto'] for (kk, mm), n_ in notas.items() if kk == k and mm >= m), D(0))
            fin_m = saldo[k] + despues - sumas  # 8 d
            r = cuenta_del_mes(fin_m, normales(k, m), deudas[k], m, ultimo_a_mano(k, m), modo)
            anotar(r)
            nuevo = d(r['suma'])
            viejo = notas[(k, m)]['monto'] if (k, m) in notas else D(0)
            if nuevo == viejo:
                continue
            saldo[k] += nuevo - viejo
            b0[k] += nuevo - viejo
            if nuevo > 0:
                notas[(k, m)] = {'monto': nuevo, 'dia': hoy}
            else:
                notas.pop((k, m))
            filas.append({'deuda': k, 'mes': m, 'fecha': hoy, 'rehecho': True, 'antes': str(viejo), 'monto': str(nuevo),
                          'texto_monto': texto_monto(nuevo, deudas[k].get('moneda', 'CRC')) if nuevo > 0 else None})

    def foto(hoy):
        fotos.append({'fecha': hoy, 'saldo': {k: str(v) for k, v in saldo.items()},
                      'b0': {k: str(v) for k, v in b0.items()},
                      'notas': sorted([{'deuda': k, 'mes': m, 'monto': str(n_['monto']), 'dia': n_['dia']}
                                       for (k, m), n_ in notas.items()], key=lambda x: (x['deuda'], x['mes']))})

    for e in caso['eventos']:
        hoy = e['fecha']
        if hoy != dia:
            if desde is None:
                desde = mes_de(hoy)  # 8 a
            if cerrado_hasta is None:
                cerrado_hasta = desde
            cerrar(hoy)
            dia = hoy
        t = e['tipo']
        if t == 'alta':
            saldo[e['deuda']] = d(e['saldo'])
            b0[e['deuda']] = d(e['saldo'])
        elif t == 'abrir':
            foto(hoy)
        elif t in ('pago', 'pago_atrasado'):
            p = dict(e)
            p['fecha'] = e.get('para', hoy)
            p['anot'] = (hoy, e['hora']) if e.get('hora') else None  # H3: la hora en que se anotó (3 d: `anotT`)
            pagos.append(p)
            saldo[p['deuda']] -= capital(p)
            if mes_de(p['fecha']) < mes_de(hoy):
                rehacer(p['deuda'], mes_de(p['fecha']), hoy)
        elif t == 'deshacer':
            p = next(x for x in pagos if x['id'] == e['id'])
            pagos.remove(p)
            saldo[p['deuda']] += capital(p)
            if mes_de(p['fecha']) < mes_de(hoy):
                rehacer(p['deuda'], mes_de(p['fecha']), hoy)
        elif t == 'extra':
            saldo[e['deuda']] -= d(e['total'])
            extras.append(e)
        elif t == 'saldo':
            # Punto 3: «el día en que la persona cambia el saldo». Escribir el mismo número no es un cambio (H9).
            if d(e['valor']) != saldo[e['deuda']]:
                # b0 sube o baja lo mismo que el saldo, para que lo pagado no cambie (el mismo principio del punto 4).
                # No es regla de K287: es lo que la app ya hace al escribir el saldo (visto con la app corriendo:
                # ₡360,000 escrito con ₡5,000 pagados deja b0 en ₡365,000). Corrección de la v3; la v2 ponía b0 = valor.
                b0[e['deuda']] += d(e['valor']) - saldo[e['deuda']]
                saldo[e['deuda']] = d(e['valor'])
                a_mano.setdefault(e['deuda'], []).append((hoy, e.get('hora')))
        else:
            raise ValueError(t)
    foto(dia)
    return {'fotos': fotos, 'filas': filas, 'huecos': huecos, 'desde': desde}


def esperado(caso):
    """Lo que la prueba compara. Con un empate de H1 en alguna cuenta, también va la otra forma de redondear."""
    a = correr(caso, ROUND_HALF_UP)
    b = correr(caso, ROUND_HALF_DOWN)
    a['otra_mitad'] = None if b['fotos'] == a['fotos'] else b['fotos']
    return a


# ---------------------------------------------------------------- casos fijos (assert)

def deuda(id_='t', apr=36, minimo=5000, **kw):
    return dict({'id': id_, 'nombre': 'Tarjeta', 'apr': apr, 'minimo': minimo, 'moneda': 'CRC'}, **kw)


def pago(fecha, total, interes=0, poliza=0, k='t', id_=None, tipo='pago', **kw):
    return dict({'fecha': fecha, 'tipo': tipo, 'id': id_ or f'p{fecha}-{k}-{total}', 'deuda': k, 'total': str(total),
                 'interes': str(interes), 'poliza': str(poliza)}, **kw)


def saldo_(fecha, valor, hora=None, k='t'):
    e = {'fecha': fecha, 'tipo': 'saldo', 'deuda': k, 'valor': str(valor)}
    if hora:
        e['hora'] = hora
    return e


def abrir(f):
    return {'fecha': f, 'tipo': 'abrir'}


def caso(nombre, deudas, saldos, eventos, alta='2026-11-01', **kw):
    ev = [{'fecha': alta, 'tipo': 'alta', 'deuda': x['id'], 'saldo': str(s)} for x, s in zip(deudas, saldos)]
    ev.append(abrir(alta))
    return dict({'nombre': nombre, 'deudas': deudas, 'eventos': ev + eventos}, **kw)


def casos_fijos():
    """(caso, {deuda: saldo final}, filas K287 no rehechas, huecos esperados)."""
    t = deuda()
    pr = deuda('p', 24, 12000, nombre='Préstamo', poliza=3000)
    c = [
        # El caso del borrador (6v8.126 caso c): ₡353,524 al 36 %, ₡5,000 con ₡0 de interés y «Sí»: ₡359,129.72.
        (caso('borrador', [t], [353524], [pago('2026-11-13', 5000), abrir('2026-12-01')]), {'t': '359129.72'}, 1, 0),
        # H2 (Wil 2 dic 03:42:14Z): lo mismo con «No, me falta pagar» también suma. La respuesta no entra en la cuenta.
        (caso('borrador_con_no', [t], [353524], [pago('2026-11-13', 5000, respuesta='no'), abrir('2026-12-01')]),
         {'t': '359129.72'}, 1, 0),
        # 6by.2: ₡700,000 al 36 %, ₡18,000 todo de interés → ₡703,000.
        (caso('n2_700000', [deuda(minimo=18000)], [700000], [pago('2026-11-10', 18000, 18000), abrir('2026-12-01')]),
         {'t': '703000'}, 1, 0),
        # 6v8.121 punto 5: ₡100,000 al 20 %, ₡30,000 con ₡0 de interés: lo pagado llega al interés → nada.
        (caso('llega', [deuda(apr=20, minimo=30000)], [100000], [pago('2026-11-10', 30000), abrir('2026-12-01')]),
         {'t': '70000'}, 0, 0),
        # 6v8.121 punto 10, borde A: la hoja dice ₡10,606; ₡10,605.60 no llega → suma ₡10,605.60.
        (caso('borde_A', [t], [353520], [pago('2026-11-13', '10605.60'), abrir('2026-12-01')]), {'t': '353520.00'}, 1, 0),
        # Borde B: la hoja dice ₡10,605; ₡10,605 llega → nada.
        (caso('borde_B', [t], [353513], [pago('2026-11-13', 10605), abrir('2026-12-01')]), {'t': '342908'}, 0, 0),
        # 6v8.121 punto 10, póliza: ₡12,999.99 con ₡3,000 de póliza escrita no llega (₡9,999.99 contra ₡10,000).
        (caso('poliza_no_llega', [pr], [500000], [pago('2026-11-13', '12999.99', 0, 3000, 'p'), abrir('2026-12-01')]),
         {'p': '500000.01'}, 1, 0),
        (caso('poliza_llega', [pr], [500000], [pago('2026-11-13', 13000, 0, 3000, 'p'), abrir('2026-12-01')]),
         {'p': '490000'}, 0, 0),
        # Punto 3: saldo escrito a mano después del último pago: no se suma.
        (caso('a_mano_despues', [t], [353524], [pago('2026-11-13', 5000),
                                                {'fecha': '2026-11-20', 'tipo': 'saldo', 'deuda': 't', 'valor': '360000'},
                                                abrir('2026-12-01')]), {'t': '360000'}, 0, 0),
        # 8 a: si la app con la regla se abre por primera vez en diciembre, noviembre no se cierra.
        (caso('desde_diciembre', [t], [353524], [pago('2026-11-13', 5000), abrir('2026-12-01')], desde='2026-12'),
         {'t': '348524'}, 0, 0),
        # 8 b: «Faltan de anotar» no se cierra.
        (caso('bienvenida', [deuda(bienvenida=True)], [353524], [pago('2026-11-13', 5000), abrir('2026-12-01')]),
         {'t': '348524'}, 0, 0),
        # Punto 2: dos meses sin abrir; noviembre suma, diciembre (sin pagos) no.
        (caso('dos_meses', [t], [353524], [pago('2026-11-13', 5000), abrir('2027-01-09')]), {'t': '359129.72'}, 1, 0),
        # Punto 2: noviembre y diciembre con ₡5,000 cada uno. Dic: F1 ₡359,129.72, interés ₡10,773.89 → ₡364,903.61.
        (caso('dos_cierres', [t], [353524], [pago('2026-11-13', 5000), abrir('2026-12-01'), pago('2026-12-13', 5000),
                                             abrir('2027-01-01')]), {'t': '364903.61'}, 2, 0),
        # Dólares: US$2,000 al 30 %, US$20 sin interés → interés US$50.00.
        (caso('dolares', [deuda('u', 30, 20, moneda='USD')], [2000], [pago('2026-11-13', 20, k='u'), abrir('2026-12-01')]),
         {'u': '2030.00'}, 1, 0),
        # Umbral de US$1: US$40 al 29.99 % (interés US$1.00), US$0.50 todo interés: pi US$0.50 → nada.
        (caso('menos_de_1', [deuda('u', '29.99', 1, moneda='USD')], [40], [pago('2026-11-13', '0.50', '0.50', k='u'),
                                                                          abrir('2026-12-01')]), {'u': '40'}, 0, 0),
        # 8 d: deshacer el pago de noviembre en diciembre: la suma se quita.
        (caso('deshacer', [t], [353524], [pago('2026-11-13', 5000, id_='x'), abrir('2026-12-01'),
                                          {'fecha': '2026-12-02', 'tipo': 'deshacer', 'id': 'x'}, abrir('2026-12-02')]),
         {'t': '353524.00'}, 1, 0),
        # H7 (Wil 2 dic 03:42:14Z): deshacer en diciembre un pago de octubre con noviembre cerrado.
        # Oct: ₡353,524, ₡5,000 → +₡10,605.72 → ₡359,129.72. Nov: ₡5,000 → F1 ₡359,129.72, +₡10,773.89 → ₡364,903.61.
        # Deshacer oct (8 d): saldo de hoy ₡369,903.61 (vuelve el capital); fin de oct = 369,903.61 + 5,000 − 21,379.61
        # = ₡353,524; octubre queda sin pagos → 0, y el saldo baja ₡10,605.72.
        # Saldo 359,297.89; fin nov = 359,297.89 + 0 − 10,773.89 = 348,524 → F1 353,524, +₡10,605.72 → ₡359,129.72.
        (caso('h7_octubre', [t], [353524], [pago('2026-10-13', 5000, id_='o'), abrir('2026-11-01'),
                                            pago('2026-11-13', 5000), abrir('2026-12-01'),
                                            {'fecha': '2026-12-02', 'tipo': 'deshacer', 'id': 'o'}, abrir('2026-12-02')],
              alta='2026-10-01'), {'t': '359129.72'}, 2, 0),
        # 8 d con un extra después: noviembre ₡5,000 y ₡3,000 (₡0 de interés) → +₡10,605.72 → ₡356,129.72. Extra de
        # ₡100,000 el 10 dic → ₡256,129.72. El 12 dic se deshace el de ₡3,000 → ₡259,129.72. Fin de nov rearmado:
        # 259,129.72 + 100,000 (el extra de diciembre) − 10,605.72 = 348,524 → F1 353,524 → la misma suma: no cambia.
        # Sin contar el extra, F1 daba 253,524 y la suma bajaba ₡3,000.
        (caso('extra_y_deshacer', [t], [353524], [pago('2026-11-13', 5000), pago('2026-11-20', 3000, id_='y'),
                                                  abrir('2026-12-01'),
                                                  {'fecha': '2026-12-10', 'tipo': 'extra', 'deuda': 't', 'total': '100000'},
                                                  {'fecha': '2026-12-12', 'tipo': 'deshacer', 'id': 'y'}, abrir('2026-12-12')]),
         {'t': '259129.72'}, 1, 0),
        # ---- H3 (punto 3 y 3 a–3 c; voto 05:35:50Z, 3 a aprobado 06:30:34Z). Tarjeta al 36 %, ₡5,000 con ₡0 de interés.
        # El caso de la tarjeta: saldo ₡353,524 escrito el 13 nov a las 9 a. m., pago a las 3 p. m., «Sí» → ₡359,129.72.
        (caso('h3_tarjeta', [t], [350000], [saldo_('2026-11-13', 353524, '09:00'),
                                            pago('2026-11-13', 5000, hora='15:00', respuesta='si'), abrir('2026-12-01')]),
         {'t': '359129.72'}, 1, 0),
        # Inverso: el pago a las 9 a. m. y el saldo escrito a las 3 p. m. → gana lo escrito.
        (caso('h3_inverso', [t], [353524], [pago('2026-11-13', 5000, hora='09:00', respuesta='si'),
                                            saldo_('2026-11-13', 348600, '15:00'), abrir('2026-12-01')]),
         {'t': '348600'}, 0, 0),
        # 3 b: el saldo guardado sin hora → la regla del día: gana lo escrito.
        (caso('h3_saldo_sin_hora', [t], [350000], [saldo_('2026-11-13', 353524),
                                                   pago('2026-11-13', 5000, hora='15:00'), abrir('2026-12-01')]),
         {'t': '348524'}, 0, 0),
        # 3 b: el pago de esa fecha guardado sin hora → la regla del día.
        (caso('h3_pago_sin_hora', [t], [350000], [saldo_('2026-11-13', 353524, '09:00'), pago('2026-11-13', 5000),
                                                  abrir('2026-12-01')]),
         {'t': '348524'}, 0, 0),
        # 3 a: un día posterior al último pago, gana lo escrito aunque la hora sea más temprana.
        (caso('h3_dia_despues', [t], [353524], [pago('2026-11-13', 5000, hora='15:00'),
                                                saldo_('2026-11-14', 348600, '08:00'), abrir('2026-12-01')]),
         {'t': '348600'}, 0, 0),
        # Un día anterior al último pago: el punto 3 no frena → se suma.
        (caso('h3_dia_antes', [t], [350000], [saldo_('2026-11-12', 353524, '20:00'),
                                              pago('2026-11-13', 5000, hora='09:00'), abrir('2026-12-01')]),
         {'t': '359129.72'}, 1, 0),
        # 3 a: un pago con fecha del 13, anotado el 15, después del saldo escrito el 13 a las 9 a. m. → lo último es el pago.
        (caso('h3_atrasado', [t], [350000], [saldo_('2026-11-13', 353524, '09:00'),
                                             pago('2026-11-15', 5000, hora='10:00', tipo='pago_atrasado', para='2026-11-13'),
                                             abrir('2026-12-01')]),
         {'t': '359129.72'}, 1, 0),
        # H9 (lectura de «cambia», sin voto): escribir el mismo número que ya tiene no es un saldo escrito → se suma.
        (caso('h9_mismo_numero', [t], [353524], [pago('2026-11-13', 5000, hora='09:00'),
                                                 saldo_('2026-11-13', 348524, '15:00'), abrir('2026-12-01')]),
         {'t': '359129.72'}, 1, 0),
        # ---- H8 (punto 4; voto 05:35:20Z, «Como hoy: devuelve el pago»). El caso medido: suma del 1 dic, saldo escrito el
        # 5 dic en ₡360,000 y «Deshacer» del pago de ₡5,000 del 13 nov → ₡365,000; la nota de noviembre no se toca.
        (caso('h8_mano_despues', [t], [353524], [pago('2026-11-13', 5000, id_='x', hora='15:00'), abrir('2026-12-01'),
                                                 saldo_('2026-12-05', 360000, '10:00'),
                                                 {'fecha': '2026-12-06', 'tipo': 'deshacer', 'id': 'x', 'hora': '10:00'},
                                                 abrir('2026-12-06')]),
         {'t': '365000'}, 1, 0),
    ]
    return c


def comprobar_fijos():
    malos = []
    for cs, final, n_filas, n_huecos in casos_fijos():
        r = correr(cs)
        ult = r['fotos'][-1]['saldo']
        # Punto 4: sin saldos escritos a mano, el saldo de inicio es el del alta más lo que quedó sumado.
        ultima = {}
        for f in r['filas']:
            ultima[(f['deuda'], f['mes'])] = D(f['monto'])
        b0_ok = any(e['tipo'] == 'saldo' for e in cs['eventos']) or all(
            D(r['fotos'][-1]['b0'][e['deuda']]) == D(e['saldo']) + sum((a for (k, _), a in ultima.items() if k == e['deuda']), D(0))
            for e in cs['eventos'] if e['tipo'] == 'alta')
        bien = b0_ok and all(D(ult[k]) == D(v) for k, v in final.items()) and \
            len([f for f in r['filas'] if not f.get('rehecho')]) == n_filas and len(r['huecos']) == n_huecos
        if not bien:
            malos.append({'caso': cs['nombre'], 'esperado': final, 'saldo': ult, 'filas': r['filas'], 'huecos': r['huecos']})
    return len(casos_fijos()) - len(malos), malos


# ---------------------------------------------------------------- casos al azar

def caso_azar(rng, i):
    """Cuatro meses (sep a dic 2026) y la apertura de enero. Cada pago y cada saldo escrito lleva hora (3 d), salvo
    uno de cada diez, que va sin hora (3 b). Lo que el generador evita, y por qué:
    · pagos de un mes que pasan del mínimo (F5 A pide el plan: fuera de la referencia);
    · préstamos con un pago que no lleva la póliza entera (la directora, 2 dic 06:36Z: en Costa Rica el pago de un
      préstamo siempre la lleva); por eso un préstamo tiene a lo sumo un pago por mes y no se deshace;
    · un pago con fecha vieja a una deuda con saldo escrito a mano;
    · escribir a mano el mismo número que ya tiene (H9);
    · dos cosas a la misma hora del mismo día. Los empates de H1 se quedan, con los dos valores."""
    usd = rng.random() < .2
    paso = CENT if usd else D(1)
    deudas, ev = [], []
    hora = lambda: f'{rng.randrange(7, 21):02d}:{rng.randrange(60):02d}'
    for j in range(1 + rng.randrange(3)):
        prestamo = rng.random() < .35
        s0 = (D(rng.randrange(100, 5000)) + D(rng.randrange(100)) / 100) if usd else \
            (D(rng.randrange(50, 2000)) * 1000 + D(rng.randrange(1000)))
        minimo = redondear(s0 * D(rng.choice([2, 3, 4, 5])) / 100, D(1), ROUND_CEILING)
        pol = (D(rng.randrange(1, 15)) if usd else D(rng.randrange(500, 5000))) if prestamo else D(0)
        if prestamo:
            minimo = max(minimo, pol + paso * 10)
        deudas.append({'id': f'd{j}', 'nombre': f'Deuda {j}', 'apr': str(rng.choice([12, 18, 24, 30, 36, '36.48', 45, '51.51'])),
                       'minimo': str(minimo), 'poliza': str(pol), 'moneda': 'USD' if usd else 'CRC'})
        ev.append({'fecha': '2026-09-01', 'tipo': 'alta', 'deuda': f'd{j}', 'saldo': str(s0)})
    ev.append(abrir('2026-09-01'))
    vivos = []  # (id, deuda, mes) de pagos normales que se pueden deshacer
    pid = 0
    a_mano = set()
    tocadas = set()  # deudas con pago de fecha vieja
    usadas = set()  # (fecha, hora) ya usadas
    def hora_libre(f):
        while True:
            h = hora()
            if (f, h) not in usadas:
                usadas.add((f, h))
                return h
    for m in ['2026-09', '2026-10', '2026-11', '2026-12']:
        if m != '2026-09':
            if rng.random() < .15:
                continue  # un mes sin abrir: sin pagos, y el mes siguiente cierra dos
            ev.append(abrir(f'{m}-{rng.choice(["01", "01", "02", "09"])}'))
        for x in deudas:
            k = x['id']
            prestamo = d(x['poliza']) > 0
            dias = sorted(rng.sample(range(10, 27), rng.choice([0, 1, 1, 1] if prestamo else [0, 1, 1, 1, 2, 3])))
            pagado = D(0)
            for dia in dias:
                cabe = d(x['minimo']) - pagado
                if cabe < paso:
                    break
                base = d(x['minimo']) * D(rng.choice(['0.2', '0.5', '0.8', '1', '1']))
                total = min(cabe, max(paso, redondear(base, paso)))
                pol = d(x['poliza'])
                if prestamo:
                    total = max(total, pol + paso)  # la póliza entera y algo más
                forma = rng.choice(['cero', 'todo', 'medio', 'parte'])
                inte = {'cero': D(0), 'todo': total - pol, 'medio': redondear((total - pol) / 2, CENT),
                        'parte': redondear((total - pol) * D('0.9'), CENT)}[forma]
                pid += 1
                f = f'{m}-{dia:02d}'
                extra_h = {} if rng.random() < .1 else {'hora': hora_libre(f)}
                ev.append(pago(f, total, inte, pol, k, f'q{pid}', respuesta=rng.choice(['si', 'no', None]), **extra_h))
                if not prestamo:
                    vivos.append((f'q{pid}', k, m))
                pagado += total
            if rng.random() < .12 and k not in tocadas:
                # El saldo escrito: la mitad de las veces el mismo día de un pago (antes o después, por la hora).
                dia = rng.choice(dias) if (dias and rng.random() < .5) else rng.randrange(10, 29)
                f = f'{m}-{dia:02d}'
                extra_h = {} if rng.random() < .1 else {'hora': hora_libre(f)}
                ev.append(dict({'fecha': f, 'tipo': 'saldo', 'deuda': k, 'valor': 'X'}, **extra_h))  # valor: al correr
                a_mano.add(k)
            if rng.random() < .06:
                ev.append({'fecha': f'{m}-27', 'tipo': 'extra', 'deuda': k, 'total': 'X', 'hora': hora_libre(f'{m}-27')})
        # deshacer (también con saldo escrito: H8) o pagar con fecha vieja (sin saldo escrito), en un mes ya cerrado
        if m in ('2026-11', '2026-12') and rng.random() < .3:
            viejos = [v for v in vivos if v[2] < m]
            if viejos and rng.random() < .6:
                v = rng.choice(viejos)
                vivos.remove(v)
                ev.append({'fecha': f'{m}-28', 'tipo': 'deshacer', 'id': v[0], 'hora': '22:00'})
                ev.append(dict(abrir(f'{m}-28'), hora='23:00'))
            else:
                x = rng.choice(deudas)
                if x['id'] not in a_mano and d(x['poliza']) == 0:
                    mm = '2026-10' if m == '2026-11' else rng.choice(['2026-10', '2026-11'])
                    pid += 1
                    tot = redondear(d(x['minimo']) * D('0.3'), paso)
                    ev.append(pago(f'{m}-28', tot, 0, 0, x['id'], f'q{pid}', tipo='pago_atrasado', para=f'{mm}-25',
                                   hora='21:00'))
                    tocadas.add(x['id'])
                    ev.append(dict(abrir(f'{m}-28'), hora='23:00'))
    ev.append(abrir('2027-01-0' + rng.choice('1239')))
    # Orden: por día y, el mismo día, por hora (abrir sin hora va primero: a las 6 a. m.; sin hora, a las 11 a. m.).
    orden = {'alta': '00:00', 'abrir': '06:00'}
    ev.sort(key=lambda e: (e['fecha'], e.get('hora') or orden.get(e['tipo'], '11:00')))
    cs = {'nombre': f'azar-{i}', 'deudas': deudas, 'eventos': ev}
    # Valores que dependen del saldo del momento (saldo a mano y extra): se ponen corriendo la referencia hasta ahí.
    for j, e in enumerate(ev):
        if e.get('valor') == 'X' or e.get('total') == 'X':
            antes = correr({'deudas': deudas, 'eventos': ev[:j] + [abrir(e['fecha'])]})['fotos'][-1]['saldo'][e['deuda']]
            s = d(antes)
            if e['tipo'] == 'saldo':
                e['valor'] = str(redondear(s * D(rng.choice(['0.98', '0.99', '1.01', '1.02'])), CENT))
            else:
                e['total'] = str(max(paso, redondear(s * D('0.1'), paso)))
    return cs


def generar(n, semilla):
    rng = random.Random(semilla)
    out, i = [], 0
    while len(out) < n:
        cs = caso_azar(rng, i)
        i += 1
        r = esperado(cs)
        if r['huecos']:
            continue  # el generador no produce huecos del spec
        if any(d(v) < 0 for f in r['fotos'] for v in f['saldo'].values()):
            continue
        cs['esperado'] = r
        out.append(cs)
    return out, i


def main():
    ok, malos = comprobar_fijos()
    print(json.dumps({'casos_fijos': f'{ok} de {len(casos_fijos())}', 'malos': malos}, ensure_ascii=False))
    assert not malos, f'{len(malos)} casos fijos fallan'
    n = int(os.environ.get('N', '200'))
    semilla = int(os.environ.get('SEMILLA', '287'))
    salida = sys.argv[sys.argv.index('--salida') + 1] if '--salida' in sys.argv else \
        os.path.join(os.path.dirname(os.path.abspath(__file__)), 'casos-k287.json')
    azar, intentos = generar(n, semilla)
    fijos = []
    for cs, final, nf, nh in casos_fijos():
        c = dict(cs)
        c['esperado'] = esperado(cs)
        fijos.append(c)
    with open(salida, 'w', encoding='utf-8') as f:
        json.dump({'spec': '6v8.129 en 05a837fd', 'semilla': semilla, 'fijos': fijos, 'azar': azar}, f,
                  ensure_ascii=False, indent=1, sort_keys=True)
    sumas = sum(len([x for x in c['esperado']['filas'] if not x.get('rehecho')]) for c in azar)
    rehechas = sum(len([x for x in c['esperado']['filas'] if x.get('rehecho')]) for c in azar)
    empates = sum(1 for c in azar if c['esperado']['otra_mitad'])
    print(json.dumps({'azar': len(azar), 'intentos': intentos, 'filas_k287': sumas, 'rehechas_8d': rehechas,
                      'casos_con_empate_H1': empates, 'salida': salida}, ensure_ascii=False))


if __name__ == '__main__':
    main()
