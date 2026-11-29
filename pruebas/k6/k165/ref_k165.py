#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ref_k165.py · referencia aparte de la pregunta de K165 (spec 6v8.98).

La escribió Revisión solo desde el spec (docs/HOMECOMING-v7-SPEC.md en
aa4b3ba8, renglones 9268 a 9304; abajo «spec:NNNN»), sin ver el código
de K165. Lo que el spec deja abierto está en LEEME.md, «Preguntas», con
la lectura que tomé en cada una.

  python3 -I ref_k165.py                 autoprueba: «X de Y»
  python3 -I ref_k165.py --mutantes      la autoprueba con cada mutante: todos tienen que fallar
  python3 -I ref_k165.py --json          entradas JSON por stdin, salidas JSON por stdout
  python3 -I ref_k165.py --azar 165 200  200 escenarios al azar (semilla 165) para la prueba que compara

El mutante sale de REF_K165_MUTANTE y solo al correr el archivo solo.
Al importarlo no se lee.
"""
import hashlib
import json
import os
import random
import sys
from datetime import datetime, timedelta, timezone
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP, ROUND_HALF_EVEN, ROUND_FLOOR, ROUND_CEILING, getcontext

getcontext().prec = 80

MUT = 0  # mutante activo; 0 = ninguno. Solo lo cambia main().

CENT = Decimal('0.01')
MARGEN = Decimal('0.005')   # spec:9273, 9282, 9283, 9292: «> 0.005»
CASI = Decimal('1e-9')      # más cerca que esto de un umbral, la app con dobles puede decir cualquiera de los dos
NBSP = ' '

# Textos nuevos de 6v8.98 (spec:9287, 9288). «esta deuda?» y «this debt?» con espacio duro (U+00A0).
# El apóstrofo de «it's» es el recto (U+0027), como lo escribe el spec.
# sh_debt_budget_up ya existe y no cambia: se compara con el diccionario de la app.
TEXTOS = {
    'es': {
        'add_first_q': 'Anotaste que pagás {budget} al mes a tus deudas. ¿Eso ya incluye esta' + NBSP + 'deuda?',
        'add_first_yes': 'Sí, la incluye',
        'add_first_no': 'No, es aparte',
    },
    'en': {
        'add_first_q': 'You wrote down that you pay {budget} a month toward your debts. Does that already include this' + NBSP + 'debt?',
        'add_first_yes': 'Yes, it does',
        'add_first_no': "No, it's extra",
    },
}

CAMINOS = ('nueva', 'editar', 'otro')
RESPUESTAS = {
    'si': 'si', 'sí': 'si', 'yes': 'si', 'incluye': 'si', 'add_first_yes': 'si',
    'no': 'no', 'aparte': 'no', 'add_first_no': 'no',
    # Cerrar sin escoger: el cuadro contesta «no» (answer(false), spec:9293).
    'cerrar': 'cerrar', 'fondo': 'cerrar', 'escape': 'cerrar', 'atras': 'cerrar', 'atrás': 'cerrar',
}


def dec(x, nombre='monto'):
    """Un monto como Decimal exacto. Un float pasa por su repr (la forma más corta que vuelve al
    mismo doble, la misma que da JavaScript), así 0.1 es 0.1 y no 0.1000000000000000055…"""
    if isinstance(x, bool) or x is None:
        raise TypeError(f'{nombre}: {x!r} no es un monto')
    if isinstance(x, Decimal):
        d = x
    elif isinstance(x, int):
        d = Decimal(x)
    elif isinstance(x, float):
        d = Decimal(repr(x))
    elif isinstance(x, str):
        try:
            d = Decimal(x.strip().replace(',', ''))
        except InvalidOperation:
            raise ValueError(f'{nombre}: {x!r} no es un monto') from None
    else:
        raise TypeError(f'{nombre}: {x!r} no es un monto')
    if not d.is_finite():
        raise ValueError(f'{nombre}: {x!r} no es finito')
    return d


def cents(v, modo=ROUND_HALF_UP):
    """cents(): a céntimos (spec:9272). El spec no dice qué hace con medio céntimo: tomo mitades
    hacia arriba y marco el caso como borde (LEEME, pregunta 2)."""
    if MUT == 11:
        modo = ROUND_HALF_EVEN
    return v.quantize(CENT, rounding=modo)


def _borde_centimo(v):
    """True si v queda a menos de 1e-6 de medio céntimo: ahí la app, que suma dobles, puede
    redondear para el otro lado."""
    resto = (abs(v) * 100) % 1
    return abs(resto - Decimal('0.5')) < Decimal('1e-6')


def _cerca(a, b):
    return abs(a - b) < CASI


def k165(B, M0, M1, saldos_antes=(), camino='nueva', respuesta=None, apagado=False):
    """Lo que pasa al tocar «Guardar» en la hoja de una deuda (spec 6v8.98).

    B            S.budget antes de tocar «Guardar» (spec:9274).
    M0, M1       mins() antes de agregar y después de agregar y de dropOnb (spec:9275, 9276).
                 El spec deja leerlos de la app.
    saldos_antes el saldo (balance) de cada deuda de S.debts antes de guardar, la de la
                 bienvenida incluida (spec:9281). Una deuda quitada ya no está en S.debts.
    camino       'nueva': debtSave de una deuda nueva en la hoja «Nueva deuda», venga de donde
                 venga el botón (spec:9280). 'editar': debtSave de una deuda ya guardada.
                 'otro': cualquier otro camino (Armá tu plan, un archivo, otro teléfono).
    respuesta    'si', 'no' o 'cerrar' (fondo, Escape, atrás). None: antes de contestar.
    apagado      True si window.__v8PreguntaPago = false (spec:9304).

    Devuelve un dict. Los montos van en Decimal. 'como_hoy' True quiere decir que la app con la
    pregunta tiene que hacer lo mismo que la app con __v8PreguntaPago = false.
    """
    if camino not in CAMINOS:
        raise ValueError(f'camino {camino!r}: tiene que ser uno de {CAMINOS}')
    r = None
    if respuesta is not None:
        clave = str(respuesta).strip().lower()
        if clave not in RESPUESTAS:
            raise ValueError(f'respuesta {respuesta!r}: tiene que ser si, no o cerrar')
        r = RESPUESTAS[clave]
        if MUT == 6 and r == 'cerrar':
            r = 'si'

    B_ = dec(B, 'B')
    M0_ = dec(M0, 'M0')
    M1_ = dec(M1, 'M1')
    saldos = [dec(s, f'saldo {i + 1}') for i, s in enumerate(saldos_antes)]

    bordes = []
    avisos_spec = []

    # N: lo de hoy, D8 (spec:9277).
    lo_de_mas_antes = max(Decimal(0), B_ - M0_)
    if MUT == 9:
        lo_de_mas_antes = B_ - M0_
    suma = M1_ + lo_de_mas_antes
    if MUT == 8:
        N_c = suma
    else:
        N_c = cents(suma)
    N = max(B_, N_c)
    N_otros = []
    if _borde_centimo(suma):
        abajo = max(B_, suma.quantize(CENT, rounding=ROUND_FLOOR))
        arriba = max(B_, suma.quantize(CENT, rounding=ROUND_CEILING))
        N_otros = [x for x in (abajo, arriba) if x != N]
        if N_otros:
            bordes.append(f'medio céntimo: M1 + max(0, B − M0) = {suma}; N puede ser {N} o {", ".join(str(x) for x in N_otros)}')

    # Las cuatro condiciones (spec:9279 a 9284).
    c1 = camino == 'nueva'
    if MUT == 5:
        c1 = camino in ('nueva', 'editar')
    if MUT == 4:
        c2 = all(s <= 0 for s in saldos)
    else:
        c2 = all(s <= MARGEN for s in saldos)          # deuda con saldo: balance > 0.005 (spec:9273)
    for i, s in enumerate(saldos):
        if _cerca(s, MARGEN):
            bordes.append(f'umbral: el saldo {i + 1} ({s}) está en 0.005')
    c3 = B_ > (0 if MUT == 10 else MARGEN)
    if _cerca(B_, MARGEN):
        bordes.append(f'umbral: B ({B_}) está en 0.005')
    c4 = N > (B_ if MUT == 15 else B_ + MARGEN)
    if MUT == 3:
        c4 = True
    if _cerca(N, B_ + MARGEN) or any(_cerca(x, B_ + MARGEN) for x in N_otros):
        bordes.append(f'umbral: N ({N}) está en B + 0.005')
    if N_otros and any((x > B_ + MARGEN) != c4 for x in N_otros):
        bordes.append('umbral: con el otro redondeo de N la condición 4 cambia')

    pregunta = c1 and c2 and c3 and c4 and (MUT == 14 or not apagado)

    salida = {
        'pregunta': pregunta,
        'condiciones': {'nueva': c1, 'sin_saldo': c2, 'hay_pago': c3, 'subiria': c4, 'apagado': bool(apagado)},
        'N': N,
        'pago': None,
        'otros_pagos': [],
        'aviso': None,
        'como_hoy': True,
        'nota_antes': 'como hoy',
        'texto': None,
        'lo_de_mas': None,
        'bordes': bordes,
        'avisos_spec': avisos_spec,
        'falta': None,
    }

    def piso(x, donde):
        # «Guardar» sigue terminando con el piso S.budget ≥ mins() (spec:9294; 6bu.7, spec:7175).
        # Después de guardar, mins() es M1.
        if MUT == 17 or x >= M1_:
            return x
        bordes.append(f'piso: {donde} {x} queda debajo de M1 {M1_}; el piso de mins() lo sube a M1')
        return M1_

    if not pregunta:
        # Si falta una condición, todo queda como hoy (spec:9284). En una deuda nueva eso es D8
        # (spec:9277, 1075) y después el piso. Editar o los otros caminos tienen sus propias
        # reglas (6bu.7 y otras): la referencia no las modela.
        if c1:
            salida['pago'] = piso(N, 'N')
            salida['otros_pagos'] = [piso(x, 'el otro N') for x in N_otros]
        return salida

    salida['como_hoy'] = False
    salida['nota_antes'] = 'no sale'                    # spec:9289
    salida['texto'] = {'clave': 'add_first_q', 'budget': B_, 'si': 'add_first_yes', 'no': 'add_first_no'}
    if M0_ > MARGEN:
        avisos_spec.append(f'M0 = {M0_}: el spec dice que con la pregunta M0 siempre es 0 (spec:9275)')

    if r is None:
        salida['falta'] = 'respuesta'
        return salida

    if r == 'si':
        # Y = max(B, M1): se queda B y, si queda por debajo de los mínimos, sube a ellos (spec:9292).
        Y = B_ if MUT == 1 else max(B_, M1_)
        if MUT == 16:
            Y = cents(Y)
        salida['pago'] = Y
        sube = Y > B_ + MARGEN
        if _cerca(Y, B_ + MARGEN):
            bordes.append(f'umbral: Y ({Y}) está en B + 0.005')
        if sube or MUT == 7:
            salida['aviso'] = Y
    else:
        # «No, es aparte» o cerrar: N, como hoy, y el aviso con N (spec:9293).
        salida['pago'] = piso(N, 'N')
        salida['otros_pagos'] = [piso(x, 'el otro N') for x in N_otros]
        if salida['pago'] != N:
            avisos_spec.append('con la pregunta el piso subió N: el spec no dice qué monto lleva el aviso (no pasa con M0 = 0)')
        if MUT != 2:
            salida['aviso'] = B_ if MUT == 13 else N
    if MUT == 13 and r == 'si' and salida['aviso'] is not None:
        salida['aviso'] = B_
    # «Lo de más» de «Tu plan» con el pago nuevo: pago − mínimos (ejemplo de spec:9298).
    salida['lo_de_mas'] = salida['pago'] - M1_
    return salida


# ---------------------------------------------------------------- JSON

def _a_json(v):
    if isinstance(v, Decimal):
        return str(v)
    if isinstance(v, dict):
        return {k: _a_json(x) for k, x in v.items()}
    if isinstance(v, (list, tuple)):
        return [_a_json(x) for x in v]
    return v


def k165_json(entrada):
    """Una entrada JSON: {"B", "M0", "M1", "saldos_antes", "camino", "respuesta", "apagado", "id"?}.
    Los montos pueden ir como número o como texto. La salida lleva los montos como texto exacto."""
    s = k165(entrada['B'], entrada['M0'], entrada['M1'], entrada.get('saldos_antes', []),
             entrada.get('camino', 'nueva'), entrada.get('respuesta'), bool(entrada.get('apagado', False)))
    s = _a_json(s)
    if 'id' in entrada:
        s['id'] = entrada['id']
    return s


# ---------------------------------------------------------------- escenarios al azar

def _monto(rng, lo, hi, dolares, tres=True):
    """Un monto con céntimos a veces; en colones casi siempre entero. tres: a veces con un tercer
    decimal, como de un archivo o un respaldo; la hoja de la deuda no lo deja escribir."""
    x = Decimal(rng.randint(lo, hi))
    tiro = rng.random()
    if dolares or tiro < 0.15:
        x += Decimal(rng.randint(0, 99)) / 100
    if tres and tiro > 0.97:
        x += Decimal(rng.randint(1, 9)) / 1000      # tres decimales, como de un archivo (6v8 H10)
    return x


def casos_al_azar(semilla=165, n=200):
    """Escenarios de estado de la app para la prueba que compara. No usa la app ni sabe M0 o M1:
    la prueba arma cada estado, lee mins() antes y después, y le pasa B, M0, M1 y los saldos a
    k165(). Los nombres de los campos son de esta referencia; la prueba los pasa a los de la app.
    El 60 % cumple las condiciones 2 y 3 a propósito, porque ahí está lo nuevo. También trae
    mezclas (una deuda con saldo junto a otras en 0), compras a cuotas entre las de antes, tasas
    de más de 100 (la app pregunta «¿es N% al año?») y préstamos con la póliza igual a la cuota
    (la hoja da error y no guarda)."""
    rng = random.Random(semilla)
    casos = []
    for i in range(n):
        dolares = rng.random() < 0.3
        moneda = '$' if dolares else '₡'
        idioma = 'en' if rng.random() < 0.3 else 'es'
        quiere_pregunta = rng.random() < 0.6
        # B (S.budget)
        t = rng.random()
        if not quiere_pregunta and t < 0.25:
            B = rng.choice([Decimal('0'), Decimal('0.004'), Decimal('0.005')])
        elif t < 0.04:
            B = Decimal('0.006')
        else:
            B = _monto(rng, 20 if dolares else 10000, 5000 if dolares else 1500000, dolares)
        # las deudas que ya están en S.debts
        deudas = []
        mezcla = not quiere_pregunta and rng.random() < 0.35
        if quiere_pregunta or mezcla or rng.random() < 0.3:
            for j in range(rng.choice([0, 0, 1, 2, 3]) + (1 if mezcla else 0)):   # ninguna con saldo
                tipo = rng.choice(['tarjeta', 'prestamo', 'cuotas', 'bienvenida']) if j == 0 else rng.choice(['tarjeta', 'prestamo', 'cuotas'])
                saldo = rng.choice([Decimal('0'), Decimal('0'), Decimal('0'), Decimal('0.004'), Decimal('0.005')])
                deudas.append({'tipo': tipo, 'saldo': saldo,
                               'minimo': _monto(rng, 1 if dolares else 5000, 200 if dolares else 90000, dolares),
                               'tasa': Decimal(0) if tipo == 'cuotas' else Decimal(rng.randint(0, 48))})
            if mezcla:                                          # y una con saldo, en cualquier lugar
                tipo = 'bienvenida' if not any(d['tipo'] == 'bienvenida' for d in deudas) and rng.random() < 0.4 else rng.choice(['tarjeta', 'prestamo', 'cuotas'])
                saldo = _monto(rng, 50 if dolares else 20000, 20000 if dolares else 6000000, dolares)
                minimo = _monto(rng, 10 if dolares else 5000, 600 if dolares else 300000, dolares)
                if tipo == 'cuotas':
                    minimo = minimo.quantize(CENT)
                    saldo = minimo * rng.randint(2, 24)
                deudas.insert(rng.randint(0, len(deudas)), {'tipo': tipo, 'saldo': saldo, 'minimo': minimo,
                                                            'tasa': Decimal(0) if tipo == 'cuotas' else Decimal(rng.randint(0, 48))})
        else:
            for j in range(rng.choice([1, 1, 2, 3])):          # al menos una con saldo
                tipo = 'bienvenida' if j == 0 and rng.random() < 0.4 else rng.choice(['tarjeta', 'prestamo', 'cuotas'])
                saldo = rng.choice([Decimal('0.006'), _monto(rng, 50 if dolares else 20000, 20000 if dolares else 6000000, dolares)])
                minimo = _monto(rng, 10 if dolares else 5000, 600 if dolares else 300000, dolares)
                if tipo == 'cuotas':
                    minimo = minimo.quantize(CENT)
                    saldo = minimo * rng.randint(1, 24)
                deudas.append({'tipo': tipo, 'saldo': saldo, 'minimo': minimo,
                               'tasa': Decimal(0) if tipo == 'cuotas' else Decimal(rng.randint(0, 48))})
        # la deuda nueva: la hoja no deja escribir un tercer decimal (v7.60), así que con dos
        t = rng.random()
        if t < 0.08:
            saldo_n = Decimal('0')
        elif t < 0.14:
            saldo_n = Decimal('0.01')
        else:
            saldo_n = _monto(rng, 30 if dolares else 10000, 30000 if dolares else 9000000, dolares, tres=False)
        t = rng.random()
        if t < 0.05:
            minimo_n = Decimal('0')
        elif t < 0.15:
            minimo_n = Decimal(rng.randint(10, 300)) + rng.choice([Decimal('0.25'), Decimal('0.01'), Decimal('0.4'), Decimal('0.99')])
        elif t < 0.25:
            minimo_n = saldo_n * 3 + 7                         # más de lo que se debe: cuenta lo que se debe (spec:9301)
        else:
            minimo_n = _monto(rng, 10 if dolares else 5000, 600 if dolares else 300000, dolares, tres=False)
        tipo_n = rng.choice(['tarjeta', 'tarjeta', 'prestamo', 'cuotas'])
        if tipo_n == 'cuotas' and saldo_n < 1:
            tipo_n = 'tarjeta'                                 # una compra a cuotas siempre debe cuota × cuotas
        t = rng.random()
        if t < 0.15:
            tasa_n = None                                      # «No la sé»
        elif t < 0.20:
            tasa_n = rng.choice([Decimal('150'), Decimal('120.5'), Decimal('101')])   # la app pregunta «¿es N% al año?»
        else:
            tasa_n = Decimal(rng.randint(0, 60)) + Decimal(rng.randint(0, 99)) / 100
        nueva = {'tipo': tipo_n, 'saldo': saldo_n, 'minimo': minimo_n, 'tasa': tasa_n}
        if tipo_n == 'prestamo' and minimo_n >= 2 and rng.random() < 0.3:
            nueva['poliza'] = Decimal(rng.randint(0, int(minimo_n) - 1))   # menos que la cuota (6v8.25)
        elif tipo_n == 'prestamo' and minimo_n >= 1 and rng.random() < 0.12:
            nueva['poliza'] = minimo_n                         # igual a la cuota: la hoja da error y no guarda (6v8.25)
        if tipo_n == 'cuotas':
            cuotas = rng.randint(2, 24)
            cuota = max(CENT, (saldo_n / cuotas).quantize(CENT))
            nueva.update({'cuota': cuota, 'cuotas': cuotas, 'saldo': cuota * cuotas, 'minimo': cuota, 'tasa': None})
        camino = 'editar' if (deudas and rng.random() < 0.1) else 'nueva'
        respuesta = rng.choice(['si', 'si', 'no', 'cerrar', 'fondo', 'escape', 'atras'])
        casos.append({'id': f'z{i + 1:03d}', 'semilla': semilla, 'moneda': moneda, 'idioma': idioma, 'B': B,
                      'deudas_antes': deudas, 'nueva': nueva, 'camino': camino, 'respuesta': respuesta})
    return casos


def casos_fijos():
    """Los ejemplos del spec (spec:9298 a 9302), unos bordes y tres de editar con budUp (6bu.7), como escenarios para comparar.cjs.
    'esperado' trae lo que dice el spec, sin pasar por la app: la pregunta y, donde el spec da la
    cifra, el pago. 'M1_spec' es el M1 que el spec da para el ejemplo."""
    D = Decimal
    tarjeta = {'tipo': 'tarjeta', 'saldo': D(300000), 'minimo': D(20000), 'tasa': D(24)}
    terminadas = [{'tipo': 'tarjeta', 'saldo': D(0), 'minimo': D(55500), 'tasa': D(36)},
                  {'tipo': 'prestamo', 'saldo': D(0), 'minimo': D(165000), 'tasa': D(18)},
                  {'tipo': 'prestamo', 'saldo': D(0), 'minimo': D(215000), 'tasa': D('11.5')}]
    usd = {'tipo': 'tarjeta', 'saldo': D(3000), 'minimo': D(25), 'tasa': D(24)}
    usd25 = dict(usd, minimo=D('25.25'))
    f = []

    def caso(i, B, deudas, nueva, respuesta, esperado, moneda='₡', idioma='es', camino='nueva', abrir='consola', **extra):
        f.append(dict({'id': f'f{i:02d}', 'moneda': moneda, 'idioma': idioma, 'B': D(B), 'deudas_antes': deudas, 'nueva': nueva,
                       'camino': camino, 'respuesta': respuesta, 'abrir': abrir, 'esperado': esperado}, **extra))
    k = 1
    for r, pago in (('si', 50000), ('no', 70000), ('cerrar', 70000), ('escape', 70000), ('atras', 70000)):
        caso(k, 50000, [], tarjeta, r, {'pregunta': True, 'pago': D(pago), 'aviso': None if r == 'si' else D(pago)}, M1_spec=D(20000)); k += 1
    caso(k, 50000, [], tarjeta, 'si', {'pregunta': True, 'pago': D(50000), 'aviso': None}, abrir='boton', M1_spec=D(20000)); k += 1
    caso(k, 50000, [], tarjeta, 'no', {'pregunta': True, 'pago': D(70000), 'aviso': D(70000)}, abrir='boton', M1_spec=D(20000)); k += 1
    for r, pago in (('si', 520000), ('no', 540000)):
        caso(k, 520000, terminadas, tarjeta, r, {'pregunta': True, 'pago': D(pago), 'aviso': None if r == 'si' else D(pago)}, M1_spec=D(20000)); k += 1
    for r, pago in (('si', 20000), ('no', 30000)):
        caso(k, 10000, [], tarjeta, r, {'pregunta': True, 'pago': D(pago), 'aviso': D(pago)}, M1_spec=D(20000)); k += 1
    for r, pago in (('si', '100.50'), ('no', '125.50')):
        caso(k, '100.50', [], usd, r, {'pregunta': True, 'pago': D(pago), 'aviso': None if r == 'si' else D(pago)}, moneda='$', M1_spec=D(25)); k += 1
    for r, pago in (('si', '100.50'), ('no', '126.50')):
        caso(k, '100.50', [], usd25, r, {'pregunta': True, 'pago': D(pago), 'aviso': None if r == 'si' else D(pago)}, moneda='$', M1_spec=D(26)); k += 1
    caso(k, 50000, [], tarjeta, 'si', {'pregunta': True, 'pago': D(50000), 'aviso': None}, idioma='en', M1_spec=D(20000)); k += 1
    # sin pregunta (spec:9302 y las condiciones)
    caso(k, 50000, [{'tipo': 'bienvenida', 'saldo': D(500000), 'minimo': D(50000), 'tasa': D(20)}], tarjeta, 'si', {'pregunta': False}); k += 1
    caso(k, 50000, [{'tipo': 'tarjeta', 'saldo': D(150000), 'minimo': D(15000), 'tasa': D(30)}], tarjeta, 'si', {'pregunta': False}); k += 1
    caso(k, 50000, [{'tipo': 'cuotas', 'saldo': D(120000), 'minimo': D(20000), 'tasa': D(0)}, {'tipo': 'tarjeta', 'saldo': D(0), 'minimo': D(9000), 'tasa': D(30)}], tarjeta, 'si', {'pregunta': False}); k += 1
    caso(k, 50000, [], dict(tarjeta, saldo=D(0)), 'si', {'pregunta': False, 'pago': D(50000)}); k += 1
    caso(k, 0, [], tarjeta, 'si', {'pregunta': False}); k += 1
    caso(k, '0.006', [], tarjeta, 'no', {'pregunta': True}); k += 1
    caso(k, 50000, [{'tipo': 'tarjeta', 'saldo': D(0), 'minimo': D(9000), 'tasa': D(30)}], tarjeta, 'si', {'pregunta': False}, camino='editar'); k += 1
    # bordes que el spec no ordena: la tasa de más de 100 y la hoja con error
    caso(k, 50000, [], dict(tarjeta, tasa=D(150)), 'no', {'pregunta': True}); k += 1
    caso(k, 50000, [], {'tipo': 'prestamo', 'saldo': D(300000), 'minimo': D(20000), 'tasa': D(24), 'poliza': D(20000)}, 'si', {'pregunta': False, 'guarda': False}); k += 1
    # editar con budUp (6bu.7, spec:7180 a 7187): K165 no pregunta al editar, y lo que hace 6bu.7 tiene que quedar como hoy.
    # La tarjeta debe ₡300,000; su mínimo de ₡60,000 subió el pago de ₡50,000 a ₡60,000 (budUp {b0 50,000, b1 60,000}).
    con_budup = [{'tipo': 'tarjeta', 'saldo': D(300000), 'minimo': D(60000), 'tasa': D(24), 'budUp': {'b0': D(50000), 'b1': D(60000)}}]
    caso(k, 60000, con_budup, {'tipo': 'tarjeta', 'saldo': D(300000), 'minimo': D(20000), 'tasa': D(24)}, 'si',
         {'pregunta': False, 'pago': D(50000), 'aviso': D(50000)}, camino='editar'); k += 1          # 3: m ≤ b0, vuelve a b0 y avisa
    caso(k, 60000, con_budup, {'tipo': 'tarjeta', 'saldo': D(300000), 'minimo': D(55000), 'tasa': D(24)}, 'si',
         {'pregunta': False, 'pago': D(55000), 'aviso': D(55000)}, camino='editar'); k += 1          # 2: b0 < m ≤ b1, pago m y avisa
    caso(k, 50000, [{'tipo': 'tarjeta', 'saldo': D(300000), 'minimo': D(20000), 'tasa': D(24)}], {'tipo': 'tarjeta', 'saldo': D(300000), 'minimo': D(70000), 'tasa': D(24)}, 'si',
         {'pregunta': False, 'pago': D(70000)}, camino='editar'); k += 1                              # la primera subida: pago = mínimos (como hoy)
    return f


# ---------------------------------------------------------------- autoprueba

def _chequeos():
    """Cada chequeo: (nombre, valor obtenido, valor esperado). Los ejemplos con «spec:» son del spec."""
    D = Decimal
    out = []

    def ver(nombre, obtenido, esperado):
        out.append((nombre, obtenido, esperado))

    def caso(nombre, esperado, **kw):
        try:
            s = k165(**kw)
        except Exception as e:  # un mutante puede romper la cuenta: cuenta como falla
            for k in esperado:
                ver(f'{nombre} · {k}', f'error: {e}', esperado[k])
            return
        for k, v in esperado.items():
            ver(f'{nombre} · {k}', s[k], v)

    # spec:9298 · sin datos (quitada «Todas mis deudas»), B ₡50,000, deuda nueva con mínimo ₡20,000
    base = dict(B=50000, M0=0, M1=20000, saldos_antes=[])
    caso('E1 sin datos, antes de contestar', {'pregunta': True, 'pago': None, 'nota_antes': 'no sale', 'falta': 'respuesta'}, **base)
    caso('E1 sin datos, Sí', {'pregunta': True, 'pago': D(50000), 'aviso': None, 'lo_de_mas': D(30000), 'como_hoy': False}, respuesta='si', **base)
    caso('E1 sin datos, No', {'pago': D('70000.00'), 'aviso': D('70000.00'), 'lo_de_mas': D('50000.00')}, respuesta='no', **base)
    for c in ('cerrar', 'fondo', 'escape', 'atrás'):
        caso(f'E1 sin datos, {c}', {'pago': D('70000.00'), 'aviso': D('70000.00')}, respuesta=c, **base)
    caso('E1b «Faltan de anotar» en 0', {'pregunta': True, 'pago': D(50000)}, respuesta='si', B=50000, M0=0, M1=20000, saldos_antes=[0])
    s = k165(respuesta='si', **base)
    ver('E1 texto: clave y monto', (s['texto'] or {}).get('clave'), 'add_first_q')
    ver('E1 texto: {budget} es B', (s['texto'] or {}).get('budget'), D(50000))
    # spec:9299 · terminadas, B ₡520,000
    caso('E2 terminadas, Sí', {'pregunta': True, 'pago': D(520000), 'aviso': None}, respuesta='si', B=520000, M0=0, M1=20000, saldos_antes=[0, 0])
    caso('E2 terminadas, No', {'pago': D('540000.00'), 'aviso': D('540000.00')}, respuesta='no', B=520000, M0=0, M1=20000, saldos_antes=[0, 0])
    # spec:9300 · B ₡10,000: Sí sube a los mínimos y avisa
    caso('E3 B 10,000, Sí', {'pago': D(20000), 'aviso': D(20000), 'lo_de_mas': D(0)}, respuesta='si', B=10000, M0=0, M1=20000, saldos_antes=[])
    caso('E3 B 10,000, No', {'pago': D('30000.00'), 'aviso': D('30000.00')}, respuesta='no', B=10000, M0=0, M1=20000, saldos_antes=[])
    # spec:9301 · dólares
    caso('E4 $100.50 mínimo $25, Sí', {'pago': D('100.5'), 'aviso': None}, respuesta='si', B=100.50, M0=0, M1=25, saldos_antes=[])
    caso('E4 $100.50 mínimo $25, No', {'pago': D('125.50'), 'aviso': D('125.50')}, respuesta='no', B=100.50, M0=0, M1=25, saldos_antes=[])
    caso('E4b mínimo $25.25 (dueMin 26), No', {'pago': D('126.50'), 'aviso': D('126.50')}, respuesta='no', B=100.50, M0=0, M1=26, saldos_antes=[])
    caso('E4b mínimo $25.25 (dueMin 26), Sí', {'pago': D('100.5'), 'aviso': None}, respuesta='si', B=100.50, M0=0, M1=26, saldos_antes=[])
    # spec:9302 · con una deuda con saldo no pregunta: D8 como hoy
    # (M1 es entrada; 50,000 es lo que midió la tarjeta 4 de TARJETAS-2 en 243c048f: «la misma deuda deja el plan en ₡50,000»)
    caso('E5 «Todas mis deudas» con saldo', {'pregunta': False, 'como_hoy': True, 'pago': D('50000.00'), 'aviso': None, 'nota_antes': 'como hoy'},
         respuesta='si', B=50000, M0=50000, M1=50000, saldos_antes=[500000])
    caso('E6 «Faltan de anotar» con saldo', {'pregunta': False}, B=50000, M0=0, M1=20000, saldos_antes=[300000])
    caso('E7 deuda propia con saldo: lo de más se queda (D8)', {'pregunta': False, 'pago': D('540000.00')},
         B=520000, M0=305500, M1=325500, saldos_antes=[1500000])
    # condición 4: si no subiría, no pregunta (spec:9283)
    caso('E8 deuda nueva en 0: M1 0', {'pregunta': False, 'pago': D(50000), 'condiciones': {'nueva': True, 'sin_saldo': True, 'hay_pago': True, 'subiria': False, 'apagado': False}},
         B=50000, M0=0, M1=0, saldos_antes=[])
    # condición 3
    caso('E9 B 0', {'pregunta': False, 'pago': D('20000.00')}, B=0, M0=0, M1=20000, saldos_antes=[])
    caso('E10 B 0.005 (no es > 0.005)', {'pregunta': False}, B='0.005', M0=0, M1=20000, saldos_antes=[])
    caso('E10b B 0.004', {'pregunta': False}, B='0.004', M0=0, M1=20000, saldos_antes=[])
    caso('E11 B 0.006', {'pregunta': True}, B='0.006', M0=0, M1=20000, saldos_antes=[])
    # condición 2: saldo > 0.005 cuenta
    caso('E12 un saldo de 0.004: pregunta', {'pregunta': True}, B=50000, M0=0, M1=20000, saldos_antes=['0.004'])
    caso('E12b un saldo de 0.005: pregunta', {'pregunta': True}, B=50000, M0=0, M1=20000, saldos_antes=['0.005'])
    caso('E12c un saldo de 0.006: no', {'pregunta': False}, B=50000, M0=0, M1=20000, saldos_antes=['0.006'])
    # condición 1
    caso('E13 editar no pregunta nunca', {'pregunta': False, 'pago': None, 'como_hoy': True}, camino='editar', respuesta='si', B=50000, M0=0, M1=20000, saldos_antes=[0])
    caso('E14 otro camino (Armá tu plan)', {'pregunta': False, 'pago': None}, camino='otro', B=50000, M0=0, M1=20000, saldos_antes=[])
    # spec:9304 · apagado
    caso('E15 apagado: como hoy', {'pregunta': False, 'como_hoy': True, 'pago': D('70000.00'), 'aviso': None}, apagado=True, respuesta='si', B=50000, M0=0, M1=20000, saldos_antes=[])
    # B con tres decimales (de un archivo): el margen de 0.005 manda
    caso('E16 B 99.999 con M1 0: N 100.00 y no pregunta', {'pregunta': False, 'N': D('100.00'), 'pago': D('100.00')}, B='99.999', M0=0, M1=0, saldos_antes=[])
    # medio céntimo: borde marcado y los dos pagos posibles
    s = k165(B='100.005', M0=0, M1=25, saldos_antes=[], respuesta='no')
    ver('E17 medio céntimo: pago con mitades hacia arriba', s['pago'], D('125.01'))
    ver('E17 medio céntimo: el otro pago posible', s['otros_pagos'], [D('125.00')])
    ver('E17 medio céntimo: marcado como borde', any('medio céntimo' in b for b in s['bordes']), True)
    # D8 con M0 > B: lo de más de antes no baja de 0
    caso('E18 M0 > B: max(0, B − M0)', {'pregunta': False, 'pago': D('100000.00')}, B=50000, M0=80000, M1=100000, saldos_antes=[900000])
    # M1 con céntimos (una compra a cuotas, o lo que se debe)
    caso('E19 M1 3,060.51, No', {'pago': D('53060.51'), 'aviso': D('53060.51')}, respuesta='no', B=50000, M0=0, M1='3060.51', saldos_antes=[])
    caso('E19 M1 3,060.51, Sí', {'pago': D(50000), 'aviso': None}, respuesta='si', B=50000, M0=0, M1='3060.51', saldos_antes=[])
    caso('E19b B 3,000 y M1 3,060.51, Sí: sube a M1 sin redondear', {'pago': D('3060.51'), 'aviso': D('3060.51')}, respuesta='si', B=3000, M0=0, M1='3060.51', saldos_antes=[])
    # Sí con M1 apenas arriba de B: el pago es M1 tal cual y no avisa (sube menos de 0.005)
    caso('E20 B 100, M1 100.004, Sí', {'pago': D('100.004'), 'aviso': None}, respuesta='si', B=100, M0=0, M1='100.004', saldos_antes=[])
    caso('E20 B 100, M1 100.004, No', {'pago': D('200.00'), 'aviso': D('200.00')}, respuesta='no', B=100, M0=0, M1='100.004', saldos_antes=[])
    # el spec dice M0 = 0 con la pregunta: si llega otro, se usa igual y se avisa
    s = k165(B=50000, M0=5, M1=20000, saldos_antes=[], respuesta='no')
    ver('E21 M0 5 con la pregunta: N usa M0', s['pago'], D('69995.00'))
    ver('E21 M0 5 con la pregunta: aviso del spec', len(s['avisos_spec']), 1)
    # D8 sin pregunta con M1 de tres decimales (de un archivo): cents(M1) queda debajo de M1 y el piso lo sube
    s = k165(B=50, M0=80, M1='100.004', saldos_antes=[900])
    ver('E23 piso: D8 da 100.00 y el piso de mins() deja 100.004', (s['N'], s['pago']), (D('100.00'), D('100.004')))
    ver('E23 piso: marcado como borde', any(b.startswith('piso') for b in s['bordes']), True)
    # con la pregunta (M0 = 0) el piso nunca cambia N ni Y: lo comprueba una barrida
    cambia = 0
    for b_ in ('0.006', '0.01', '1', '99.999', '100.005', '50000'):
        for m1 in ('0', '0.004', '0.006', '1', '25.001', '100.004', '20000', '3060.51'):
            for r_ in ('si', 'no'):
                s = k165(B=b_, M0=0, M1=m1, saldos_antes=[], respuesta=r_)
                cambia += any(x.startswith('piso') for x in s['bordes'])
    ver('E24 con M0 = 0 el piso no cambia nada (96 combinaciones)', cambia, 0)
    # un doble que no es exacto: se lee por su repr
    caso('E22 B 0.1 + 0.2 (doble 0.30000000000000004)', {'pregunta': True, 'pago': D('20000.30')}, respuesta='no', B=0.1 + 0.2, M0=0, M1=20000, saldos_antes=[])
    # textos
    ver('T es: el ejemplo del spec (spec:9287)', textos()['es']['add_first_q'].replace('{budget}', '₡50,000'),
        'Anotaste que pagás ₡50,000 al mes a tus deudas. ¿Eso ya incluye esta' + NBSP + 'deuda?')
    for idioma, frase in (('es', 'esta' + NBSP + 'deuda?'), ('en', 'this' + NBSP + 'debt?')):
        q = textos()[idioma]['add_first_q']
        ver(f'T {idioma}: espacio duro antes de la última palabra', q.endswith(frase), True)
        ver(f'T {idioma}: un solo espacio duro', q.count(NBSP), 1)
        ver(f'T {idioma}: un solo {{budget}}', q.count('{budget}'), 1)
        for b in ('add_first_yes', 'add_first_no'):
            ver(f'T {idioma}: {b} sin espacio duro', NBSP in textos()[idioma][b], False)
    ver('T es: botones', (textos()['es']['add_first_yes'], textos()['es']['add_first_no']), ('Sí, la incluye', 'No, es aparte'))
    ver('T en: botones', (textos()['en']['add_first_yes'], textos()['en']['add_first_no']), ('Yes, it does', "No, it's extra"))
    # entradas malas
    for nombre, kw in (('respuesta rara', dict(respuesta='quizás')), ('camino raro', dict(camino='bienvenida')), ('B no finito', dict(B=float('nan'))),
                       ('B con símbolo', dict(B='₡50,000')), ('B None', dict(B=None)), ('B True', dict(B=True))):
        kk = dict(B=50000, M0=0, M1=20000, saldos_antes=[])
        kk.update(kw)
        try:
            k165(**kk)
            ver(f'X {nombre}: levanta error', False, True)
        except (ValueError, TypeError):
            ver(f'X {nombre}: levanta error', True, True)
    # JSON
    j = k165_json({'id': 'j1', 'B': 100.5, 'M0': 0, 'M1': 26, 'saldos_antes': [], 'respuesta': 'no'})
    ver('J salida JSON: montos como texto exacto', (j['pago'], j['aviso'], j['id']), ('126.50', '126.50', 'j1'))
    # escenarios al azar: los mismos con la misma semilla, y válidos para k165()
    a, b = casos_al_azar(165, 50), casos_al_azar(165, 50)
    ver('Z misma semilla, mismos escenarios', json.dumps(_a_json(a), ensure_ascii=False) == json.dumps(_a_json(b), ensure_ascii=False), True)
    ver('Z otra semilla, otros escenarios', json.dumps(_a_json(a), ensure_ascii=False) == json.dumps(_a_json(casos_al_azar(166, 50)), ensure_ascii=False), False)
    zs = casos_al_azar(165, 400)
    ver('Z hay casos que cumplen 2 y 3 y casos que no', (any(all(d['saldo'] <= MARGEN for d in z['deudas_antes']) and z['B'] > MARGEN for z in zs),
                                                         any(any(d['saldo'] > MARGEN for d in z['deudas_antes']) for z in zs),
                                                         any(z['B'] <= MARGEN for z in zs)), (True, True, True))
    ver('Z hay deudas nuevas en 0 y en 0.01', {D('0'), D('0.01')} <= {z['nueva']['saldo'] for z in zs}, True)
    ver('Z la deuda nueva nunca trae un tercer decimal', all(x == x.quantize(CENT) for z in zs for k, x in z['nueva'].items() if isinstance(x, Decimal)), True)
    ver('Z hay mezclas, cuotas de antes, tasas de más de 100 y pólizas iguales a la cuota',
        (any(any(d['saldo'] > MARGEN for d in z['deudas_antes']) and any(d['saldo'] <= MARGEN for d in z['deudas_antes']) for z in zs),
         any(any(d['tipo'] == 'cuotas' for d in z['deudas_antes']) for z in zs),
         any(z['nueva']['tasa'] is not None and z['nueva']['tasa'] > 100 for z in zs),
         any(z['nueva'].get('poliza') is not None and z['nueva']['poliza'] >= z['nueva']['minimo'] for z in zs)), (True, True, True, True))
    # los casos fijos: lo que dicen del spec cuadra con la referencia, con el M1 que da el spec
    for c in casos_fijos():
        e = c['esperado']
        if 'M1_spec' not in c:
            continue
        s = k165(c['B'], 0, c['M1_spec'], [d['saldo'] for d in c['deudas_antes']], c['camino'], c['respuesta'])
        ver(f"F {c['id']} ({c['moneda']}{c['B']}, {c['respuesta']}): pregunta, pago y aviso", (s['pregunta'], s['pago'], s['aviso']), (e['pregunta'], e['pago'], e['aviso']))
    ver('F ids únicos', len({c['id'] for c in casos_fijos()}) == len(casos_fijos()), True)
    ver('Z las compras a cuotas cuadran: saldo = cuota × cuotas', all(z['nueva']['saldo'] == z['nueva']['cuota'] * z['nueva']['cuotas'] for z in zs if z['nueva']['tipo'] == 'cuotas'), True)
    return out


def textos():
    if MUT == 12:
        return {k: {kk: vv.replace(NBSP, ' ') for kk, vv in v.items()} for k, v in TEXTOS.items()}
    return TEXTOS


def autoprueba(callado=False):
    chequeos = _chequeos()
    malos = [(n, o, e) for n, o, e in chequeos if o != e]
    if not callado:
        for n, o, e in malos:
            print(f'FALLA {n}: dio {o!r}, esperaba {e!r}')
    return len(chequeos) - len(malos), len(chequeos)


N_MUTANTES = 17
NOMBRES_MUTANTES = {
    1: 'Sí deja B aunque quede por debajo de los mínimos',
    2: 'No sin aviso',
    3: 'sin la condición 4 (pregunta aunque no subiría)',
    4: 'condición 2 con saldo > 0 y no > 0.005',
    5: 'editar también pregunta',
    6: 'cerrar cuenta como Sí',
    7: 'Sí avisa aunque no suba',
    8: 'N sin cents()',
    9: 'N sin max(0, B − M0)',
    10: 'condición 3 con B > 0 y no > 0.005',
    11: 'cents() con mitades al par',
    12: 'textos sin espacio duro',
    13: 'el aviso con B y no con el pago nuevo',
    14: '__v8PreguntaPago = false no apaga',
    15: 'condición 4 sin el margen de 0.005',
    16: 'Y redondeado a céntimos',
    17: 'sin el piso S.budget ≥ mins() después de D8',
}


def _encabezado(que):
    with open(os.path.abspath(__file__), 'rb') as f:
        md5 = hashlib.md5(f.read()).hexdigest()[:8]
    cr = datetime.now(timezone(timedelta(hours=-6)))
    hora = cr.strftime('%I:%M %p').lstrip('0').replace('AM', 'a. m.').replace('PM', 'p. m.')
    quien = os.environ.get('REF_K165_QUIEN', 'sin nombre')
    return f'ref_k165.py (md5 {md5}) · {que} · corrida por {quien} · {cr.day} {["ene","feb","mar","abr","may","jun","jul","ago","set","oct","nov","dic"][cr.month - 1]}, {hora} hora de Costa Rica · no usa la app'


def main(argv):
    global MUT
    if '--json' in argv:
        datos = json.load(sys.stdin)
        lista = datos if isinstance(datos, list) else [datos]
        res = [k165_json(e) for e in lista]
        json.dump(res if isinstance(datos, list) else res[0], sys.stdout, ensure_ascii=False, indent=1)
        print()
        return 0
    if '--fijos' in argv:
        json.dump(_a_json(casos_fijos()), sys.stdout, ensure_ascii=False, indent=1)
        print()
        return 0
    if '--azar' in argv:
        i = argv.index('--azar')
        semilla = int(argv[i + 1]) if len(argv) > i + 1 else 165
        n = int(argv[i + 2]) if len(argv) > i + 2 else 200
        json.dump(_a_json(casos_al_azar(semilla, n)), sys.stdout, ensure_ascii=False, indent=1)
        print()
        return 0
    if '--mutantes' in argv:
        print(_encabezado('mutantes'))
        MUT = 0
        x, y = autoprueba(callado=True)
        print(f'sin mutante: {x} de {y}')
        fallan = 0
        for m in range(1, N_MUTANTES + 1):
            MUT = m
            x, y = autoprueba(callado=True)
            MUT = 0
            falla = x < y
            fallan += falla
            print(f'mutante {m:2d} ({NOMBRES_MUTANTES[m]}): {x} de {y}{"  ← la autoprueba falla, bien" if falla else "  ← NO FALLA"}')
        print(f'mutantes que hacen fallar la autoprueba: {fallan} de {N_MUTANTES}')
        return 0 if fallan == N_MUTANTES else 1
    MUT = int(os.environ.get('REF_K165_MUTANTE', '0') or 0)
    print(_encabezado('autoprueba' + (f', mutante {MUT}' if MUT else '')))
    x, y = autoprueba()
    print(f'autoprueba: {x} de {y}')
    return 0 if x == y else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
