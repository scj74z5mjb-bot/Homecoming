#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ref_q54.py: referencia aparte de la cuenta de spec 6v8.54 («El saldo baja dos
veces»), punto 3 («Lo que guarda una casilla marcada»), con lo que los puntos
1, 4, 5 y 8 dicen de la cuenta.

Escrita solo desde el spec (docs/HOMECOMING-v7-SPEC.md) y el anexo K123 de la
tanda 6 (k123.md), sin ver el código de la app ni sus pruebas.
Los renglones citados («spec:NNNN») son los de ese archivo en 9e565781. Los
renglones 1 a 8761 son los mismos que en 5eb33526, salvo el 7664 (H9, que no
toca esta cuenta) y el 8739 (el monto, con la decisión de P3); los 8762 a 8769
son el punto 9 (las respuestas a las preguntas de esta referencia).

Montos exactos: todo se cuenta con fractions.Fraction. Se redondea solo donde
el spec lo dice, y con la regla que dice:
  - interés de «Ya pagué» (estInterest): en colones al colón con las mitades
    hacia arriba, floor(x + 0.5); en otras monedas al céntimo,
    floor(x*100 + 0.5)/100 (spec:1568, spec:1657);
  - interés del motor (mes del plan): al céntimo (spec:1279, spec:1281, spec:7208);
  - dueMin: hacia arriba, ceil(cDue − 0.005), en unidades enteras de la moneda
    (spec:1282, spec:7205);
  - el monto de un pago antes: en tarjeta o préstamo ceil(d.min − 0.005),
    con B menor o mayor que el mínimo; en compra a cuotas cents(d.min)
    (spec:8767);
  - el interés topado por la regla 3 de U2: total − ins tal cual, sin
    redondear al colón (spec:8768).

Se importa (`from ref_q54 import pago_antes, ...`) o se corre solo:
    python3 -I ref_q54.py              autoprueba, imprime «X de Y»
    python3 -I ref_q54.py --mutantes   corre la autoprueba con cada mutante
    REF_Q54_MUTANTE=3 python3 -I ref_q54.py   un mutante solo

El mutante se lee de REF_Q54_MUTANTE y solo al correr el archivo solo, nunca
al importarlo: así un MUTANTE=… de otra prueba no lo cambia.
"""

from __future__ import annotations

import datetime as _dt
import math
import os
import sys
from decimal import Decimal
from fractions import Fraction

# 0 = sin mutante. Lo cambia solo el bloque __main__ (o una prueba, a mano).
MUTANTE = 0

MUTANTES = {
    1: "el saldo baja con el pago antes (B − capital)",
    2: "el interés sale del saldo escrito B, no de S0",
    3: "se acepta un pago antes de otro mes",
    4: "redondeo al par (round de Python) en el interés",
    5: "deshacer un pago antes sube el saldo",
    6: "S0 sin restar la póliza",
    7: "el monto es el mínimo escrito, sin redondear hacia arriba",
    8: "la hoja también pregunta por la deuda que vence hoy (<= en vez de <)",
    9: "en dólares el interés se redondea a la unidad, no al céntimo",
    10: "una moneda que no está en la lista pasa callada como «otra moneda»",
    11: "el interés no se topa en el disponible (cuota que no cubre el interés)",
    12: "con B menor que el mínimo, el monto es dueMin(d) recortado a B",
    13: "el archivo exige que el día del pago sea el de la deuda hoy",
    14: "las horas no cuentan el capital de un pago antes",
    15: "con B menor que el mínimo, el monto es d.min tal cual (sin hacia arriba)",
    16: "en una compra a cuotas, el monto se redondea hacia arriba",
    17: "el interés topado se redondea al colón",
}

COLONES = "₡"
OTRAS_MONEDAS = ("$", "€", "£", "MX$")
# Las monedas de Ajustes que nombra el spec (spec:1568: «colones (₡) … toda
# otra moneda de la lista de Ajustes ($, €, £, MX$)»). Nada más.
MONEDAS = (COLONES,) + OTRAS_MONEDAS


def revisar_moneda(moneda) -> str:
    """Devuelve la moneda si está en MONEDAS; si no, levanta ValueError.
    Una moneda desconocida («CRC», «USD», «¢») no pasa callada como «otra
    moneda»: cambiaría la regla de redondeo del interés sin avisar."""
    if MUTANTE == 10:
        return moneda
    if not isinstance(moneda, str) or moneda not in MONEDAS:
        raise ValueError(
            "moneda %r no reconocida: usá una de %s (los símbolos de Ajustes, "
            "spec:1568), no un código como 'CRC' o 'USD'"
            % (moneda, ", ".join(repr(m) for m in MONEDAS)))
    return moneda

# ---------------------------------------------------------------------------
# Ayudantes de números
# ---------------------------------------------------------------------------


def _fr(x) -> Fraction:
    """Pasa un monto a Fraction sin perder nada. Acepta int, str, Decimal,
    Fraction y float (el float se lee por su repr, como lo escribiría una
    persona)."""
    if x is None:
        return Fraction(0)
    if isinstance(x, Fraction):
        return x
    if isinstance(x, bool):
        raise TypeError("un monto no puede ser bool")
    if isinstance(x, int):
        return Fraction(x)
    if isinstance(x, Decimal):
        return Fraction(x)
    if isinstance(x, float):
        return Fraction(Decimal(repr(x)))
    if isinstance(x, str):
        return Fraction(Decimal(x.strip()))
    raise TypeError("monto no reconocido: %r" % (x,))


def _dec(x: Fraction, lugares: int = 2) -> Decimal:
    """Fraction a Decimal con 2 decimales. Solo para montos que ya están al
    céntimo (si no, avisa: no se redondea a escondidas)."""
    x = _fr(x)
    escala = 10 ** lugares
    if (x * escala).denominator != 1:
        raise ValueError("monto con más de %d decimales: %s" % (lugares, x))
    return Decimal(int(x * escala)) / Decimal(escala)


def mitad_arriba(x) -> Fraction:
    """Al entero, las mitades hacia arriba: floor(x + 0.5).
    spec:1568 (colones, `Math.round`) y spec:1657 («en colones floor(x+0.5)…
    No el round() de Python»)."""
    x = _fr(x)
    if MUTANTE == 4:
        return Fraction(round(x))  # Fraction.__round__ redondea al par
    return Fraction(math.floor(x + Fraction(1, 2)))


def centimos(x) -> Fraction:
    """Al céntimo, las mitades hacia arriba: floor(x*100 + 0.5)/100.
    spec:1657 («cents(x)=floor(x*100+0.5)/100»), spec:1281 (C3)."""
    x = _fr(x)
    if MUTANTE == 4:
        return Fraction(round(x * 100), 100)
    return Fraction(math.floor(x * 100 + Fraction(1, 2)), 100)


def hacia_arriba(x) -> Fraction:
    """Hacia arriba a la unidad entera: ceil(x − 0.005).
    spec:7205 («dueMin = ceil(cDue − 0.005)»), spec:1282 (C4), spec:8618."""
    x = _fr(x)
    return Fraction(math.ceil(x - Fraction(5, 1000)))


def _tasa_mes(apr) -> Fraction:
    """Tasa del mes = tasa al año ÷ 1200. spec:1279 (C1)."""
    return _fr(apr) / 1200


# ---------------------------------------------------------------------------
# Fechas
# ---------------------------------------------------------------------------


def _fecha(x) -> _dt.date:
    if isinstance(x, _dt.datetime):
        return x.date()
    if isinstance(x, _dt.date):
        return x
    if isinstance(x, str):
        return _dt.date.fromisoformat(x)
    raise TypeError("fecha no reconocida: %r" % (x,))


def _fecha_iso_estricta(x):
    """Lee «AAAA-MM-DD» (texto, 10 caracteres). Devuelve date o None."""
    if not isinstance(x, str) or len(x) != 10 or x[4] != "-" or x[7] != "-":
        return None
    try:
        return _dt.date.fromisoformat(x)
    except ValueError:
        return None


def dias_del_mes(anio: int, mes: int) -> int:
    if mes == 12:
        siguiente = _dt.date(anio + 1, 1, 1)
    else:
        siguiente = _dt.date(anio, mes + 1, 1)
    return (siguiente - _dt.timedelta(days=1)).day


def dia_en_mes(dia_deuda: int, anio: int, mes: int) -> int:
    """El día de la deuda en un mes: min(d.due, días de ese mes).
    spec:8086 (`dueIn(d, M)`; «Una deuda del 31 dice 30 en una fila de
    noviembre»)."""
    return min(int(dia_deuda), dias_del_mes(anio, mes))


def dia_este_mes(deuda: dict, hoy) -> int:
    """`dueThisMonth(d)`: el día de la deuda en el mes de hoy. spec:8086,
    spec:4801."""
    h = _fecha(hoy)
    return dia_en_mes(_campo(deuda, "dia"), h.year, h.month)


# ---------------------------------------------------------------------------
# La deuda
# ---------------------------------------------------------------------------
# Una deuda es un dict. Nombres en español; entre paréntesis el nombre que
# usa el spec para el campo guardado:
#   id                         (id)
#   tipo: 'tarjeta' | 'prestamo' | 'cuotas'   (type: card | loan | cuotas)
#   saldo                      (balance)   el saldo que se escribió, B
#   tasa                       (apr)       al año, nominal; en cuotas, 0
#   minimo                     (min)       el mínimo o la cuota (con la póliza
#                                          adentro en un préstamo)
#   poliza                     (ins)       solo en préstamos
#   dia                        (due)       el día del mes que toca pagar
#   faltan_de_anotar: bool     la deuda de la bienvenida («Faltan de anotar»)

_ALIAS = {
    "saldo": "balance",
    "tasa": "apr",
    "minimo": "min",
    "poliza": "ins",
    "dia": "due",
    "tipo": "type",
}
_TIPOS = {
    "tarjeta": "tarjeta",
    "card": "tarjeta",
    "prestamo": "prestamo",
    "préstamo": "prestamo",
    "loan": "prestamo",
    "cuotas": "cuotas",
}


def _campo(deuda: dict, nombre: str, defecto=None):
    if nombre in deuda:
        return deuda[nombre]
    alias = _ALIAS.get(nombre)
    if alias and alias in deuda:
        return deuda[alias]
    return defecto


def tipo_de(deuda: dict) -> str:
    t = _campo(deuda, "tipo", "tarjeta")
    if t not in _TIPOS:
        raise ValueError("tipo de deuda no reconocido: %r" % (t,))
    return _TIPOS[t]


def poliza_de(deuda: dict) -> Fraction:
    """La póliza solo existe en préstamos; en lo demás es 0. spec:8741."""
    if tipo_de(deuda) != "prestamo":
        return Fraction(0)
    return _fr(_campo(deuda, "poliza", 0))


# ---------------------------------------------------------------------------
# Las cuentas de base
# ---------------------------------------------------------------------------


def interes_mes_motor(saldo, apr) -> Fraction:
    """Interés del mes como lo cuenta el motor: cents(saldo × tasa ÷ 1200).
    spec:1279 (C1), spec:1281 (C3), spec:7208 («interés del mes
    cents(5000 × 20 ÷ 1200) = ₡83.33»)."""
    return centimos(_fr(saldo) * _tasa_mes(apr))


def est_interest(base, apr, moneda: str = COLONES) -> Fraction:
    """`estInterest(base, apr, cur)`: el interés de «Ya pagué» (6l U2, regla 1).
    base × tasa ÷ 1200, en colones al colón entero (`Math.round`, mitades
    arriba) y en toda otra moneda al céntimo (`cents()`).
    spec:1568, spec:1657 (empate ₡123,450 al 12 % → 1235).
    Una moneda fuera de MONEDAS levanta ValueError (revisar_moneda)."""
    moneda = revisar_moneda(moneda)
    x = _fr(base) * _fr(apr) / 1200
    if moneda == COLONES:
        return mitad_arriba(x)
    if MUTANTE == 9:
        return mitad_arriba(x)
    return centimos(x)


def lo_que_cobra(deuda: dict) -> Fraction:
    """`cDue`: lo que el banco puede cobrar este mes, al céntimo.
    - tarjeta y préstamo: el mínimo escrito; si se debe menos, saldo + interés
      del mes + póliza (spec:1282 C4, spec:7204, spec:7208, y spec:1289:
      «lo menor entre lo que debe (saldo + interés del mes) y su mínimo menos
      la póliza», además de la póliza).
    - compra a cuotas: c = cents(d.min) (spec:7747), sin pasar del saldo; sin
      interés ni póliza.
    El saldo es el de la deuda tal como está (B): al terminar Armá tu plan la
    deuda nueva no tiene pagos este mes."""
    saldo = _fr(_campo(deuda, "saldo"))
    minimo = _fr(_campo(deuda, "minimo"))
    if tipo_de(deuda) == "cuotas":
        return min(centimos(minimo), saldo)
    ins = poliza_de(deuda)
    interes = interes_mes_motor(saldo, _campo(deuda, "tasa", 0))
    return min(minimo, saldo + interes + ins)


def due_min(deuda: dict) -> Fraction:
    """`dueMin(d)`: lo que cobra el banco ese mes, hacia arriba a la unidad
    entera de la moneda: ceil(cDue − 0.005). En dólares, a dólares enteros.
    spec:1282 (C4: «₡96,859.45 cuenta como ₡96,860; en dólares, a dólares
    enteros: dueMin»), spec:7205, spec:7204 (₡5,000 → ₡5,084)."""
    if MUTANTE == 7:
        return _fr(_campo(deuda, "minimo"))
    return hacia_arriba(lo_que_cobra(deuda))


def monto_pago_antes(deuda: dict) -> Fraction:
    """El monto (`total`) de un pago antes (spec:8739; P3 en spec:8765;
    P15 y P16 en spec:8767).
    - Tarjeta o préstamo: ceil(d.min − 0.005), en unidades enteras de la
      moneda (C4, spec:1282), con B menor o mayor que el mínimo. Es lo que da
      dueMin(d) cuando B + interés + póliza alcanza el mínimo; con B menor
      que el mínimo, P3 (Wil, «La cuota de la deuda», 21 nov 17:35:17Z) pide
      el mínimo o la cuota y no dueMin(d) recortado a B. En un préstamo,
      d.min trae la póliza adentro. Con ₡46,000.40 el pago es ₡46,001 siempre.
    - Compra a cuotas: la cuota con sus céntimos, cents(d.min) (spec:8767,
      spec:7747), también con B menor que la cuota."""
    if MUTANTE == 12:
        return due_min(deuda)
    B = _fr(_campo(deuda, "saldo"))
    minimo = _fr(_campo(deuda, "minimo"))
    if MUTANTE == 7:
        return minimo
    if tipo_de(deuda) == "cuotas":
        if MUTANTE == 16:
            return hacia_arriba(centimos(minimo))
        return centimos(minimo)
    if MUTANTE == 15 and B < minimo:
        return minimo
    return hacia_arriba(minimo)


def interes_topado(interes, total, ins) -> Fraction:
    """La regla 3 de U2 aplicada al pago antes (spec:8764, P2; tabla de
    spec:1575 a 1583). Disponible = total − póliza.
      - disponible ≤ 0: interés 0 (esa fila se mira primero, spec:1579);
      - interés ≥ disponible: interés = disponible, capital 0 (spec:1582, 1583);
      - si no: el interés como viene.
    Así un pago antes nunca trae interés mayor que total − póliza.
    El disponible va tal cual, con céntimos si la póliza los tiene: no se
    redondea al colón (spec:8768, P17)."""
    interes = _fr(interes)
    if MUTANTE == 11:
        return interes
    disponible = _fr(total) - _fr(ins)
    if disponible <= 0:
        return Fraction(0)
    if interes >= disponible:
        if MUTANTE == 17:
            return mitad_arriba(disponible)
        return disponible
    return interes


def capital_de(pago: dict) -> Fraction:
    """`principalOf(p)`: total − interés − póliza, nunca menos de 0.
    spec:1291 (F1)."""
    c = _fr(pago.get("total")) - _fr(pago.get("interest")) - _fr(pago.get("ins"))
    return max(Fraction(0), c)


# ---------------------------------------------------------------------------
# Punto 1: cuándo sale la hoja
# ---------------------------------------------------------------------------


def pagos_regulares_del_mes(deuda_id, pagos, anio: int, mes: int) -> list:
    """`monthRegular(d, ym)`: los pagos de esa deuda con fecha en ese mes que
    no son «extra». spec:1570 («devuelve solo los pagos de ese mes»),
    k123.md:48."""
    pref = "%04d-%02d-" % (anio, mes)
    salida = []
    for p in pagos or ():
        if p.get("deuda", p.get("debt")) != deuda_id:
            continue
        if p.get("extra"):
            continue
        if str(p.get("fecha", p.get("date", ""))).startswith(pref):
            salida.append(p)
    return salida


def debe_preguntar(deuda: dict, hoy, pagos=(), nueva: bool = True,
                   dia_de_pago=None) -> bool:
    """¿Sale esta deuda en la hoja «¿Ya pagaste alguna de estas este mes?»?
    spec:8732–8736. Las tres cosas, solo para deudas anotadas en esta pasada
    (`nueva`):
      - saldo de más de ₡0;
      - `dueThisMonth(d)` menor que el día de hoy;
      - ningún pago regular (no «extra») anotado este mes.
    Las compras a cuotas cuentan igual; «Faltan de anotar» no cuenta.
    `dia_de_pago` (el día que le pagan a la persona) se recibe y no se usa:
    el punto 1 no lo nombra."""
    if not nueva:
        return False
    if deuda.get("faltan_de_anotar"):
        return False
    if _fr(_campo(deuda, "saldo")) <= 0:
        return False
    h = _fecha(hoy)
    dia = dia_este_mes(deuda, h)
    if MUTANTE == 8:
        if not dia <= h.day:
            return False
    elif not dia < h.day:
        return False
    if pagos_regulares_del_mes(deuda.get("id"), pagos, h.year, h.month):
        return False
    return True


def filas_de_la_hoja(deudas, hoy, pagos=(), ids_al_abrir=()) -> list:
    """Las deudas que salen en la hoja, en el orden de su día (spec:8737).
    Con el mismo día quedan en el orden de la lista (el spec no lo dice:
    ver LEEME, pregunta 7). Devuelve una lista de dicts
    {'id', 'dia', 'fecha', 'marcada': False} (las casillas empiezan sin
    marcar, spec:8737)."""
    h = _fecha(hoy)
    al_abrir = set(ids_al_abrir or ())
    filas = []
    for orden, d in enumerate(deudas):
        nueva = d.get("id") not in al_abrir
        if debe_preguntar(d, h, pagos, nueva=nueva):
            dia = dia_este_mes(d, h)
            filas.append((dia, orden, {
                "id": d.get("id"),
                "dia": dia,
                "fecha": _dt.date(h.year, h.month, dia).isoformat(),
                "marcada": False,
            }))
    filas.sort(key=lambda t: (t[0], t[1]))
    return [f for _, _, f in filas]


# ---------------------------------------------------------------------------
# Punto 3: lo que guarda una casilla marcada
# ---------------------------------------------------------------------------


def saldo_inicio_s0(deuda: dict, total, ins) -> Fraction:
    """S0 = (B + total − ins) ÷ (1 + apr ÷ 1200). spec:8742.
    No se redondea: el spec no lo dice (LEEME, pregunta 4)."""
    B = _fr(_campo(deuda, "saldo"))
    apr = _fr(_campo(deuda, "tasa", 0))
    if MUTANTE == 6:
        return (B + _fr(total)) / (1 + apr / 1200)
    return (B + _fr(total) - _fr(ins)) / (1 + apr / 1200)


def calcular_pago_antes(deuda: dict, hoy, moneda: str = COLONES,
                        dia_de_pago=None) -> dict:
    """La cuenta entera del punto 3 (spec:8738–8743) para una deuda marcada.

    Devuelve un dict:
      'pago'             lo que se guarda (ver pago_antes);
      'S0'               el saldo de inicio de mes de la fórmula (Fraction,
                         sin redondear);
      'capital'          principalOf(pago) (Decimal);
      'saldo_queda'      el saldo de la deuda después de guardar: B
                         («no se toca», spec:8743) (Decimal);
      'saldo_inicio_mes' el saldo de inicio que usa el motor: B + capital
                         (spec:8744, spec:1569) (Decimal).

    No revisa el punto 1: eso es debe_preguntar. `dia_de_pago` no se usa
    (el punto 3 no lo nombra). Una moneda fuera de MONEDAS levanta
    ValueError, también en una compra a cuotas (donde no se usa)."""
    moneda = revisar_moneda(moneda)
    h = _fecha(hoy)
    tipo = tipo_de(deuda)
    B = _fr(_campo(deuda, "saldo"))
    apr = _fr(_campo(deuda, "tasa", 0))

    # monto: ceil(d.min − 0.005); en cuotas cents(d.min). spec:8739, 8765, 8767
    total = monto_pago_antes(deuda)
    # póliza: la de la deuda en un préstamo; si no, 0. spec:8741
    ins = poliza_de(deuda)
    # intereses: 0 en compras a cuotas; si no, estInterest(S0, apr, cur). spec:8742
    S0 = saldo_inicio_s0(deuda, total, ins)
    if tipo == "cuotas":
        interes = Fraction(0)
    elif MUTANTE == 2:
        interes = est_interest(B, apr, moneda)
    else:
        interes = est_interest(S0, apr, moneda)
    if tipo != "cuotas":
        # la cuota que no cubre el interés: regla 3 de U2. spec:8764
        interes = interes_topado(interes, total, ins)
    # fecha: dueThisMonth(d) en este mes. spec:8740
    dia = dia_este_mes(deuda, h)
    fecha = _dt.date(h.year, h.month, dia).isoformat()

    pago = {
        "deuda": deuda.get("id"),
        "fecha": fecha,
        "total": _dec(total),
        "interest": _dec(interes),
        "ins": _dec(ins),
        "antes": 1,
    }
    capital = capital_de(pago)
    if MUTANTE == 1:
        saldo_queda = B - capital
    else:
        saldo_queda = B  # «saldo: no se toca. d.balance sigue en B.» spec:8743
    return {
        "pago": pago,
        "S0": S0,
        "capital": _dec(capital),
        "saldo_queda": _dec(saldo_queda),
        "saldo_inicio_mes": _dec(B + capital),
    }


def pago_antes(deuda: dict, hoy, moneda: str = COLONES,
               dia_de_pago=None) -> dict:
    """Lo que guarda una casilla marcada (spec:8738–8742): un pago regular de
    este mes a esa deuda, sin «extra», con:
      'deuda'    el id de la deuda;
      'fecha'    «AAAA-MM-DD», el día de la deuda en este mes (dueThisMonth);
      'total'    ceil(d.min − 0.005) en tarjeta o préstamo; cents(d.min) en
                 compra a cuotas (spec:8739, 8765, 8767) (Decimal);
      'interest' 0 en compras a cuotas; si no, estInterest(S0, d.apr, moneda),
                 sin pasar de total − ins (spec:8742, 8764, 8768);
      'ins'      la póliza en un préstamo; si no, 0;
      'antes'    1."""
    return calcular_pago_antes(deuda, hoy, moneda, dia_de_pago)["pago"]


def guardar_casillas(deudas, marcadas, hoy, moneda: str = COLONES) -> list:
    """Lo que guarda «Guardar»: un pago antes por cada casilla marcada, en el
    orden de `deudas`. Sin marcadas (o cerrar la hoja, o atrás) no guarda nada
    (spec:8737: «Cerrar la hoja o tocar atrás vale como “ninguna”»).
    Una moneda fuera de MONEDAS levanta ValueError aunque no haya marcadas."""
    moneda = revisar_moneda(moneda)
    marc = set(marcadas or ())
    return [pago_antes(d, hoy, moneda) for d in deudas if d.get("id") in marc]


# ---------------------------------------------------------------------------
# Puntos 4 y 5: saldo de inicio, deshacer, logros
# ---------------------------------------------------------------------------


def saldo_inicio_mes(saldo_hoy, pagos_regulares_mes) -> Decimal:
    """El saldo de inicio de mes con que cuenta el motor: saldo de hoy + el
    capital de los pagos regulares de este mes (spec:8744: «con el saldo de
    inicio = B + el capital del pago»; spec:1569). Un pago antes cuenta como
    cualquier otro pago regular."""
    s = _fr(saldo_hoy)
    for p in pagos_regulares_mes or ():
        s += capital_de(p)
    return _dec(s)


def deshacer(saldo_actual, pago: dict) -> Decimal:
    """El saldo después de borrar un pago del historial («Deshacer» o
    quitarlo). Un pago con antes: 1 no sube el saldo, porque nunca bajó
    (spec:8748). Cualquier otro devuelve principalOf(pago), exacto
    (spec:1602, U2 regla 9)."""
    s = _fr(saldo_actual)
    if pago.get("antes") == 1 and MUTANTE != 5:
        return _dec(s)
    return _dec(s + capital_de(pago))


def da_logros(pago: dict) -> bool:
    """Un pago antes no da logros, ni el aviso de las horas, ni «Logro nuevo»
    (spec:8746–8747). Para los demás el spec de este punto no dice nada: se
    devuelve True como «sigue como hoy»."""
    return pago.get("antes") != 1


def da_aviso_horas(pago: dict) -> bool:
    """Un pago antes no saca el aviso de las horas (spec:8746, spec:8766)."""
    return pago.get("antes") != 1


def capital_en_horas(pago: dict) -> Decimal:
    """El capital que cuentan las horas: principalOf(pago), también en un pago
    antes (spec:8766, P12; spec:8750: «en el historial, el CSV y las horas
    cuenta como un pago más»). Cómo se pasan a horas no es de este punto."""
    if MUTANTE == 14 and pago.get("antes") == 1:
        return _dec(Fraction(0))
    return _dec(capital_de(pago))


# ---------------------------------------------------------------------------
# Punto 5: el respaldo y un archivo
# ---------------------------------------------------------------------------


def inicio_del_plan(hoy, start_at=None, pagos=()) -> _dt.date:
    """El inicio del plan de 6bu.18 (spec:7480–7484):
      - con `S.startAt` válida (AAAA-MM-DD y no futura): el día 1 de su mes;
      - sin ella: el día 1 del mes del pago más viejo, nunca antes del día 1
        del mes de hace 12 meses; sin pagos, el día 1 del mes de hoy."""
    h = _fecha(hoy)
    sa = _fecha_iso_estricta(start_at) if start_at is not None else None
    if sa is not None and sa <= h:
        return _dt.date(sa.year, sa.month, 1)
    fechas = []
    for p in pagos or ():
        f = _fecha_iso_estricta(p.get("fecha", p.get("date")))
        if f is not None:
            fechas.append(f)
    if not fechas:
        return _dt.date(h.year, h.month, 1)
    vieja = min(fechas)
    a, m = h.year, h.month - 12
    while m < 1:
        m += 12
        a -= 1
    piso = _dt.date(a, m, 1)
    return max(_dt.date(vieja.year, vieja.month, 1), piso)


def acepta_pago_antes(pago: dict, hoy, start_at=None, pagos=(), deudas=None,
                      lectura: str = "inicio", exigir_dia: bool = False):
    """¿El respaldo (okShared) o un archivo (okFile) aceptan este pago?
    spec:8750: «lo aceptan con antes: 1 y con la fecha del punto 3. Todo lo
    demás se rechaza como hoy». La fecha del punto 3 (spec:8740): el día de la
    deuda en su mes; «puede tener fecha anterior a S.startAt, pero no de otro
    mes».

    Devuelve (True|False|None, motivo):
      None  el pago no trae la clave 'antes': lo decide la regla de hoy, que
            este modelo no cubre.
      False 'antes' no es exactamente el número 1; o es «extra» o «pre»; o la
            fecha no es AAAA-MM-DD real; o cae fuera del mes permitido; o
            (con exigir_dia) el día no es el de la deuda.
      True  lo demás.

    `lectura` dice cuál es «otro mes»:
      'inicio' (la decidida, spec:8763, P1): no antes del mes del inicio de
               6bu.18 (el de S.startAt; sin ella, el de inicio_del_plan) y
               antes de hoy.
      'mes_de_hoy' y 'mes_de_start_at': las dos lecturas que spec:8763
               descarta; quedan solo para comparar.
    `exigir_dia`: además, el día tiene que ser min(d.due, días del mes) de su
    deuda (si la deuda está en `deudas`). spec:8763 dice que no se exige: por
    eso el valor por defecto es False."""
    if "antes" not in pago:
        return None, "sin antes: regla de hoy"
    v = pago.get("antes")
    if isinstance(v, bool) or not isinstance(v, int) or v != 1:
        return False, "antes no es 1"
    if pago.get("extra"):
        return False, "un pago antes es regular, no extra"
    if pago.get("pre"):
        return False, "antes y pre a la vez"
    f = _fecha_iso_estricta(pago.get("fecha", pago.get("date")))
    if f is None:
        return False, "fecha no es AAAA-MM-DD real"
    h = _fecha(hoy)
    ini = inicio_del_plan(h, start_at, pagos)
    mes_f = (f.year, f.month)
    if MUTANTE == 13:
        exigir_dia = True
    if MUTANTE == 3:
        pass
    elif lectura == "inicio":
        if mes_f < (ini.year, ini.month):
            return False, "fecha de un mes anterior al inicio del plan"
        if not f < h:
            return False, "fecha de hoy o futura"
    elif lectura == "mes_de_hoy":
        if mes_f != (h.year, h.month):
            return False, "fecha de otro mes que hoy"
    elif lectura == "mes_de_start_at":
        if mes_f != (ini.year, ini.month):
            return False, "fecha de otro mes que S.startAt"
    else:
        raise ValueError("lectura desconocida: %r" % (lectura,))
    if exigir_dia and deudas:
        did = pago.get("deuda", pago.get("debt"))
        for d in deudas:
            if d.get("id") == did:
                if f.day != dia_en_mes(_campo(d, "dia"), f.year, f.month):
                    return False, "el día no es el de la deuda"
                break
    return True, "ok"


def acepta_archivo(pagos, hoy, start_at=None, deudas=None, **kw) -> bool:
    """Un archivo o un respaldo se rechaza entero si un pago antes no pasa
    (como hoy: okShared y okFile rechazan el paquete). Los pagos sin 'antes'
    no los juzga este modelo."""
    for p in pagos or ():
        ok, _ = acepta_pago_antes(p, hoy, start_at, pagos, deudas, **kw)
        if ok is False:
            return False
    return True


# ---------------------------------------------------------------------------
# Punto 4: la deuda que recibe lo de más queda a medias
# ---------------------------------------------------------------------------


def parte_mes1(deudas, pagos_mes=(), presupuesto=0, camino: str = "bola"):
    """Modelo chico del mes 1 del motor, solo para ver qué fila queda pagada y
    cuál a medias después de un pago antes (spec:8744). No es el motor: cubre
    el caso en que lo de más va a una sola deuda que no termina este mes.

    - Saldo de inicio: B + capital de los pagos regulares del mes
      (spec:8744, spec:1219 P6).
    - Interés del mes: cents(inicio × tasa ÷ 1200), o el ya anotado si es
      mayor (spec:7220, 8e.5). Compras a cuotas: 0.
    - c (lo que cobra el banco): póliza + lo menor entre (saldo + interés) y
      (mínimo − póliza) (spec:1289); en cuotas, lo menor entre cents(cuota) y
      el saldo (spec:7747).
    - Lo de más: presupuesto − Σ c, a una sola deuda (no cuotas, no
      «Faltan de anotar»): bola de nieve = el saldo menor después del mínimo;
      avalancha = la tasa mayor, con empate el saldo menor; con empate, la
      primera de la lista (spec:1288).
    - Parte que se muestra (spec:8593): ninguna menor que c hacia arriba al
      colón; el colón que falta sale de la que recibe lo de más; el total es
      el pago del mes al colón.

    Devuelve una lista de dicts por deuda: id, inicio, interes, c, parte
    (Fraction, al céntimo), recibe_extra, parte_mostrada (Fraction o None si
    el caso está fuera de este modelo)."""
    filas = []
    for d in deudas:
        did = d.get("id")
        B = _fr(_campo(d, "saldo"))
        apr = _fr(_campo(d, "tasa", 0))
        tipo = tipo_de(d)
        regs = [p for p in (pagos_mes or ())
                if p.get("deuda", p.get("debt")) == did and not p.get("extra")]
        inicio = B + sum((capital_de(p) for p in regs), Fraction(0))
        anotado = sum((_fr(p.get("interest")) for p in regs), Fraction(0))
        if tipo == "cuotas":
            interes = Fraction(0)
            ins = Fraction(0)
            debe = inicio
            c = min(centimos(_fr(_campo(d, "minimo"))), debe)
        else:
            interes = max(interes_mes_motor(inicio, apr), anotado)
            ins = poliza_de(d)
            debe = inicio + interes
            c = ins + min(debe, _fr(_campo(d, "minimo")) - ins)
        filas.append({
            "id": did, "tipo": tipo, "apr": apr, "inicio": inicio,
            "interes": interes, "c": c, "parte": c,
            "resto": debe - (c - ins), "recibe_extra": False,
            "faltan_de_anotar": bool(d.get("faltan_de_anotar")),
        })
    presupuesto = _fr(presupuesto)
    extra = presupuesto - sum((f["c"] for f in filas), Fraction(0))
    candidatas = [f for f in filas
                  if f["tipo"] != "cuotas" and not f["faltan_de_anotar"]
                  and f["resto"] > 0]
    fuera = False
    if extra > 0 and candidatas:
        if camino == "bola":
            meta = min(candidatas, key=lambda f: f["resto"])
        else:
            meta = max(candidatas, key=lambda f: (f["apr"], -f["resto"]))
        if extra >= meta["resto"]:
            fuera = True  # termina y pasa lo que sobra: fuera del modelo
        meta["parte"] = meta["c"] + min(extra, meta["resto"])
        meta["recibe_extra"] = True
    for f in filas:
        f["parte"] = centimos(f["parte"])
    if fuera:
        for f in filas:
            f["parte_mostrada"] = None
        return filas
    total_colon = mitad_arriba(presupuesto)
    metas = [f for f in filas if f["recibe_extra"]]
    otras = [f for f in filas if not f["recibe_extra"]]
    for f in otras:
        f["parte_mostrada"] = hacia_arriba(f["c"])
    if metas:
        metas[0]["parte_mostrada"] = total_colon - sum(
            (f["parte_mostrada"] for f in otras), Fraction(0))
    return filas


def faltan_fila(parte_mostrada, pagado, c, falta_para_terminar=None) -> Fraction:
    """Lo que falta de una fila del mes (spec:8594, 6bh.3 pago a medias):
    máx(0, parte − lo pagado al colón, c − lo pagado hacia arriba, y si la
    deuda termina este mes: lo que falta para terminarla hacia arriba).
    La fila sale pagada con ₡0.50 o menos (spec:8719)."""
    pagado = _fr(pagado)
    opciones = [Fraction(0),
                _fr(parte_mostrada) - mitad_arriba(pagado),
                hacia_arriba(_fr(c) - pagado)]
    if falta_para_terminar is not None:
        opciones.append(hacia_arriba(_fr(falta_para_terminar) - pagado))
    return max(opciones)


def fila_pagada(faltan) -> bool:
    """Pagada si faltan ₡0.50 o menos (spec:8719)."""
    return _fr(faltan) <= Fraction(1, 2)


# ===========================================================================
# Autoprueba
# ===========================================================================

HOY = "2026-11-20"  # el plan se arma el 20 de noviembre de 2026 (k123.md, caso de Revisión)


def _D(s):
    return Decimal(s)


def _casos():
    """Cada caso: (nombre, renglón del spec, valor calculado, valor esperado).
    Los esperados se calcularon a mano desde el spec; la cuenta va en el
    comentario de cada bloque."""
    C = []

    def chk(nombre, renglon, obtenido, esperado):
        C.append((nombre, renglon, obtenido, esperado))

    # --- 1. Caso de Revisión (spec:8728, k123.md:73) -----------------------
    # Tarjeta B ₡440,000, mínimo ₡46,000, 36 % (3 % al mes), vence el 5, hoy 20 nov 2026.
    # dueMin: interés del mes 440,000 × 0.03 = 13,200; se debe 453,200 > 46,000 → 46,000.
    # S0 = (440,000 + 46,000 − 0) ÷ 1.03 = 471,844.660…
    # interés = 471,844.660… × 0.03 = 14,155.339… → al colón 14,155.
    # capital = 46,000 − 14,155 = 31,845; inicio de mes 440,000 + 31,845 = 471,845.
    # El saldo queda en 440,000 (spec:8743), no en 407,200 (el error, spec:8728).
    rev = {"id": "tarjeta", "tipo": "tarjeta", "saldo": "440000", "tasa": "36",
           "minimo": "46000", "dia": 5}
    r = calcular_pago_antes(rev, HOY)
    chk("revision: sale en la hoja", "8732-8736", debe_preguntar(rev, HOY), True)
    chk("revision: fecha", "8740", r["pago"]["fecha"], "2026-11-05")
    chk("revision: total", "8739", r["pago"]["total"], _D("46000"))
    chk("revision: interest", "8742", r["pago"]["interest"], _D("14155"))
    chk("revision: ins", "8741", r["pago"]["ins"], _D("0"))
    chk("revision: antes", "8738", r["pago"]["antes"], 1)
    chk("revision: sin extra", "8738", "extra" in r["pago"], False)
    chk("revision: saldo queda en 440,000", "8743", r["saldo_queda"], _D("440000"))
    chk("revision: capital", "1291", r["capital"], _D("31845"))
    chk("revision: inicio de mes", "8744", r["saldo_inicio_mes"], _D("471845"))
    chk("revision: S0 menos capital da B (±₡0.50)", "8742",
        abs(r["S0"] - 31845 - 440000) <= Fraction(1, 2), True)
    chk("revision: no da logros", "8746", da_logros(r["pago"]), False)

    # --- 2. Tarjeta con mínimo con céntimos (spec:1282 C4, spec:7205) -------
    # B ₡1,250,000, mínimo ₡62,500.40, 30 % (2.5 % al mes), vence el 15.
    # dueMin = ceil(62,500.40 − 0.005) = 62,501.
    # S0 = (1,250,000 + 62,501) ÷ 1.025 = 1,280,488.780…
    # interés = 1,280,488.780… × 0.025 = 32,012.195… → 32,012.
    # capital = 62,501 − 32,012 = 30,489; inicio 1,280,489.
    t2 = {"id": "visa", "tipo": "tarjeta", "saldo": "1250000", "tasa": "30",
          "minimo": "62500.40", "dia": 15}
    r = calcular_pago_antes(t2, HOY)
    chk("tarjeta: fecha", "8740", r["pago"]["fecha"], "2026-11-15")
    chk("tarjeta: total hacia arriba", "8739/1282", r["pago"]["total"], _D("62501"))
    chk("tarjeta: interest", "8742", r["pago"]["interest"], _D("32012"))
    chk("tarjeta: saldo no se toca", "8743", r["saldo_queda"], _D("1250000"))
    chk("tarjeta: inicio de mes", "8744", r["saldo_inicio_mes"], _D("1280489"))

    # --- 3. Préstamo con póliza (spec:8741, spec:8742) ---------------------
    # B ₡5,000,000, cuota ₡135,000 (con la póliza adentro), póliza ₡12,500, 18 % (1.5 % al mes), vence el 10.
    # dueMin: 5,000,000 + 75,000 + 12,500 > 135,000 → 135,000.
    # S0 = (5,000,000 + 135,000 − 12,500) ÷ 1.015 = 5,122,500 ÷ 1.015 = 5,046,798.029…
    # interés = 5,046,798.029… × 0.015 = 75,701.970… → 75,702.
    # capital = 135,000 − 75,702 − 12,500 = 46,798; inicio 5,046,798.
    pr = {"id": "carro", "tipo": "prestamo", "saldo": "5000000", "tasa": "18",
          "minimo": "135000", "poliza": "12500", "dia": 10}
    r = calcular_pago_antes(pr, HOY)
    chk("prestamo: fecha", "8740", r["pago"]["fecha"], "2026-11-10")
    chk("prestamo: total", "8739", r["pago"]["total"], _D("135000"))
    chk("prestamo: ins", "8741", r["pago"]["ins"], _D("12500"))
    chk("prestamo: interest", "8742", r["pago"]["interest"], _D("75702"))
    chk("prestamo: capital", "1291", r["capital"], _D("46798"))
    chk("prestamo: saldo no se toca", "8743", r["saldo_queda"], _D("5000000"))

    # --- 4. Compra a cuotas (spec:8742: intereses 0; spec:8736: cuentan igual) ----
    # Cuota ₡40,000, faltan 6 → saldo ₡240,000, vence el 5.
    # total = ceil(min(40,000, 240,000) − 0.005) = 40,000; interés 0; póliza 0.
    # capital 40,000; inicio 280,000.
    cu = {"id": "cel", "tipo": "cuotas", "saldo": "240000", "tasa": "0",
          "minimo": "40000", "dia": 5}
    r = calcular_pago_antes(cu, HOY)
    chk("cuotas: sale en la hoja", "8736", debe_preguntar(cu, HOY), True)
    chk("cuotas: total", "8739", r["pago"]["total"], _D("40000"))
    chk("cuotas: interest 0", "8742", r["pago"]["interest"], _D("0"))
    chk("cuotas: ins 0", "8741", r["pago"]["ins"], _D("0"))
    chk("cuotas: saldo no se toca", "8743", r["saldo_queda"], _D("240000"))
    chk("cuotas: inicio de mes", "8744", r["saldo_inicio_mes"], _D("280000"))
    # Cuota con céntimos: ₡33,333.33 × 3 = ₡99,999.99, vence el 1.
    # total = la cuota con sus céntimos, cents(33,333.33) = 33,333.33 (spec:8767, spec:7747).
    # capital 33,333.33; inicio 99,999.99 + 33,333.33 = 133,333.32.
    cu2 = {"id": "tele", "tipo": "cuotas", "saldo": "99999.99", "tasa": "0",
           "minimo": "33333.33", "dia": 1}
    r = calcular_pago_antes(cu2, HOY)
    chk("cuotas céntimos: total = cents(d.min)", "8767", r["pago"]["total"], _D("33333.33"))
    chk("cuotas céntimos: interest 0", "8742", r["pago"]["interest"], _D("0"))
    chk("cuotas céntimos: inicio de mes", "8744/8767", r["saldo_inicio_mes"], _D("133333.32"))

    # --- 5. Dólares con céntimos (spec:1568: al céntimo; spec:1282: dueMin a dólares enteros) ----
    # Tarjeta $2,450.75, mínimo $73.52, 24 % (2 % al mes), vence el 3.
    # dueMin = ceil(73.52 − 0.005) = 74.
    # S0 = (2,450.75 + 74) ÷ 1.02 = 2,524.75 ÷ 1.02 = 2,475.245098…
    # interés = 2,475.245098… × 0.02 = 49.504901… → al céntimo 49.50.
    # capital = 74 − 49.50 = 24.50; inicio 2,475.25.
    us = {"id": "usd", "tipo": "tarjeta", "saldo": "2450.75", "tasa": "24",
          "minimo": "73.52", "dia": 3}
    r = calcular_pago_antes(us, HOY, moneda="$")
    chk("dolares: fecha", "8740", r["pago"]["fecha"], "2026-11-03")
    chk("dolares: total a dólares enteros", "8739/1282", r["pago"]["total"], _D("74"))
    chk("dolares: interest al céntimo", "8742/1568", r["pago"]["interest"], _D("49.50"))
    chk("dolares: capital", "1291", r["capital"], _D("24.50"))
    chk("dolares: saldo no se toca", "8743", r["saldo_queda"], _D("2450.75"))
    chk("dolares: inicio de mes", "8744", r["saldo_inicio_mes"], _D("2475.25"))
    # Préstamo en dólares con póliza con céntimos: $18,000, cuota $455.37, póliza $12.85, 9.5 %, vence el 12.
    # dueMin = ceil(455.37 − 0.005) = 456.
    # S0 = (18,000 + 456 − 12.85) ÷ (1 + 9.5/1200) = 18,443.15 × 1200 ÷ 1209.5 = 18,298.288548…
    # interés = 18,298.288548… × 9.5 ÷ 1200 = 144.861451… → 144.86.
    # capital = 456 − 144.86 − 12.85 = 298.29; inicio 18,298.29.
    up = {"id": "usdp", "tipo": "prestamo", "saldo": "18000", "tasa": "9.5",
          "minimo": "455.37", "poliza": "12.85", "dia": 12}
    r = calcular_pago_antes(up, HOY, moneda="$")
    chk("dolares prestamo: total", "8739", r["pago"]["total"], _D("456"))
    chk("dolares prestamo: ins", "8741", r["pago"]["ins"], _D("12.85"))
    chk("dolares prestamo: interest", "8742", r["pago"]["interest"], _D("144.86"))
    chk("dolares prestamo: capital", "1291", r["capital"], _D("298.29"))

    # --- 6. «No la sé» en colones: d.apr guardada 36.48 (spec:1596) --------
    # B ₡300,000, mínimo ₡15,000, vence el 1. Tasa al mes 0.0304.
    # S0 = 315,000 ÷ 1.0304 = 305,706.521…; interés = 9,293.478… → 9,293.
    nl = {"id": "nolase", "tipo": "tarjeta", "saldo": "300000", "tasa": "36.48",
          "minimo": "15000", "dia": 1}
    r = calcular_pago_antes(nl, HOY)
    chk("no la sé: interest", "8742/1596", r["pago"]["interest"], _D("9293"))
    chk("no la sé: inicio de mes", "8744", r["saldo_inicio_mes"], _D("305707"))

    # --- 7. Empate de medio colón (spec:1657: ₡123,450 al 12 % → 1235, mitades arriba) ----
    # B ₡114,684.50, mínimo ₡10,000, 12 % (1 % al mes), vence el 1.
    # S0 = (114,684.50 + 10,000) ÷ 1.01 = 123,450 exacto; interés = 1,234.5 → 1,235 (no 1,234).
    em = {"id": "empate", "tipo": "tarjeta", "saldo": "114684.50", "tasa": "12",
          "minimo": "10000", "dia": 1}
    r = calcular_pago_antes(em, HOY)
    chk("empate: S0 exacto", "8742", r["S0"], Fraction(123450))
    chk("empate: interest mitad arriba", "1568/1657", r["pago"]["interest"], _D("1235"))
    chk("empate: inicio de mes", "8744", r["saldo_inicio_mes"], _D("123449.50"))

    # --- 8. Los bordes que decidió el punto 9 (spec:8764 P2, 8765 P3, 8767 P15 y P16, 8768 P17) ----
    # 8a. La cuota no cubre el interés (P2, regla 3 de U2: spec:8764, tabla spec:1575 a 1583).
    # B ₡1,000,000, mínimo ₡20,000, 36 %, vence el 2. total 20,000 (B ≥ mínimo: dueMin).
    # S0 = 1,020,000 ÷ 1.03 = 990,291.262…; interés del punto 3 29,708.737… → 29,709.
    # Disponible = 20,000 − 0 = 20,000; 29,709 ≥ 20,000 → interest = 20,000, capital 0.
    # Inicio de mes = B = 1,000,000 (spec:8764: «queda en B»).
    n2 = {"id": "n2", "tipo": "tarjeta", "saldo": "1000000", "tasa": "36",
          "minimo": "20000", "dia": 2}
    r = calcular_pago_antes(n2, HOY)
    chk("cuota menor que el interés: interest = disponible", "8764", r["pago"]["interest"], _D("20000"))
    chk("cuota menor que el interés: capital 0", "8764", r["capital"], _D("0"))
    chk("cuota menor que el interés: inicio = B", "8764", r["saldo_inicio_mes"], _D("1000000"))
    chk("cuota menor que el interés: interest ≤ total − ins", "8764",
        r["pago"]["interest"] <= r["pago"]["total"] - r["pago"]["ins"], True)
    # Préstamo: B ₡3,000,000, cuota ₡50,000 con póliza ₡10,000, 36 %, vence el 2.
    # S0 = (3,000,000 + 50,000 − 10,000) ÷ 1.03 = 2,951,456.310…; interés 88,543.689… → 88,544.
    # Disponible = 50,000 − 10,000 = 40,000 → interest 40,000; capital 0; inicio 3,000,000.
    n2p = {"id": "n2p", "tipo": "prestamo", "saldo": "3000000", "tasa": "36",
           "minimo": "50000", "poliza": "10000", "dia": 2}
    r = calcular_pago_antes(n2p, HOY)
    chk("préstamo, cuota menor que el interés: interest = disponible", "8764",
        (r["pago"]["total"], r["pago"]["ins"], r["pago"]["interest"]),
        (_D("50000"), _D("10000"), _D("40000")))
    chk("préstamo, cuota menor que el interés: capital 0, inicio = B", "8764",
        (r["capital"], r["saldo_inicio_mes"]), (_D("0"), _D("3000000")))
    # 8b. Saldo menor que el mínimo (P3, Wil «La cuota de la deuda», spec:8739 y spec:8765).
    # B ₡10,000, mínimo ₡46,000, 36 %, vence el 5. B < d.min → total = d.min = 46,000.
    # S0 = (10,000 + 46,000) ÷ 1.03 = 54,368.932… (spec:8765: «S0 = ₡54,369»).
    # interés = 54,368.932… × 0.03 = 1,631.067… → 1,631; capital 44,369; inicio 54,369.
    # El saldo sigue en 10,000. La otra opción (₡10,300, S0 ₡19,709) «no va».
    ch = {"id": "chica", "tipo": "tarjeta", "saldo": "10000", "tasa": "36",
          "minimo": "46000", "dia": 5}
    r = calcular_pago_antes(ch, HOY)
    chk("saldo menor que el mínimo: total = d.min", "8739/8765", r["pago"]["total"], _D("46000"))
    chk("saldo menor que el mínimo: S0 al colón 54,369", "8765", mitad_arriba(r["S0"]), Fraction(54369))
    chk("saldo menor que el mínimo: interest", "8742/8765", r["pago"]["interest"], _D("1631"))
    chk("saldo menor que el mínimo: inicio de mes", "8744", r["saldo_inicio_mes"], _D("54369"))
    chk("saldo menor que el mínimo: saldo queda", "8743/8765", r["saldo_queda"], _D("10000"))
    # 8c. Mínimo con céntimos (P15 y P16, spec:8767): B ₡20,000, mínimo ₡46,000.40, 36 %, vence el 5.
    # total = ceil(46,000.40 − 0.005) = 46,001, con B menor o mayor que el mínimo.
    # S0 = (20,000 + 46,001) ÷ 1.03 = 64,078.640…; interés 1,922.359… → 1,922.
    # capital = 46,001 − 1,922 = 44,079; inicio 64,079.
    chc = {"id": "chicac", "tipo": "tarjeta", "saldo": "20000", "tasa": "36",
           "minimo": "46000.40", "dia": 5}
    r = calcular_pago_antes(chc, HOY)
    chk("mínimo con céntimos, B menor: total 46,001", "8767", r["pago"]["total"], _D("46001"))
    chk("mínimo con céntimos, B menor: interest, capital, inicio", "8742/8767",
        (r["pago"]["interest"], r["capital"], r["saldo_inicio_mes"]),
        (_D("1922"), _D("44079"), _D("64079")))
    # La misma deuda con B ₡500,000 (mayor que el mínimo): también 46,001 («siempre», spec:8767).
    chk("mínimo con céntimos, B mayor: total 46,001", "8767",
        pago_antes(dict(chc, saldo="500000"), HOY)["total"], _D("46001"))
    # 8d. Préstamo con B menor que la cuota: B ₡100,000, cuota ₡135,000 (póliza ₡12,500 adentro), 18 %.
    # total = 135,000 (spec:8765: «en un préstamo con la póliza adentro»).
    # S0 = (100,000 + 135,000 − 12,500) ÷ 1.015 = 219,211.822…; interés 3,288.177… → 3,288.
    # capital = 135,000 − 3,288 − 12,500 = 119,212; inicio 219,212.
    prc = dict(pr, id="carro2", saldo="100000")
    r = calcular_pago_antes(prc, HOY)
    chk("préstamo con B menor que la cuota: total, ins, interest", "8765",
        (r["pago"]["total"], r["pago"]["ins"], r["pago"]["interest"]),
        (_D("135000"), _D("12500"), _D("3288")))
    chk("préstamo con B menor que la cuota: inicio de mes", "8744", r["saldo_inicio_mes"], _D("219212"))
    # 8e. Compra a cuotas con B menor que la cuota: B ₡30,000, cuota ₡40,000.
    # total = la cuota = 40,000 (spec:8765); interés 0; capital 40,000; inicio 70,000.
    cuc = dict(cu, id="cel2", saldo="30000")
    r = calcular_pago_antes(cuc, HOY)
    chk("cuotas con B menor que la cuota: total = la cuota", "8765/8767",
        (r["pago"]["total"], r["pago"]["interest"], r["saldo_inicio_mes"]),
        (_D("40000"), _D("0"), _D("70000")))
    # 8f. Compra a cuotas con B menor que la cuota y cuota con céntimos: B ₡20,000, cuota ₡33,333.33.
    # total = cents(33,333.33) = 33,333.33 (spec:8767), no 20,000 ni 33,334; inicio 53,333.33.
    cuf = dict(cu2, id="tele2", saldo="20000")
    r = calcular_pago_antes(cuf, HOY)
    chk("cuotas con B menor y céntimos: total = cents(d.min)", "8767",
        (r["pago"]["total"], r["saldo_inicio_mes"]), (_D("33333.33"), _D("53333.33")))
    # 8g. Póliza con céntimos y P2 (P17, spec:8768). Préstamo B ₡3,000,000, cuota ₡50,000,
    # póliza ₡10,517.33, 36 %, vence el 2. total = 50,000; disponible = 50,000 − 10,517.33 = 39,482.67.
    # S0 = (3,000,000 + 50,000 − 10,517.33) ÷ 1.03 = 2,950,954.048…; interés 88,528.621… → 88,529.
    # 88,529 ≥ 39,482.67 → interest = 39,482.67 tal cual (no 39,483); capital 0; inicio 3,000,000.
    p17 = {"id": "p17", "tipo": "prestamo", "saldo": "3000000", "tasa": "36",
           "minimo": "50000", "poliza": "10517.33", "dia": 2}
    r = calcular_pago_antes(p17, HOY)
    chk("póliza con céntimos y P2: interest = total − ins con céntimos", "8768",
        (r["pago"]["total"], r["pago"]["ins"], r["pago"]["interest"]),
        (_D("50000"), _D("10517.33"), _D("39482.67")))
    chk("póliza con céntimos y P2: capital 0, inicio = B", "8764/8768",
        (r["capital"], r["saldo_inicio_mes"]), (_D("0"), _D("3000000")))

    # --- 9. Punto 1: cuándo sale (spec:8732–8736) ---------------------------
    chk("sale: vence el 20, hoy 20 → no", "8734",
        debe_preguntar(dict(rev, dia=20), HOY), False)
    chk("sale: vence el 25 → no", "8734", debe_preguntar(dict(rev, dia=25), HOY), False)
    chk("sale: vence el 19 → sí", "8734", debe_preguntar(dict(rev, dia=19), HOY), True)
    chk("sale: saldo 0 → no", "8733", debe_preguntar(dict(rev, saldo="0"), HOY), False)
    chk("sale: con pago regular este mes → no", "8735",
        debe_preguntar(rev, HOY, [{"deuda": "tarjeta", "fecha": "2026-11-03",
                                   "total": "46000"}]), False)
    chk("sale: con solo un pago extra este mes → sí", "8735",
        debe_preguntar(rev, HOY, [{"deuda": "tarjeta", "fecha": "2026-11-03",
                                   "total": "5000", "extra": 1}]), True)
    chk("sale: pago regular del mes pasado → sí", "8735",
        debe_preguntar(rev, HOY, [{"deuda": "tarjeta", "fecha": "2026-10-05",
                                   "total": "46000"}]), True)
    chk("sale: «Faltan de anotar» → no", "8736",
        debe_preguntar(dict(rev, faltan_de_anotar=True), HOY), False)
    chk("sale: deuda que ya estaba al abrir → no", "8732",
        debe_preguntar(rev, HOY, nueva=False), False)
    chk("sale: vence el 31, hoy 30 nov (dice 30) → no", "8734/8086",
        debe_preguntar(dict(rev, dia=31), "2026-11-30"), False)
    chk("sale: vence el 30, hoy 31 dic → sí, fecha 30", "8734/8740",
        (debe_preguntar(dict(rev, dia=30), "2026-12-31"),
         pago_antes(dict(rev, dia=30), "2026-12-31")["fecha"]),
        (True, "2026-12-30"))
    # Orden de las filas por su día (spec:8737); la vieja no sale.
    ds = [dict(pr, id="p10"), dict(t2, id="v15"), dict(rev, id="t5"),
          dict(rev, id="vieja", dia=1), dict(rev, id="fda", faltan_de_anotar=True)]
    filas = filas_de_la_hoja(ds, HOY, [], ids_al_abrir=["vieja"])
    chk("hoja: orden por día", "8737", [f["id"] for f in filas], ["t5", "p10", "v15"])
    chk("hoja: casillas sin marcar", "8737", [f["marcada"] for f in filas], [False] * 3)
    chk("hoja: cerrar = ninguna", "8737", guardar_casillas(ds, [], HOY), [])

    # --- 10. La deuda que recibe lo de más queda a medias (spec:8744; k123.md:78) ----
    # Una sola deuda, la de Revisión, con pago al mes ₡80,000 (mínimo 46,000 + 34,000 de más).
    # Inicio 471,845; interés del mes = máx(cents(471,845 × 0.03), 14,155) = 14,155.35.
    # c = 46,000; lo de más 34,000 → a ella; parte 80,000; pagado 46,000 → faltan 34,000.
    p_rev = pago_antes(rev, HOY)
    f1 = parte_mes1([rev], [p_rev], "80000", "bola")[0]
    chk("lo de más: inicio", "8744", f1["inicio"], Fraction(471845))
    chk("lo de más: interés del mes del motor", "7220", f1["interes"], Fraction("14155.35"))
    chk("lo de más: parte que se muestra", "8593", f1["parte_mostrada"], Fraction(80000))
    fa = faltan_fila(f1["parte_mostrada"], p_rev["total"], f1["c"])
    chk("lo de más: faltan 34,000", "8744/8594", fa, Fraction(34000))
    chk("lo de más: queda a medias", "8744", fila_pagada(fa), False)
    # Dos deudas marcadas: la tarjeta (recibe lo de más) y un préstamo ₡2,000,000, cuota ₡60,000, 15 %, vence el 10.
    # Préstamo: S0 = 2,060,000 ÷ 1.0125 = 2,034,567.901…; interés 25,432.098… → 25,432; capital 34,568.
    # Pago al mes ₡130,000: mínimos 106,000, lo de más 24,000 → a la tarjeta (saldo después del mínimo
    # 440,000.35 < 2,000,000.10). Partes 70,000 y 60,000. Tarjeta faltan 24,000; préstamo pagado.
    pb = {"id": "banco", "tipo": "prestamo", "saldo": "2000000", "tasa": "15",
          "minimo": "60000", "poliza": "0", "dia": 10}
    p_pb = pago_antes(pb, HOY)
    chk("dos deudas: préstamo interest", "8742", p_pb["interest"], _D("25432"))
    for camino in ("bola", "avalancha"):
        fs = {f["id"]: f for f in parte_mes1([rev, pb], [p_rev, p_pb], "130000", camino)}
        ft, fb = fs["tarjeta"], fs["banco"]
        chk("dos deudas (%s): la tarjeta recibe lo de más" % camino, "1288",
            (ft["recibe_extra"], fb["recibe_extra"]), (True, False))
        chk("dos deudas (%s): partes 70,000 y 60,000" % camino, "8593",
            (ft["parte_mostrada"], fb["parte_mostrada"]), (Fraction(70000), Fraction(60000)))
        fat = faltan_fila(ft["parte_mostrada"], p_rev["total"], ft["c"])
        fab = faltan_fila(fb["parte_mostrada"], p_pb["total"], fb["c"])
        chk("dos deudas (%s): tarjeta a medias, faltan 24,000" % camino, "8744",
            (fat, fila_pagada(fat)), (Fraction(24000), False))
        chk("dos deudas (%s): préstamo pagado" % camino, "8744",
            (fab, fila_pagada(fab)), (Fraction(0), True))

    # --- 11. Deshacer (spec:8748; control: spec:1602) -----------------------
    chk("deshacer antes: el saldo no sube", "8748", deshacer("440000", p_rev), _D("440000"))
    normal = {"deuda": "tarjeta", "fecha": "2026-11-20", "total": "46000",
              "interest": "13200", "ins": "0"}
    # Control: un pago normal de 46,000 con 13,200 de interés bajó 32,800 (407,200);
    # deshacerlo devuelve principalOf exacto → 440,000.
    chk("deshacer normal (control): sube principalOf", "1602", deshacer("407200", normal), _D("440000"))
    chk("logros: un pago normal sí (control)", "8746", da_logros(normal), True)

    # --- 12. Respaldo y archivo (spec:8740, spec:8750; k123.md:80) ----------
    ok = dict(p_rev)  # antes: 1, fecha 2026-11-05
    chk("archivo: antes del mes → se acepta", "8750",
        acepta_pago_antes(ok, HOY, start_at="2026-11-20")[0], True)
    chk("archivo: antes de otro mes (oct) → se rechaza", "8740/8750",
        acepta_pago_antes(dict(ok, fecha="2026-10-05"), HOY, start_at="2026-11-20")[0], False)
    chk("archivo: antes de otro mes (dic) → se rechaza", "8740/8750",
        acepta_pago_antes(dict(ok, fecha="2026-12-05"), HOY, start_at="2026-11-20")[0], False)
    chk("archivo: entero con un antes de otro mes → se rechaza", "8750",
        acepta_archivo([ok, dict(ok, fecha="2026-10-05")], HOY, start_at="2026-11-20"), False)
    chk("archivo: entero con antes del mes → se acepta", "8750",
        acepta_archivo([ok, normal], HOY, start_at="2026-11-20"), True)
    chk("archivo: antes true → se rechaza", "8750",
        acepta_pago_antes(dict(ok, antes=True), HOY, start_at="2026-11-20")[0], False)
    chk("archivo: antes 2 → se rechaza", "8750",
        acepta_pago_antes(dict(ok, antes=2), HOY, start_at="2026-11-20")[0], False)
    chk("archivo: antes \"1\" → se rechaza", "8750",
        acepta_pago_antes(dict(ok, antes="1"), HOY, start_at="2026-11-20")[0], False)
    chk("archivo: fecha 2026-11-31 → se rechaza", "8750",
        acepta_pago_antes(dict(ok, fecha="2026-11-31"), HOY, start_at="2026-11-20")[0], False)
    chk("archivo: antes y extra → se rechaza", "8738/8750",
        acepta_pago_antes(dict(ok, extra=1), HOY, start_at="2026-11-20")[0], False)
    chk("archivo: sin startAt ni pagos, el mes de hoy → se acepta", "7481/8750",
        acepta_pago_antes(ok, HOY)[0], True)
    chk("archivo: sin startAt ni pagos, octubre → se rechaza", "7481/8750",
        acepta_pago_antes(dict(ok, fecha="2026-10-05"), HOY)[0], False)
    chk("archivo: pago sin antes → no lo juzga (regla de hoy)", "8750",
        acepta_pago_antes(normal, HOY, start_at="2026-11-20")[0], None)
    # startAt del 20 oct (la bienvenida) y el plan del 20 nov: el antes del 5 nov es legítimo;
    # uno del 5 oct es anterior a startAt pero del mismo mes (spec:8740) → se acepta;
    # uno del 5 set es de otro mes → se rechaza.
    chk("archivo: startAt 20 oct, antes 5 nov → se acepta", "7480/8740",
        acepta_pago_antes(ok, HOY, start_at="2026-10-20")[0], True)
    chk("archivo: startAt 20 oct, antes 5 oct → se acepta", "8740",
        acepta_pago_antes(dict(ok, fecha="2026-10-05"), HOY, start_at="2026-10-20")[0], True)
    chk("archivo: startAt 20 oct, antes 5 set → se rechaza", "8740",
        acepta_pago_antes(dict(ok, fecha="2026-09-05"), HOY, start_at="2026-10-20")[0], False)
    # Restaurar meses después (lectura elegida, LEEME pregunta 1): se acepta.
    chk("archivo: restaurar el 10 ene 2027 un antes del 5 nov → se acepta", "8750",
        acepta_pago_antes(ok, "2027-01-10", start_at="2026-11-20")[0], True)

    # P1 (spec:8763): no se exige que el día sea el de la deuda hoy. La deuda
    # cambió su día al 10 después: el antes del 5 nov se sigue aceptando.
    chk("archivo: la deuda cambió su día al 10 → se acepta igual", "8763",
        acepta_pago_antes(ok, HOY, start_at="2026-11-20",
                          deudas=[dict(rev, dia=10)])[0], True)
    chk("archivo: con exigir_dia=True se rechazaría (control del parámetro)", "8763",
        acepta_pago_antes(ok, HOY, start_at="2026-11-20",
                          deudas=[dict(rev, dia=10)], exigir_dia=True)[0], False)

    # --- 12 b. Las horas (P12, spec:8766; spec:8750) -----------------------
    # El pago antes de Revisión: capital 31,845 cuenta en las horas; no saca el aviso.
    chk("horas: cuentan el capital del pago antes", "8766", capital_en_horas(p_rev), _D("31845"))
    chk("horas: un pago antes no saca el aviso", "8746/8766", da_aviso_horas(p_rev), False)
    chk("horas: un pago normal, 32,800 y aviso (control)", "8766",
        (capital_en_horas(normal), da_aviso_horas(normal)), (_D("32800"), True))

    # --- 13. Moneda fuera de la lista (spec:1568: ₡, $, €, £, MX$) -----------
    # «CRC» pasado por error no puede caer callado en la regla del céntimo
    # (daría 14,155.34 en vez de 14,155): tiene que levantar ValueError.
    def levanta(fn):
        try:
            fn()
        except ValueError:
            return True
        return False

    chk("moneda: pago_antes con 'CRC' levanta ValueError", "1568",
        levanta(lambda: pago_antes(rev, HOY, "CRC")), True)
    chk("moneda: calcular_pago_antes con 'USD' levanta ValueError", "1568",
        levanta(lambda: calcular_pago_antes(us, HOY, moneda="USD")), True)
    chk("moneda: est_interest con 'CRC' levanta ValueError", "1568",
        levanta(lambda: est_interest("471844.66", "36", "CRC")), True)
    chk("moneda: compra a cuotas con '¢' levanta ValueError", "1568",
        levanta(lambda: pago_antes(cu, HOY, "¢")), True)
    chk("moneda: guardar_casillas sin marcadas con 'USD' levanta ValueError", "1568",
        levanta(lambda: guardar_casillas([rev], [], HOY, "USD")), True)
    chk("moneda: las cinco de la lista no levantan (control)", "1568",
        [levanta(lambda m=m: pago_antes(rev, HOY, m)) for m in ("₡", "$", "€", "£", "MX$")],
        [False] * 5)
    chk("moneda: '€' cuenta al céntimo como '$' (control)", "1568",
        pago_antes(us, HOY, "€")["interest"], _D("49.50"))
    return C


def autoprueba(verbose: bool = True):
    casos = _casos()
    malos = []
    for nombre, renglon, obtenido, esperado in casos:
        if obtenido != esperado:
            malos.append((nombre, renglon, obtenido, esperado))
    if verbose:
        for nombre, renglon, obtenido, esperado in malos:
            print("  FALLA  %s (spec:%s): da %r, se espera %r"
                  % (nombre, renglon, obtenido, esperado))
    bien = len(casos) - len(malos)
    return bien, len(casos), malos


def _correr_mutantes():
    global MUTANTE
    todos_fallan = True
    for k, desc in MUTANTES.items():
        MUTANTE = k
        try:
            bien, total, malos = autoprueba(verbose=False)
            nombres = [m[0] for m in malos]
        except Exception as e:  # un mutante que revienta también cuenta como falla
            bien, total, nombres = 0, 0, ["excepción: %s" % e]
        MUTANTE = 0
        estado = "FALLA (bien)" if nombres else "NO FALLA (mal)"
        if not nombres:
            todos_fallan = False
        print("mutante %d, %s: %d de %d → %s" % (k, desc, bien, total, estado))
        for n in nombres[:4]:
            print("    cae: %s" % n)
        if len(nombres) > 4:
            print("    … y %d más" % (len(nombres) - 4))
    return todos_fallan


if __name__ == "__main__":
    if "--mutantes" in sys.argv[1:]:
        b, t, _ = autoprueba(verbose=True)
        print("sin mutante: %d de %d" % (b, t))
        ok = _correr_mutantes()
        sys.exit(0 if (ok and b == t) else 1)
    MUTANTE = int(os.environ.get("REF_Q54_MUTANTE", "0") or 0)
    if MUTANTE:
        print("mutante %d: %s" % (MUTANTE, MUTANTES.get(MUTANTE, "?")))
    b, t, _ = autoprueba(verbose=True)
    print("%d de %d" % (b, t))
    sys.exit(0 if b == t else 1)
