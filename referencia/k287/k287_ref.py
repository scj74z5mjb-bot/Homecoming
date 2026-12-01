"""Referencia independiente de K287 · spec 6v8.129 (commit ace78de2 de claude/project-thread-lni42k).

El día 1 (o el primer día que se abre la app en un mes nuevo), cada deuda suma a su saldo el interés del mes
que terminó que el pago no cubrió, más la póliza que faltó (`pi + pf`), cuando la fila de ese mes quedó pagada.

Escrita SOLO desde el spec, sin abrir app/index.html ni las pruebas del Constructor. Cada regla cita su sección:
  · 6v8.129 puntos 1 a 5 y 8 (K287).
  · F1 · «La base del mes» y F1 · «El capital de un pago» (aclaraciones del 14 oct, 8b).
  · 8e.1 B (la rama «con su pago del mes completo») y 8e.4 (la póliza que falta).
  · 6by.2 (N2 este mes, umbral de ₡1, saldo > ₡0.005).
  · 6v8.126 punto 3 (K281: lo pagado no llega al interés que dice la hoja).
  · 6v8.121 puntos 1 y 10 (`estInterest`: en colones, a colones enteros; en dólares, en céntimos).
Lo que esta referencia NO cubre está en LEEME.md («Fuera de la referencia»). Los puntos que el spec no decide están en
LEEME.md («Hallazgos»); donde hubo que elegir, la elección se nombra con la letra del hallazgo (H1, H2...).

Uso:
  python3 k287_ref.py            corre los casos fijos (assert) y escribe casos-k287.json (N=200, SEMILLA=287)
  N=500 SEMILLA=7 python3 k287_ref.py --salida otro.json
Solo biblioteca estándar. Montos con Decimal; ningún float entra en una cuenta.
"""
import json
import os
import random
import sys
from decimal import Decimal as D, ROUND_HALF_UP, ROUND_CEILING

CENT = D('0.01')
MEDIO_CENT = D('0.005')
MESES_ES = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre',
            'noviembre', 'diciembre']
MESES_EN = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October',
            'November', 'December']


def d(x):
    return x if isinstance(x, D) else D(str(x))


def cents(x):
    """C3: cada interés se redondea a céntimos. H1: mitad hacia arriba, sobre el valor exacto."""
    return d(x).quantize(CENT, rounding=ROUND_HALF_UP)


def mes_de(fecha):
    return fecha[:7]  # 'AAAA-MM'


def mes_siguiente(m):
    a, n = int(m[:4]), int(m[5:7])
    return f'{a + (n == 12)}-{1 if n == 12 else n + 1:02d}'


def meses_entre(desde, hasta_excl):
    m = desde
    while m < hasta_excl:
        yield m
        m = mes_siguiente(m)


def est_interest(f1, apr, moneda):
    """6v8.121 punto 10: el interés que dice la hoja «Ya pagué». Colones: a colones enteros. Dólares: céntimos."""
    x = d(f1) * d(apr) / D(1200)
    if moneda == 'USD':
        return x.quantize(CENT, rounding=ROUND_HALF_UP)
    return x.quantize(D(1), rounding=ROUND_HALF_UP)  # H1: mitad hacia arriba


def capital(p):
    """F1 (14 oct): el capital de un pago es su total menos el interés y la póliza, y nunca baja de 0."""
    return max(D(0), d(p['total']) - d(p.get('interes', 0)) - d(p.get('poliza', 0)))


def cuenta_del_mes(saldo_fin, pagos_regulares, deuda, mes, ultimo_saldo_a_mano=None):
    """La cuenta de 6v8.129 punto 1 para una deuda y un mes M ya terminado.

    saldo_fin: el saldo guardado al terminar M («el saldo de hoy» de 8e.1 B, visto desde el cierre).
    pagos_regulares: los pagos normales de M a esa deuda (monthRegK sin copias: ver «Fuera de la referencia»).
    Devuelve un dict con la suma (0 si no se suma) y los pasos, para que una prueba pueda decir dónde difiere.
    """
    moneda = deuda.get('moneda', 'CRC')
    apr = d(deuda['apr'])
    poliza_mes = d(deuda.get('poliza', 0))
    r = {'deuda': deuda['id'], 'mes': mes, 'suma': '0', 'por': None}
    if not pagos_regulares:
        r['por'] = 'sin_pagos'  # 6v8.129 punto 2: un mes sin pagos no suma nada
        return r
    cap = sum((capital(p) for p in pagos_regulares), D(0))
    f1 = d(saldo_fin) + cap  # F1: saldo de hoy + capital de los pagos normales del mes
    interes_f1 = cents(f1 * apr / D(1200))
    anotado_int = sum((d(p.get('interes', 0)) for p in pagos_regulares), D(0))
    anotado_pol = sum((d(p.get('poliza', 0)) for p in pagos_regulares), D(0))
    pi = max(D(0), interes_f1 - anotado_int)  # 6by.2 y 8e.1 B
    pf = max(D(0), poliza_mes - anotado_pol)  # 8e.4
    pagado = sum((d(p['total']) - d(p.get('poliza', 0)) for p in pagos_regulares), D(0))  # 6v8.126 punto 3
    est = est_interest(f1, apr, moneda)
    fila_pagada = any(p.get('era_todo') is True for p in pagos_regulares) or bool(deuda.get('_cubre', {}).get(mes))
    n2 = cap <= MEDIO_CENT and d(saldo_fin) > MEDIO_CENT  # 6by.2
    k281 = pagado < est - MEDIO_CENT  # 6v8.126 punto 3
    uno = D(1)  # ₡1 o US$1 (6v8.129 punto 1; 116-Q37)
    r.update({'f1': str(f1), 'interes_f1': str(interes_f1), 'est_hoja': str(est), 'anotado_interes': str(anotado_int),
              'anotado_poliza': str(anotado_pol), 'pagado_sin_poliza': str(pagado), 'capital': str(cap),
              'pi': str(pi), 'pf': str(pf), 'fila_pagada': fila_pagada, 'n2': n2, 'k281': k281,
              # Bordes: a menos de ₡0.01 del corte de 6v8.126 punto 3 o del umbral de ₡1 (sirve para mirar a mano).
              'borde': abs(pagado - (est - MEDIO_CENT)) < CENT or abs((pi + pf) - uno) < CENT})
    if not fila_pagada:
        r['por'] = 'fila_no_pagada'  # H2: punto 1, «con la fila pagada (x.paid)»
        return r
    if not (n2 or k281):
        r['por'] = 'cubrio'
        return r
    if pi + pf < uno:
        r['por'] = 'menos_de_1'
        return r
    ultimo_pago = max(p['fecha'] for p in pagos_regulares)
    if ultimo_saldo_a_mano is not None and ultimo_saldo_a_mano >= ultimo_pago:
        r['por'] = 'saldo_a_mano'  # 6v8.129 punto 3 (H3: el día, sin hora; «igual o posterior»)
        return r
    r['suma'] = str(pi + pf)  # punto 1: en céntimos, sin redondear
    r['por'] = 'suma'
    return r


def dinero(x, moneda):
    """8e: el monto de la fila con «+» delante y sin horas. H5: a la unidad entera, mitad hacia arriba."""
    v = d(x).quantize(D(1), rounding=ROUND_HALF_UP)
    s = f'{int(v):,}'
    return ('+₡' if moneda == 'CRC' else '+$') + s


def correr(caso):
    """Corre un caso: deudas + eventos fechados. Devuelve los saldos de cada mes (al abrir) y las filas del historial.

    Eventos (en orden de fecha; con la misma fecha, en el orden de la lista):
      {'fecha','tipo':'alta','deuda','saldo'}                     la deuda entra con ese saldo
      {'fecha','tipo':'pago','id','deuda','total','interes','poliza','era_todo'}   «Ya pagué» (normal)
      {'fecha','tipo':'extra','deuda','total'}                    «Me cayó plata extra»
      {'fecha','tipo':'saldo','deuda','valor'}                    el saldo escrito a mano
      {'fecha','tipo':'deshacer','id'}                            deshace un pago normal (8d)
      {'fecha','tipo':'pago_atrasado', ... como 'pago'}           «Ya pagué» con fecha de otro mes (8d); 'para' es esa fecha
      {'fecha','tipo':'abrir'}                                    abrir la app sin hacer nada
    Cada evento es un día en que la app está abierta: antes del primero de cada día corren los cierres (punto 2).
    """
    deudas = {x['id']: dict(x) for x in caso['deudas']}
    saldo = {}
    b0_sube = {k: D(0) for k in deudas}
    pagos = []  # pagos normales vivos: dict con 'fecha' (la del pago) y 'deuda'
    extras = []
    notas = {}  # (deuda, mes) -> {'monto': D, 'dia': fecha}
    a_mano = {}  # deuda -> lista de fechas en que se escribió el saldo a mano
    filas = []
    aperturas = []
    desde = None
    cerrado_hasta = None  # el primer mes que todavía no se cerró
    dia_abierto = None

    def regulares(deuda, mes):
        return [p for p in pagos if p['deuda'] == deuda and mes_de(p['fecha']) == mes]

    def ultimo_a_mano(deuda, mes):
        fs = [f for f in a_mano.get(deuda, []) if mes_de(f) == mes]
        return max(fs) if fs else None

    def se_cierra(k):
        x = deudas[k]
        return k in saldo and not x.get('cuotas') and not x.get('bienvenida') and not x.get('quitada')

    def cerrar(hoy):
        nonlocal cerrado_hasta
        for m in meses_entre(cerrado_hasta, mes_de(hoy)):
            for k in deudas:
                if not se_cierra(k):
                    continue
                r = cuenta_del_mes(saldo[k], regulares(k, m), deudas[k], m, ultimo_a_mano(k, m))
                if r['por'] == 'suma':
                    monto = d(r['suma'])
                    saldo[k] += monto
                    b0_sube[k] += monto  # punto 4: el saldo de inicio sube lo mismo
                    notas[(k, m)] = {'monto': monto, 'dia': hoy}
                    filas.append(fila(k, m, monto, hoy, d(r['pf'])))
            cerrado_hasta = mes_siguiente(m)

    def fila(k, m, monto, hoy, pf):
        x = deudas[k]
        n = int(m[5:7]) - 1
        return {'deuda': k, 'mes': m, 'fecha': hoy, 'monto': str(monto), 'texto_monto': dinero(monto, x.get('moneda', 'CRC')),
                'clave': 'dh_row_k287_ins' if pf > 0 else 'dh_row_k287',  # H6
                'month_es': MESES_ES[n], 'month_en': MESES_EN[n],
                'cuenta_en_pagaste': False, 'cuenta_en_historial_de_progreso': False}  # punto 5

    def rehacer(k, m, hoy):
        """8d: un pago de un mes cerrado cambió. Se rearma el saldo al final de M y se rehace su cuenta."""
        if not se_cierra(k) or m < desde or m >= cerrado_hasta:
            return
        nota = notas.get((k, m))
        if any(mes_de(f) > m for f in a_mano.get(k, [])):
            return  # punto 4 y 8 d: el saldo escrito a mano después del día 1 no se toca (H8)
        despues = sum((capital(p) for p in pagos if p['deuda'] == k and mes_de(p['fecha']) > m), D(0))
        sumas = sum((n_['monto'] for (kk, mm), n_ in notas.items() if kk == k and mm >= m), D(0))
        fin_m = saldo[k] + despues - sumas
        r = cuenta_del_mes(fin_m, regulares(k, m), deudas[k], m, ultimo_a_mano(k, m))
        nuevo = d(r['suma'])
        viejo = nota['monto'] if nota else D(0)
        if nuevo == viejo:
            return
        saldo[k] += nuevo - viejo
        b0_sube[k] += nuevo - viejo
        if nuevo > 0:
            notas[(k, m)] = {'monto': nuevo, 'dia': hoy}
        else:
            notas.pop((k, m), None)
        filas.append({'deuda': k, 'mes': m, 'fecha': hoy, 'rehecho': True, 'antes': str(viejo), 'monto': str(nuevo),
                      'texto_monto': dinero(nuevo, deudas[k].get('moneda', 'CRC')) if nuevo > 0 else None})

    for e in caso['eventos']:
        hoy = e['fecha']
        if hoy != dia_abierto:
            if desde is None:
                desde = caso.get('desde') or mes_de(hoy)  # punto 8 a
                cerrado_hasta = desde
            cerrar(hoy)
            dia_abierto = hoy
            aperturas.append({'fecha': hoy, 'saldos': {k: str(v) for k, v in saldo.items()}})
        t = e['tipo']
        if t == 'alta':
            saldo[e['deuda']] = d(e['saldo'])
        elif t == 'pago':
            p = dict(e)
            pagos.append(p)
            saldo[p['deuda']] -= capital(p)
        elif t == 'pago_atrasado':
            p = dict(e)
            p['fecha'] = e['para']
            pagos.append(p)
            saldo[p['deuda']] -= capital(p)
            rehacer(p['deuda'], mes_de(p['fecha']), hoy)
        elif t == 'deshacer':
            p = next(x for x in pagos if x.get('id') == e['id'])
            pagos.remove(p)
            saldo[p['deuda']] += capital(p)
            rehacer(p['deuda'], mes_de(p['fecha']), hoy)
        elif t == 'extra':
            extras.append(dict(e))
            saldo[e['deuda']] -= d(e['total'])
        elif t == 'saldo':
            saldo[e['deuda']] = d(e['valor'])
            a_mano.setdefault(e['deuda'], []).append(hoy)
        elif t == 'abrir':
            pass
        else:
            raise ValueError(t)
        aperturas[-1]['saldos'] = {k: str(v) for k, v in saldo.items()}
    return {'saldos_al_abrir': aperturas, 'filas': filas, 'b0_sube': {k: str(v) for k, v in b0_sube.items()},
            'saldo_final': {k: str(v) for k, v in saldo.items()},
            'notas': [{'deuda': k, 'mes': m, 'monto': str(n_['monto']), 'dia': n_['dia']} for (k, m), n_ in sorted(notas.items())]}


# ---------------------------------------------------------------- casos fijos (assert)

def tarjeta(saldo, apr, **kw):
    return dict({'id': 't', 'nombre': 'Tarjeta', 'apr': apr, 'minimo': 5000, 'moneda': 'CRC'}, **kw), saldo


def fijo(nombre, deuda, saldo0, pagos, abrir='2026-12-01', alta='2026-11-01', **extra):
    ev = [{'fecha': alta, 'tipo': 'alta', 'deuda': deuda['id'], 'saldo': str(saldo0)}]
    ev += pagos
    ev.append({'fecha': abrir, 'tipo': 'abrir'})
    return dict({'nombre': nombre, 'deudas': [deuda], 'eventos': ev}, **extra)


def pago(fecha, total, interes=0, poliza=0, era_todo=True, deuda='t', id_=None):
    return {'fecha': fecha, 'tipo': 'pago', 'id': id_ or f'p{fecha}{total}', 'deuda': deuda, 'total': str(total),
            'interes': str(interes), 'poliza': str(poliza), 'era_todo': era_todo}


def casos_fijos():
    c = []
    t, s = tarjeta(353524, 36)
    # El caso del borrador (directora 22:40Z) y 6v8.126 caso (c): ₡5,000 con ₡0 de interés y «Sí»: ₡359,129.72.
    c.append((fijo('borrador_353524', t, s, [pago('2026-11-13', 5000, 0)]), {'t': '359129.72'}, 1))
    # Lo mismo con «No, me falta pagar» (₡5,000 = el mínimo, la fila pide al menos el mínimo: H2, no se suma).
    c.append((fijo('borrador_con_no', t, s, [pago('2026-11-13', 5000, 0, era_todo=False)]), {'t': '348524'}, 0))
    # 6by.2: ₡700,000 al 36 %, ₡18,000 todo de interés y «Sí, era todo» → ₡703,000 (N2).
    t2, s2 = tarjeta(700000, 36, minimo=18000)
    c.append((fijo('n2_700000', t2, s2, [pago('2026-11-10', 18000, 18000)]), {'t': '703000'}, 1))
    # 6v8.121 punto 5 con «Sí»: ₡100,000 al 20 %, ₡30,000 con ₡0 de interés: llega al interés → nada.
    t3, s3 = tarjeta(100000, 20, minimo=30000)
    c.append((fijo('llega_100000', t3, s3, [pago('2026-11-10', 30000, 0)]), {'t': '70000'}, 0))
    # 6v8.121 punto 10, borde A con «Sí»: ₡353,520, pago ₡10,605.60, ₡0 escrito; la hoja dice ₡10,606: no llega → suma.
    t4, s4 = tarjeta(353520, 36)
    c.append((fijo('borde_A', t4, s4, [pago('2026-11-13', '10605.60', 0)]), {'t': '353520.00'}, 1))
    # Borde B con «Sí»: ₡353,513, pago ₡10,605; la hoja dice ₡10,605: llega → nada.
    t5, s5 = tarjeta(353513, 36)
    c.append((fijo('borde_B', t5, s5, [pago('2026-11-13', 10605, 0)]), {'t': '342908'}, 0))
    # 6v8.121 punto 10, póliza, con «Sí»: préstamo ₡500,000 al 24 %, póliza ₡3,000, pago ₡12,999.99 con póliza escrita.
    pr = {'id': 'p', 'nombre': 'Préstamo', 'apr': 24, 'minimo': 12000, 'poliza': 3000, 'moneda': 'CRC'}
    c.append((fijo('poliza_no_llega', pr, 500000, [pago('2026-11-13', '12999.99', 0, 3000, deuda='p')]),
              {'p': '500000.01'}, 1))
    c.append((fijo('poliza_llega', pr, 500000, [pago('2026-11-13', 13000, 0, 3000, deuda='p')]), {'p': '490000'}, 0))
    # 8e.4 y 6by.2: el mismo préstamo, ₡5,000 sin interés ni póliza escritos y «Sí»: suma ₡10,000 + ₡3,000 de póliza.
    c.append((fijo('poliza_falta', pr, 500000, [pago('2026-11-13', 5000, 0, 0, deuda='p')]), {'p': '508000'}, 1))
    # Punto 3: saldo escrito a mano el mismo día del último pago (o después): no se suma.
    caso = fijo('a_mano_despues', t, s, [pago('2026-11-13', 5000, 0),
                                         {'fecha': '2026-11-20', 'tipo': 'saldo', 'deuda': 't', 'valor': '360000'}])
    c.append((caso, {'t': '360000'}, 0))
    # Saldo a mano antes del último pago: se suma (F1 sale del saldo escrito más el capital del mes: H4).
    caso = fijo('a_mano_antes', t, s, [{'fecha': '2026-11-05', 'tipo': 'saldo', 'deuda': 't', 'valor': '353524'},
                                       pago('2026-11-13', 5000, 0)])
    c.append((caso, {'t': '359129.72'}, 1))
    # Punto 8 a: si la app con la regla se abre por primera vez el 1 dic, noviembre no se cierra.
    caso = fijo('desde_diciembre', t, s, [pago('2026-11-13', 5000, 0)], desde='2026-12')
    c.append((caso, {'t': '348524'}, 0))
    # Punto 8 b: «Faltan de anotar» no se cierra.
    tb = dict(t, bienvenida=True)
    c.append((fijo('bienvenida', tb, s, [pago('2026-11-13', 5000, 0)]), {'t': '348524'}, 0))
    # Punto 2: dos meses sin abrir; noviembre suma y diciembre (sin pagos) no.
    caso = fijo('dos_meses', t, s, [pago('2026-11-13', 5000, 0)], abrir='2027-01-09')
    c.append((caso, {'t': '359129.72'}, 1))
    # Punto 2: noviembre y diciembre, cada uno con su pago de ₡5,000 y «Sí»; se abre el 1 de cada mes.
    caso = fijo('dos_cierres', t, s, [pago('2026-11-13', 5000, 0), {'fecha': '2026-12-01', 'tipo': 'abrir'},
                                     pago('2026-12-13', 5000, 0)], abrir='2027-01-01')
    # dic: saldo guardado 359,129.72 − 5,000 = 354,129.72; F1 359,129.72; interés 10,773.89 → 364,903.61
    c.append((caso, {'t': '364903.61'}, 2))
    # Dólares: US$2,000 al 30 %, pago US$20 con US$0 de interés y «Sí»: interés US$50.00 → 2,030.
    td = {'id': 'u', 'nombre': 'Visa', 'apr': 30, 'minimo': 20, 'moneda': 'USD'}
    c.append((fijo('dolares', td, 2000, [pago('2026-11-13', 20, 0, deuda='u')]), {'u': '2030.00'}, 1))
    # Umbral de US$1: US$40 al 29.99 % (interés US$1.00 → 0.9997 → 1.00), pago US$0.50 todo interés... N2 y pi = 0.50 < 1.
    td2 = dict(td, apr='29.99', minimo=1)
    c.append((fijo('menos_de_1', td2, 40, [pago('2026-11-13', '0.50', '0.50', deuda='u')]), {'u': '40'}, 0))
    # 8d: deshacer en diciembre el pago de noviembre: la cuenta de noviembre se rehace (sin pago → 0) y la suma se quita.
    caso = fijo('deshacer', t, s, [pago('2026-11-13', 5000, 0, id_='x'), {'fecha': '2026-12-01', 'tipo': 'abrir'},
                                   {'fecha': '2026-12-02', 'tipo': 'deshacer', 'id': 'x'}], abrir='2026-12-03')
    c.append((caso, {'t': '353524.00'}, 1))
    return c


def comprobar_fijos():
    ok = 0
    malos = []
    for caso, esperado, n_filas in casos_fijos():
        r = correr(caso)
        bien = all(D(r['saldo_final'][k]) == D(v) for k, v in esperado.items()) and \
            len([f for f in r['filas'] if not f.get('rehecho')]) == n_filas
        ok += bien
        if not bien:
            malos.append({'caso': caso['nombre'], 'esperado': esperado, 'saldo_final': r['saldo_final'], 'filas': r['filas']})
    return ok, malos


# ---------------------------------------------------------------- casos al azar

def _sin_empate(f1, apr):
    """H1: la app redondea con números de coma flotante; en un empate exacto de medio céntimo o medio colón
    la referencia y la app pueden diferir sin error. Los casos al azar los evitan."""
    x = d(f1) * d(apr) / D(1200)
    return (x * 100) % 1 != D('0.5') and (x % 1) != D('0.5')


def caso_azar(rng, i):
    moneda = 'USD' if rng.random() < .2 else 'CRC'
    n = 1 + rng.randrange(3)
    deudas, ev = [], []
    for j in range(n):
        es_prestamo = rng.random() < .35
        apr = rng.choice([12, 18, 24, 30, 36, D('36.48'), 45, D('51.51')])
        if moneda == 'CRC':
            s0 = D(rng.randrange(50, 2000)) * 1000 + D(rng.randrange(0, 1000))
        else:
            s0 = D(rng.randrange(100, 5000)) + D(rng.randrange(0, 100)) / 100
        minimo = (s0 * D(rng.choice([2, 3, 4, 5])) / 100).quantize(D(1), rounding=ROUND_CEILING)
        poliza = (D(rng.randrange(500, 5000)) if moneda == 'CRC' else D(rng.randrange(1, 15))) if es_prestamo else D(0)
        x = {'id': f'd{j}', 'nombre': f'Deuda {j}', 'apr': str(apr), 'minimo': str(minimo), 'poliza': str(poliza),
             'moneda': moneda}
        if rng.random() < .07:
            x['bienvenida'] = True
        deudas.append(x)
        ev.append({'fecha': '2026-09-01', 'tipo': 'alta', 'deuda': x['id'], 'saldo': str(s0)})
    # Cuatro meses, de septiembre a diciembre; se abre el 1 (o más tarde) y a veces se salta un mes entero.
    meses = ['2026-09', '2026-10', '2026-11', '2026-12']
    saldo = {x['id']: d(ev[k]['saldo']) for k, x in enumerate(deudas)}
    pid = 0
    for m in meses:
        if m != '2026-09' and rng.random() < .8:
            ev.append({'fecha': f'{m}-{rng.choice(["01", "01", "02", "09"])}', 'tipo': 'abrir'})
        for x in deudas:
            k = x['id']
            npag = rng.choice([0, 1, 1, 1, 2, 3])
            dias = sorted(rng.sample(range(10, 28), npag))
            interes_f1 = None
            si = rng.random() < .65  # la fila se contesta «Sí, era todo» en el último pago
            # Con «No», lo pagado no llega al mínimo (H2); con «Sí», no pasa del mínimo (F5 A fuera: ver LEEME).
            tope = d(x['minimo']) - ((1 if moneda == 'CRC' else D('0.01')) if not si else 0)
            pagado = D(0)
            for t_, dia in enumerate(dias):
                f1 = saldo[k] + sum((capital(p) for p in ev if p.get('tipo') == 'pago' and p['deuda'] == k
                                     and mes_de(p['fecha']) == m), D(0))
                if interes_f1 is None:
                    interes_f1 = cents(f1 * d(x['apr']) / 1200)
                forma = rng.choice(['interes_cero', 'todo_interes', 'hoja', 'corto', 'medio'])
                base = d(x['minimo']) if rng.random() < .6 else interes_f1 * D(rng.choice(['0.3', '0.8', '0.99', '1', '1.2']))
                total = max(D(1), base.quantize(D(1) if moneda == 'CRC' else CENT, rounding=ROUND_HALF_UP))
                cabe = tope - pagado
                if cabe < (1 if moneda == 'CRC' else CENT):
                    break
                total = min(total, cabe)
                pol = min(total, d(x['poliza'])) if rng.random() < .7 else D(0)
                if forma == 'interes_cero':
                    inte = D(0)
                elif forma == 'todo_interes':
                    inte = total - pol
                elif forma == 'hoja':
                    inte = min(total - pol, est_interest(f1, x['apr'], moneda))
                elif forma == 'corto':
                    inte = ((total - pol) * D('0.5')).quantize(CENT)
                else:
                    inte = min(total - pol, interes_f1)
                inte = max(D(0), inte)
                pid += 1
                ev.append(pago(f'{m}-{dia}', total, inte, pol, era_todo=(si and t_ == len(dias) - 1), deuda=k,
                               id_=f'q{pid}'))
                saldo[k] -= capital(ev[-1])
                pagado += total
            if rng.random() < .08 and saldo[k] > 1000:
                v = (saldo[k] * D(rng.choice(['0.98', '1', '1.02']))).quantize(CENT)
                ev.append({'fecha': f'{m}-{rng.choice([5, 27, 28]):02d}', 'tipo': 'saldo', 'deuda': k, 'valor': str(v)})
                saldo[k] = v
            if rng.random() < .06 and saldo[k] > 2000:
                tot = (saldo[k] * D('0.1')).quantize(D(1))
                ev.append({'fecha': f'{m}-{rng.choice([11, 26])}', 'tipo': 'extra', 'deuda': k, 'total': str(tot)})
                saldo[k] -= tot
    ev.append({'fecha': '2027-01-0' + rng.choice('1239'), 'tipo': 'abrir'})
    ev.sort(key=lambda e: e['fecha'])  # estable: con la misma fecha queda el orden de arriba
    return {'nombre': f'azar-{i}', 'deudas': deudas, 'eventos': ev, 'desde': '2026-09'}


def generar(n, semilla):
    rng = random.Random(semilla)
    out = []
    i = 0
    while len(out) < n:
        c = caso_azar(rng, i)
        i += 1
        if _tiene_empate(c):  # H1: fuera los casos con alguna cuenta en un empate exacto
            continue
        c['esperado'] = correr(c)
        out.append(c)
    return out


def _tiene_empate(caso):
    deudas = {x['id']: x for x in caso['deudas']}
    hay = []
    orig = cuenta_del_mes

    def espia(saldo_fin, pagos_reg, deuda, mes, ultimo=None):
        r = orig(saldo_fin, pagos_reg, deuda, mes, ultimo)
        if 'f1' in r and not _sin_empate(d(r['f1']), deuda['apr']):
            hay.append(1)
        return r
    g = globals()
    g['cuenta_del_mes'] = espia
    try:
        correr(caso)
    finally:
        g['cuenta_del_mes'] = orig
    return bool(hay)


def main():
    ok, malos = comprobar_fijos()
    total = len(casos_fijos())
    print(json.dumps({'casos_fijos': f'{ok} de {total}', 'malos': malos}, ensure_ascii=False))
    assert not malos, f'{len(malos)} casos fijos fallan'
    n = int(os.environ.get('N', '200'))
    semilla = int(os.environ.get('SEMILLA', '287'))
    salida = sys.argv[sys.argv.index('--salida') + 1] if '--salida' in sys.argv else \
        os.path.join(os.path.dirname(os.path.abspath(__file__)), 'casos-k287.json')
    azar = generar(n, semilla)
    fijos = []
    for caso, esperado, n_filas in casos_fijos():
        c = dict(caso)
        c['esperado'] = correr(caso)
        fijos.append(c)
    with open(salida, 'w', encoding='utf-8') as f:
        json.dump({'spec': '6v8.129 en ace78de2', 'semilla': semilla, 'fijos': fijos, 'azar': azar}, f,
                  ensure_ascii=False, indent=1, sort_keys=True)
    sumas = sum(len([x for x in c['esperado']['filas'] if not x.get('rehecho')]) for c in azar)
    print(json.dumps({'azar': len(azar), 'filas_k287_en_azar': sumas, 'salida': salida}, ensure_ascii=False))


if __name__ == '__main__':
    main()
