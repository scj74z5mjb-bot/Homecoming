#!/usr/bin/env python3
"""Referencia mensual de simulate, derivada únicamente de HOMECOMING-v7-SPEC.md."""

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


def _a_centimos(valor, campo):
    centimos = _fraccion(valor) * 100
    if centimos.denominator != 1:
        raise ValueError(f"{campo} debe tener como máximo dos decimales")
    if centimos < 0:
        raise ValueError(f"{campo} no puede ser negativo")
    return centimos.numerator


def _redondeo_a_centimos(valor):
    """Redondea al centésimo más cercano; el empate es un hueco del spec."""
    piso = valor.numerator // valor.denominator
    resto = valor - piso
    if resto * 2 > 1:
        return piso + 1
    if resto * 2 < 1:
        return piso
    raise HuecoSpecError(
        "HUECO EN EL SPEC: no define cómo redondear un medio céntimo exacto"
    )


def _techo_unidad(centimos):
    return ((centimos + 99) // 100) * 100


def _texto(centimos):
    signo = "-" if centimos < 0 else ""
    centimos = abs(centimos)
    return f"{signo}{centimos // 100}.{centimos % 100:02d}"


def _normalizar(entrada):
    moneda = entrada.get("moneda", "CRC")
    if moneda not in ("CRC", "USD"):
        raise ValueError("Esta referencia solo cubre CRC y USD")
    metodo = entrada.get("metodo", "snowball")
    if metodo not in ("snowball", "avalanche"):
        raise ValueError("metodo debe ser snowball o avalanche")

    deudas = []
    ids = set()
    for posicion, original in enumerate(entrada.get("deudas", [])):
        deuda = dict(original)
        identificador = str(deuda.get("id", f"deuda-{posicion + 1}"))
        if identificador in ids:
            raise ValueError(f"ID repetido: {identificador}")
        ids.add(identificador)
        saldo = _a_centimos(deuda.get("saldo", deuda.get("balance", 0)), "saldo")
        minimo = _a_centimos(deuda.get("minimo", deuda.get("min", 0)), "minimo")
        poliza = _a_centimos(deuda.get("poliza", deuda.get("ins", 0)), "poliza")
        if saldo > 0 and poliza > minimo:
            raise HuecoSpecError(
                "HUECO EN EL SPEC: no define el pago mínimo cuando la póliza "
                "supera el mínimo escrito"
            )
        deudas.append(
            {
                "id": identificador,
                "saldo": saldo,
                "tasa": _fraccion(deuda.get("tasa", deuda.get("apr", 0))),
                "minimo": minimo,
                "poliza": poliza,
                "cuotas": bool(deuda.get("compra_a_cuotas", False)),
                "posicion": posicion,
            }
        )
        if deudas[-1]["tasa"] < 0:
            raise ValueError("La tasa no puede ser negativa")

    return {
        "moneda": moneda,
        "metodo": metodo,
        "presupuesto": _a_centimos(
            entrada.get("presupuesto", entrada.get("budget", 0)), "presupuesto"
        ),
        "deudas": deudas,
    }


def _interes(deuda, saldo=None):
    if saldo is None:
        saldo = deuda["saldo"]
    return _redondeo_a_centimos(
        Fraction(saldo * deuda["tasa"].numerator, 1200 * deuda["tasa"].denominator)
    )


def _fila(deuda, saldo_inicial, interes, poliza, minimo, extra, saldo_final):
    return {
        "id": deuda["id"],
        "saldo_inicial": _texto(saldo_inicial),
        "interes": _texto(interes),
        "pago_poliza": _texto(poliza),
        "pago_minimo": _texto(minimo),
        "pago_extra": _texto(extra),
        "pago_aplicado": _texto(poliza + minimo + extra),
        "saldo_final": _texto(saldo_final),
    }


def simulate(entrada):
    """Devuelve una traza mensual; todos los importes son textos en unidad mayor."""
    estado = _normalizar(entrada)
    deudas = estado["deudas"]
    presupuesto = estado["presupuesto"]
    metodo = estado["metodo"]
    saldos = [d["saldo"] for d in deudas]
    meses = []
    interes_total = 0
    polizas_total = 0

    if not any(saldos):
        return {
            "estado": "pagado",
            "moneda": estado["moneda"],
            "metodo": metodo,
            "meses": [],
            "meses_simulados": 0,
            "total_meses": 0,
            "total_intereses": "0.00",
            "total_polizas": "0.00",
            "remanente": "0.00",
        }

    intereses_iniciales = [_interes(d) for d in deudas]
    minimos_requeridos = []
    for deuda, saldo, interes in zip(deudas, saldos, intereses_iniciales):
        if saldo == 0:
            minimos_requeridos.append(0)
            continue
        adeudado = saldo + interes + deuda["poliza"]
        minimos_requeridos.append(
            min(_techo_unidad(deuda["minimo"]), _techo_unidad(adeudado))
        )
    requerido = sum(minimos_requeridos)
    if presupuesto < requerido:
        return {
            "estado": "pago_insuficiente",
            "moneda": estado["moneda"],
            "metodo": metodo,
            "meses": [],
            "meses_simulados": 0,
            "total_meses": None,
            "total_intereses": "0.00",
            "total_polizas": "0.00",
            "minimo_requerido": _texto(requerido),
            "faltante": _texto(requerido - presupuesto),
            "remanente": _texto(presupuesto),
        }

    for numero in range(1, 1201):
        iniciales = saldos[:]
        total_inicial = sum(iniciales)
        intereses = [_interes(d, saldo) if saldo else 0 for d, saldo in zip(deudas, saldos)]
        saldos = [saldo + interes for saldo, interes in zip(saldos, intereses)]
        interes_total += sum(intereses)
        disponible = presupuesto
        pagos_poliza = [0] * len(deudas)
        pagos_minimo = [0] * len(deudas)
        pagos_extra = [0] * len(deudas)

        for i, deuda in enumerate(deudas):
            if iniciales[i] == 0:
                continue
            pago = deuda["poliza"]
            pagos_poliza[i] = pago
            disponible -= pago
            polizas_total += pago

        for i, deuda in enumerate(deudas):
            if saldos[i] == 0:
                continue
            pago = min(saldos[i], deuda["minimo"] - deuda["poliza"])
            pagos_minimo[i] = pago
            saldos[i] -= pago
            disponible -= pago

        elegibles = [
            i
            for i, deuda in enumerate(deudas)
            if saldos[i] > 0 and not deuda["cuotas"]
        ]
        if metodo == "snowball":
            elegibles.sort(key=lambda i: (saldos[i], i))
        else:
            elegibles.sort(key=lambda i: (-deudas[i]["tasa"], saldos[i], i))

        for i in elegibles:
            if disponible == 0:
                break
            pago = min(saldos[i], disponible)
            pagos_extra[i] = pago
            saldos[i] -= pago
            disponible -= pago

        filas = [
            _fila(
                deuda,
                iniciales[i],
                intereses[i],
                pagos_poliza[i],
                pagos_minimo[i],
                pagos_extra[i],
                saldos[i],
            )
            for i, deuda in enumerate(deudas)
        ]
        meses.append(
            {
                "mes": numero,
                "deudas": filas,
                "pago_total": _texto(presupuesto - disponible),
                "remanente": _texto(disponible),
            }
        )

        if not any(saldos):
            return {
                "estado": "pagado",
                "moneda": estado["moneda"],
                "metodo": metodo,
                "meses": meses,
                "meses_simulados": len(meses),
                "total_meses": len(meses),
                "total_intereses": _texto(interes_total),
                "total_polizas": _texto(polizas_total),
                "remanente": _texto(disponible),
            }

        if numero >= 3 and sum(saldos) >= total_inicial:
            return {
                "estado": "no_termina",
                "moneda": estado["moneda"],
                "metodo": metodo,
                "meses": meses,
                "meses_simulados": len(meses),
                "total_meses": None,
                "total_intereses": _texto(interes_total),
                "total_polizas": _texto(polizas_total),
                "remanente": "0.00",
            }

    return {
        "estado": "tope_1200",
        "moneda": estado["moneda"],
        "metodo": metodo,
        "meses": meses,
        "meses_simulados": len(meses),
        "total_meses": None,
        "total_intereses": _texto(interes_total),
        "total_polizas": _texto(polizas_total),
        "remanente": "0.00",
    }


def _verificar_archivo(ruta):
    with ruta.open(encoding="utf-8") as archivo:
        casos = json.load(archivo)
    errores = 0
    for caso in casos:
        obtenido = simulate(caso["entrada"])
        if obtenido != caso["resultado"]:
            errores += 1
            print(f"FALLA {caso['nombre']}", file=sys.stderr)
            print(json.dumps({"esperado": caso["resultado"], "obtenido": obtenido}, ensure_ascii=False, indent=2), file=sys.stderr)
        else:
            print(f"OK {caso['nombre']}")
    if len(casos) != 10:
        print(f"Se esperaban 10 casos y hay {len(casos)}", file=sys.stderr)
        errores += 1
    return errores


def main():
    analizador = argparse.ArgumentParser(description=__doc__)
    analizador.add_argument("json", type=Path, help="Entrada individual o archivo de casos")
    analizador.add_argument("--check", action="store_true", help="Compara los resultados de casos.json")
    argumentos = analizador.parse_args()
    if argumentos.check:
        return 1 if _verificar_archivo(argumentos.json) else 0
    with argumentos.json.open(encoding="utf-8") as archivo:
        entrada = json.load(archivo)
    print(json.dumps(simulate(entrada), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
