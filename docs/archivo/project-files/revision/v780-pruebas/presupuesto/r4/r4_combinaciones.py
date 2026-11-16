# Prueba del revisor · las 8 combinaciones de P1, P2 y P4 del borrador del presupuesto PRO (claude/dreamy-faraday-wt46rh @ f91a8b6).
# Escrita desde el texto, sin leer el JS. 28 oct 2026. Solo lee.
# Uso: python3 -I r4_combinaciones.py
# Para cada combinación y cada día de pago (15, 24, 30), recorre día por día un período de pago con gastos fijos y mira:
#  - «Lo que te queda» que se ve (P4 A: free; P4 B: free − G) y «Por semana» r (solo P1 B: free − Gs).
#  - Propiedad: entre un día de pago y el siguiente no entra plata, así que esos números nunca suben. Cada subida es un hueco.
#  - Propiedad: lo que se gastó en el período anterior no baja los números del período nuevo.
import json
from datetime import date, timedelta
IDS = ['casa', 'comida', 'pasajes', 'familia', 'gustos']
GRP = {'casa': 380000, 'comida': 220000, 'pasajes': 90000, 'familia': 60000, 'gustos': 50000}; M = sum(GRP.values())
FREE = 250000

def dia_pago(y, m, p):
    ult = (date(y + (m == 12), m % 12 + 1, 1) - timedelta(days=1)).day
    return date(y, m, min(p, ult))

def ultimo_pago(hoy, p):
    L = dia_pago(hoy.year, hoy.month, p)
    if L > hoy:
        y, m = (hoy.year - 1, 12) if hoy.month == 1 else (hoy.year, hoy.month - 1)
        L = dia_pago(y, m, p)
    return L

def ventana(hoy, p2, p):
    return (hoy.replace(day=1), hoy) if p2 == 'A' else (ultimo_pago(hoy, p), hoy)

def numeros(gastos, hoy, p1, p2, p4, p):
    ini, fin = ventana(hoy, p2, p)
    v = [x for x in gastos if ini <= x[0] <= fin]
    Sg = sum(a for d, a, k in v if k != 'otros'); O = sum(a for d, a, k in v if k == 'otros')
    if p4 == 'A':
        X = M - Sg - O; G = 0; Gs = max(0, Sg + O - M)
    else:
        X = M - Sg; G = max(0, Sg - M) + O; Gs = G
    queda = FREE - G
    semana_r = FREE - Gs if p1 == 'B' else None
    return {'X': X, 'queda': queda, 'r': semana_r}

def recorrer(p1, p2, p4, p):
    # Período de pago de octubre a noviembre de 2026 para el día p, con un período antes para ver el arrastre.
    L0 = dia_pago(2026, 9, p); L1 = dia_pago(2026, 10, p); L2 = dia_pago(2026, 11, p)
    # Gastos: en el período anterior, ₡150,000 en «Otros» y ₡700,000 en Casa y Comida (se pasa ₡-; da G); en el período nuevo, ₡100,000 en «Otros» el día después del pago.
    ant = L1 - timedelta(days=3)
    gastos = [(ant, 150000, 'otros'), (ant, 500000, 'casa'), (ant, 350000, 'comida'), (L1 + timedelta(days=1), 100000, 'otros')]
    subidas = []; arrastre = []
    prev = None; d = L1
    while d < L2:
        n = numeros(gastos, d, p1, p2, p4, p)
        if prev is not None:
            for k in ('queda', 'r'):
                if n[k] is not None and prev[k] is not None and n[k] > prev[k]:
                    subidas.append({'dia': str(d), 'que': k, 'de': prev[k], 'a': n[k]})
        if d == L1:  # el día de pago: no debería cargar nada del período anterior
            limpio = numeros([], d, p1, p2, p4, p)
            for k in ('queda', 'r'):
                if n[k] is not None and n[k] != limpio[k]:
                    arrastre.append({'dia': str(d), 'que': k, 'se_ve': n[k], 'sin_lo_de_antes': limpio[k]})
        prev = n; d += timedelta(days=1)
    return subidas, arrastre

out = {}
for p in (15, 24, 30):
    for p1 in 'AB':
        for p2 in 'AB':
            for p4 in 'AB':
                s, a = recorrer(p1, p2, p4, p)
                out.setdefault(f'pago_{p}', {})[f'P1{p1}_P2{p2}_P4{p4}'] = {'huecos': len(s) + len(a), 'subidas_sin_plata': s[:2], 'arrastre_del_periodo_anterior': a[:2]}
resumen = {k: sorted([c for c, v in d.items() if v['huecos'] > 0]) for k, d in out.items()}
print(json.dumps({'combinaciones_con_huecos': resumen, 'detalle': out}, ensure_ascii=False, indent=1))
