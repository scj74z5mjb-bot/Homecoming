#!/usr/bin/env python3
"""Prueba: la calculadora (calculadora-pro.html, bloque <script id="modelo">) da lo mismo que
proyeccion-pro.py. Corre el modelo de la página con node y compara personas necesarias y
resultados. Sale con 1 si una cifra no calza.
    python3 docs/tablero/calculadora-prueba.py [ruta-al-html]
"""
import importlib.util, json, os, re, subprocess, sys, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
html = sys.argv[1] if len(sys.argv) > 1 else os.path.join(AQUI, "calculadora-pro.html")
src = open(html, encoding="utf-8").read()
m = re.search(r'<script id="modelo">(.*?)</script>', src, re.S)
assert m, "no encontré el bloque del modelo"

spec = importlib.util.spec_from_file_location("p", os.path.join(AQUI, "proyeccion-pro.py"))
p = importlib.util.module_from_spec(spec); spec.loader.exec_module(p)
MOD = {x[0]: x for x in p.MODELOS}

casos = []
for herr in (0, 58, 138, 288):
    for v in (12, 30):
        for c in (0.02, 0.05):
            for pa in (6000, 12000, 14000, 18000):
                casos.append(dict(herr=herr, versiones=v, conv=c * 100, pAnual=pa))

def py_personas(nombre, c, herr, v):
    mm = MOD[nombre]
    net = p.neto_anio1(mm)
    for n in range(100, 200001, 100):
        if n * c * net >= p.gasto_anual(p.infra_hi_generica(n, v), herr):
            return n
    return None

def py_result(nombre, n, c, herr, v):   # año 1, al año
    return n * c * p.neto_anio1(MOD[nombre]) - p.gasto_anual(p.infra_hi_generica(n, v), herr)

js = m.group(1) + """
var casos = %s, out = [];
casos.forEach(function (k) {
  var s = {canal: "pasarela", pAnual: k.pAnual, conv: k.conv, herr: k.herr, meta: 0, pMensual: 2500, meses: 6, pUnico: 18000,
           renov: 50, versiones: k.versiones, despliegues: 2, dominio: 72, comPct: 5, comFijo: 250, iva: 13, fx: 500};
  out.push({anual: Modelo.personas("anual", s, 0, 100, 200000), mensual: Modelo.personas("mensual", s, 0, 100, 200000),
            unico1: Modelo.personas("unico1", s, 0, 100, 200000),
            r1000: Modelo.resultadoMes("anual", 1000, s) * 12, r10000u: Modelo.resultadoMes("unico1", 10000, s) * 12,
            r5000s: Modelo.resultadoMes("unico", 5000, s) * 12});
});
console.log(JSON.stringify(out));
""" % json.dumps(casos)
with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False) as fh:
    fh.write(js); ruta = fh.name
out = json.loads(subprocess.check_output(["node", ruta]))
os.unlink(ruta)

malos = 0
for k, o in zip(casos, out):
    c, herr, v = k["conv"] / 100, k["herr"], k["versiones"]
    anual = ("Anual ₡" + f"{k['pAnual']:,}".replace(",", "."))
    if anual not in MOD:
        MOD[anual] = (anual, k["pAnual"], "anual", 1)
    esper = {"anual": py_personas(anual, c, herr, v), "mensual": py_personas("Mensual ₡2.500", c, herr, v),
             "unico1": py_personas("Único ₡18.000", c, herr, v),
             "r1000": py_result(anual, 1000, c, herr, v), "r10000u": py_result("Único ₡18.000", 10000, c, herr, v),
             "r5000s": p.ingreso_anio(MOD["Único ₡18.000"], 5000, c, 2, 0.5) - p.gasto_anual(p.infra_hi_generica(5000, v), herr)}
    for clave, e in esper.items():
        g = o[clave]
        ok = (g == e) if clave in ("anual", "mensual", "unico1") else abs(g - e) < 0.01
        if not ok:
            malos += 1
            if malos <= 10:
                print(f"NO CALZA {clave} {k}: página {g} · script {e}")
# App nativa (tienda): cuenta escrita aquí, a mano, sin usar la página.
def netlify(cred):
    op = [0] if cred <= 300 else []
    for base, incl, pq, pc in ((9, 1000, 5, 500), (20, 3000, 10, 1500)):
        op.append(base if cred <= incl else base + pq * -(-(cred - incl) // pc))
    return min(op)
def tienda_personas(pa, c, herr):
    net = pa / 1.13 - 0.15 * (pa / 1.13)   # la tienda cobra sobre el precio sin IVA
    for n in range(100, 200001, 100):
        infra = netlify(2108 / 10000 * n + 15 * 2) + (5 if n >= 1000 else 0) + 15 / 12 + 99 / 12
        if n * c * net >= 12 * (infra + herr) * 500:
            return n
    return None
casos_t = [dict(pAnual=pa, conv=c, herr=h) for pa in (6000, 14000, 18000) for c in (1, 2, 5) for h in (0, 58, 138, 288)]
js_t = m.group(1) + """
var out = %s.map(function (k) {
  var s = {canal: "tienda", pAnual: k.pAnual, conv: k.conv, herr: k.herr, meta: 0, pMensual: 1950, meses: 6, pUnico: 18000,
           renov: 50, versiones: 12, despliegues: 2, dominio: 15, comPct: 15, comFijo: 0, iva: 13, fx: 500};
  return Modelo.personas("anual", s, 0, 100, 200000);
});
console.log(JSON.stringify(out));
""" % json.dumps(casos_t)
with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False) as fh:
    fh.write(js_t); ruta = fh.name
out_t = json.loads(subprocess.check_output(["node", ruta]))
os.unlink(ruta)
for k, g in zip(casos_t, out_t):
    e = tienda_personas(k["pAnual"], k["conv"] / 100, k["herr"])
    if g != e:
        malos += 1
        if malos <= 10:
            print(f"NO CALZA tienda {k}: página {g} · cuenta aparte {e}")
total = len(casos) * 6 + len(casos_t)
if malos:
    print(f"FALLA: {malos} de {total} cifras no calzan."); sys.exit(1)
print(f"PASA: {total} cifras calzan: {len(casos) * 6} con proyeccion-pro.py (beta web) y {len(casos_t)} con una cuenta aparte (app nativa).")
