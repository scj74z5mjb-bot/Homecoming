# Prueba del revisor, v7.70 (T10, nota 16). 20 oct. dA y dB con la regla de R10 (dA = mín(debt, Σ de las filas que vencen el 15 o antes))
# contra «primero las vivas, cada una en su quincena; lo que quede del pago del mes, a las filas de deudas quitadas que vencen el 15 o antes».
# Las filas son las que dio monthPayments() de la v7.64 en sonda_k5.py y m29.py (vence, parte del plan o lo pagado, ¿quitada?). Uso: python3 t10_vivas.py
def r10(debt, f): SA = sum(p for d, p, g in f if d <= 15); dA = min(debt, SA); return dA, debt - dA
def vivas(debt, f):
    LA = sum(p for d, p, g in f if not g and d <= 15); LB = sum(p for d, p, g in f if not g and d > 15)
    a = min(debt, LA); b = min(debt - a, LB); R = debt - a - b
    GA = sum(p for d, p, g in f if g and d <= 15); ga = min(R, GA); return a + ga, debt - a - ga
E = {'1 cubierta': (50000, [(3, 60000, 1)]), '2 reparto': (50000, [(3, 30000, 1), (20, 20000, 0)]),
     '3 de más (parte 80,000)': (100000, [(10, 80000, 0), (25, 20000, 0)]), '3b sin pago': (100000, [(10, 80000, 0), (25, 20000, 0)]),
     '4 sin saldo': (50000, []), '5 a medias': (100000, [(10, 80000, 0), (25, 20000, 0)]),
     '6 quitada, dos pagos': (100000, [(12, 60000, 0), (20, 40000, 1)]), '7 quitada el 18': (50000, [(10, 20000, 0), (18, 300000, 1)]),
     'm29 con la Tarjeta': (50000, [(5, 300000, 1), (20, 20000, 0)])}
inc, a1, e1 = 1000000, 300000, 200000
for k, (debt, f) in E.items():
    x, y = r10(debt, f), vivas(debt, f)
    print(f'{k:26s} R10 dA/dB {x}  vivas primero {y}' + ('' if x == y else f'   <- distinto; cajitas (a = ₡300,000, lo básico ₡400,000): R10 {(a1 - e1 - x[0], inc - a1 - e1 - x[1])} · vivas {(a1 - e1 - y[0], inc - a1 - e1 - y[1])}'))
