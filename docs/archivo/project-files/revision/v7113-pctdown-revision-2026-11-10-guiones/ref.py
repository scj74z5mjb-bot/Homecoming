"""Revisión 10 nov · referencia propia de pctDown (spec 6bl.2): el entero hacia abajo del porcentaje exacto, en céntimos.
Cada monto se lee como el decimal que escribió la persona (repr del double), se pasa a céntimos con redondeo a la mitad hacia arriba
(como Math.round), y el porcentaje es floor(100·P/T) en fracciones exactas. T<=0 da 0. No usa la app.
Uso: python3 ref.py <pd_a.js> [<pd_b.js> ...]  (cada archivo trae solo la función pctDown)"""
import json, math, random, subprocess, sys
from fractions import Fraction
from decimal import Decimal

def cents(x):
    f = Fraction(Decimal(repr(x))) * 100
    return math.floor(f + Fraction(1, 2))

def ref(p, tt):
    if not (math.isfinite(p) and math.isfinite(tt)): return None   # fuera del dominio: no se compara
    P, T = cents(p), cents(tt)
    if T <= 0: return 0
    return (100 * P) // T

rng = random.Random(10113)
C = []   # (grupo, p, tt)
# 1) reales: montos con 2 decimales, hasta 10^12, con porcentajes exactos k/100 (la clase de 0.29)
for _ in range(4000):
    Tc = rng.randint(1, 10**14); k = rng.randint(0, 100)
    if (Tc * k) % 100: Tc = Tc - (Tc % 100) or 100
    Pc = Tc * k // 100
    C.append(('real_exacto', Pc / 100, Tc / 100))
for _ in range(4000):
    Tc = rng.randint(1, 10**14); Pc = rng.randint(0, Tc)
    C.append(('real_azar', Pc / 100, Tc / 100))
# 2) grandes con céntimos (10^12 a 10^15): ya no son reales, pero caben
for _ in range(2000):
    e = rng.randint(12, 15); T = rng.randint(1, 10**e); k = rng.randint(0, 100)
    C.append(('grande', float(T * k // 100), float(T)))
# 3) rotos enormes: mantisa corta, porcentaje exacto en decimal (k/100), exponente de 15 a 308
for _ in range(6000):
    e = rng.randint(15, 306); k = rng.randint(0, 100); m = rng.randint(1, 99)
    T = float(f'{m}e{e}'); P = float(f'{m*k}e{e-2}')
    if math.isfinite(T) and math.isfinite(P): C.append(('roto_exacto', P, T))
for _ in range(6000):
    e = rng.randint(15, 308); T = rng.uniform(1, 1.7976) * 10.0 ** e
    if math.isfinite(T): C.append(('roto_azar', rng.uniform(0, 1) * T, T))
# 4) bordes
for p, t in [(0, 0), (5, 0), (0, 1), (1, 1), (0.29, 1), (290, 1000), (1e308, 1e308), (5e304, 1e305), (1e305, 3e305), (2.9e305, 1e306),
             (2.9e306, 1e307), (0.29e308, 1e308), (1e-300, 1), (0.005, 1), (0.015, 1), (1.005, 100), (1e308, 1e-300)]:
    C.append(('borde', float(p), float(t)))

def correr(js):
    src = open(js).read()
    prog = src + '\nconst C=JSON.parse(require("fs").readFileSync(0,"utf8"));console.log(JSON.stringify(C.map(([g,p,t])=>{const r=pctDown(p,t);return Number.isFinite(r)?r:String(r);})));'
    out = subprocess.run(['node', '-e', prog], input=json.dumps(C), capture_output=True, text=True, check=True).stdout
    return json.loads(out)

R = [ref(p, t) for _, p, t in C]
res = {'casos': len(C)}
for js in sys.argv[1:]:
    A = correr(js); por = {}; ej = {}
    for (g, p, t), a, r in zip(C, A, R):
        if r is None: continue
        d = por.setdefault(g, [0, 0]); d[0] += 1
        if a != r:
            d[1] += 1; e = ej.setdefault(g, [])
            if len(e) < 4: e.append({'p': repr(p), 'tt': repr(t), 'app': a, 'ref': r})
    res[js.rsplit('/', 1)[-1]] = {'por_grupo': {g: f'{v[1]} de {v[0]} distintos' for g, v in por.items()}, 'ejemplos': ej}
print(json.dumps(res, ensure_ascii=False, indent=1))
