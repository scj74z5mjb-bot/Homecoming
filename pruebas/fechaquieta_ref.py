#!/usr/bin/env python3
"""Modelo de referencia independiente: fecha en que se terminan de pagar las deudas.

Escrito solo desde spec-extracto.md (§3, C1-C7, F1-F7). Python 3 puro; dinero con Decimal.
"""
import random
from decimal import Decimal, ROUND_HALF_UP, ROUND_CEILING, getcontext

getcontext().prec = 60  # alcanza para saldo * tasa / 1200 sin perder el .5 exacto

CENT = Decimal('0.01')
TOPE_MESES = 1200  # C6


def dec(x):
    return x if isinstance(x, Decimal) else Decimal(str(x))


def c2(x):
    """Redondeo a céntimos (C3).
    SUPUESTO: .5 de céntimo sube (ROUND_HALF_UP). El spec no lo dice; es el redondeo
    de calculadora/JS (Math.round en positivos) y no el de banquero, y con Decimal no
    hay error de coma flotante que invente o esconda un .5."""
    return dec(x).quantize(CENT, rounding=ROUND_HALF_UP)


def techo(x):
    """Hacia arriba a unidades enteras (C4: colones o dólares enteros)."""
    return dec(x).to_integral_value(rounding=ROUND_CEILING)


def interes_mes(saldo, apr):
    """C1: saldo * tasa / 1200, a céntimos (C3)."""
    return c2(dec(saldo) * dec(apr) / Decimal(1200))


# --------------------------------------------------------------------------- simular
def simular(deudas, pago_mes, metodo, tope=TOPE_MESES, g=0, int1=None, orden1=None):
    """8d.1 (15 oct), agregado por otro agente desde el spec: `g` es lo pagado este mes a deudas
    quitadas (regla A). Con g > 0 el mes 1 usa el pago reducido
    max(min(pago_mes, suma de mínimos de las deudas que quedan), pago_mes - g); del mes 2 en adelante,
    el pago entero. Lo que falta en el mes 1 no pasa al mes siguiente. Con g = 0 nada cambia.
    8e.1 (15 oct, H1), agregado por otro agente desde el spec: `int1` (id -> monto) es el interés del
    mes 1 de cada deuda (lo arma `interes_mes1`). Una deuda que no está en `int1` cobra su interés de
    siempre. Solo vale en el mes 1; con int1 = None nada cambia.
    8e.9 (H8, 16 oct), agregado por otro agente desde el spec: `orden1` (id -> saldo) es el saldo con que empezó el mes
    de cada deuda, solo para ORDENAR el mes 1 (lo arma `saldos_para_ordenar`). «Para ordenar, a la deuda con plata extra
    este mes se le hace el mismo mes 1 del motor (interés y mínimo) desde su saldo con esa plata sumada; las demás se
    ordenan como siempre». Los montos siguen saliendo del saldo de `deudas`. Con orden1 = None nada cambia."""
    pago_mes = dec(pago_mes)
    g = dec(g)
    ds = []
    for i, d in enumerate(deudas):
        ds.append({'id': d['id'], 'idx': i, 'bal': dec(d['balance']), 'apr': dec(d['apr']),
                   'min': dec(d['min']), 'ins': dec(d.get('ins', 0)), 'cuota': bool(d.get('cuota', False)),
                   # SUPUESTO: «Faltan de anotar» (C2, 6l Q) no está en el dict del spec; la marco con
                   # la clave opcional 'faltan': True. Va de última en el orden y sí recibe lo de más.
                   'faltan': bool(d.get('faltan', False))})
    # §B "solo cuentan las deudas con saldo"
    ds = [d for d in ds if d['bal'] > 0]
    res = {'ok': False, 'short': False, 'never': False, 'meses': 0,
           'interes_total': Decimal(0), 'pagos': [], 'saldos': [], 'hits': [],   # hits (8e.3): mes a mes, a quién le llega lo de más
           'orden': []}   # orden (16 oct, 17c): mes a mes, el orden en que el mes reparte lo de más (C2), aunque no le llegue nada
    if not ds:
        res['ok'] = True  # C6 (aclaración 14 oct): sin deudas con saldo el plan tiene 0 meses
        return res

    total_ini = sum(d['bal'] for d in ds)   # saldo total al empezar el mes (C6)
    for m in range(1, tope + 1):
        # C2: primero el interés del mes sobre el saldo con que empezó el mes
        for d in ds:
            d['int'] = interes_mes(d['bal'], d['apr'])
            if m == 1 and int1 is not None and d['id'] in int1:
                # 8e.1 (H1): el interés del mes 1 es el que se le pasa (máx(anotado, interés de la base F1)).
                # SUPUESTO: ese interés también cuenta como «lo que debe ese mes» de C4 (el mínimo de una deuda
                # que debe menos que su mínimo); el spec habla del interés del mes, y el mes 1 tiene uno solo.
                d['int'] = dec(int1[d['id']])
            d['deuda_mes'] = d['bal'] + d['int']                # lo que debe (saldo + interés del mes)
            d['due'] = d['deuda_mes'] + d['ins']                # ...con la póliza
            # C4 (aclaración 14 oct) «alcanza» (§3): dueMin = ceil(min(min, póliza + saldo + interés))
            d['dueMin'] = techo(min(d['min'], d['due']))
            # C4 (aclaración 14 oct): en la cuenta le toca, además de su póliza, lo menor entre lo que
            # debe (saldo + interés) y su mínimo menos la póliza, con los céntimos escritos (sin techo).
            # SUPUESTO: si el mínimo es menor que la póliza, «mínimo - póliza» se toma como 0 (la póliza
            # igual se paga primero); con el mínimo >= póliza no se usa.
            d['parte_min'] = min(d['deuda_mes'], max(Decimal(0), d['min'] - d['ins']))
        suma_min = sum(d['dueMin'] for d in ds)
        if pago_mes < suma_min:                                 # §3 / C6 «alcanza»: no se simula
            res['short'] = True
            res['meses'] = 0
            res['pagos'] = []
            return res
        # 8d.1 (15 oct), agregado por otro agente desde el spec: pago del mes 1 con lo de las quitadas.
        # SUPUESTO: «las pólizas más los mínimos de las deudas que quedan» = suma de los mínimos en el
        # sentido de C4 (`dueMin`, que ya trae la póliza dentro porque el mínimo la incluye), de las
        # deudas con saldo que quedan en ese mes 1. La comparación «alcanza» de arriba sigue con el
        # pago entero (el piso garantiza que el reducido nunca baja de esos mínimos).
        if m == 1 and g > 0:
            pago_m = max(min(pago_mes, suma_min), pago_mes - g)
            # Ronda 6 de la revisión (16 oct, cazatest 5042), agregado por otro agente desde el spec: con el piso de 8d.1,
            # «Cuánto va a cada deuda» «muestra los mínimos» (los de C4, hacia arriba). `partes_del_mes` los toma de aquí.
            # SUPUESTO: el piso manda cuando el pago reducido queda por DEBAJO de los mínimos («nunca baja de»); si queda
            # justo en los mínimos, las filas salen del reparto, como con el pago al mes igual a los mínimos sin quitadas.
            res['piso1'] = pago_mes - g < min(pago_mes, suma_min)
            res['min1'] = {d['id']: d['dueMin'] for d in ds}
            res['due1'] = {d['id']: d['due'] for d in ds}
        else:
            pago_m = pago_mes

        # C2: se pagan las pólizas y los mínimos (con la parte del mínimo de C4, con céntimos)
        for d in ds:
            d['pago'] = d['ins'] + d['parte_min']
        # C4 (aclaración 14 oct): la diferencia entre el techo y los céntimos escritos (< ₡1 por deuda)
        # queda en lo de más, junto con el resto del presupuesto.
        resto = max(Decimal(0), pago_m - sum(d['pago'] for d in ds))

        # C2 (aclaración 14 oct): el orden se decide dentro del mes, DESPUÉS de sumar el interés y
        # pagar pólizas y mínimos, con el saldo que queda en ese momento. Sin compras a cuotas (C5).
        for d in ds:
            d['queda'] = d['due'] - d['pago']
        # 8e.9 (H8): en el mes 1, la deuda que empezó el mes con otro saldo (plata extra, o lo pagado de más de F5 A, que
        # cuenta como plata extra) se ordena con el mes 1 del motor desde ese saldo: interés (con 8e.5, el mayor entre ese
        # interés y el que ya trae `int1`, que nunca pasa del de ese saldo salvo por lo ya anotado) y mínimo (C4).
        # SUPUESTO: «el mismo mes 1 del motor» incluye la regla de 8e.5 cuando está puesta (int1).
        if m == 1 and orden1 is not None:
            for d in ds:
                sv = dec(orden1.get(d['id'], d['bal']))
                if sv == d['bal']:
                    continue
                iv = interes_mes(sv, d['apr'])
                if int1 is not None and d['id'] in int1:
                    iv = max(iv, dec(int1[d['id']]))
                dm = sv + iv
                d['queda'] = dm - min(dm, max(Decimal(0), d['min'] - d['ins']))   # = due - (póliza + parte del mínimo)
        cand = [d for d in ds if not d['cuota']]
        if metodo == 'snowball':
            # C2 (aclaración 14 oct): saldo menor; empate: la que está antes en la lista; «faltan» última
            cand.sort(key=lambda d: (d['faltan'], d['queda'], d['idx']))
        elif metodo == 'avalanche':
            # C2 (aclaración 14 oct): tasa mayor; misma tasa: saldo menor; empate: antes en la lista; «faltan» última
            cand.sort(key=lambda d: (d['faltan'], -d['apr'], d['queda'], d['idx']))
        else:
            raise ValueError(metodo)
        res['orden'].append([d['id'] for d in cand])
        hit = []
        for d in cand:                      # lo que sobra pasa a la siguiente en el mismo mes
            if resto <= 0:
                break
            falta = d['due'] - d['pago']
            if falta <= 0:
                continue
            x = min(resto, falta)
            d['pago'] += x
            resto -= x
            hit.append(d['id'])
        res['hits'].append(hit)

        # actualizar saldos: la póliza es gasto (no baja el saldo); el resto es capital
        total_fin = Decimal(0)
        pagos_mes = {}
        for d in ds:
            capital = d['pago'] - d['ins']
            d['bal'] = c2(d['bal'] + d['int'] - capital)
            if d['bal'] < 0:
                d['bal'] = Decimal(0)
            res['interes_total'] += d['int']
            if d['pago'] > 0:
                pagos_mes[d['id']] = d['pago']
            total_fin += d['bal']
        res['pagos'].append(pagos_mes)
        res['saldos'].append({d['id']: d['bal'] for d in ds})
        ds = [d for d in ds if d['bal'] > 0]

        if total_fin == 0:
            res['ok'] = True
            res['meses'] = m
            return res
        # C6 (aclaración 14 oct): «el saldo total no baja» se mira desde el mes 3: si al final del mes
        # el total no es menor que al empezar ese mes, el plan no termina.
        if m >= 3 and total_fin >= total_ini:
            res['never'] = True
            res['meses'] = 0  # SUPUESTO: sin fin, meses = 0
            return res
        total_ini = total_fin
    res['never'] = True  # tope de 1200 meses
    res['meses'] = 0
    return res


# --------------------------------------------------------------------------- F1
def _mes(fecha):
    return str(fecha)[:7]


def base_del_mes(deudas_hoy, pagos, hoy):
    """F1: saldo de hoy + capital de los pagos normales con fecha en el mes de hoy.
    Capital = total - interés - póliza (§2). Deuda quitada (no está en deudas_hoy): no entra.
    SUPUESTO: una deuda agregada este mes se marca con 'nueva': True (el dict del spec no trae fecha
    de alta) y entra con su saldo de hoy, sin sumar pagos.
    F1 (aclaración 14 oct): el capital de cada pago no baja de 0."""
    mes = _mes(hoy)
    capital = {}
    for p in pagos:
        if p.get('extra'):
            continue
        if _mes(p['date']) != mes:
            continue
        # F1 (aclaración 14 oct): el capital de un pago es total - interés - póliza y nunca baja de 0
        cap = max(Decimal(0), dec(p['total']) - dec(p.get('interest', 0)) - dec(p.get('ins', 0)))
        capital[p['debt']] = capital.get(p['debt'], Decimal(0)) + cap
    out = []
    for d in deudas_hoy:
        e = dict(d)
        bal = dec(d['balance'])
        if not d.get('nueva'):
            bal = bal + capital.get(d['id'], Decimal(0))
        e['balance'] = bal
        out.append(e)
    return out


def sumar_meses(ym, n):
    y, m = int(ym[:4]), int(ym[5:7])
    t = y * 12 + (m - 1) + n
    return '%04d-%02d' % (t // 12, t % 12 + 1)


def a_colones(x):
    """Colones enteros, .5 sube (mismo SUPUESTO que c2)."""
    return dec(x).quantize(Decimal(1), rounding=ROUND_HALF_UP)


def partes_del_mes(base, pago_mes, metodo, g=0, int1=None, orden1=None):
    """F5 propuesta A: «su parte del pago del mes» = lo que cada deuda recibe en el mes 1 de `simular`
    sobre la base del mes (póliza + mínimo + extra), a colones enteros por mayor resto para que las
    partes sumen exacto el presupuesto redondeado. Devuelve (dict id -> parte entera, resultado de simular).
    SUPUESTO: «el presupuesto redondeado» = la suma de lo que el mes 1 reparte, redondeada a colones
    (es el presupuesto cuando todo se gasta; si el mes 1 salda todo y sobra, sobra y no se reparte).
    SUPUESTO: en el mayor resto, un empate de restos lo gana la deuda que está antes en la lista.
    `int1` (16 oct, 8e.5 H4): el interés del mes 1 de cada deuda (lo arma `interes_h4`); None, como antes.
    `orden1` (16 oct, 8e.9 H8): los saldos para ordenar el mes 1 (`saldos_para_ordenar`); None, como antes."""
    r = simular(base, pago_mes, metodo, g=g, int1=int1, orden1=orden1)   # 8d.1 (15 oct): el mes 1 con el pago reducido por g
    if not r['ok'] or not r['pagos']:
        return None, r
    if r.get('piso1'):
        # Ronda 6 de la revisión (16 oct, cazatest 5042), agregado por otro agente desde el spec: con el piso de 8d.1 las filas
        # son los mínimos que se muestran (C4: hacia arriba a colones o dólares enteros; si debe menos, lo que debe, hacia arriba),
        # no el reparto del motor (que da los céntimos del techo como lo de más a la deuda del mes). Suman el pago del mes 1 (el piso).
        # Antes: Compra 1 $199.20 → $199 y los $0.80 a Tarjeta 4 → $308; pagando $199 la compra quedaba con $0.20 y la fecha se corría un mes.
        # «Con esto queda en cero» (`en_cero1`, lo usa `terminas`): la fila cubre lo que debe en el mes (saldo + interés + póliza).
        partes = {d['id']: r['min1'].get(d['id'], Decimal(0)) for d in base}
        r['en_cero1'] = {i for i, v in r['min1'].items() if v >= r['due1'][i]}
        return partes, r
    crudo = [(d['id'], r['pagos'][0].get(d['id'], Decimal(0))) for d in base]
    piso = {i: v.to_integral_value(rounding='ROUND_FLOOR') for i, v in crudo}
    meta = a_colones(sum(v for _, v in crudo))
    faltan = int(meta - sum(piso.values()))
    orden = sorted(range(len(crudo)), key=lambda k: (-(crudo[k][1] - piso[crudo[k][0]]), k))
    partes = dict(piso)
    for k in orden[:max(0, faltan)]:
        partes[crudo[k][0]] += 1
    return partes, r


def pagado_a_quitadas(deudas_hoy, pagos, hoy):
    """8d.1 (15 oct), agregado por otro agente desde el spec: g = lo pagado este mes (pagos normales,
    no «extra») a deudas cuyo id ya no está en `deudas_hoy`, cada deuda quitada redondeada a colones.
    El spec deja fuera los pagos de la bienvenida asignados con «¿A qué deuda fue?» (los cuenta F2).
    SUPUESTO: el dict de pagos no trae ese dato; lo marco con la clave opcional 'bienvenida_asignado':
    True y esos pagos no suman a g. Los de la bienvenida sin asignar sí entran (son pagos comunes)."""
    ids = set(d['id'] for d in deudas_hoy)
    mes = _mes(hoy)
    por_deuda = {}
    for p in pagos:
        if p.get('extra') or p.get('bienvenida_asignado'):
            continue
        if _mes(p['date']) != mes or p['debt'] in ids:
            continue
        por_deuda[p['debt']] = por_deuda.get(p['debt'], Decimal(0)) + dec(p['total'])
    return sum((a_colones(v) for v in por_deuda.values()), Decimal(0))


def interes_mes1(deudas_hoy, pagos, hoy, base_f1=None):
    """REGLA A de 8e.1 (la primera propuesta; el spec la cambió por B el 15 oct). Se deja solo para comparar
    (terminas(..., h1='A')): las pruebas muestran que con deudas quitadas y una pagada de más rompe F4.
    8e.1 A (15 oct, H1), agregado por otro agente desde el spec: en el mes 1 del plan desde la base, el
    interés de cada deuda es el mayor entre (a) el interés ya anotado este mes en sus pagos normales (no los
    «extra») y (b) el interés de su base F1 (saldo de hoy + capital de sus pagos normales de este mes), en
    céntimos, sin restar lo pagado de más ni la plata extra. Sin pagos normales este mes, (a) es 0 y queda
    (b): no cambia nada. Devuelve {id: interés} solo para las deudas con algún pago normal este mes (las otras
    cobran el interés de siempre sobre el saldo con que empieza el plan).
    SUPUESTO (lectura de «sin restar ... la plata extra»): (b) es el interés de la base F1 tal como la define
    F1 (el saldo de hoy ya trae la plata extra restada; no se le vuelve a sumar). Así lo lee también el modelo
    del revisor (`regla_interes.py`). La plata extra sola, sin pago normal, no cambia nada.
    SUPUESTO: una deuda agregada este mes ('nueva') usa también lo anotado en sus pagos normales de este mes."""
    if base_f1 is None:
        base_f1 = base_del_mes(deudas_hoy, pagos, hoy)
    mes = _mes(hoy)
    anotado = {}
    for p in pagos:
        if p.get('extra') or _mes(p['date']) != mes:
            continue
        anotado[p['debt']] = anotado.get(p['debt'], Decimal(0)) + dec(p.get('interest', 0))
    out = {}
    for d in base_f1:
        if d['id'] in anotado:
            out[d['id']] = max(anotado[d['id']], interes_mes(d['balance'], d['apr']))
    return out


def interes_h4(base_reparto, pagos, hoy):
    """8e.5 (H4, 16 oct), agregado por otro agente desde el spec: en el reparto del mes 1 (las filas de «Cuánto va a
    cada deuda», la parte de F5 A, la deuda del mes, «Lo de más va a» del mes 1 y «Empezás por»), el interés del mes de
    cada deuda es el mayor entre el del saldo con que arranca ESE reparto (en céntimos) y el ya anotado en sus pagos
    normales de este mes. `base_reparto` = la base F1 para las filas y la parte de F5 A; la base con F5 A para F6.
    La cuenta es la de la regla A de 8e.1 («es la regla A, pero solo para el reparto del mes 1»), con otra base:
    se pasa a `simular(..., int1=...)`, que también la usa para lo que se cobra (el mínimo o lo que debe, C4).
    Precisiones del 16 oct (spec 8e.5): una deuda que arranca el reparto en ₡0 no lleva interés (`simular` no la cuenta: solo entran las que tienen
    saldo), y lo que se cobra con esta regla cuenta para el piso de 8d.1 (`simular` arma el piso con `dueMin`, que ya trae este interés)."""
    return interes_mes1(None, pagos, hoy, base_f1=base_reparto)


def saldos_para_ordenar(deudas_hoy, pagos, hoy, base_f1=None):
    """8e.9 (H8, 16 oct), agregado por otro agente desde el spec: «el orden del reparto del mes 1 (cuál es la deuda del mes
    y a cuál pasa lo de más después) sale de los saldos con que empezó el mes: para cada deuda, su base F1 más el capital de
    su plata extra de este mes (el capital como en la aclaración F1)». Capital = total − interés − póliza, sin bajar de 0.
    Lo pagado de más de F5 A cuenta como plata extra (F5 A): ya está dentro de la base F1 (F1 suma el capital de todos los
    pagos normales), así que no se suma otra vez. SUPUESTO: es la lectura de «los saldos con que empezó el mes»; sumarlo
    dos veces (F1 + lo pagado de más) daría un saldo que la deuda nunca tuvo.
    SUPUESTO: una deuda agregada este mes ('nueva') también suma su plata extra (el spec dice «para cada deuda»).
    Devuelve {id: saldo}."""
    if base_f1 is None:
        base_f1 = base_del_mes(deudas_hoy, pagos, hoy)
    mes = _mes(hoy)
    cap = {}
    for p in pagos:
        if not p.get('extra') or _mes(p['date']) != mes:
            continue
        c = max(Decimal(0), dec(p['total']) - dec(p.get('interest', 0)) - dec(p.get('ins', 0)))
        cap[p['debt']] = cap.get(p['debt'], Decimal(0)) + c
    return {d['id']: dec(d['balance']) + cap.get(d['id'], Decimal(0)) for d in base_f1}


def hay_pagos_este_mes(pagos, hoy):
    """8e.1 B: «si este mes hay algún pago (normal, "Me cayó plata extra" o a una deuda quitada)»."""
    return any(_mes(p['date']) == _mes(hoy) for p in pagos)


def poliza_que_falta(d, pagos, fecha):
    """8e.4 (15 oct): la póliza que falta este mes = la del préstamo menos la ya anotada en sus pagos normales del mes
    de `fecha`, sin bajar de 0. Es lo que trae la hoja de «Ya pagué» en «Pólizas y cargos incluidos»."""
    ya = sum((dec(p.get('ins', 0)) for p in pagos if p['debt'] == d['id'] and not p.get('extra') and _mes(p['date']) == _mes(fecha)), Decimal(0))
    return max(Decimal(0), dec(d.get('ins', 0)) - ya)


def mes1_regla_b(deudas_hoy, pagos, hoy, partes, en_cero=()):
    """8e.1 B (15 oct, con la corrección del mismo día por la revisión del código), agregado por otro agente desde el
    spec: el mes 1 del plan termina donde quedás si pagás lo que falta de «Cuánto va a cada deuda». Deuda por deuda:
      - con su pago del mes completo (o pagada de más): el saldo de hoy;
      - con algo que falta (la fila, entera o lo que falta de un pago a medias): el saldo de hoy menos el capital de
        lo que falta = lo que falta − la póliza que falta este mes (8e.4) − el interés del mes que no se anotó (el de su
        base F1, en céntimos, menos el ya anotado). Si lo que falta no cubre ese interés y esa póliza (N2), el capital
        sale negativo y el saldo sube por lo que no cubre, como en el plan de siempre (F3);
      - sin fila (el plan no le da nada este mes y no tiene pagos normales): el saldo de hoy más el interés que falta anotar;
      - una fila que dice «con esto queda en cero» (`en_cero`: el plan del mes la deja en 0): ₡0.
    Los intereses (y las pólizas) del mes 1 son los ya anotados más los que faltan.
    «Lo que falta» de cada fila = máx(0, su parte (F5 A, `partes_del_mes` sobre la base F1, con 8d.1) − lo pagado
    este mes en pagos normales, a colones), como «Cuánto va a cada deuda» (spec 6l S «Pago a medias», P6 a).
    SUPUESTO (la letra del spec): con N2 sube también la póliza que lo que falta no cubre (capital = falta − póliza −
    interés, sin piso). En el plan de siempre la póliza no entra al saldo; solo pasa si lo que falta es menor que la póliza.
    SUPUESTO: una deuda con saldo de hoy 0 y algo que «falta» (pagada entera con plata extra) termina en 0.
    Devuelve (saldos al final del mes 1 {id: saldo}, interés del mes 1 {id: monto}, póliza del mes 1 {id: monto})."""
    mes = _mes(hoy)
    base = {d['id']: d['balance'] for d in base_del_mes(deudas_hoy, pagos, hoy)}
    fin, intereses, polizas = {}, {}, {}
    for d in deudas_hoy:
        regs = [p for p in pagos if p['debt'] == d['id'] and not p.get('extra') and _mes(p['date']) == mes]
        anotado = sum((dec(p.get('interest', 0)) for p in regs), Decimal(0))
        pol = sum((dec(p.get('ins', 0)) for p in regs), Decimal(0))
        pagado = a_colones(sum((dec(p['total']) for p in regs), Decimal(0)))
        parte = partes.get(d['id'], Decimal(0))
        falta = max(Decimal(0), parte - pagado)
        hoy_bal = dec(d['balance'])
        pend = max(Decimal(0), interes_mes(base[d['id']], d['apr']) - anotado) if hoy_bal > 0 else Decimal(0)
        if hoy_bal <= 0:
            fin[d['id']] = Decimal(0); intereses[d['id']] = anotado; polizas[d['id']] = pol
        elif falta > 0:
            ins = poliza_que_falta(d, pagos, hoy)
            cap = falta - ins - pend                       # sin piso: con N2 el saldo sube (corrección del 15 oct)
            fin[d['id']] = Decimal(0) if d['id'] in en_cero else max(Decimal(0), hoy_bal - cap)
            intereses[d['id']] = anotado + pend
            polizas[d['id']] = pol + ins
        elif parte <= 0 and not regs:                      # sin fila
            fin[d['id']] = hoy_bal + pend
            intereses[d['id']] = anotado + pend
            polizas[d['id']] = pol
        else:                                              # su pago del mes completo, o pagada de más
            fin[d['id']] = hoy_bal
            intereses[d['id']] = anotado
            polizas[d['id']] = pol
    return fin, intereses, polizas


def terminas(deudas_hoy, pagos, hoy, pago_mes, metodo, f5='A', h1='B', detalle=False, h4=False, h8=False):
    """F2/F5: simula desde la base del mes; mes 1 = mes de hoy; fin = mes de hoy + (N-1).
    f5='B': todo pago normal vuelve entero a la base (F5 decidido: pagar de más no adelanta).
    f5='A' (propuesta, por defecto): lo que los pagos normales de este mes a una deuda pasan de su
    parte del pago del mes cuenta como «Me cayó plata extra»: se resta de la base de esa deuda sin
    bajar de su saldo de hoy. Pagar la parte entera o menos no mueve la fecha.
    h1='B' (8e.1 B, 15 oct, por defecto): con algún pago este mes, el mes 1 termina donde quedás si pagás lo que
    falta de «Cuánto va a cada deuda» (`mes1_regla_b`) y el plan sigue desde ahí con el pago entero (8d.1 solo
    toca el mes 1, que ya está hecho). N = 1 + los meses que siguen. Sin pagos este mes, como siempre. Solo con
    f5='A' (con f5='B', la regla vieja de F5, el mes 1 sigue como antes: esa variante solo existe para las pruebas viejas).
    h1='A': la primera propuesta de 8e.1 (interés del mes 1 = máx(anotado, interés de la base F1)), para comparar.
    h1=False: la regla de antes de 8e (v7.61 en e9506e3), para ver que las pruebas fallan.
    «Cuánto va a cada deuda» (las partes de F5 A) no cambia con 8e.1.
    detalle=True devuelve (resultado de simular, base con F5 A) en vez del resumen: lo usan las pruebas de 8e.2
    (intereses de ¿Y si…?) y de F6 («Lo de más va a»). Con la regla B, el resultado junta el mes 1 de B con los
    meses que siguen; sus `hits` del mes 1 son los del plan desde la base de antes (F6: «a quién le llega lo de más
    este mes sigue saliendo del mes 1 del plan desde la base, como antes»).
    SUPUESTO: si el plan desde la base no se puede simular (short/never), la regla B no se aplica (no hay partes).
    h4=True (8e.5, 16 oct; agregado por otro agente desde el spec): el reparto del mes 1 cobra el interés de `interes_h4`:
    las partes (F5 A y las filas de la regla B, con su «queda en cero») con la base F1, y el mes 1 de «Lo de más va a»
    (los `hits` del mes 1) con la base con F5 A. El final del mes 1 de la regla B no cambia (`mes1_regla_b`), salvo por
    las filas nuevas. Solo con f5='A' y h1='B'. Con h4=False (por defecto), como antes: las otras pruebas no cambian.
    h8=True (8e.9, 16 oct; agregado por otro agente desde el spec): todos los repartos del mes 1 desde la base (las partes
    y filas de la regla B, con su «queda en cero», y el mes 1 de «Lo de más va a») se ORDENAN con `saldos_para_ordenar`
    (base F1 + capital de la plata extra de este mes); los montos no cambian de base. Desde el mes 2, como siempre.
    Solo con f5='A' y h1='B'. Con h8=False (por defecto), como antes."""
    if h1 is True:
        h1 = 'A'
    base = base_del_mes(deudas_hoy, pagos, hoy)
    base_f1 = base
    int1 = interes_mes1(deudas_hoy, pagos, hoy, base) if h1 == 'A' else None
    g = pagado_a_quitadas(deudas_hoy, pagos, hoy)   # 8d.1 (15 oct), agregado por otro agente desde el spec
    h4 = h4 and f5 == 'A' and h1 == 'B'
    i4 = (lambda b: interes_h4(b, pagos, hoy)) if h4 else (lambda b: None)
    h8 = h8 and f5 == 'A' and h1 == 'B'
    o1 = saldos_para_ordenar(deudas_hoy, pagos, hoy, base_f1) if h8 else None   # 8e.9 (H8): el orden del mes 1
    if f5 == 'A':
        partes, _ = partes_del_mes(base, pago_mes, metodo, g, int1=i4(base), orden1=o1)
        if partes is not None:  # SUPUESTO: si el plan no se puede simular (short/never) no hay partes: como B
            mes = _mes(hoy)
            pagado = {}
            for p in pagos:
                if p.get('extra') or _mes(p['date']) != mes:
                    continue
                pagado[p['debt']] = pagado.get(p['debt'], Decimal(0)) + dec(p['total'])
            nueva = []
            for d, h in zip(base, deudas_hoy):
                e = dict(d)
                if d['id'] in pagado:
                    sobra = a_colones(pagado[d['id']]) - partes.get(d['id'], Decimal(0))
                    if sobra > 0:
                        e['balance'] = max(dec(h['balance']), dec(d['balance']) - sobra)
                nueva.append(e)
            base = nueva
    elif f5 != 'B':
        raise ValueError(f5)
    if h4:
        int1 = i4(base)   # 8e.5: el mes 1 de «Lo de más va a» (F6) arranca de la base con F5 A
    r = simular(base, pago_mes, metodo, g=g, int1=int1, orden1=o1)   # 8d.1: mes 1 con el pago reducido; 8e.1 A: su interés; 8e.9: su orden
    if h1 == 'B' and f5 == 'A' and r['ok'] and hay_pagos_este_mes(pagos, hoy):
        partes, rp = partes_del_mes(base_f1, pago_mes, metodo, g, int1=i4(base_f1), orden1=o1)   # 8e.5: las filas, con la base F1; 8e.9: su orden
        if partes is not None:
            en_cero = rp['en_cero1'] if 'en_cero1' in rp else {i for i, v in rp['saldos'][0].items() if v == 0}   # con el piso de 8d.1, las filas son los mínimos
            fin, intereses, _pol = mes1_regla_b(deudas_hoy, pagos, hoy, partes, en_cero)
            sigue = [dict(d, balance=fin[d['id']]) for d in deudas_hoy]
            r2 = simular(sigue, pago_mes, metodo)          # meses 2 en adelante, «igual que siempre»
            rb = {'ok': r2['ok'], 'short': r2['short'], 'never': r2['never'],
                  'meses': (1 + r2['meses']) if r2['ok'] else 0,
                  'interes_total': sum(intereses.values(), Decimal(0)) + r2['interes_total'],
                  'pagos': [None] + r2['pagos'], 'saldos': [fin] + r2['saldos'],
                  'hits': r['hits'][:1] + r2['hits'], 'orden': r['orden'][:1] + r2['orden'], 'mes1': fin}
            r = rb
    if detalle:
        return r, base
    out = {'ok': r['ok'], 'short': r['short'], 'never': r['never'], 'N': r['meses'], 'fin': None}
    if r['ok'] and r['meses'] > 0:
        out['fin'] = sumar_meses(_mes(hoy), r['meses'] - 1)
    return out


def n_calendario(out):
    """v7.113 · spec 6bl.3 (Wilmer, 10 nov 02:20:32Z, «Meses de calendario en todo»): el «en N meses» que se ve es N = meses del plan − 1 (los meses de
    calendario entre este mes y el mes de la fecha «Terminás»). `terminas()` sigue devolviendo en 'N' los meses del plan (F2 antes de 6bl.3)."""
    return max(0, out['N'] - 1) if out['ok'] else out['N']


# --------------------------------------------------------------------------- C7
def caso_banco(monto, tasa, cuota_con_centimos, plazo):
    """C7: monto, tasa y cuota con céntimos del banco, sin mínimo redondeado.
    ok = (después del mes del plazo quedan menos de 1) y (último pago + ese resto está a menos de 1
    de la cuota). Último pago = el último pago mayor que 0 dentro del plazo.
    SUPUESTO: «quedan menos de ₡1» se mide sobre el saldo después del interés y el pago del mes
    número `plazo`; si el préstamo se saldó antes, el resto es 0 y el último pago sale chico (falla
    el segundo lado, que es justo lo que se busca)."""
    saldo = dec(monto)
    cuota = dec(cuota_con_centimos)
    ultimo = Decimal(0)
    interes = Decimal(0)
    saldado_en = None
    for m in range(1, plazo + 1):
        if saldo <= 0:
            break
        i = interes_mes(saldo, tasa)
        interes += i
        pago = min(cuota, saldo + i)
        saldo = c2(saldo + i - pago)
        ultimo = pago
        if saldo == 0 and saldado_en is None:
            saldado_en = m
    resto = saldo
    ok = (resto < 1) and (abs(ultimo + resto - cuota) < 1)
    return {'ok': ok, 'resto_tras_plazo': resto, 'ultimo_pago': ultimo,
            'detalle': {'saldado_en': saldado_en, 'interes_total': interes,
                        'dif_ultimo_mas_resto_vs_cuota': ultimo + resto - cuota}}


# --------------------------------------------------------------------------- pruebas
def D(x):
    return Decimal(str(x))


def deuda(id, balance, apr, min, ins=0, cuota=False, nueva=False):
    return {'id': id, 'balance': D(balance), 'apr': D(apr), 'min': D(min), 'ins': D(ins),
            'cuota': cuota, 'nueva': nueva}


def pago_normal(debt, date, total, interest=0, ins=0, extra=False):
    return {'debt': debt, 'date': date, 'total': D(total), 'interest': D(interest), 'ins': D(ins), 'extra': extra}


def gen_escenario(rng):
    n = rng.randint(1, 5)
    ds = []
    for i in range(n):
        bal = rng.randint(30, 3000) * 1000
        apr = rng.choice([0, 0, 12, 18.5, 24, 27, 36.48, 41.5, rng.randint(1, 40)])
        if rng.random() < 0.2:
            # compra a cuotas: sin interés, cuota = saldo / k
            k = rng.randint(2, 12)
            cuota = (bal // k // 1000 + 1) * 1000
            ds.append(deuda('d%d' % i, bal, 0, cuota, 0, cuota=True))
            continue
        mn = max(5000, int(bal * rng.choice([0.02, 0.03, 0.05, 0.1])) + rng.choice([0, 0.45, 0.45]))
        ins = rng.choice([0, 0, 0, rng.randint(1, 4) * 500])
        mn = max(mn, ins + 1000)
        ds.append(deuda('d%d' % i, bal, apr, D(mn), ins))
    return ds


def pago_de(ds, rng):
    sm = sum(techo(d['min']) for d in ds)
    return sm + rng.choice([0, 1000, 25000, 90000, 300000, D('1234.56')])


def aplicar_mes1(base, pago_mes, metodo, mes_pago):
    """Arma los registros de pagos que deja pagar lo planeado del mes 1 (con su interés y póliza).
    Devuelve (deudas con el saldo al final del mes 1, pagos)."""
    r = simular(base, pago_mes, metodo)
    pagos = []
    nuevo = []
    for d in base:
        p = r['pagos'][0].get(d['id'], Decimal(0))
        i = interes_mes(d['balance'], d['apr']) if D(d['balance']) > 0 else Decimal(0)
        if p > 0:
            pagos.append(pago_normal(d['id'], mes_pago, p, i, d['ins']))
        e = dict(d)
        e['balance'] = r['saldos'][0].get(d['id'], Decimal(0)) if D(d['balance']) > 0 else D(d['balance'])
        nuevo.append(e)
    return nuevo, pagos, r


def terminas_ingenuo(deudas_hoy, pagos, hoy, pago_mes, metodo):
    """Versión mala a propósito (simula desde el saldo de hoy y corre la fecha): para ver que
    las pruebas F3/F4/F5 SÍ pueden fallar."""
    r = simular(deudas_hoy, pago_mes, metodo)
    out = {'ok': r['ok'], 'short': r['short'], 'never': r['never'], 'N': r['meses'], 'fin': None}
    if r['ok'] and r['meses'] > 0:
        out['fin'] = sumar_meses(_mes(hoy), r['meses'] - 1)
    return out


def antes_o_igual(a, b):
    """Fechas 'YYYY-MM'; None = ya no hay deuda (N=0), que cuenta como lo más temprano."""
    return a is None or (b is not None and a <= b)


def terminas_sin_filtro_de_mes(deudas_hoy, pagos, hoy, pago_mes, metodo):
    """Mutante: suma el capital de pagos de CUALQUIER mes a la base (olvida 'en el mes de hoy')."""
    falsos = [dict(p, date=str(hoy)) for p in pagos]
    return terminas(deudas_hoy, falsos, hoy, pago_mes, metodo, f5='B')


def pruebas_banco():
    casos_resto = [  # los del extracto, con su resto
        (5310000, 17, '108514.12', 84, '0.65'),
        (531000, 27, '28875.90', 24, '0.02'),
    ]
    casos_ok = [
        (1062000, 17, '96859.45', 12), (1062000, 17, '26393.44', 60), (53500000, 7.5, '430992.36', 240),
        (10000, 24, '287.68', 60), (3000, 28, '206.02', 18), (2000000, 16.52, '98423.87', 24),
        (4000, 18.4, '200.47', 24),
    ]
    print('== C7 casos de banco ==')
    fallos = 0
    for monto, tasa, cuota, plazo, resto_esp in casos_resto:
        r = caso_banco(monto, tasa, cuota, plazo)
        print('  %s @%s%% x%d cuota %s -> ok=%s resto=%s (extracto: %s) ultimo=%s' % (
            monto, tasa, plazo, cuota, r['ok'], r['resto_tras_plazo'], resto_esp, r['ultimo_pago']))
        fallos += (not r['ok']) or (r['resto_tras_plazo'] != D(resto_esp))
    for monto, tasa, cuota, plazo in casos_ok:
        r = caso_banco(monto, tasa, cuota, plazo)
        print('  %s @%s%% x%d cuota %s -> ok=%s resto=%s ultimo=%s' % (
            monto, tasa, plazo, cuota, r['ok'], r['resto_tras_plazo'], r['ultimo_pago']))
        fallos += not r['ok']
    print('  -- misma prueba con la tasa +-0.25 (tienen que dar NO ok, si no la prueba no puede fallar) --')
    sensibles = 0
    total = 0
    for monto, tasa, cuota, plazo, _ in casos_resto:
        casos_ok.append((monto, tasa, cuota, plazo))
    for monto, tasa, cuota, plazo in casos_ok:
        for delta in (D('-0.25'), D('0.25')):
            r = caso_banco(monto, D(tasa) + delta, cuota, plazo)
            total += 1
            sensibles += (not r['ok'])
            print('    tasa %+.2f %s x%d: ok=%s resto=%s ultimo=%s (cuota %s)' % (
                delta, monto, plazo, r['ok'], r['resto_tras_plazo'], r['ultimo_pago'], cuota))
    assert fallos == 0, 'casos de banco con tasa correcta fallaron'
    assert sensibles == total, 'la prueba no distingue +-0.25 en %d de %d' % (total - sensibles, total)
    print('  OK: %d casos pasan con su tasa y %d/%d variantes +-0.25 fallan' % (len(casos_ok), sensibles, total))
    # solo plazo no alcanza: con menos interés, ¿el plazo sale igual?
    r = caso_banco(5310000, D('16.75'), '108514.12', 84)
    print('  (menos interés, 16.75%%: saldado_en=%s, ultimo=%s -> falla por el último pago, no por el plazo)' % (
        r['detalle']['saldado_en'], r['ultimo_pago']))


def pruebas_a_mano():
    print('== Casos chicos a mano ==')
    # Caso 1: una deuda ₡1,000 al 12 % (1 %/mes), mínimo ₡600, pago ₡600.
    #   Mes 1: interés 10.00 -> debe 1010.00; paga 600 -> queda 410.00
    #   Mes 2: saldo 410 < mínimo 600 -> mínimo = lo que debe = 410 + 4.10 = 414.10 (¢415 con techo);
    #          paga 414.10 -> 0. Meses = 2, interés total = 14.10.
    r = simular([deuda('a', 1000, 12, 600)], 600, 'snowball')
    assert r['ok'] and r['meses'] == 2 and r['interes_total'] == D('14.10'), r
    assert r['pagos'] == [{'a': D(600)}, {'a': D('414.10')}], r['pagos']
    print('  caso 1 ok:', r['meses'], 'meses, interés', r['interes_total'], r['pagos'])

    # Caso 2: bola de nieve, 0 %: A 1000 mín 100; B 500 mín 50; pago 300.
    #   M1: mínimos 150, sobran 150 a B (menor saldo): B 500-200=300, A 900.
    #   M2: B 300 -> 100 (de nuevo 200), A 800.
    #   M3: B(100): mín 50 + extra 50 = 100 -> 0; los otros 100 pasan a A el mismo mes: A paga 100+100 -> 600.
    #   M4: A 600-300=300. M5: A 300-300=0. Meses=5, sin intereses, 5 pagos de 300 (1500 en total).
    r = simular([deuda('A', 1000, 0, 100), deuda('B', 500, 0, 50)], 300, 'snowball')
    assert r['ok'] and r['meses'] == 5 and r['interes_total'] == 0, r
    assert r['pagos'][2] == {'B': D(100), 'A': D(200)}, r['pagos'][2]
    assert sum(sum(p.values()) for p in r['pagos']) == 1500
    print('  caso 2 ok: 5 meses; mes 3 =', r['pagos'][2])

    # Caso 3: compra a cuotas nunca recibe lo de más (C5). X 1000 mín 100; C 300 cuota 100 (cuota=True), pago 400.
    #   M1: X 1000-300=700 (100 + 200 de más), C 300-100=200.  M2: X 400, C 100.
    #   M3: mín X 100, C 100, sobran 200 -> X (aunque C tiene el menor saldo): X 400-300=100, C 0.
    #   M4: X 100 (saldo 100 no es < mín 100) paga 100 -> 0. Meses = 4.
    r = simular([deuda('X', 1000, 0, 100), deuda('C', 300, 0, 100, cuota=True)], 400, 'snowball')
    assert r['ok'] and r['meses'] == 4, r
    assert r['pagos'][0] == {'X': D(300), 'C': D(100)}, r['pagos'][0]
    print('  caso 3 ok: 4 meses; mes 1 =', r['pagos'][0])

    # Caso 4: avalancha: A 1000 al 10 %, B 1000 al 30 %, mín 100 cada una, pago 300 -> B recibe lo de más en M1.
    #   M1: interés A 8.33, B 25.00. A: 1000+8.33-100 = 908.33; B: 1000+25-200 = 825.00.
    r = simular([deuda('A', 1000, 10, 100), deuda('B', 1000, 30, 100)], 300, 'avalanche')
    assert r['saldos'][0] == {'A': D('908.33'), 'B': D('825.00')}, r['saldos'][0]
    print('  caso 4 ok: saldos fin M1', r['saldos'][0])

    # Caso 5: mínimo con céntimos del banco ₡96,859.45 cuenta ₡96,860 (C4); pago ₡96,859.45 no cubre -> short.
    r = simular([deuda('P', 1062000, 17, D('96859.45'))], D('96859.45'), 'snowball')
    assert r['short'] and not r['ok']
    r = simular([deuda('P', 1062000, 17, D('96859.45'))], 96860, 'snowball')
    assert r['ok'] and r['pagos'][0]['P'] == 96860
    print('  caso 5 ok: mínimo ₡96,859.45 -> ₡96,860 (short con 96,859.45)')

    # Caso 6: no termina: ₡1,000,000 al 36 % (₡30,000/mes de interés), mín = pago = ₡30,000 -> nunca baja.
    r = simular([deuda('T', 1000000, 36, 30000)], 30000, 'snowball')
    assert r['never'] and not r['ok'] and not r['short']
    print('  caso 6 ok: never')

    # Caso 7: .5 de céntimo: 1000.50 al 12 % -> 10.005 -> 10.01 con HALF_UP (banquero daría 10.00).
    assert interes_mes('1000.50', 12) == D('10.01')
    print('  caso 7 ok: interés 10.005 -> 10.01')

    # Caso 8: póliza sale primero y no baja el saldo: ₡1,000 al 0 %, mín 150 con póliza 50, pago 150.
    #   Capital por mes = 100; 10 meses.
    r = simular([deuda('L', 1000, 0, 150, ins=50)], 150, 'snowball')
    assert r['ok'] and r['meses'] == 10, r
    print('  caso 8 ok: póliza no baja el saldo,', r['meses'], 'meses')

    # Caso 10 (C4, aclaración 14 oct): mínimo con céntimos ₡100.50, deuda ₡1,000 al 0 %.
    #   «Alcanza»: dueMin = ceil(min(100.50, 1000)) = 101 -> con pago 100.99 es short, con 101 no.
    #   En la cuenta le toca 100.50 (céntimos escritos) y los 0.50 que sobran quedan en lo de más; como es
    #   la única deuda, los recibe: paga 101 en total y el saldo queda 899.
    r = simular([deuda('A', 1000, 0, D('100.50'))], D('100.99'), 'snowball')
    assert r['short'], r
    r = simular([deuda('A', 1000, 0, D('100.50'))], 101, 'snowball')
    assert r['ok'] and r['pagos'][0] == {'A': D('101.00')} and r['saldos'][0] == {'A': D('899.00')}, r
    # con dos deudas, los 0.50 van a la que ataca el orden, no a la del mínimo con céntimos:
    #   A 1000 mín 100.50 (más grande) y B 500 mín 100, pago 201. Mínimos en cuenta 200.50, sobra 0.50 -> B (saldo menor).
    r = simular([deuda('A', 1000, 0, D('100.50')), deuda('B', 500, 0, 100)], 201, 'snowball')
    assert r['pagos'][0] == {'A': D('100.50'), 'B': D('100.50')}, r['pagos'][0]
    print('  caso 10 ok: mínimo con céntimos, alcanza con ceil y sobra < 1 a lo de más')

    # Caso 11 (C2, aclaración 14 oct): el orden mira el saldo que queda DESPUÉS de pagar mínimos.
    #   A 1000 mín 900, B 500 mín 10, 0 %, pago 1000, bola de nieve. Después de los mínimos A queda en 100
    #   y B en 490; los 90 de lo de más van a A (saldo menor ahora), aunque al inicio A (1000) > B (500).
    r = simular([deuda('A', 1000, 0, 900), deuda('B', 500, 0, 10)], 1000, 'snowball')
    assert r['pagos'][0] == {'A': D(990), 'B': D(10)}, r['pagos'][0]
    # avalancha con la misma tasa: va primero el saldo menor que queda; empate total: la primera de la lista
    r = simular([deuda('A', 1000, 12, 100), deuda('B', 1000, 12, 100)], 300, 'avalanche')
    assert r['pagos'][0] == {'A': D(200), 'B': D(100)}, r['pagos'][0]
    r = simular([deuda('A', 1000, 12, 100), deuda('B', 900, 12, 100)], 300, 'avalanche')
    assert r['pagos'][0] == {'A': D(100), 'B': D(200)}, r['pagos'][0]
    # «Faltan de anotar» va de última aunque tenga el menor saldo
    f = deuda('F', 100, 0, 10); f['faltan'] = True
    r = simular([f, deuda('B', 5000, 0, 10)], 200, 'snowball')
    assert r['pagos'][0] == {'F': D(10), 'B': D(190)}, r['pagos'][0]
    print('  caso 11 ok: orden después de mínimos, empates por la lista, «faltan» de última')

    # Caso 12 (C6, aclaración 14 oct): sin deudas con saldo, 0 meses y ok.
    r = simular([deuda('Z', 0, 20, 100)], 0, 'snowball')
    assert r['ok'] and r['meses'] == 0
    r = terminas([], [], '2026-10-14', 0, 'snowball')
    assert r['ok'] and r['N'] == 0 and r['fin'] is None
    print('  caso 12 ok: sin deudas, 0 meses')

    # Caso 13 (F1, aclaración 14 oct): el capital de un pago nunca baja de 0. Pago de 5 con interés 10:
    #   capital = max(0, 5-10) = 0, no -5; la base no sube.
    b = base_del_mes([deuda('a', 100, 0, 10)], [pago_normal('a', '2026-10-02', 5, 10, 0)], '2026-10-14')
    assert b[0]['balance'] == D(100), b
    print('  caso 13 ok: capital >= 0')

    # Caso 9: terminas(): préstamo 600 al 0 %, mín 100, pago 100; hoy 2026-10-14, nada pagado: 6 meses -> 2027-03.
    r = terminas([deuda('p', 600, 0, 100)], [], '2026-10-14', 100, 'snowball', f5='B')
    assert r['N'] == 6 and r['fin'] == '2027-03', r
    print('  caso 9 ok:', r)


def pruebas_F(semilla=761, n=400):
    print('== F3 / F4 / F5 (aleatorias, semilla %d) ==' % semilla)
    rng = random.Random(semilla)
    hoy = '2026-10-14'
    sig = '2026-11-02'
    probados = {'F3a_entero': 0, 'F3b_medias': 0, 'F3c_extra': 0, 'F3c_extra_estricto': 0, 'F4': 0, 'F5': 0,
                'F5_extra_adelanta': 0, 'saltados': 0, 'saltados_capital_negativo': 0, 'ingenuo_F3_falla': 0, 'ingenuo_F4_falla': 0}
    while sum(v for k, v in probados.items() if k in ('F3a_entero',)) < n:
        ds = gen_escenario(rng)
        pm = pago_de(ds, rng)
        metodo = rng.choice(['snowball', 'avalanche'])
        fin0 = terminas(ds, [], hoy, pm, metodo)
        if not fin0['ok']:
            probados['saltados'] += 1
            continue
        # F3a: pagar lo planeado del mes (entero)
        hoy_ds, pagos, _ = aplicar_mes1(ds, pm, metodo, '2026-10-05')
        if any(p['total'] - p['interest'] - p['ins'] < 0 for p in pagos):
            # F1 recorta el capital a 0, pero el saldo del motor sí crece cuando el pago no cubre el
            # interés: F3/F4 con ese pago no son idénticos (ver «ambigüedades» del informe). Se cuentan aparte.
            probados['saltados_capital_negativo'] += 1
            continue
        a = terminas(hoy_ds, pagos, hoy, pm, metodo, f5='B')
        assert (a['fin'], a['N']) == (fin0['fin'], fin0['N']), ('F3 entero', ds, pm, metodo, a, fin0)
        probados['F3a_entero'] += 1
        ing = terminas_ingenuo(hoy_ds, pagos, hoy, pm, metodo)
        if (ing['fin'], ing['N']) != (fin0['fin'], fin0['N']):
            probados['ingenuo_F3_falla'] += 1
        # F3b: pagos a medias (capital al azar, con interés y póliza anotados), varias deudas
        hoy2, pagos2 = [], []
        for d in ds:
            e = dict(d)
            if rng.random() < 0.7:
                i = interes_mes(d['balance'], d['apr'])
                cap = (d['balance'] * D(rng.choice(['0.1', '0.37', '0.5', '0.9', '1']))).quantize(CENT)
                cap = min(cap, d['balance'])
                pagos2.append(pago_normal(d['id'], '2026-10-%02d' % rng.randint(1, 14), cap + i + d['ins'], i, d['ins']))
                e['balance'] = d['balance'] - cap
            hoy2.append(e)
        b = terminas(hoy2, pagos2, hoy, pm, metodo, f5='B')
        assert (b['fin'], b['N']) == (fin0['fin'], fin0['N']), ('F3 medias', ds, pagos2, b, fin0)
        probados['F3b_medias'] += 1
        # F5: pagar de más (toda la deuda de una) como pago normal no adelanta
        k = rng.randrange(len(ds))
        d = ds[k]
        i = interes_mes(d['balance'], d['apr'])
        hoy3 = [dict(x) for x in ds]
        hoy3[k]['balance'] = Decimal(0)
        pg = [pago_normal(d['id'], '2026-10-03', d['balance'] + i + d['ins'], i, d['ins'])]
        c = terminas(hoy3, pg, hoy, pm, metodo, f5='B')  # F5 con B: pagar de más como normal NO adelanta
        assert (c['fin'], c['N']) == (fin0['fin'], fin0['N']), ('F5', ds, c, fin0)
        probados['F5'] += 1
        # ...y el mismo dinero como EXTRA sí puede adelantar: fin igual o antes (F3)
        pe = [pago_normal(d['id'], '2026-10-03', d['balance'] + i + d['ins'], i, d['ins'], extra=True)]
        e = terminas(hoy3, pe, hoy, pm, metodo)
        assert e['ok'] and e['N'] <= fin0['N'] and antes_o_igual(e['fin'], fin0['fin']), ('F3 extra', ds, e, fin0)
        probados['F3c_extra'] += 1
        if e['N'] < fin0['N']:
            probados['F3c_extra_estricto'] += 1
            probados['F5_extra_adelanta'] += 1
        # extra parcial + normal del plan
        hoy4, pagos4 = [], []
        for d in ds:
            x = dict(d)
            ex = (d['balance'] * D(rng.choice(['0', '0.2', '0.6']))).quantize(CENT)
            if ex > 0:
                pagos4.append(pago_normal(d['id'], '2026-10-07', ex, 0, 0, extra=True))
                x['balance'] = d['balance'] - ex
            hoy4.append(x)
        f = terminas(hoy4, pagos4, hoy, pm, metodo)
        assert f['ok'] and f['N'] <= fin0['N'] and antes_o_igual(f['fin'], fin0['fin']), ('F3 extra parcial', ds, pagos4, f, fin0)
        # F4: pasa al mes siguiente tras pagar lo planeado: misma fecha, N baja en 1
        if fin0['N'] >= 2:
            g = terminas(hoy_ds, pagos, sig, pm, metodo, f5='B')  # pagos de octubre ya no cuentan en noviembre
            assert g['fin'] == fin0['fin'] and g['N'] == fin0['N'] - 1, ('F4', ds, pm, metodo, g, fin0)
            probados['F4'] += 1
            gi = terminas_sin_filtro_de_mes(hoy_ds, pagos, sig, pm, metodo)
            if gi['fin'] != fin0['fin'] or gi['N'] != fin0['N'] - 1:
                probados['ingenuo_F4_falla'] += 1
    print('  ', probados)
    assert probados['ingenuo_F3_falla'] > 0 and probados['ingenuo_F4_falla'] > 0, 'las pruebas no detectan al ingenuo'
    assert probados['F5_extra_adelanta'] > 0, 'nunca se vio que un extra adelante la fecha'
    print('  OK: F3 (entero, a medias, extra), F4 y F5 pasan; dos mutantes fallan: simular desde el saldo de hoy rompe F3 (%d casos) y olvidar el filtro de mes rompe F4 (%d casos)' % (
        probados['ingenuo_F3_falla'], probados['ingenuo_F4_falla']))
    # F4 cuando NO se pagó lo planeado: la fecha puede correrse (honesto), nunca adelantarse
    rng = random.Random(7)
    corridas = 0
    for _ in range(300):
        ds = gen_escenario(rng)
        pm = pago_de(ds, rng)
        fin0 = terminas(ds, [], hoy, pm, 'snowball')
        if not fin0['ok'] or fin0['N'] < 2:
            continue
        r = terminas(ds, [], sig, pm, 'snowball')  # no se pagó nada en octubre: la base de noviembre = saldos iniciales
        assert r['fin'] is not None and r['fin'] >= fin0['fin'], (ds, r, fin0)
        corridas += r['fin'] is not None and r['fin'] > fin0['fin']
    print('  F4 sin pagar: la fecha se corrió en %d de 300 y nunca se adelantó' % corridas)


def pruebas_motor_invariantes(semilla=99, n=500):
    """Chequeos internos del simulador: el dinero cuadra mes a mes."""
    print('== Invariantes del simulador ==')
    rng = random.Random(semilla)
    vistos = 0
    for _ in range(n):
        ds = gen_escenario(rng)
        pm = pago_de(ds, rng)
        metodo = rng.choice(['snowball', 'avalanche'])
        r = simular(ds, pm, metodo)
        if not r['ok']:
            continue
        vistos += 1
        assert all(sum(p.values()) <= D(pm) for p in r['pagos'])
        # nunca se paga a una compra a cuotas más que su cuota, nunca más de lo que se debe
        for p in r['pagos']:
            for d in ds:
                if d['cuota'] and d['id'] in p:
                    assert p[d['id']] <= techo(d['min']), (d, p)
        # saldo final cero y cuenta total: pagado = deuda + intereses + pólizas pagadas
        tot_pagado = sum(sum(p.values()) for p in r['pagos'])
        pol = Decimal(0)
        for k, p in enumerate(r['pagos']):
            for d in ds:
                if d['id'] in p:
                    pol += d['ins']
        assert tot_pagado == sum(d['balance'] for d in ds) + r['interes_total'] + pol, (ds, tot_pagado)
    print('  OK: %d planes: pago <= presupuesto, cuotas <= su cuota, pagado = capital + intereses + pólizas' % vistos)


def pruebas_quitada_8d1():
    """8d.1 (15 oct), agregado por otro agente desde el spec: deuda quitada con pagos de este mes (regla A)."""
    print('== 8d.1 deuda quitada con pagos de este mes ==')
    hoy = '2026-10-14'
    T = deuda('T', 200000, 36, 20000)    # Tarjeta: interés del mes 200,000 x 36 / 1200 = 6,000
    P = deuda('P', 900000, 24, 40000)    # Préstamo: interés del mes 900,000 x 24 / 1200 = 18,000
    # A mano (bola de nieve, ₡100,000 al mes; mínimos 20,000 + 40,000 = 60,000):
    #   Con la quitada (regla A): el mes 1 tiene 100,000 - 40,000 = 60,000 (el piso, pólizas + mínimos = 60,000,
    #   da lo mismo). Todo va a los mínimos y no sobra nada: Tarjeta 200,000 + 6,000 - 20,000 = 186,000;
    #   Préstamo 900,000 + 18,000 - 40,000 = 878,000. Del mes 2 en adelante, 100,000 enteros: mes 2 Tarjeta
    #   186,000 + 5,580 - 20,000 - 40,000 (lo de más, saldo menor) = 131,580 y Préstamo 855,560; mes 3 Tarjeta
    #   75,527.40 y Préstamo 832,671.20. Termina en el mes 14 (oct. 2026 + 13 = nov. 2027). Lo comprobé aparte
    #   con una cuenta en coma flotante escrita a propósito sin este módulo.
    #   Sin la regla (mes 1 de 100,000): el mes 1 deja Tarjeta 146,000 y termina en el mes 13 = oct. 2027.
    #   Eso es lo que decía Tu plan antes (octubre) y el 3 nov pasaba a noviembre: lo que rompía F4.
    # La deuda «c» (Préstamo Chico): se pagó 40,000 el 3 oct, con 396 de interés. En la lista, con saldo 0 hoy,
    #   mínimo 40,000 y 12 % (396.04 de interés sobre los 39,604 de capital: el 12 % da 396.00 con 39,600),
    #   la base de c es 0 + 39,604 y el mes 1 le paga 40,000 de la misma bolsa de 100,000: a la Tarjeta y al
    #   Préstamo les quedan 60,000, igual que con la regla. A c le sobran 0.04 de saldo que se pagan en el mes 2.
    pg = [pago_normal('c', '2026-10-03', 40000, 396)]
    c0 = deuda('c', 0, 12, 40000)
    assert pagado_a_quitadas([T, P], pg, hoy) == 40000
    for met in ('snowball',):
        con_regla = terminas([T, P], pg, hoy, 100000, met)
        en_lista = terminas([T, P, c0], pg, hoy, 100000, met)
        assert con_regla['ok'] and (con_regla['N'], con_regla['fin']) == (14, '2027-11'), con_regla
        assert (en_lista['N'], en_lista['fin']) == (con_regla['N'], con_regla['fin']), (en_lista, con_regla)
        # la prueba tiene que poder fallar: sin la regla (g = 0) da oct. 2027, un mes antes
        sin = terminas([T, P], [], hoy, 100000, met)
        assert (sin['N'], sin['fin']) == (13, '2027-10'), sin
        assert (sin['N'], sin['fin']) != (con_regla['N'], con_regla['fin'])
    # las partes del mes (F5 A) con la regla: 20,000 y 40,000 (todo a mínimos), y suman el pago reducido 60,000
    base = base_del_mes([T, P], pg, hoy)
    partes, _ = partes_del_mes(base, 100000, 'snowball', 40000)
    assert partes == {'T': 20000, 'P': 40000}, partes
    partes0, _ = partes_del_mes(base, 100000, 'snowball', 0)
    assert partes0 == {'T': 60000, 'P': 40000}, partes0   # sin la regla la Tarjeta recibiría los 40,000 de más
    print('  (a) caso del spec ok: quitada = c en la lista con saldo 0 -> N=14, nov. 2027 (sin la regla: N=13, oct. 2027)')

    # (b) el piso: ₡100,000 a la quitada. g = 100,000 > 100,000 - 60,000, así que pago_mes - g = 0 queda por
    #   debajo de los mínimos (60,000): el mes 1 es máx(mín(100,000, 60,000), 0) = 60,000, no 0 ni negativo.
    #   Mismo mes 1 que en (a) -> mismo N y mes. Lo que falta (40,000) no pasa al mes 2.
    pg2 = [pago_normal('c', '2026-10-03', 100000, 396)]
    assert pagado_a_quitadas([T, P], pg2, hoy) == 100000
    r2 = terminas([T, P], pg2, hoy, 100000, 'snowball')
    assert (r2['N'], r2['fin']) == (14, '2027-11'), r2
    r2c = terminas([T, P, c0], pg2, hoy, 100000, 'snowball')   # c en la lista: base 99,604, sobran 60,000 de la parte
    assert (r2c['N'], r2c['fin']) == (14, '2027-11'), r2c
    # el mes 1 de la simulación con g = 100,000 reparte exactamente 60,000
    s1 = simular(base, 100000, 'snowball', g=100000)
    assert s1['pagos'][0] == {'T': D(20000), 'P': D(40000)} and s1['saldos'][0] == {'T': D(186000), 'P': D(878000)}
    # un g enorme (más que el pago del mes) tampoco baja de los mínimos ni arrastra al mes 2
    s2 = simular(base, 100000, 'snowball', g=10**9)
    assert s2['pagos'][0] == s1['pagos'][0] and s2['pagos'][1] == simular(base, 100000, 'snowball', g=40000)['pagos'][1]
    print('  (b) piso ok: con ₡100,000 a la quitada el mes 1 queda en los mínimos (60,000) y el resto no pasa al mes 2 -> N=14, nov. 2027')

    # (c) Ronda 6 de la revisión (16 oct, cazatest 5042, en dólares), agregado por otro agente desde el spec: con el piso, las filas son los
    #   mínimos que se muestran (C4, hacia arriba), no el reparto del motor. Compra 1 (a cuotas, 0 %, cuota $199.20, debe hoy $1,111.20 y pagó $84
    #   este mes), Tarjeta 3 $2,407.06 al 24 % (mínimo $200), Tarjeta 4 $2,055 al 32.03 % (mínimo $307); $1,289.37 al mes, bola de nieve;
    #   $26,609.82 pagados este mes a Préstamo 2, que se quitó. g = $26,610 deja el mes 1 en el piso: $200 + $200 + $307 = $707.
    #   A mano, pagando lo que falta de cada fila: Compra 1 $1,111.20 − ($200 − $84) = $995.20; Tarjeta 3 interés 2,407.06 × 24 / 1200 = 48.14,
    #   $2,407.06 + 48.14 − 200 = $2,255.20; Tarjeta 4 interés 2,055 × 32.03 / 1200 = 54.85, $2,055 + 54.85 − 307 = $1,802.85 (los de la app
    #   según la revisión). La compra paga $199.20 al mes: $995.20 = 5 × 199.20 − 0.80, se termina en el mes 6 (marzo de 2027), igual que la app.
    #   Con las filas del reparto (Compra 1 $199, Tarjeta 4 $308), la compra quedaba con $996.20, le sobraban $0.20 y daba 7 meses (abril).
    hoy5 = '2026-10-16'
    C1 = deuda('C1', D('1111.20'), 0, D('199.20'), cuota=True); T3 = deuda('T3', D('2407.06'), 24, 200); T4 = deuda('T4', 2055, D('32.03'), 307)
    pg5 = [pago_normal('P2', hoy5, D('468.82'), 0), pago_normal('P2', hoy5, 26141, D('4271.82')), pago_normal('C1', hoy5, 84, 0)]
    assert pagado_a_quitadas([C1, T3, T4], pg5, hoy5) == 26610
    base5 = base_del_mes([C1, T3, T4], pg5, hoy5)
    partes5, rp5 = partes_del_mes(base5, D('1289.37'), 'snowball', 26610)
    assert partes5 == {'C1': 200, 'T3': 200, 'T4': 307}, partes5
    fin5, _i5, _p5 = mes1_regla_b([C1, T3, T4], pg5, hoy5, partes5)   # ninguna queda en cero este mes
    assert fin5 == {'C1': D('995.20'), 'T3': D('2255.20'), 'T4': D('1802.85')}, fin5
    r5 = terminas([C1, T3, T4], pg5, hoy5, D('1289.37'), 'snowball')
    assert (r5['N'], r5['fin']) == (6, '2027-03'), r5
    print('  (c) piso con céntimos ok: las filas son los mínimos de C4 ($200, $200, $307), fin del mes 1 $995.20, $2,255.20, $1,802.85 -> N=6, mar. 2027')

    # Otros: g = 0 no cambia nada; extra, otro mes y bienvenida asignada no suman; dos quitadas se redondean cada una.
    assert terminas([T, P], [], hoy, 100000, 'snowball') == terminas([T, P], [pago_normal('c', '2026-09-30', 40000, 396)], hoy, 100000, 'snowball')
    assert pagado_a_quitadas([T, P], [pago_normal('c', '2026-10-03', 40000, 396, extra=True)], hoy) == 0
    assert pagado_a_quitadas([T, P], [dict(pago_normal('c', '2026-10-03', 40000, 396), bienvenida_asignado=True)], hoy) == 0
    assert pagado_a_quitadas([T, P], [pago_normal('c', '2026-10-03', D('100.4'), 0), pago_normal('c', '2026-10-09', D('0.2'), 0),
                                      pago_normal('d', '2026-10-04', D('50.5'), 0), pago_normal('T', '2026-10-04', 5, 0)], hoy) == 101 + 51
    print('  otros ok: g=0 igual, extra/otro mes/bienvenida asignada fuera, cada quitada redondeada a colones y sumadas')


def terminas_A_malo(deudas_hoy, pagos, hoy, pago_mes, metodo, sin_piso=False, sin_parte=False):
    """Mutantes de A: sin_parte -> resta todo lo pagado (no solo lo que pasa de la parte);
    sin_piso -> deja que la base baje de su saldo de hoy."""
    base = base_del_mes(deudas_hoy, pagos, hoy)
    partes, _ = partes_del_mes(base, pago_mes, metodo)
    if partes is not None:
        mes = _mes(hoy)
        pagado = {}
        for p in pagos:
            if p.get('extra') or _mes(p['date']) != mes:
                continue
            pagado[p['debt']] = pagado.get(p['debt'], Decimal(0)) + dec(p['total'])
        for d, h in zip(base, deudas_hoy):
            if d['id'] in pagado:
                parte = Decimal(0) if sin_parte else partes.get(d['id'], Decimal(0))
                sobra = a_colones(pagado[d['id']]) - parte
                if sobra > 0:
                    d['balance'] = d['balance'] - sobra if sin_piso else max(dec(h['balance']), d['balance'] - sobra)
    r = simular(base, pago_mes, metodo)
    out = {'ok': r['ok'], 'short': r['short'], 'never': r['never'], 'N': r['meses'], 'fin': None}
    if r['ok'] and r['meses'] > 0:
        out['fin'] = sumar_meses(_mes(hoy), r['meses'] - 1)
    return out


def pruebas_F5_A(semilla=5, n=400):
    print('== F5 propuesta A (la parte del pago del mes) ==')
    hoy = '2026-10-14'
    # a mano: préstamo 600 al 0 %, mín 100, pago 100 -> su parte es 100.
    #   Sin pagos: 6 meses, 2027-03. Pagar 100 (la parte): igual. Pagar 250 normal: hoy 350, base 600,
    #   sobran 150 -> base 450 -> 5 meses (4 x 100 + 50) -> 2027-02 (B dice 2027-03).
    #   Pagar 600: hoy 0, base 600, sobran 500 -> base 100 -> 1 mes -> 2026-10.
    def uno(total):
        return terminas([deuda('p', 600 - total, 0, 100)], [pago_normal('p', '2026-10-05', total)], hoy, 100, 'snowball')
    def uno_b(total):
        return terminas([deuda('p', 600 - total, 0, 100)], [pago_normal('p', '2026-10-05', total)], hoy, 100, 'snowball', f5='B')
    assert (uno(100)['fin'], uno(100)['N']) == ('2027-03', 6) and uno(50)['fin'] == '2027-03'
    assert (uno(250)['fin'], uno(250)['N']) == ('2027-02', 5), uno(250)
    assert (uno_b(250)['fin'], uno_b(250)['N']) == ('2027-03', 6), uno_b(250)
    assert (uno(600)['fin'], uno(600)['N']) == ('2026-10', 1), uno(600)
    print('  a mano ok: parte 100 -> sin cambio; 250 -> 2027-02 (B: 2027-03); 600 -> 2026-10')
    # piso: la base de una deuda nunca baja de su saldo de hoy. A 6,000 al 36 % (interés del mes 180) con
    #   mínimo 10; B 5,000 al 0 % con mín 100; pago 400, bola de nieve: el extra va a B, así que la parte
    #   de A es solo 10. Se anota un pago normal a A de 400 con interés 180: capital 220, hoy 5,780, base
    #   6,000, sobran 390 -> candidato 5,610 < hoy 5,780 -> la base es 5,780.
    ca = deuda('A', 5780, 36, 10)
    B5 = deuda('B', 5000, 0, 100)
    pg = [pago_normal('A', '2026-10-05', 400, 180, 0)]
    # 8e.1 B (15 oct): con pagos este mes la fecha ya no sale de la base de F5 A (el mes 1 termina en el saldo de hoy de A,
    #   5,780, porque su fila está pagada: N=45). El piso de F5 A sigue decidiendo el mes 1 de F6 («Lo de más va a»), así
    #   que se prueba con la regla de antes de 8e (h1=False), que es la que usa esa base.
    x = terminas([ca, B5], pg, hoy, 400, 'snowball', h1=False)
    xb = terminas([ca, B5], pg, hoy, 400, 'snowball')
    assert (xb['N'], xb['fin']) == (45, '2030-06'), xb
    y = terminas([deuda('A', 5780, 36, 10), B5], [], hoy, 400, 'snowball', f5='B')   # base explícita 5,780
    z = terminas_A_malo([ca, B5], pg, hoy, 400, 'snowball', sin_piso=True)           # base 5,610
    w = terminas([deuda('A', 5610, 36, 10), B5], [], hoy, 400, 'snowball', f5='B')
    print('  piso:', 'A =', x, '| base 5,780 =', y, '| sin piso (5,610) =', z)
    assert x['ok'] and (x['N'], x['fin']) == (y['N'], y['fin'])
    assert (y['N'], y['fin']) != (w['N'], w['fin']) and (z['N'], z['fin']) == (w['N'], w['fin']), 'esta prueba no distingue el piso'
    print('  piso ok: la base queda en el saldo de hoy (distingue 5,780 de 5,610)')

    rng = random.Random(semilla)
    cont = {'exacto_parcial': 0, 'sobrepago': 0, 'sobrepago_adelanta': 0, 'sobrepago_igual': 0, 'saltados': 0,
            'mut_sin_parte_falla': 0, 'mut_sin_piso_falla': 0}
    while cont['sobrepago'] < n:
        ds = gen_escenario(rng)
        pm = pago_de(ds, rng)
        metodo = rng.choice(['snowball', 'avalanche'])
        fin0 = terminas(ds, [], hoy, pm, metodo, f5='B')
        if not fin0['ok']:
            cont['saltados'] += 1
            continue
        partes, _ = partes_del_mes(ds, pm, metodo)
        assert sum(partes.values()) == a_colones(sum(simular(ds, pm, metodo)['pagos'][0].values()))  # mayor resto: suma exacta
        # (1) exacto y a medias: A == B == sin pagos
        hoy1, pag1 = [], []
        for d in ds:
            e = dict(d)
            parte = partes[d['id']]
            if parte > 0 and rng.random() < 0.8:
                t = parte if rng.random() < 0.5 else (parte * D(rng.choice(['0.1', '0.5', '0.99']))).to_integral_value(rounding='ROUND_FLOOR')
                i = interes_mes(d['balance'], d['apr'])
                cap = t - i - d['ins']
                if t > 0 and 0 <= cap <= d['balance']:
                    pag1.append(pago_normal(d['id'], '2026-10-%02d' % rng.randint(1, 14), t, i, d['ins']))
                    e['balance'] = d['balance'] - cap
            hoy1.append(e)
        ra, rb = terminas(hoy1, pag1, hoy, pm, metodo), terminas(hoy1, pag1, hoy, pm, metodo, f5='B')
        # 8e.1 B corregida (15 oct): con N2 el saldo del mes 1 sube por lo que la fila no cubre, así que también con N2 da
        # lo mismo que sin pagos (con la versión de B que cortaba el interés, aquí fallaban 4 casos de N2)
        assert ra == rb == fin0, ('A exacto/parcial', ds, pm, metodo, pag1, ra, rb, fin0)
        cont['exacto_parcial'] += 1
        # el mutante «resta todo lo pagado» tiene que fallar en esto
        if pag1 and terminas_A_malo(hoy1, pag1, hoy, pm, metodo, sin_parte=True) != fin0:
            cont['mut_sin_parte_falla'] += 1
        # (2) sobrepago de una deuda: nunca más tarde; B queda igual que sin pagos
        k = rng.randrange(len(ds))
        d = ds[k]
        i = interes_mes(d['balance'], d['apr'])
        tope = d['balance'] + i + d['ins'] - 1   # capital <= saldo
        maxk = int(tope - partes[d['id']])
        if maxk < 1:
            continue
        t = partes[d['id']] + rng.randint(1, maxk)
        cap = t - i - d['ins']
        if cap < 0 or cap > d['balance']:
            continue
        hoy2 = [dict(x) for x in ds]
        hoy2[k]['balance'] = d['balance'] - cap
        pag2 = [pago_normal(d['id'], '2026-10-06', t, i, d['ins'])]
        ra, rb = terminas(hoy2, pag2, hoy, pm, metodo), terminas(hoy2, pag2, hoy, pm, metodo, f5='B')
        assert rb == fin0, ('B sobrepago', rb, fin0)
        assert ra['ok'] and ra['N'] <= fin0['N'] and antes_o_igual(ra['fin'], fin0['fin']), ('A sobrepago más tarde', ds, pag2, ra, fin0)
        cont['sobrepago'] += 1
        cont['sobrepago_adelanta'] += ra['N'] < fin0['N']
        cont['sobrepago_igual'] += ra['N'] == fin0['N']
        m2 = terminas_A_malo(hoy2, pag2, hoy, pm, metodo, sin_piso=True)
        if m2 != ra:
            cont['mut_sin_piso_falla'] += 1
    print('  ', cont)
    assert cont['sobrepago_adelanta'] > 0 and cont['mut_sin_parte_falla'] > 0
    print('  OK: exacto/parcial da lo mismo que B (%d); un sobrepago nunca atrasa la fecha (%d, adelanta %d, igual %d)' % (
        cont['exacto_parcial'], cont['sobrepago'], cont['sobrepago_adelanta'], cont['sobrepago_igual']))
    print('  mutante «resta todo lo pagado» falla en %d casos; mutante «sin piso» difiere en %d' % (
        cont['mut_sin_parte_falla'], cont['mut_sin_piso_falla']))
    # F3a con céntimos (pagar «lo planeado» con los céntimos del motor) bajo A: ¿difiere de B?
    rng = random.Random(761)
    difiere = total = 0
    for _ in range(400):
        ds = gen_escenario(rng)
        pm = pago_de(ds, rng)
        metodo = rng.choice(['snowball', 'avalanche'])
        fin0 = terminas(ds, [], hoy, pm, metodo, f5='B')
        if not fin0['ok']:
            continue
        hoy_ds, pagos, _ = aplicar_mes1(ds, pm, metodo, '2026-10-05')
        if any(p['total'] - p['interest'] - p['ins'] < 0 for p in pagos):
            continue
        total += 1
        a = terminas(hoy_ds, pagos, hoy, pm, metodo)
        difiere += a != fin0
    print('  info: pagar lo planeado con céntimos del motor, A distinto de sin pagos: %d de %d' % (difiere, total))


def _anotar(d, pagos, total, extra, fecha):
    """Anota un pago como la hoja de «Ya pagué» (8e.1: «interés del mes = el anotado más el que falta»):
    el interés de un pago normal es lo que falta del interés del mes de su base F1, sin pasar del total menos
    la póliza; la póliza es la que falta este mes (8e.4: la del préstamo menos la ya anotada en pagos normales del
    mes, sin bajar de 0). La plata extra no trae interés ni póliza. (La hoja real redondea el interés al colón; aquí
    va en céntimos: ronda2test lee los campos de la hoja cuando eso importa.)
    Cambia d['balance'] (saldo de hoy). SUPUESTO de la prueba, no del spec: así anota la hoja."""
    mes = _mes(fecha)
    regs = [p for p in pagos if p['debt'] == d['id'] and not p['extra'] and _mes(p['date']) == mes]
    total = dec(total)
    if extra:
        it, ins = Decimal(0), Decimal(0)
    else:
        base = base_del_mes([d], pagos, fecha)[0]['balance']
        ins = poliza_que_falta(d, pagos, fecha)   # 8e.4: la póliza que falta este mes
        falta = max(Decimal(0), interes_mes(base, d['apr']) - sum((dec(p['interest']) for p in regs), Decimal(0)))
        it = max(Decimal(0), min(falta, total - ins))
    p = pago_normal(d['id'], fecha, total, it, ins, extra)
    pagos.append(p)
    d['balance'] = max(Decimal(0), dec(d['balance']) - max(Decimal(0), total - it - ins))
    return p


def pruebas_8e1(semilla=815, n=1500):
    """8e.1 B (15 oct, H1), agregado por otro agente desde el spec: con algún pago este mes, el mes 1 termina donde
    quedás si pagás lo que falta de «Cuánto va a cada deuda». Compara con la regla A (la primera propuesta) y con la
    de antes (e9506e3)."""
    print('== 8e.1 B: el mes 1 termina donde quedás si pagás lo que falta (H1) ==')
    hoy, nov = '2026-10-14', '2026-11-03'
    # (a) El ejemplo del spec (caso 12 de la revisión): tarjeta al 30 %, empezó el mes en ₡317,000, mínimo ₡16,000,
    #   pago al mes ₡26,000. 5 oct «Ya pagué» ₡26,000 con interés ₡7,925 (317,000 x 30 / 1200); 8 oct ₡70,000 de plata
    #   extra. Saldo de hoy: 317,000 - 18,075 - 70,000 = 228,925. La fila de «Cuánto va» (₡26,000) está pagada, así que
    #   con B el mes 1 termina en el saldo de hoy, ₡228,925: el mismo con que empieza noviembre (F4). Con la regla de
    #   antes el mes 1 cerraba en 247,000 + 6,175 - 26,000 = 227,175 (₡1,750 más abajo) y la fecha salía ago. 2027.
    V = deuda('d0', 228925, 30, 16000)
    ps = [pago_normal('d0', '2026-10-05', 26000, 7925), pago_normal('d0', '2026-10-08', 70000, 0, extra=True)]
    r, _ = terminas([V], ps, hoy, 26000, 'snowball', detalle=True)
    assert r['saldos'][0] == {'d0': D(228925)}, r['saldos'][0]
    assert r['interes_total'] - terminas([V], [], nov, 26000, 'snowball', detalle=True)[0]['interes_total'] == D(7925)   # interés del mes 1 = el anotado
    r0, _ = terminas([V], ps, hoy, 26000, 'snowball', h1=False, detalle=True)
    assert r0['saldos'][0] == {'d0': D(227175)}, r0['saldos'][0]
    b_, a_, viejo, n_ = (terminas([V], ps, hoy, 26000, 'snowball'), terminas([V], ps, hoy, 26000, 'snowball', h1='A'),
                         terminas([V], ps, hoy, 26000, 'snowball', h1=False), terminas([V], [], nov, 26000, 'snowball'))
    assert (b_['fin'], a_['fin'], viejo['fin'], n_['fin']) == ('2027-09', '2027-09', '2027-08', '2027-09'), (b_, a_, viejo, n_)
    print('  (a) ejemplo del spec ok: oct = set. 2027 = nov con B (y con A); la regla de antes daba ago. 2027')
    # (b) Una fila sin pagar: Tarjeta ₡100,000 al 24 % (interés 2,000), mínimo 10,000, pago al mes 10,000, sin pagos
    #   normales y ₡5,000 de plata extra hoy (saldo de hoy 95,000). La fila pide ₡10,000; la hoja anotaría interés
    #   2,000 - 0 = ... de la base F1, que es el saldo de hoy (95,000 x 2 % = 1,900): capital 8,100 -> fin del mes 1
    #   95,000 - 8,100 = 86,900. Interés del mes 1 = 1,900.
    T = deuda('t', 95000, 24, 10000)
    fin, it, pol = mes1_regla_b([T], [pago_normal('t', '2026-10-09', 5000, extra=True)], hoy, {'t': D(10000)})
    assert fin == {'t': D(86900)} and it == {'t': D(1900)} and pol == {'t': D(0)}, (fin, it, pol)
    #   La misma con póliza 1,500 (préstamo, mínimo 10,000 incluye la póliza): capital 10,000 - 1,500 - 1,900 = 6,600.
    L = deuda('l', 95000, 24, 10000, 1500)
    fin, it, pol = mes1_regla_b([L], [pago_normal('l', '2026-10-09', 5000, extra=True)], hoy, {'l': D(10000)})
    assert fin == {'l': D(88400)} and pol == {'l': D(1500)}, (fin, pol)
    #   A medias: ya pagó 4,000 con interés 1,900 anotado (y la póliza 1,500); falta 6,000 = todo capital.
    L2 = deuda('l', D(95000) - 600, 24, 10000, 1500)
    fin, it, pol = mes1_regla_b([L2], [pago_normal('l', '2026-10-05', 4000, 1900, 1500)], hoy, {'l': D(10000)})
    assert fin == {'l': D(94400) - 6000} and it == {'l': D(1900)}, (fin, it)
    print('  (b) mes 1 deuda por deuda ok: fila entera, con póliza y a medias')
    # (b2) Corrección del 15 oct (N2 y F3), el ejemplo de la revisión del código: Tarjeta A ₡2,500,000 al 45 % (mínimo
    #   ₡75,000; interés 93,750: el mínimo no lo cubre, N2), una compra a cuotas de ₡10,000 (cuota ₡1,000) y Tarjeta B
    #   ₡2,500,000 al 30 % (mínimo ₡75,000), ₡326,000 al mes, bola de nieve. Lo de más va a B (después de mínimos B queda
    #   más chica: 2,487,500 contra 2,518,750). Anotar solo la cuota de ₡1,000 no puede mover «Terminás» (F3): 23 meses.
    #   La fila de A pide 75,000: capital 75,000 - 93,750 = -18,750, así que A termina el mes en 2,518,750 (sube), como
    #   en el plan de siempre. Si se corta el interés en lo que falta (la versión de B antes de la corrección), A queda
    #   en 2,500,000 y la fecha sale antes.
    A_ = deuda('a', 2500000, 45, 75000); C_ = deuda('c', 9000, 0, 1000, cuota=True); B_ = deuda('b', 2500000, 30, 75000)
    pc = [pago_normal('c', '2026-10-05', 1000)]
    sinp = terminas([A_, dict(C_, balance=D(10000)), B_], [], hoy, 326000, 'snowball')
    conp = terminas([A_, C_, B_], pc, hoy, 326000, 'snowball')
    assert (sinp['N'], conp['N']) == (23, 23), (sinp, conp)
    pt, _ = partes_del_mes(base_del_mes([A_, C_, B_], pc, hoy), 326000, 'snowball')
    fin, it, _p = mes1_regla_b([A_, C_, B_], pc, hoy, pt)
    assert fin['a'] == D(2518750) and it['a'] == D(93750), (fin, it)
    cortado = dict(fin, a=D(2500000))
    r_cortado = simular([dict(d, balance=cortado[d['id']]) for d in (A_, C_, B_)], 326000, 'snowball')
    assert 1 + r_cortado['meses'] < 23, r_cortado['meses']   # la versión sin corregir adelantaba la fecha: la prueba puede fallar
    print('  (b2) N2 y F3 ok: anotar la cuota de ₡1,000 deja 23 meses (cortando el interés: %d)' % (1 + r_cortado['meses']))
    # (b3) 8e.4: un préstamo con póliza pagado en dos mitades; la segunda trae solo la póliza que falta (0).
    Lp = deuda('l', 1200000, 24, 45000, 3000); hojas = []
    _anotar(Lp, hojas, 22500, False, '2026-10-05'); _anotar(Lp, hojas, 22500, False, '2026-10-20')
    assert [h['ins'] for h in hojas] == [D(3000), D(0)] and Lp['balance'] == D(1200000 + 24000 - 42000), (hojas, Lp)
    print('  (b3) 8e.4 ok: póliza 3,000 y después 0; saldo 1,182,000')
    # (c) Sin ningún pago este mes no cambia nada; con un pago del mes pasado tampoco.
    assert terminas([V], [], hoy, 26000, 'snowball') == terminas([V], [], hoy, 26000, 'snowball', h1=False)
    assert terminas([V], [pago_normal('d0', '2026-09-20', 26000, 7000)], hoy, 26000, 'snowball') == terminas([V], [], hoy, 26000, 'snowball', h1=False)
    print('  (c) sin pagos este mes, igual que antes')
    # (d) Al azar: pagos normales justos, a medias o de más, plata extra antes o después, y a veces una deuda quitada con
    #   pagos este mes (8d.1). Se paga lo que falta de «Cuánto va a cada deuda» y se mira F4 el 3 nov. Fuera: pagos que
    #   no cubren el interés más la póliza (N2, ambigüedad conocida) y céntimos sueltos. Con B, F4 tiene que cumplirse
    #   siempre (el spec: «F4 se cumple por definición»); A y la regla de antes se cuentan para ver que la prueba falla.
    rng = random.Random(semilla)
    c = {'casos': 0, 'con_quitada': 0, 'f4_antes': 0, 'f4_A': 0, 'f4_A_con_quitada': 0, 'f4_B': 0, 'f4_N2': 0, 'fuera': 0}
    while c['casos'] < n:
        ds = []
        for j in range(rng.choice([1, 2, 2, 3])):
            bal = rng.randrange(30, 900) * 1000; apr = rng.choice([12, 18, 24, 30, 36, D('36.48')])
            ins = rng.choice([0, 0, 1500]); mn = max(5000, round(bal * rng.choice([0.03, 0.05, 0.08]) / 1000) * 1000)
            ds.append(deuda('d%d' % j, bal, apr, mn, ins))
        met = rng.choice(['snowball', 'avalanche'])
        pm = int(sum(techo(min(d['min'], d['balance'] + interes_mes(d['balance'], d['apr']) + d['ins'])) for d in ds)) + rng.choice([0, 10000, 40000, 120000])
        hoy_ds = [dict(d) for d in ds]; pagos = []
        quitada = rng.random() < 0.4
        if quitada:   # una deuda que se pagó este mes y ya no está en la lista
            for k in range(rng.choice([1, 2])):
                pagos.append(pago_normal('q0', '2026-10-%02d' % rng.randrange(2, 13), rng.choice([5000, 20000, 60000, 150000, 250000])))
        modos = [rng.choice(['nada', 'justo', 'medias', 'demas', 'extra_despues', 'extra_antes']) for _ in ds]
        for j, d in enumerate(hoy_ds):
            if modos[j] == 'extra_antes':
                _anotar(d, pagos, min(rng.choice([5000, 30000, 100000]), int(d['balance'])), True, '2026-10-03')
        g = pagado_a_quitadas(hoy_ds, pagos, hoy)
        partes, _ = partes_del_mes(base_del_mes(hoy_ds, pagos, hoy), pm, met, g)
        if partes is None:
            continue
        for j, d in enumerate(hoy_ds):
            parte = partes.get(d['id'], Decimal(0))
            if parte <= 0 or modos[j] in ('nada', 'extra_antes'):
                continue
            debe = int(d['balance'] + interes_mes(d['balance'], d['apr']) + d['ins'])
            tot = {'demas': min(debe, int(parte) + rng.choice([5000, 30000, 100000])), 'medias': (parte / 2).to_integral_value()}.get(modos[j], parte)
            _anotar(d, pagos, tot, False, '2026-10-05')
        for j, d in enumerate(hoy_ds):
            if modos[j] == 'extra_despues' and d['balance'] > 0:
                _anotar(d, pagos, min(rng.choice([5000, 30000, 100000]), int(d['balance'])), True, '2026-10-08')
        if not any(d['balance'] > 0 for d in hoy_ds):
            continue
        oct_b, oct_a, oct_v = (terminas(hoy_ds, pagos, hoy, pm, met), terminas(hoy_ds, pagos, hoy, pm, met, h1='A'),
                               terminas(hoy_ds, pagos, hoy, pm, met, h1=False))
        if not (oct_b['ok'] and oct_a['ok'] and oct_v['ok']):
            continue
        # pagar lo que falta de «Cuánto va a cada deuda»: por fila, máx(0, parte - lo pagado este mes en pagos normales)
        partes, _ = partes_del_mes(base_del_mes(hoy_ds, pagos, hoy), pm, met, g)
        nov_ds = [dict(d) for d in hoy_ds]; pagos2 = list(pagos)
        for d in nov_ds:
            pagado = a_colones(sum((p['total'] for p in pagos if p['debt'] == d['id'] and not p['extra']), Decimal(0)))
            falta = partes.get(d['id'], Decimal(0)) - pagado
            if falta > 0 and d['balance'] > 0:
                _anotar(d, pagos2, falta, False, hoy)
        ids = {d['id'] for d in ds}
        if any(p['debt'] in ids and not p['extra'] and dec(p['total']) - dec(p['interest']) - dec(p['ins']) < 0 for p in pagos2):
            c['fuera'] += 1
            continue
        if not any(d['balance'] > 0 for d in nov_ds) or any(0 < d['balance'] < 1 for d in nov_ds + hoy_ds):
            continue   # sin deudas, o céntimos sueltos (el pago se escribió en colones enteros)
        n_ = terminas(nov_ds, [], nov, pm, met)
        if not n_['ok']:
            continue
        c['casos'] += 1; c['con_quitada'] += quitada
        n2 = any(d['min'] - d['ins'] < interes_mes(d['balance'], d['apr']) for d in ds)   # N2: el mínimo no cubre interés + póliza
        c['f4_antes'] += oct_v['fin'] != n_['fin']
        c['f4_A'] += oct_a['fin'] != n_['fin']; c['f4_A_con_quitada'] += quitada and oct_a['fin'] != n_['fin']
        if oct_b['fin'] != n_['fin']:
            c['f4_N2' if n2 else 'f4_B'] += 1
            if not n2:
                print('  B FALLA', modos, met, pm, [(d['id'], d['balance'], d['apr'], d['min'], d['ins']) for d in ds], oct_b, n_)
    print('  ', c)
    assert c['f4_antes'] > 0 and c['f4_A'] > 0, 'la prueba no ve el error de antes ni el de A (no puede fallar)'
    assert c['f4_B'] == 0, 'la regla B rompe F4'
    print('  OK: F4 falla en %d de %d con la regla de antes, en %d con A (%d con una quitada) y en 0 con B (más %d con N2, que el spec deja fuera)' % (
        c['f4_antes'], c['casos'], c['f4_A'], c['f4_A_con_quitada'], c['f4_N2']))


def pruebas_8e9(semilla=89, n=1500):
    """8e.9 (H8, 16 oct), agregado por otro agente desde el spec: la plata extra a otra deuda no cambia la deuda del mes.
    El orden del reparto del mes 1 sale de los saldos con que empezó el mes (base F1 + capital de la plata extra)."""
    print('== 8e.9 H8: la plata extra a otra deuda no cambia la deuda del mes ==')
    hoy = '2026-10-14'
    # (a) El ejemplo del spec (ysi_azar.py, semilla 41, caso 97): bola de nieve, ₡152,001 al mes. Tarjeta Roja ₡181,000 al 12 % y
    #   Banco Azul ₡268,000 al 30 % (cuota ₡27,000). El spec no da el mínimo de Tarjeta Roja: le pongo ₡9,050 (5 %); con cualquier
    #   mínimo menor que ₡125,001 el mes pide ₡125,001 a Tarjeta Roja (la más chica después de mínimos) y ₡27,000 a Banco Azul.
    #   Se pagan las dos el 14 (interés del mes: Tarjeta 1,810; Banco 6,700) y después ₡100,000 de plata extra a Banco Azul.
    #   Hoy: Tarjeta 181,000 + 1,810 - 125,001 = 57,809; Banco 268,000 + 6,700 - 27,000 - 100,000 = 147,700.
    #   Base F1: Tarjeta 181,000; Banco 147,700 + 20,300 = 168,000 (más chica que Tarjeta: sin la regla pasa a ser la deuda del mes).
    #   Con la regla se ordena con 168,000 + 100,000 = 268,000: Tarjeta sigue primero y las partes suman ₡152,001.
    V = deuda('v', 57809, 12, 9050); B = deuda('b', 147700, 30, 27000)
    ps = [pago_normal('v', '2026-10-14', 125001, 1810), pago_normal('b', '2026-10-14', 27000, 6700),
          pago_normal('b', '2026-10-14', 100000, extra=True)]
    f1 = base_del_mes([V, B], ps, hoy)
    assert [d['balance'] for d in f1] == [D(181000), D(168000)], f1
    o1 = saldos_para_ordenar([V, B], ps, hoy)
    assert o1 == {'v': D(181000), 'b': D(268000)}, o1
    con, _ = partes_del_mes(f1, 152001, 'snowball', int1=interes_h4(f1, ps, hoy), orden1=o1)
    sin, _ = partes_del_mes(f1, 152001, 'snowball', int1=interes_h4(f1, ps, hoy))
    assert con == {'v': D(125001), 'b': D(27000)}, con
    assert sin != con and sin['b'] > 27000, sin    # sin la regla Banco Azul vuelve a pedir lo de más: la prueba puede fallar
    r, _ = terminas([V, B], ps, hoy, 152001, 'snowball', h4=True, h8=True, detalle=True)
    assert r['hits'][0] == ['v'], r['hits'][0]     # el mes 1 de «Lo de más va a» (F6): Tarjeta Roja
    print('  (a) ejemplo del spec ok: partes', {k: int(v) for k, v in con.items()}, '(sin la regla:', {k: int(v) for k, v in sin.items()}, ')')
    # (b) Al azar: pagos de este mes (nada, a medias, justo y a veces de más) y después plata extra a una deuda (la plata extra
    #   baja la base F1 de esa deuda, que no la cuenta). Con la regla:
    #   - el orden del mes 1 (de las filas, base F1, y de «Lo de más va a», base con F5 A) es el mismo antes y después de la
    #     plata extra (los saldos con que empezó el mes no cambian);
    #   - si la plata extra va a otra deuda (no a una que recibe lo de más este mes), la deuda del mes no cambia, y sin pagos de
    #     más (F5 A) las filas (lo pagado o su parte, lo mayor) no suman más que el pago del mes (lo que mide extra_cambia.py);
    #   - «Terminás» queda igual o antes (F3).
    #   Sin la regla (h8 apagado) alguna de esas tiene que fallar, si no la prueba no sirve.
    rng = random.Random(semilla)
    c = {'casos': 0, 'a_otra': 0, 'f5a': 0, 'orden_cambia': 0, 'mes_cambia': 0, 'filas_de_mas': 0, 'atrasa': 0,
         'sin_regla_orden': 0, 'sin_regla_mes': 0, 'sin_regla_filas': 0}
    def orden1(r):
        return r['orden'][0] if r['orden'] else []
    while c['casos'] < n:
        ds = []
        for j in range(rng.choice([2, 2, 3, 4])):
            bal = rng.randrange(30, 900) * 1000; apr = rng.choice([12, 18, 24, 30, 36, D('36.48')])
            ins = rng.choice([0, 0, 1500]); mn = max(5000, round(bal * rng.choice([0.03, 0.05, 0.08]) / 1000) * 1000)
            ds.append(deuda('d%d' % j, bal, apr, mn, ins, cuota=rng.random() < 0.1))
        met = rng.choice(['snowball', 'snowball', 'avalanche'])
        t = rng.choice([24, 30, 36])
        for d in ds:
            if d['cuota']:
                d['apr'] = D(0); d['ins'] = D(0)
            elif met == 'avalanche' and rng.random() < 0.8:   # avalancha: solo cambia algo con tasas iguales
                d['apr'] = D(t)
        pm = int(sum(techo(min(d['min'], d['balance'] + interes_mes(d['balance'], d['apr']) + d['ins'])) for d in ds)) + rng.choice([0, 10000, 40000, 120000, 300000])
        hoy_ds = [dict(d) for d in ds]; pagos = []
        partes0, _ = partes_del_mes(base_del_mes(hoy_ds, pagos, hoy), pm, met)
        if partes0 is None:
            continue
        demas = False
        for d in hoy_ds:
            parte = partes0.get(d['id'], Decimal(0))
            modo = rng.choice(['nada', 'justo', 'justo', 'justo', 'medias', 'demas'])
            if parte <= 0 or modo == 'nada':
                continue
            debe = int(d['balance'] + interes_mes(d['balance'], d['apr']) + d['ins'])
            tot = {'demas': min(debe, int(parte) + rng.choice([5000, 30000, 100000])), 'medias': (parte / 2).to_integral_value()}.get(modo, parte)
            demas = demas or tot > parte
            _anotar(d, pagos, tot, False, '2026-10-05')
        vivas = [d for d in hoy_ds if d['balance'] > 1000 and not d['cuota']]
        if not vivas:
            continue
        def mirar(h8):
            f1 = base_del_mes(hoy_ds, pagos, hoy)
            o = saldos_para_ordenar(hoy_ds, pagos, hoy) if h8 else None
            pt, rp = partes_del_mes(f1, pm, met, int1=interes_h4(f1, pagos, hoy), orden1=o)
            r6 = terminas(hoy_ds, pagos, hoy, pm, met, h4=True, h8=h8, detalle=True)[0]
            return pt, rp, r6
        a_pt, a_rp, a_r6 = mirar(True)
        if a_pt is None or not a_r6['ok']:
            continue
        x = rng.choice(vivas)
        otra = x['id'] not in a_rp['hits'][0] and x['id'] not in (a_r6['hits'][0] if a_r6['hits'] else [])
        _anotar(x, pagos, min(int(x['balance']), rng.choice([5000, 30000, 100000, 300000])), True, '2026-10-09')
        # «a otra deuda»: además, la plata extra no la deja debiendo menos que su mínimo (si la deja en cero o debajo de su
        # mínimo, su parte baja y lo que suelta pasa a la deuda del mes: es el «salvo cuando la deja debiendo menos que la fila»)
        otra = otra and x['balance'] > 2 * x['min']
        if any(0 < d['balance'] < 1 for d in hoy_ds):
            continue   # céntimos sueltos (la plata extra se escribe en colones enteros): es H6/N4, no H8
        sigue = {d['id'] for d in hoy_ds if d['balance'] > 0}
        pagado = {d['id']: a_colones(sum((p['total'] for p in pagos if p['debt'] == d['id'] and not p['extra']), Decimal(0))) for d in hoy_ds}
        c['casos'] += 1; c['a_otra'] += otra; c['f5a'] += demas
        for h8 in (True, False):
            pt, rp, r6 = mirar(h8)
            fallo = {}
            fallo['orden'] = ([i for i in orden1(rp) if i in sigue] != [i for i in orden1(a_rp) if i in sigue]
                              or [i for i in orden1(r6) if i in sigue] != [i for i in orden1(a_r6) if i in sigue])
            fallo['mes'] = otra and (rp['hits'][0][:1] != a_rp['hits'][0][:1] or r6['hits'][0][:1] != a_r6['hits'][0][:1])
            fallo['filas'] = otra and not demas and sum(max(pt.get(i, Decimal(0)), pagado[i]) for i in pagado) > pm
            if h8:
                c['orden_cambia'] += fallo['orden']; c['mes_cambia'] += fallo['mes']; c['filas_de_mas'] += fallo['filas']
                if not (r6['ok'] and r6['meses'] <= a_r6['meses']):
                    c['atrasa'] += 1
                    print('  ATRASA', a_r6['meses'], r6['meses'], met, pm, [(d['id'], d['balance'], d['apr'], d['min'], d['ins'], d['cuota']) for d in hoy_ds], x['id'], [(p['debt'], p['total'], p['interest'], p['ins'], p['extra']) for p in pagos])
                if any(fallo.values()):
                    print('  FALLA', fallo, met, pm, [(d['id'], d['balance'], d['apr'], d['min'], d['ins']) for d in hoy_ds], x['id'])
            else:
                c['sin_regla_orden'] += fallo['orden']; c['sin_regla_mes'] += fallo['mes']; c['sin_regla_filas'] += fallo['filas']
    print('  ', c)
    assert c['orden_cambia'] == 0 and c['mes_cambia'] == 0 and c['filas_de_mas'] == 0 and c['atrasa'] == 0, c
    assert c['sin_regla_orden'] > 0 and c['sin_regla_mes'] > 0 and c['sin_regla_filas'] > 0, 'sin la regla nada cambia: la prueba no puede fallar'
    print('  OK con la regla (%d casos, %d con la plata extra a otra deuda, %d con pagos de más): el orden del mes 1, la deuda del mes y las filas no cambian y «Terminás» no se atrasa. Sin la regla: el orden cambia en %d, la deuda del mes en %d y las filas pasan del pago del mes en %d' % (
        c['casos'], c['a_otra'], c['f5a'], c['sin_regla_orden'], c['sin_regla_mes'], c['sin_regla_filas']))


if __name__ == '__main__':
    pruebas_banco()
    pruebas_a_mano()
    pruebas_motor_invariantes()
    pruebas_F()
    pruebas_F5_A()
    pruebas_quitada_8d1()
    pruebas_8e1()
    pruebas_8e9()
    print('TODO PASÓ')
