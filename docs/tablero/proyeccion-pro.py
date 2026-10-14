#!/usr/bin/env python3
"""Proyección del cobro del PRO de Homecoming: ingresos contra gastos mínimos.

Solo biblioteca estándar. Todo número que no sale de una fuente del repo es un
SUPUESTO y está marcado así. Cambiá los parámetros y corré:
    python3 docs/tablero/proyeccion-pro.py           # tablas en Markdown
    python3 docs/tablero/proyeccion-pro.py --prueba  # comprueba el modelo de Netlify contra S5
"""
import math
import sys

FX = 500                 # colones por dólar (aprox.; ₡373.092 de salario mínimo ≈ US$751 → ₡497)
IVA = 0.13               # SUPUESTO: tarifa general; falta el contador (fuera de alcance)
FEE_PCT, FEE_FIJO = 0.05, 250   # SUPUESTO: comisión de ejemplo con tarjeta (5 % + ₡250)

# ---------------------------------------------------------------------------
# Infraestructura. Fuente: docs/investigacion/2026-10-05/finerd/servidor/
# S5-producto-ley-costo.md §4.1–4.3. Las tarifas de Netlify son [R] en S5:
# salen de resúmenes que S5 no pudo abrir. Aquí se reproducen para poder
# cambiar el número de versiones al mes.
# ---------------------------------------------------------------------------
# Créditos por persona-escala (S5 §4.1, fila de 4 versiones al mes):
PESO_POR_VERSION = {100: 30 / 4, 1000: 302 / 4, 10000: 3016 / 4}   # todas bajan cada versión
PETICIONES = {100: 25, 1000: 214, 10000: 2108}                     # techo de S5
CRED_DEPLOY = 15
# Planes (S5 §4.1): (US$ base, créditos incluidos, US$ por paquete, créditos por paquete)
PLANES = {"Free": (0, 300, None, None), "Personal": (9, 1000, 5, 500), "Pro": (20, 3000, 10, 1500)}
# Lo demás, en US$ al mes (S5 §4.3): Cloudflare 0–5 desde 1.000 personas; dominio 1–6
# (.cr US$70 + IVA al año ≈ 6; .com ≈ 1). Los totales de S5 ya incluyen el dominio.
CLOUDFLARE = {100: (0, 0), 1000: (0, 5), 10000: (0, 5)}
DOMINIO = (1, 6)
RITMO_S5 = (4, 12)       # versiones al mes que usó S5
RITMO_REAL = 30          # SUPUESTO, techo: la fila que eligió S5 §4.1 (de v7.16 a v7.51 en el repo del 26 set al
                         # 2 oct). Medido en Netlify: 10 deploys del 11 set al 6 oct, unos 12 al mes (ESTADO de App).


def creditos(n, versiones):
    return PESO_POR_VERSION[n] * versiones + PETICIONES[n] + CRED_DEPLOY * versiones


def netlify_usd(cred):
    """Plan más barato que cubre esos créditos (el Free pausa el sitio al pasar de 300)."""
    mejor = None
    for base, incl, pq_usd, pq_cred in PLANES.values():
        if cred <= incl:
            costo = base
        elif pq_usd is None:
            continue
        else:
            costo = base + pq_usd * math.ceil((cred - incl) / pq_cred)
        mejor = costo if mejor is None else min(mejor, costo)
    return mejor


def infra(n, versiones_lo, versiones_hi):
    lo = netlify_usd(creditos(n, versiones_lo)) + CLOUDFLARE[n][0] + DOMINIO[0]
    hi = netlify_usd(creditos(n, versiones_hi)) + CLOUDFLARE[n][1] + DOMINIO[1]
    return lo, hi


ESCALAS = [100, 1000, 10000]
INFRA_S5 = {n: infra(n, *RITMO_S5) for n in ESCALAS}
INFRA_REAL = {n: infra(n, RITMO_REAL, RITMO_REAL) for n in ESCALAS}
PISO_SIN_GENTE = netlify_usd(CRED_DEPLOY * RITMO_REAL)   # solo los deploys

# Herramientas de trabajo por mes (US$), de Wilmer (14 oct, 1:55 p. m. CR): Claude 100 (a donde quiere
# volver), Figma 24, Weave 14 «creo»; ChatGPT 20 «no cuenta». Este mes Claude fue 250 → 288.
HERRAMIENTAS = [0, 138, 288]

# Modelos de cobro: (nombre, precio en ₡, tipo, cobros por pagadora y año)
MODELOS = [
    ("Anual ₡6.000", 6000, "anual", 1),
    ("Anual ₡12.000", 12000, "anual", 1),
    ("Anual ₡14.000", 14000, "anual", 1),     # el que le suena a Wilmer (14 oct)
    ("Anual ₡18.000", 18000, "anual", 1),
    ("Mensual ₡2.500", 2500, "mensual", 6),   # SUPUESTO: 6 meses pagados de media
    ("Único ₡18.000", 18000, "unico", 1),
    ("Único ₡30.000", 30000, "unico", 1),
]
CONVERSIONES = [0.01, 0.02, 0.05]   # 2 % ≈ resumen de RevenueCat para freemium (de segunda mano)
RENOVACIONES = [0.5, 0.8]           # SUPUESTO


def neto_por_cobro(precio, tarjeta=True):
    """Lo que queda de un cobro: sin IVA y sin comisión."""
    fee = (FEE_PCT * precio + FEE_FIJO) if tarjeta else 0
    return precio / (1 + IVA) - fee


def neto_anio1(m, tarjeta=True):
    _, precio, _, cobros = m
    return cobros * neto_por_cobro(precio, tarjeta)


def gasto_anual(infra_usd_mes, herr_usd_mes):
    return 12 * (infra_usd_mes + herr_usd_mes) * FX


def f(n):
    """Entero con punto de miles (como en Costa Rica)."""
    s = f"{abs(n):,.0f}".replace(",", ".")
    return ("−" if round(n) < 0 else "") + s


def pct(x):
    """Porcentaje con coma decimal."""
    return f"{x:.1f}".replace(".", ",") + " %"


def usd(a, b):
    return f"US${a}" if a == b else f"US${a}–{b}"


def tabla_gastos():
    print("### Gastos mínimos por mes\n")
    print(f"Dos ritmos de versiones: el de S5 ({RITMO_S5[0]} a {RITMO_S5[1]} al mes) y {RITMO_REAL} al mes, un techo que no está medido (en Netlify se midieron unos 12 al mes del 11 set al 6 oct). "
          f"Cada versión la baja todo el mundo, así que con más gente cada versión cuesta más. "
          f"Sin nadie usando la app, {RITMO_REAL} versiones al mes ya piden el plan de US${PISO_SIN_GENTE} "
          f"(el gratis se pausa a los 300 créditos, 20 versiones).\n")
    print("| Personas que usan la app | Infraestructura, 4–12 versiones | Infraestructura, 30 versiones | 30 versiones + tus herramientas (US$138) | 30 versiones + herramientas de este mes (US$288) |")
    print("|---|---|---|---|---|")
    for n in ESCALAS:
        (a, b), (c, d) = INFRA_S5[n], INFRA_REAL[n]
        print(f"| {f(n)} | {usd(a, b)} (₡{f(a*FX)}–{f(b*FX)}) | {usd(c, d)} (₡{f(c*FX)}–{f(d*FX)}) | "
              f"{usd(c+138, d+138)} | {usd(c+288, d+288)} |")
    print()


def pagadoras(gasto, net):
    return math.ceil(gasto / net)


def tabla_equilibrio():
    print("### Cuántas personas tienen que pagar para cubrir los gastos del año (cobro con tarjeta)\n")
    print("Se usa el extremo alto de cada rango. «Neto» = lo que queda de lo que paga una persona en un año, sin IVA ni comisión. "
          "Cada celda: pagadoras necesarias con 100 / 1.000 / 10.000 personas usando la app.\n")
    print("| Modelo | Neto por pagadora y año | Solo infraestructura, 4–12 versiones | Solo infraestructura, 30 versiones | 30 versiones + US$138 | 30 versiones + US$288 |")
    print("|---|---|---|---|---|---|")
    for m in MODELOS:
        net = neto_anio1(m)
        celdas = [" / ".join(f(pagadoras(gasto_anual(INFRA_S5[n][1], 0), net)) for n in ESCALAS)]
        for h in HERRAMIENTAS:
            celdas.append(" / ".join(f(pagadoras(gasto_anual(INFRA_REAL[n][1], h), net)) for n in ESCALAS))
        print(f"| {m[0]} | ₡{f(net)} | " + " | ".join(celdas) + " |")
    print()
    print("Lo mismo en porcentaje de las 1.000 personas (conversión que hace falta; sale de las pagadoras redondeadas hacia arriba):\n")
    print("| Modelo | Solo infraestructura, 4–12 versiones | Solo infraestructura, 30 versiones | 30 versiones + US$138 | 30 versiones + US$288 |")
    print("|---|---|---|---|---|")
    for m in MODELOS:
        net = neto_anio1(m)
        cs = [pct(pagadoras(gasto_anual(INFRA_S5[1000][1], 0), net) / 10)]
        cs += [pct(pagadoras(gasto_anual(INFRA_REAL[1000][1], h), net) / 10) for h in HERRAMIENTAS]
        print(f"| {m[0]} | " + " | ".join(cs) + " |")
    print()


def ingreso_anio(m, n, c, anio, r):
    """Ingreso neto del año `anio` con `n` personas fijas y renovación `r`.

    SUPUESTO de estado estable: cada año se va una parte (1 − r) de TODAS las
    personas y llega la misma cantidad de gente nueva, que convierte a `c`.
    - Anual: cada año hay c·n pagadoras (renuevan r y entran c·n·(1 − r)).
    - Mensual: cada año c·n pagadoras con 6 meses de media (mismo supuesto que el año 1).
    - Único: el año 1 pagan c·n; después solo la gente nueva, c·n·(1 − r).
    """
    net = neto_anio1(m)
    if m[2] == "unico" and anio > 1:
        return n * c * (1 - r) * net
    return n * c * net


def tabla_resultado(n, herr, anios, r=None):
    gasto = gasto_anual(INFRA_REAL[n][1], herr)
    rr = r if r is not None else 0.5
    titulo = "del año 1" if anios == 1 else f"de los {anios} primeros años juntos, renovación {int(rr*100)} %"
    print(f"### Resultado {titulo}: {f(n)} personas, herramientas de US${herr} al mes, 30 versiones (cobro con tarjeta)\n")
    print(f"Gasto: ₡{f(gasto*anios)}{'' if anios == 1 else f' ({anios} años)'}. Resultado = ingreso neto − gasto, en miles de colones (negativo = no alcanza).\n")
    print("| Modelo | Conversión 1 % | 2 % | 5 % |")
    print("|---|---|---|---|")
    for m in MODELOS:
        celdas = []
        for c in CONVERSIONES:
            ingreso = sum(ingreso_anio(m, n, c, a, rr) for a in range(1, anios + 1))
            celdas.append(f((ingreso - gasto * anios) / 1000))
        print(f"| {m[0]} | " + " | ".join(celdas) + " |")
    print()


def infra_hi_generica(n, versiones=RITMO_REAL):
    """Extremo alto de infraestructura para cualquier n. Interpolación [I]: por persona,
    los créditos de la fila de 10.000 de S5 (peso por versión y peticiones)."""
    cred = (PESO_POR_VERSION[10000] / 10000 * n * versiones + PETICIONES[10000] / 10000 * n
            + CRED_DEPLOY * versiones)
    return netlify_usd(cred) + (5 if n >= 1000 else 0) + DOMINIO[1]


def personas_necesarias(m, c, herr, versiones=RITMO_REAL):
    """Cuántas personas usando la app hacen falta para que el año cubra sus gastos."""
    net = neto_anio1(m)
    for n in range(100, 200001, 100):
        if n * c * net >= gasto_anual(infra_hi_generica(n, versiones), herr):
            return n
    return None


def tabla_personas(versiones=RITMO_REAL):
    print(f"### Cuántas personas tienen que usar la app para cubrir el año ({versiones} versiones al mes, cobro con tarjeta)\n")
    print("Cada celda: personas usando la app (de cien en cien) para que lo que entra en un año cubra los gastos de ese año, "
          "con 2 % / 5 % de conversión. Para escalas que no son 100, 1.000 o 10.000, la infraestructura sale "
          "de interpolar la fila de 10.000 de S5 (estimación mía).\n")
    print("| Modelo | Solo infraestructura | + tus herramientas (US$138) | + las de este mes (US$288) |")
    print("|---|---|---|---|")
    for m in MODELOS:
        celdas = []
        for h in HERRAMIENTAS:
            vs = [personas_necesarias(m, c, h, versiones) for c in (0.02, 0.05)]
            celdas.append(" / ".join(f(v) if v else "más de 200.000" for v in vs))
        print(f"| {m[0]} | " + " | ".join(celdas) + " |")
    print()
    print("Ojo: para el pago único es solo el año 1; los años siguientes solo paga la gente nueva (ver los 3 años).\n")


def acumulado(m, r, anios):
    """Neto acumulado por pagadora nueva a los `anios` años (cobro con tarjeta)."""
    net = neto_anio1(m)
    if m[2] == "anual":
        return net * sum(r ** i for i in range(anios))
    return net   # único: se paga una vez; mensual: los 6 meses ya incluidos


def anio_que_alcanza(anual, unico, r):
    meta = neto_anio1(unico)
    return next((a for a in range(1, 51) if acumulado(anual, r, a) > meta), None)


def tabla_acumulado():
    print("### Lo que deja cada pagadora nueva con los años (neto, cobro con tarjeta)\n")
    print("Para el anual depende de cuánta gente renueva (SUPUESTO: 50 % y 80 %); el pago único y el mensual se pagan una vez (el mensual, 6 meses de media, SUPUESTO).\n")
    print("| Modelo | Año 1 | Año 2 | Año 3 | Año 5 |")
    print("|---|---|---|---|---|")
    for m in MODELOS:
        if m[2] == "anual":
            for r in RENOVACIONES:
                fila = [f(acumulado(m, r, a)) for a in (1, 2, 3, 5)]
                print(f"| {m[0]}, renueva {int(r*100)} % | ₡" + " | ₡".join(fila) + " |")
        else:
            v = f(acumulado(m, 0, 1))
            print(f"| {m[0]} | ₡{v} | ₡{v} | ₡{v} | ₡{v} |")
    print()
    por_nombre = {m[0]: m for m in MODELOS}
    for an, un in (("Anual ₡6.000", "Único ₡18.000"), ("Anual ₡12.000", "Único ₡18.000"), ("Anual ₡14.000", "Único ₡18.000"), ("Anual ₡14.000", "Único ₡30.000")):
        for r in RENOVACIONES:
            a = anio_que_alcanza(por_nombre[an], por_nombre[un], r)
            tope = neto_anio1(por_nombre[an]) / (1 - r)
            txt = f"pasa al {un.lower()} en el año {a}" if a else f"nunca pasa al {un.lower()}"
            print(f"- {an} con {int(r*100)} % de renovación: {txt} (tope por pagadora: ₡{f(tope)}).")
    print()


def prueba():
    """Comprueba que el modelo de Netlify da los números de S5 §4.1 y §4.3. Puede fallar."""
    s5_41 = {(100, 4): 0, (100, 12): 0, (100, 30): 9, (1000, 4): 9, (1000, 12): 14, (10000, 4): 40, (10000, 12): 80}
    s5_cred = {(100, 4): 115, (100, 12): 296, (1000, 4): 576, (1000, 12): 1299, (10000, 4): 5184, (10000, 12): 11336}
    s5_43 = {100: (1, 6), 1000: (10, 25), 10000: (41, 91)}
    malos = []
    for (n, v), esperado in s5_41.items():
        got = netlify_usd(creditos(n, v))
        if got != esperado:
            malos.append(f"Netlify {n} personas, {v} versiones: {got} ≠ {esperado}")
    for (n, v), esperado in s5_cred.items():
        got = round(creditos(n, v))
        if abs(got - esperado) > 1:
            malos.append(f"créditos {n}/{v}: {got} ≠ {esperado}")
    for n, esperado in s5_43.items():
        if INFRA_S5[n] != esperado:
            malos.append(f"total S5 {n}: {INFRA_S5[n]} ≠ {esperado}")
    if malos:
        print("FALLA:\n" + "\n".join(malos))
        sys.exit(1)
    print(f"PASA: {len(s5_41)} planes, {len(s5_cred)} créditos y {len(s5_43)} totales calzan con S5.")


if __name__ == "__main__":
    if "--prueba" in sys.argv:
        prueba()
        sys.exit(0)
    tabla_gastos()
    tabla_equilibrio()
    tabla_personas(12)
    tabla_personas(RITMO_REAL)
    tabla_resultado(1000, 138, 1)
    tabla_resultado(1000, 138, 3, 0.5)
    tabla_resultado(1000, 138, 3, 0.8)
    tabla_resultado(10000, 138, 3, 0.5)
    tabla_acumulado()
