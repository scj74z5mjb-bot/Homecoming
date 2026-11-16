#!/usr/bin/env python3
"""Referencia independiente de 6bu.9 / 116-Q56 / 116-Q57."""

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path


class HuecoSpecError(ValueError):
    pass


def _fraccion(valor):
    if isinstance(valor, Fraction):
        return valor
    if isinstance(valor, bool):
        raise ValueError("Los valores numéricos no pueden ser booleanos")
    return Fraction(str(valor))


def _centimos(valor, campo="monto"):
    resultado = _fraccion(valor) * 100
    if resultado.denominator != 1:
        raise ValueError(f"{campo} debe tener como máximo dos decimales")
    if resultado < 0:
        raise ValueError(f"{campo} no puede ser negativo")
    return resultado.numerator


def _cercano_centimo(valor):
    piso = valor.numerator // valor.denominator
    resto = valor - piso
    if resto * 2 > 1:
        return piso + 1
    if resto * 2 < 1:
        return piso
    raise HuecoSpecError("HUECO EN EL SPEC: medio céntimo exacto sin regla")


def _techo(centimos):
    return ((centimos + 99) // 100) * 100


def _unidad(centimos):
    return (centimos + 50) // 100 * 100


def _texto(centimos):
    signo = "-" if centimos < 0 else ""
    centimos = abs(centimos)
    return f"{signo}{centimos // 100}.{centimos % 100:02d}"


def _interes(saldo, tasa):
    return _cercano_centimo(Fraction(saldo * tasa.numerator, 1200 * tasa.denominator))


def _pago_normal(pago):
    return {
        "total": _centimos(pago.get("total", 0), "pago.total"),
        "interes": _centimos(pago.get("interes", 0), "pago.interes"),
        "poliza": _centimos(pago.get("poliza", 0), "pago.poliza"),
    }


def _normalizar(entrada):
    moneda = entrada.get("moneda", "CRC")
    if moneda not in ("CRC", "USD"):
        raise ValueError("Esta referencia cubre CRC y USD")
    metodo = entrada.get("metodo", "snowball")
    if metodo not in ("snowball", "avalanche"):
        raise ValueError("metodo debe ser snowball o avalanche")
    deudas = []
    ids = set()
    for posicion, original in enumerate(entrada.get("deudas", [])):
        identificador = str(original.get("id", f"deuda-{posicion + 1}"))
        if identificador in ids:
            raise ValueError(f"ID repetido: {identificador}")
        ids.add(identificador)
        pagos = [_pago_normal(p) for p in original.get("pagos_normales", [])]
        actual = _centimos(original.get("saldo", 0), "saldo")
        capital = sum(max(p["total"] - p["interes"] - p["poliza"], 0) for p in pagos)
        base = actual + capital
        tasa = _fraccion(original.get("tasa", 0))
        if tasa < 0:
            raise ValueError("La tasa no puede ser negativa")
        minimo = _centimos(original.get("minimo", 0), "minimo")
        poliza = _centimos(original.get("poliza", 0), "poliza")
        if base > 0 and poliza > 0 and poliza >= minimo:
            raise ValueError("La póliza debe ser menor que el mínimo")
        interes_base = _interes(base, tasa) if base else 0
        interes_anotado = sum(p["interes"] for p in pagos)
        deudas.append(
            {
                "id": identificador,
                "actual": actual,
                "base": base,
                "tasa": tasa,
                "minimo": minimo,
                "poliza": poliza,
                "cuotas": bool(original.get("compra_a_cuotas", False)),
                "posicion": posicion,
                "pagos": pagos,
                "pagado": sum(p["total"] for p in pagos),
                "capital_pagado": capital,
                "interes_anotado": interes_anotado,
                "poliza_anotada": sum(p["poliza"] for p in pagos),
                "interes_base": interes_base,
                "interes": max(interes_base, interes_anotado),
            }
        )

    quitados_por_deuda = {}
    for pago in entrada.get("pagos_quitados", []):
        identificador = str(pago.get("id", "quitada"))
        quitados_por_deuda[identificador] = quitados_por_deuda.get(identificador, 0) + _centimos(
            pago.get("total", 0), "pago quitado"
        )
    quitados = sum(_techo(total) for total in quitados_por_deuda.values())
    return {
        "moneda": moneda,
        "metodo": metodo,
        "deudas": deudas,
        "quitados": quitados,
        "cambiado": bool(entrada.get("campo_cambiado", True)),
        "escrito": _centimos(entrada.get("pago_escrito", 0), "pago_escrito"),
        "actual": _centimos(entrada.get("pago_actual", entrada.get("pago_escrito", 0))),
        "todo_pagado": bool(entrada.get("todo_pagado", False)),
    }


def _minimos(deudas):
    resultado = 0
    for d in deudas:
        if d["base"]:
            resultado += min(_techo(d["minimo"]), _techo(d["base"] + d["interes"] + d["poliza"]))
    return resultado


def _candidato(estado):
    exacto = estado["quitados"]
    for d in estado["deudas"]:
        if d["base"]:
            exacto += d["poliza"] + d["base"] + d["interes"]
    return _techo(exacto), exacto


def _reparto_mes(deudas, saldos_iniciales, intereses, presupuesto, metodo, quitados=0):
    saldos = [saldo + interes for saldo, interes in zip(saldos_iniciales, intereses)]
    disponible = presupuesto - quitados
    pagos_poliza = [0] * len(deudas)
    pagos_minimo = [0] * len(deudas)
    pagos_extra = [0] * len(deudas)

    for i, d in enumerate(deudas):
        if saldos_iniciales[i]:
            pagos_poliza[i] = d["poliza"]
            disponible -= d["poliza"]
    for i, d in enumerate(deudas):
        if saldos[i]:
            pago = min(saldos[i], d["minimo"] - d["poliza"])
            saldos[i] -= pago
            disponible -= pago
            pagos_minimo[i] = pago

    elegibles = [i for i, d in enumerate(deudas) if saldos[i] > 0 and not d["cuotas"]]
    if metodo == "snowball":
        elegibles.sort(key=lambda i: (saldos[i], i))
    else:
        elegibles.sort(key=lambda i: (-deudas[i]["tasa"], saldos[i], i))
    for i in elegibles:
        if disponible <= 0:
            break
        pago = min(saldos[i], disponible)
        saldos[i] -= pago
        disponible -= pago
        pagos_extra[i] = pago

    filas = []
    for i, d in enumerate(deudas):
        aplicado = pagos_poliza[i] + pagos_minimo[i] + pagos_extra[i]
        filas.append(
            {
                "id": d["id"],
                "saldo_inicial": saldos_iniciales[i],
                "interes": intereses[i],
                "poliza": pagos_poliza[i],
                "minimo": pagos_minimo[i],
                "extra": pagos_extra[i],
                "aplicado": aplicado,
                "cargo": pagos_poliza[i] + pagos_minimo[i],
                "saldo_final": saldos[i],
                "queda_cero": saldos_iniciales[i] > 0 and saldos[i] == 0,
            }
        )
    return filas, max(disponible, 0)


def _partes_mostradas(filas, presupuesto_activo):
    if not filas:
        return []
    partes = [f["aplicado"] // 100 * 100 for f in filas]
    objetivo = _unidad(presupuesto_activo)
    restante = objetivo - sum(partes)
    orden = sorted(
        range(len(filas)),
        key=lambda i: (filas[i]["aplicado"] % 100, -filas[i]["extra"], -i),
        reverse=True,
    )
    for i in orden:
        if restante < 100:
            break
        partes[i] += 100
        restante -= 100

    for i, fila in enumerate(filas):
        piso = _techo(fila["cargo"])
        if fila["queda_cero"]:
            piso = max(piso, _techo(fila["aplicado"]))
        if partes[i] >= piso:
            continue
        falta = piso - partes[i]
        partes[i] = piso
        donantes = sorted(
            (j for j in range(len(filas)) if j != i and filas[j]["extra"] > 0 and not filas[j]["queda_cero"]),
            key=lambda j: filas[j]["extra"],
            reverse=True,
        )
        for j in donantes:
            while falta > 0 and partes[j] - 100 >= _techo(filas[j]["cargo"]):
                partes[j] -= 100
                falta -= 100
    return partes


def _filas_mes(estado, filas_motor, presupuesto):
    partes = _partes_mostradas(filas_motor, presupuesto - estado["quitados"])
    resultado = []
    for d, motor, parte in zip(estado["deudas"], filas_motor, partes):
        pagado_unidad = _unidad(d["pagado"])
        falta_banco = _techo(max(motor["cargo"] - d["pagado"], 0))
        falta_total = _techo(max(motor["aplicado"] - d["pagado"], 0)) if motor["queda_cero"] else 0
        faltan = max(0, parte - pagado_unidad, falta_banco, falta_total)
        pagada = faltan == 0 or (d["actual"] == 0 and d["pagado"] > 0)
        resultado.append(
            {
                "id": d["id"],
                "parte": parte,
                "pagado": d["pagado"],
                "faltan": faltan,
                "queda_cero": motor["queda_cero"],
                "pagada": pagada,
                "sin_saldo": d["actual"] == 0,
            }
        )
    return resultado


def _fin_mes_real(estado, filas_motor, filas, hay_pagos):
    if not hay_pagos:
        return [f["saldo_final"] for f in filas_motor]
    finales = []
    for d, motor, fila in zip(estado["deudas"], filas_motor, filas):
        interes_faltante = max(d["interes_base"] - d["interes_anotado"], 0)
        poliza_faltante = max(d["poliza"] - d["poliza_anotada"], 0)
        if fila["pagada"]:
            final = d["actual"]
            if (
                d["capital_pagado"] == 0
                and d["actual"] > 0
                and interes_faltante + poliza_faltante >= 100
            ):
                final += interes_faltante + poliza_faltante
        elif fila["queda_cero"]:
            final = 0
        elif fila["parte"] == 0 and fila["pagado"] == 0:
            final = d["actual"] + interes_faltante
        else:
            final = d["actual"] - fila["faltan"] + interes_faltante + poliza_faltante
        finales.append(final)
    return finales


def _fila_json(fila):
    return {
        "id": fila["id"],
        "saldo_inicial": _texto(fila["saldo_inicial"]),
        "interes": _texto(fila["interes"]),
        "pago_poliza": _texto(fila["poliza"]),
        "pago_minimo": _texto(fila["minimo"]),
        "pago_extra": _texto(fila["extra"]),
        "pago_aplicado": _texto(fila["aplicado"]),
        "saldo_final": _texto(fila["saldo_final"]),
    }


def _plan(estado, presupuesto):
    deudas = estado["deudas"]
    if not any(d["actual"] for d in deudas) or estado["todo_pagado"]:
        return {"estado": "pagado", "meses": [], "total_meses": 0, "termina_este_mes": True}
    minimos = _minimos(deudas)
    if presupuesto < minimos:
        return {
            "estado": "pago_insuficiente",
            "meses": [],
            "total_meses": None,
            "termina_este_mes": False,
            "minimo_requerido": _texto(minimos),
            "faltante": _texto(minimos - presupuesto),
        }

    bases = [d["base"] for d in deudas]
    intereses = [d["interes"] if base else 0 for d, base in zip(deudas, bases)]
    motor, remanente = _reparto_mes(deudas, bases, intereses, presupuesto, estado["metodo"], estado["quitados"])
    filas = _filas_mes(estado, motor, presupuesto)
    hay_pagos = estado["quitados"] > 0 or any(d["pagos"] for d in deudas)
    finales = _fin_mes_real(estado, motor, filas, hay_pagos)
    meses = [
        {
            "mes": 1,
            "deudas": [_fila_json(f) for f in motor],
            "pago_quitadas": _texto(estado["quitados"]),
            "remanente": _texto(remanente),
            "saldo_final_real": {d["id"]: _texto(final) for d, final in zip(deudas, finales)},
        }
    ]

    saldos = finales
    if not any(saldos):
        return {
            "estado": "pagado",
            "meses": meses,
            "total_meses": 1,
            "termina_este_mes": True,
            "filas": [
                {
                    "id": f["id"],
                    "parte": _texto(f["parte"]),
                    "pagado": _texto(f["pagado"]),
                    "faltan": _texto(f["faltan"]),
                    "queda_cero": f["queda_cero"],
                    "pagada": f["pagada"],
                    "sin_saldo": f["sin_saldo"],
                }
                for f in filas
            ],
        }

    futuras = []
    for d in deudas:
        futura = dict(d)
        futura["base"] = 0
        futura["interes"] = 0
        futuras.append(futura)
    for numero in range(2, 1201):
        iniciales = saldos[:]
        total_inicial = sum(iniciales)
        intereses = [_interes(saldo, d["tasa"]) if saldo else 0 for saldo, d in zip(saldos, futuras)]
        motor, remanente = _reparto_mes(futuras, iniciales, intereses, presupuesto, estado["metodo"])
        meses.append(
            {
                "mes": numero,
                "deudas": [_fila_json(f) for f in motor],
                "pago_quitadas": "0.00",
                "remanente": _texto(remanente),
            }
        )
        saldos = [f["saldo_final"] for f in motor]
        if not any(saldos):
            return {
                "estado": "pagado",
                "meses": meses,
                "total_meses": len(meses),
                "termina_este_mes": False,
            }
        if numero >= 3 and sum(saldos) >= total_inicial:
            return {
                "estado": "no_termina",
                "meses": meses,
                "total_meses": None,
                "termina_este_mes": False,
            }
    return {
        "estado": "tope_1200",
        "meses": meses,
        "total_meses": None,
        "termina_este_mes": False,
    }


def _comprobacion(estado, candidato):
    deudas = estado["deudas"]
    bases = [d["base"] for d in deudas]
    intereses = [d["interes"] if base else 0 for d, base in zip(deudas, bases)]
    motor, _ = _reparto_mes(deudas, bases, intereses, candidato, estado["metodo"], estado["quitados"])
    filas = _filas_mes(estado, motor, candidato)
    hay_pagos = estado["quitados"] > 0 or any(d["pagos"] for d in deudas)
    finales = _fin_mes_real(estado, motor, filas, hay_pagos)
    motor_cero = all(f["saldo_final"] == 0 for f in motor)
    filas_ok = all(f["queda_cero"] or f["pagada"] or f["sin_saldo"] for f in filas)
    return {
        "motor_mes1_cero": motor_cero,
        "plan_este_mes": not any(finales),
        "filas_ok": filas_ok,
        "filas": [
            {
                "id": f["id"],
                "parte": _texto(f["parte"]),
                "pagado": _texto(f["pagado"]),
                "faltan": _texto(f["faltan"]),
                "queda_cero": f["queda_cero"],
                "pagada": f["pagada"],
                "sin_saldo": f["sin_saldo"],
                "saldo_final_real": _texto(final),
            }
            for f, final in zip(filas, finales)
        ],
    }


def evaluar(entrada):
    estado = _normalizar(entrada)
    deudas = estado["deudas"]
    minimos = _minimos(deudas)
    candidato, exacto = _candidato(estado)
    sin_pendientes = estado["todo_pagado"] or not any(d["actual"] for d in deudas)
    cuotas_vivas = any(d["cuotas"] and d["base"] > d["minimo"] for d in deudas)

    comprobacion = None
    valido = not sin_pendientes and not cuotas_vivas
    if valido:
        comprobacion = _comprobacion(estado, candidato)
        valido = (
            comprobacion["motor_mes1_cero"]
            and comprobacion["plan_este_mes"]
            and comprobacion["filas_ok"]
        )

    extra_escrito = estado["escrito"] - minimos
    tope = 10000000 if estado["moneda"] == "USD" else 5000000000
    supera_tope = extra_escrito > tope
    aplica = (
        estado["cambiado"]
        and not supera_tope
        and valido
        and estado["escrito"] >= candidato
    )
    guardado = candidato if aplica else estado["escrito"]
    if supera_tope:
        motivo = "tope_lo_de_mas"
        guardado = estado["actual"]
        plan = None
    else:
        plan = _plan(estado, guardado)
        if sin_pendientes:
            motivo = "sin_nada_que_pagar"
        elif cuotas_vivas:
            motivo = "compra_con_varias_cuotas"
        elif not valido:
            motivo = "no_cumple_plan_y_filas"
        elif not estado["cambiado"]:
            motivo = "campo_sin_cambios"
        elif estado["escrito"] < candidato:
            motivo = "monto_insuficiente"
        else:
            motivo = "aplica"

    return {
        "aplica_aviso": aplica,
        "recorta": aplica,
        "motivo": motivo,
        "moneda": estado["moneda"],
        "monto_minimo": _texto(candidato) if valido else None,
        "monto_calculado": _texto(candidato),
        "total_exacto_antes_de_redondeo": _texto(exacto),
        "minimos": _texto(minimos),
        "lo_de_mas_minimo": _texto(candidato - minimos) if valido else None,
        "pago_escrito": _texto(estado["escrito"]),
        "pago_guardado": _texto(guardado),
        "lo_de_mas_guardado": _texto(guardado - minimos),
        "pagos_quitados": _texto(estado["quitados"]),
        "comprobacion_candidato": comprobacion,
        "plan_resultante": plan,
    }


def prueba_un_centimo():
    entrada = {
        "moneda": "CRC",
        "campo_cambiado": True,
        "pago_escrito": "100.00",
        "deudas": [{"id": "exacta", "saldo": "100.00", "tasa": "0", "minimo": "10.00"}],
    }
    justo = evaluar(entrada)
    assert justo["monto_minimo"] == "100.00" and justo["aplica_aviso"]
    menos = evaluar({**entrada, "pago_escrito": "99.99"})
    assert not menos["aplica_aviso"]
    assert menos["plan_resultante"]["total_meses"] == 2
    assert not menos["plan_resultante"]["termina_este_mes"]
    return menos


def _verificar(ruta):
    casos = json.loads(ruta.read_text(encoding="utf-8"))
    errores = 0
    for caso in casos:
        obtenido = evaluar(caso["entrada"])
        if obtenido != caso["resultado"]:
            errores += 1
            print(f"FALLA {caso['nombre']}", file=sys.stderr)
        else:
            print(f"OK {caso['nombre']}")
    if len(casos) != 10:
        errores += 1
        print(f"Se esperaban 10 casos y hay {len(casos)}", file=sys.stderr)
    try:
        prueba_un_centimo()
    except AssertionError:
        errores += 1
        print("FALLA prueba_un_centimo", file=sys.stderr)
    else:
        print("OK prueba_un_centimo: con 0.01 menos el plan termina en el mes 2")
    return errores


def main():
    analizador = argparse.ArgumentParser(description=__doc__)
    analizador.add_argument("json", type=Path)
    analizador.add_argument("--check", action="store_true")
    argumentos = analizador.parse_args()
    if argumentos.check:
        return 1 if _verificar(argumentos.json) else 0
    entrada = json.loads(argumentos.json.read_text(encoding="utf-8"))
    print(json.dumps(evaluar(entrada), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
