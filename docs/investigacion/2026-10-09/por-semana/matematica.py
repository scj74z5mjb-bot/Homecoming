#!/usr/bin/env python3
# Matemática de «Por semana: opciones». Recalcula TODOS los montos de la página desde la fórmula (Python, Fraction,
# sin copiar el código de la maqueta) y los compara con cuatro cosas:
#   1) lo que calculó la maqueta (calc, en JS, con freeCash/paydays/daysToPay/weekAmount),
#   2) lo que muestran las capturas (el texto leído del DOM en cada cajita y cada hoja),
#   3) cada monto escrito en la página (los marcados con data-m) y que no haya montos sueltos sin marcar,
#   4) propiedades sobre miles de escenarios (nunca promete más de lo que hay; O2c sí lo hace).
# Sale con código 1 y la lista de fallas si algo no cuadra. Se usa también desde probar.py (con una página rota tiene que fallar).
#   SP=... python matematica.py [--html RUTA] [--medidas RUTA]
import os, sys, re, json, math, html, random, datetime, argparse
from fractions import Fraction as Fr
sys.dont_write_bytecode = True
SP = os.environ['SP']
ap = argparse.ArgumentParser(); ap.add_argument('--html', default=f'{SP}/por-semana/index.html'); ap.add_argument('--medidas', default=f'{SP}/por-semana/medidas.json'); A = ap.parse_args()
fallas = []; n_ok = [0]
def ck(nombre, esperado, visto):
    if esperado == visto: n_ok[0] += 1
    else: fallas.append(f'{nombre}: la fórmula da {esperado!r} y se ve {visto!r}')
def ck_true(nombre, cond, detalle=''):
    if cond: n_ok[0] += 1
    else: fallas.append(f'{nombre}: no se cumple {detalle}')

# ------------------------------------------------------------------ las fórmulas (en palabras simples; ₡ = redondeo al millar, $ no entra)
def piso(x): return math.floor(Fr(x))
def mil(x): return piso(Fr(x) / 1000) * 1000
def cen(x): return piso(Fr(x) / 100) * 100
def por_dia(queda, dias): return piso(Fr(queda, dias))                     # lo que queda ÷ días, hacia abajo
def S1a(free, ciclo): return mil(7 * por_dia(free, ciclo))                   # parejo en el mes (la cuenta de hoy, weekAmount)
def S1b(free, ciclo): return cen(por_dia(free, ciclo))                       # por día
def S1c(free, ciclo, faltan): return mil(por_dia(free, ciclo) * faltan)      # hasta el día de pago, si gastaste parejo
def S1d(N, faltan):                                                          # con lo que la persona anotó hoy
    return mil(7 * por_dia(N, faltan))
def S2a(free, gastado, faltan): return mil(7 * por_dia(free - gastado, faltan)) if free - gastado > 0 else 0
def O2c(free, faltan): return mil(7 * por_dia(free, faltan))                 # lo que se eligió y no cuadra
def con_tope(queda, faltan):                                                 # regla propuesta: con menos de 7 días no hay «por semana»; sale lo que queda hasta el pago
    return ('hasta', mil(queda)) if faltan < 7 else ('semana', mil(7 * por_dia(queda, faltan)))

# ------------------------------------------------------------------ el ejemplo base, con fechas calculadas aquí (no leídas de la maqueta)
HOY = datetime.date(2026, 10, 5); PAGO = 24
ultimo = datetime.date(2026, 9, PAGO); siguiente = datetime.date(2026, 10, PAGO)
CICLO = (siguiente - ultimo).days; FALTAN = (siguiente - HOY).days
M = json.load(open(A.medidas, encoding='utf-8')); c = M['calc']
P = c['partes']; FREE = P['inc'] - P['ess'] - P['debt'] - P['fund'] - P['yr']
G = 20000; N = 30000
ck('días del período', CICLO, c['ciclo']); ck('días que faltan', FALTAN, c['dias']); ck('lo que te queda = ingreso − básicos − deudas − ahorro − año', FREE, c['free'])
ck('weekAmount() real de la maqueta = S1a', S1a(FREE, CICLO), c['real'])
num = lambda t: int(re.search(r'\d[\d,]*', t.replace('−', '')).group().replace(',', ''))
ESP = {  # lo que tiene que decir cada cosa
 'free': FREE,
 'S1a.dia': por_dia(FREE, CICLO), 'S1a.raw': 7 * por_dia(FREE, CICLO), 'S1a.caja': S1a(FREE, CICLO),
 'S1b.dia': por_dia(FREE, CICLO), 'S1b.caja': S1b(FREE, CICLO),
 'S1c.dia': por_dia(FREE, CICLO), 'S1c.raw': por_dia(FREE, CICLO) * FALTAN, 'S1c.caja': S1c(FREE, CICLO, FALTAN),
 'S1d.N': N, 'S1d.porDia': por_dia(N, FALTAN), 'S1d.raw': 7 * por_dia(N, FALTAN), 'S1d.caja': S1d(N, FALTAN),
 'S2a.G': G, 'S2a.queda': FREE - G, 'S2a.porDia': por_dia(FREE - G, FALTAN), 'S2a.raw': 7 * por_dia(FREE - G, FALTAN), 'S2a.caja': S2a(FREE, G, FALTAN),
 'O2c.caja': O2c(FREE, FALTAN), 'O2c.promete': por_dia(FREE, FALTAN) * FALTAN, 'O2c.queda': FREE - G,
 'borde.dias': 3, 'borde.queda': FREE - G, 'borde.sinTope': S2a(FREE, G, 3), 'borde.tope': con_tope(FREE - G, 3)[1],
 'S1b.minimo': next(f for f in range(1, 10**5) if S1b(f, CICLO) > 0), 'S1c.pasados': CICLO - FALTAN, 'ciclo': CICLO, 'faltan': FALTAN,
}
ck('S1c: días ya pasados + días que faltan = días del período', CICLO, ESP['S1c.pasados'] + FALTAN)
ck('con tope: con 3 días sale «hasta», no «por semana»', 'hasta', con_tope(FREE - G, 3)[0]); ck('con tope: con 19 días sale «semana»', 'semana', con_tope(FREE - G, 19)[0])
# 1) lo que calculó la maqueta
for k, ruta in (('S1a.dia', ('S1a', 'dia')), ('S1a.raw', ('S1a', 'raw')), ('S1a.caja', ('S1a', 'sem')), ('S1b.dia', ('S1b', 'dia')), ('S1b.caja', ('S1b', 'cen')), ('S1c.dia', ('S1c', 'dia')), ('S1c.raw', ('S1c', 'raw')), ('S1c.caja', ('S1c', 'mil')),
                ('S1c.pasados', ('S1c', 'pasados')), ('S1d.porDia', ('S1d', 'porDia')), ('S1d.raw', ('S1d', 'raw')), ('S1d.caja', ('S1d', 'sem')), ('S2a.queda', ('S2a', 'queda')), ('S2a.porDia', ('S2a', 'porDia')), ('S2a.raw', ('S2a', 'raw')),
                ('S2a.caja', ('S2a', 'sem')), ('O2c.caja', ('O2c', 'sem')), ('O2c.promete', ('O2c', 'promete')), ('borde.sinTope', ('borde', 'sem')), ('borde.tope', ('borde', 'tope')), ('borde.queda', ('borde', 'queda'))):
    ck('maqueta (JS) ' + k, ESP[k], c[ruta[0]][ruta[1]])
# 2) lo que muestran las capturas: cajita (texto leído del DOM) y filas de cada hoja
for k, ruta in (('S1a', 'S1a.caja'), ('S1b', 'S1b.caja'), ('S1c', 'S1c.caja'), ('S1d', 'S1d.caja'), ('S2a', 'S2a.caja')):
    ck('cajita ' + k, ESP[ruta], num(M['dom'][k][1]))
FILAS = {'S1a': ['free', 'S1a.dia', 'S1a.raw', 'S1a.caja'], 'S1b': ['free', 'S1b.dia', 'S1b.caja'], 'S1c': ['free', 'S1c.dia', 'faltan', 'S1c.raw', 'S1c.caja'],
         'S1d': ['S1d.N', 'S1d.porDia', 'S1d.raw', 'S1d.caja'], 'S2a': ['free', 'S2a.G', 'S2a.queda', 'S2a.porDia', 'S2a.raw', 'S2a.caja']}
for k, claves in FILAS.items():
    vistas = [num(t) for t in M['hoja_dom'][k]['filas']]
    ck('hoja ' + k + ': filas', [ESP[x] for x in claves], vistas)
    # cada fila sale de la anterior: la cuenta se puede seguir con la calculadora
ck('hoja S2a: lo que te queda hoy = lo del mes − lo gastado', num(M['hoja_dom']['S2a']['filas'][0]) - num(M['hoja_dom']['S2a']['filas'][1]), num(M['hoja_dom']['S2a']['filas'][2]))
ck('hoja S1a: por 7 días = por día × 7', num(M['hoja_dom']['S1a']['filas'][1]) * 7, num(M['hoja_dom']['S1a']['filas'][2]))
ck('hoja S1c: por día × días que faltan', num(M['hoja_dom']['S1c']['filas'][1]) * num(M['hoja_dom']['S1c']['filas'][2]), num(M['hoja_dom']['S1c']['filas'][3]))
# 3) la página: cada monto marcado con data-m y ningún monto suelto
T = open(A.html, encoding='utf-8').read()
cuerpo = T.split('<script>')[0]
vistos = {}
for k, v in re.findall(r'<span class="m" data-m="([^"]+)">(.*?)</span>', cuerpo, flags=re.S):
    t = html.unescape(re.sub(r'<[^>]+>', '', v)); vistos.setdefault(k, []).append(t)
for k, ts in vistos.items():
    if k not in ESP: fallas.append(f'la página marca «{k}» y no hay fórmula para ese monto'); continue
    for t in ts: ck('página ' + k, ESP[k], num(t))
faltan_en_pagina = [k for k in ESP if k not in vistos and k not in ('free', 'S1c.pasados', 'ciclo', 'faltan', 'O2c.queda', 'borde.dias')]
ck_true('la página dice cada monto de las cinco opciones', not faltan_en_pagina, f'faltan en la página: {faltan_en_pagina}')
sin_marca = re.sub(r'<span class="m" data-m="[^"]+">.*?</span>', '', cuerpo, flags=re.S)
sueltos = re.findall(r'₡\s?\d[\d,]*', html.unescape(re.sub(r'<[^>]+>', ' ', sin_marca)))
ck_true('ningún monto en ₡ sin marcar', not sueltos, f'montos sueltos: {sueltos[:5]}')
# 4) propiedades sobre muchos escenarios (semilla fija)
rnd = random.Random(7); viol_O2c = viol_S2a = viol_S2a_sin_tope = 0; probados = 0
for _ in range(20000):
    free = rnd.randint(1, 4_000_000); ciclo = rnd.choice([28, 29, 30, 31]); faltan = rnd.randint(1, ciclo); gast = rnd.choice([0, rnd.randint(0, 2 * free)])
    ex = Fr(7 * free, ciclo)
    a = S1a(free, ciclo); ck_true('S1a nunca pasa de lo exacto', a <= ex, f'{free},{ciclo}'); ck_true('S1a pierde menos de ₡1,007', ex - a < 1007, f'{free},{ciclo}')
    ck_true('S1a: las semanas del período suman menos que lo que queda', Fr(a * ciclo, 7) <= free, f'{free},{ciclo}')
    b = S1b(free, ciclo); ck_true('S1b no pasa de lo exacto', b <= Fr(free, ciclo) and Fr(free, ciclo) - b < 101, f'{free},{ciclo}')
    cc = S1c(free, ciclo, faltan); ck_true('S1c no pasa de lo exacto', cc <= Fr(free * faltan, ciclo), f'{free},{ciclo},{faltan}')
    ck_true('S1c: lo parejo ya gastado + S1c no pasa de lo que queda del mes', por_dia(free, ciclo) * (ciclo - faltan) + cc <= free, f'{free},{ciclo},{faltan}')
    queda = free - gast
    if queda > 0 and faltan >= 7:
        s = S2a(free, gast, faltan); ck_true('S2a nunca promete más de lo que queda', Fr(s * faltan, 7) <= queda, f'{free},{gast},{faltan}')
        ck_true('S2a con gasto 0 es la cuenta de O2c', gast != 0 or s == O2c(free, faltan), f'{free},{faltan}')
        ck_true('S1d con lo anotado = S2a con ese gasto', S1d(queda, faltan) == s, f'{queda},{faltan}')
        probados += 1
        o = O2c(free, faltan)
        if Fr(o * faltan, 7) > queda: viol_O2c += 1
        if Fr(s * faltan, 7) > queda: viol_S2a += 1
    if queda > 0 and faltan < 7:
        sin = S2a(free, gast, faltan); t = con_tope(queda, faltan)
        ck_true('con menos de 7 días el tope sale «hasta» y no pasa de lo que queda', t[0] == 'hasta' and t[1] <= queda, f'{queda},{faltan}')
        if sin > queda: viol_S2a_sin_tope += 1
ck_true('O2c SÍ promete más de lo que queda cuando ya se gastó algo (eso la descarta)', viol_O2c > 0, f'violaciones de O2c: {viol_O2c}')
ck_true('S2a nunca lo hace', viol_S2a == 0, f'violaciones de S2a: {viol_S2a}')
ck_true('sin el tope de 7 días, «por semana» SÍ pasaría de lo que queda (por eso el tope)', viol_S2a_sin_tope > 0, f'{viol_S2a_sin_tope}')
print(f'comprobaciones que cuadran: {n_ok[0]} · escenarios con 7+ días probados: {probados} · O2c promete de más en {viol_O2c} de ellos, S2a en {viol_S2a} · sin tope, con menos de 7 días pasaría de lo que queda en {viol_S2a_sin_tope}')
if fallas:
    print('FALLAN %d:' % len(fallas)); [print('  -', f) for f in fallas[:25]]; sys.exit(1)
print('matematica.py: todo cuadra')
