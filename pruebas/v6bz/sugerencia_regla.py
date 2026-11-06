"""v6bz/sugerencia_regla.py · la regla PROPUESTA de 6bz.5 («la app sugiere cuánto apartar»), escrita por quien escribió el spec.
No es código de la app: la app no la tiene. Sirve para sacar los ejemplos del spec y para compararla con la referencia independiente
(v6bz/sugerencia_ref.py, escrita por otro modelo solo desde el texto de 6bz.5). Uso: python v6bz/sugerencia_regla.py"""
import math, json

def sugerir(e, f, m, D, cur='₡', hoy=(2026, 11), N=6, mitad=0.5):
    """e: lo básico al mes; f: ahorro hoy; m: ahorro al mes; D: lo que queda al mes sin ahorrar (te llega − lo básico − gastos del año − pago del plan).
    Devuelve dict con la sugerencia o el motivo de no sugerir."""
    U = 1000 if cur == '₡' else 1
    if not e > 0:
        return {'caso': 'sin_basico'}
    pasos = [(e * 12 / 52, 'goal_w'), (e, 'goal_1'), (e * 2, 'goal_2'), (e * 3, 'goal_3')]
    sig = next((p for p in pasos if f < p[0] - .005), None)
    if sig is None:
        return {'caso': 'tres_meses'}
    F = math.ceil(sig[0] - f)
    B = math.ceil(F / N / U) * U
    T = math.floor(max(0, D) * mitad / U) * U
    S = min(B, T)
    if S < U:
        return {'caso': 'no_alcanza', 'F': F, 'B': B, 'T': T}
    if m >= S:
        return {'caso': 'ya_aparta', 'F': F, 'B': B, 'T': T, 'S': S}
    n = math.ceil(F / S)
    y, mo = hoy
    k = (mo - 1) + n
    return {'caso': 'sugiere', 'meta': sig[1], 'F': F, 'B': B, 'T': T, 'S': S, 'n': n, 'llegas': f'{y + k // 12}-{k % 12 + 1:02d}'}

DEMOS = {  # medidos en la v7.105 con loadDemo(d) el 6 nov 2026 (monthParts({budget:S.budget,fund:0}))
    'base':   dict(e=800000, f=1800000, m=60000, D=101292),
    'small':  dict(e=480000, f=40000,   m=10000, D=103333),
    'house':  dict(e=1100000, f=600000, m=50000, D=237083),
    'split':  dict(e=480000, f=30000,   m=10000, D=150000),
    'tight':  dict(e=450000, f=0,       m=0,     D=-43000),
    'cuotas': dict(e=430000, f=20000,   m=10000, D=120000),
    'cards':  dict(e=650000, f=150000,  m=20000, D=113750),
}
if __name__ == '__main__':
    for k, v in DEMOS.items():
        print(k, json.dumps(sugerir(**v), ensure_ascii=False))
