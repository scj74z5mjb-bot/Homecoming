#!/usr/bin/env python3
"""Proyección del cobro del PRO de Homecoming: ingresos contra gastos mínimos.

Solo biblioteca estándar. Todo número que no sale de una fuente del repo es un
SUPUESTO y está marcado así. Cambiá los parámetros y corré:
    python3 docs/tablero/proyeccion-pro.py
Salida: las tablas de docs/tablero/proyeccion-pro.md, en Markdown.
"""
FX = 500                 # colones por dólar (aprox.; ₡373.092 de salario mínimo ≈ US$751 → ₡497)
IVA = 0.13               # SUPUESTO: tarifa general; falta el contador (fuera de alcance)
FEE_PCT, FEE_FIJO = 0.05, 250   # SUPUESTO: comisión de ejemplo con tarjeta (5 % + ₡250)

# Infraestructura por mes (US$) según personas que usan la app (gratis + PRO).
# Fuente: docs/investigacion/2026-10-05/finerd/servidor/S5-producto-ley-costo.md §4.3
# (tarifas de Netlify sin confirmar) + dominio .cr de US$70 al año (§4.2, sin confirmar).
DOMINIO_MES = 70 / 12
INFRA = {100: (1 + DOMINIO_MES, 6 + DOMINIO_MES),
         1000: (10 + DOMINIO_MES, 25 + DOMINIO_MES),
         10000: (41 + DOMINIO_MES, 91 + DOMINIO_MES)}

# Herramientas de trabajo por mes (US$): SUPUESTO, no son los números de Wilmer.
HERRAMIENTAS = [0, 100, 200]

# Modelos de cobro: (nombre, precio en ₡, tipo, meses pagados por pagadora en total)
MODELOS = [
    ("Anual ₡6.000", 6000, "anual", 12),
    ("Anual ₡12.000", 12000, "anual", 12),
    ("Anual ₡18.000", 18000, "anual", 12),
    ("Mensual ₡2.500", 2500, "mensual", 6),   # SUPUESTO: 6 meses pagados de media
    ("Único ₡18.000", 18000, "unico", 12),
    ("Único ₡30.000", 30000, "unico", 12),
]
CONVERSIONES = [0.01, 0.02, 0.05]   # 2 % ≈ resumen de RevenueCat para freemium (de segunda mano)


def neto_por_cobro(precio, tarjeta=True):
    """Lo que queda de un cobro: sin IVA y sin comisión."""
    fee = (FEE_PCT * precio + FEE_FIJO) if tarjeta else 0
    return precio / (1 + IVA) - fee


def neto_anio1(m, tarjeta=True):
    _, precio, tipo, meses = m
    if tipo == "mensual":
        return meses * neto_por_cobro(precio, tarjeta)
    return neto_por_cobro(precio, tarjeta)


def gasto_anual(infra_usd_mes, herr_usd_mes):
    return 12 * (infra_usd_mes + herr_usd_mes) * FX


def f(n):
    return f"{n:,.0f}".replace(",", ".")


def tabla_gastos():
    print("### Gastos mínimos por mes\n")
    print("| Personas que usan la app | Infraestructura (US$/mes) | Con herramientas de US$100 | Con herramientas de US$200 |")
    print("|---|---|---|---|")
    for n, (lo, hi) in INFRA.items():
        print(f"| {f(n)} | US${lo:,.0f}–{hi:,.0f} (₡{f(lo*FX)}–{f(hi*FX)}) | "
              f"US${lo+100:,.0f}–{hi+100:,.0f} (₡{f((lo+100)*FX)}–{f((hi+100)*FX)}) | "
              f"US${lo+200:,.0f}–{hi+200:,.0f} (₡{f((lo+200)*FX)}–{f((hi+200)*FX)}) |")
    print()


def tabla_equilibrio():
    print("### Cuántas personas tienen que pagar para cubrir los gastos del año (cobro con tarjeta)\n")
    print("Se usa el extremo alto de la infraestructura de cada escala. «Neto» = lo que queda de lo que paga una persona en el año 1, sin IVA ni comisión. Cada celda: pagadoras necesarias con 100 / 1.000 / 10.000 personas usando la app.\n")
    print("| Modelo | Neto por pagadora | Solo infraestructura | Con herramientas de US$100 | Con herramientas de US$200 |")
    print("|---|---|---|---|---|")
    for m in MODELOS:
        net = neto_anio1(m)
        celdas = []
        for h in HERRAMIENTAS:
            celdas.append(" / ".join(f(gasto_anual(hi, h) / net + 0.4999) for n, (lo, hi) in INFRA.items()))
        print(f"| {m[0]} | ₡{f(net)} | " + " | ".join(celdas) + " |")
    print()
    print("En porcentaje de las 1.000 personas (conversión que hace falta, cobro con tarjeta):\n")
    print("| Modelo | Solo infraestructura | Con herramientas de US$100 | Con herramientas de US$200 |")
    print("|---|---|---|---|")
    hi = INFRA[1000][1]
    for m in MODELOS:
        net = neto_anio1(m)
        cs = [f"{gasto_anual(hi, h) / net / 1000 * 100:.1f} %" for h in HERRAMIENTAS]
        print(f"| {m[0]} | " + " | ".join(cs) + " |")
    print()


def tabla_resultado(n_personas, herr):
    lo, hi = INFRA[n_personas]
    gasto = gasto_anual(hi, herr)
    print(f"### Resultado del año 1 con {f(n_personas)} personas, herramientas de US${herr} al mes (cobro con tarjeta)\n")
    print(f"Gasto del año: ₡{f(gasto)}. Resultado = ingreso neto − gasto, en miles de colones (negativo = no alcanza).\n")
    print("| Modelo | Conversión 1 % | 2 % | 5 % |")
    print("|---|---|---|---|")
    for m in MODELOS:
        net = neto_anio1(m)
        celdas = [f"{(n_personas * c * net - gasto) / 1000:,.0f}".replace(",", ".") for c in CONVERSIONES]
        print(f"| {m[0]} | " + " | ".join(celdas) + " |")
    print()


def acumulado(m, renueva, anios):
    """Neto acumulado por pagadora nueva a los `anios` años (cobro con tarjeta)."""
    net = neto_anio1(m)
    if m[2] == "anual":
        return net * sum(renueva ** i for i in range(anios))
    return net   # único: se paga una vez; mensual: los 6 meses ya incluidos


def tabla_acumulado():
    print("### Lo que deja cada pagadora nueva con los años (neto, cobro con tarjeta)\n")
    print("Para el anual depende de cuánta gente renueva (SUPUESTO: 50 % y 80 %); el pago único y el mensual se pagan una vez (el mensual, 6 meses de media, SUPUESTO).\n")
    print("| Modelo | Año 1 | Año 2 | Año 3 | Año 5 |")
    print("|---|---|---|---|---|")
    for m in MODELOS:
        if m[2] == "anual":
            for r in (0.5, 0.8):
                fila = [f(acumulado(m, r, a)) for a in (1, 2, 3, 5)]
                print(f"| {m[0]}, renueva {int(r*100)} % | ₡" + " | ₡".join(fila) + " |")
        else:
            v = f(acumulado(m, 0, 1))
            print(f"| {m[0]} | ₡{v} | ₡{v} | ₡{v} | ₡{v} |")
    print()
    # en cuántos años el anual de ₡6.000 alcanza al único de ₡18.000
    a6, u18 = MODELOS[0], MODELOS[4]
    for r in (0.5, 0.8):
        tope = neto_anio1(a6) / (1 - r)
        alcanza = next((a for a in range(1, 51) if acumulado(a6, r, a) >= neto_anio1(u18)), None)
        print(f"- El anual de ₡6.000 con {int(r*100)} % de renovación llega como máximo a ₡{f(tope)} por pagadora; "
              f"{'alcanza al único de ₡18.000 en el año ' + str(alcanza) if alcanza else 'nunca alcanza al único de ₡18.000'}.")
    print()


if __name__ == "__main__":
    tabla_gastos()
    tabla_equilibrio()
    tabla_resultado(1000, 0)
    tabla_resultado(1000, 100)
    tabla_resultado(10000, 100)
    tabla_acumulado()
