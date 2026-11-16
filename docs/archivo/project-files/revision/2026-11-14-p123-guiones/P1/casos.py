# P1 · casos con deudas quitadas en el borde Σmínimos ≤ pago al colón < Σmínimos + lo de las quitadas (8d.1 «Piso», 6bh.3 «Modo corto»).
# Hoy 2026-10-14. Cada caso: deudas de hoy, pagos del mes, pago al mes, orden.
def card(i, name, bal, apr, mn, typ='card', ins=0):
    return dict(id='d%d' % i, onb=False, name=name, type=typ, balance=bal, apr=apr, min=mn, due=15, ins=ins)

def quitada(total, debt='q0', name='Quitada 1', date='2026-10-05'):
    return dict(id='g' + debt + str(total), debt=debt, name=name, date=date, total=total, interest=0, ins=0, extra=False)

CASOS = {
    # El caso de App (informe, P1): T debe 100.60 con mínimo 99.30; tres tarjetas con mínimo 50.01; pago 300; 100 a una quitada.
    'T': dict(debts=[card(0, 'Tarjeta T', 100.60, 0, 99.30), card(1, 'Tarjeta A', 1000, 0, 50.01), card(2, 'Tarjeta B', 1000, 0, 50.01), card(3, 'Tarjeta C', 1000, 0, 50.01)],
              payments=[quitada(100)], budget=300, method='snowball'),
    # Caso para lo que se ve: T es la última; la otra termina este mes con su mínimo hacia arriba.
    'V': dict(debts=[card(0, 'Tarjeta T', 100.60, 0, 99.30), card(1, 'Tarjeta C', 50.01, 0, 60)],
              payments=[quitada(100)], budget=200, method='snowball'),
    # El mismo borde con montos de verdad: préstamo al 12 % y tarjeta al 36 %.
    'V2': dict(debts=[card(0, 'Préstamo', 19803.27, 12, 20000.45, typ='loan'), card(1, 'Tarjeta', 14500.20, 36, 15000)],
               payments=[quitada(20000)], budget=50000, method='snowball'),
    # Control: el mismo V2 con pago al mes que sí alcanza los mínimos después de la quitada (fuera del borde): las dos lecturas tienen que coincidir.
    'V2fuera': dict(debts=[card(0, 'Préstamo', 19803.27, 12, 20000.45, typ='loan'), card(1, 'Tarjeta', 14500.20, 36, 15000)],
                    payments=[quitada(10000)], budget=50000, method='snowball'),
    # Para la pregunta 3: W debe 49.50 con mínimo 49.80 (debe menos que su mínimo, pero ⌈49.50⌉ = 50 ≥ 49.80).
    'W': dict(debts=[card(0, 'Tarjeta T', 100.60, 0, 99.30), card(1, 'Tarjeta W', 49.50, 0, 49.80), card(2, 'Tarjeta A', 1000, 0, 50.01)],
              payments=[quitada(100)], budget=300, method='snowball'),
    # «Lo de más va a» en el mes 2: con T en ₡0.60 al final del mes, A queda a ₡0.01 de terminar; con T en ₡0, A termina y sobran ₡0.59 para B.
    'N': dict(debts=[card(0, 'Tarjeta T', 100.60, 0, 99.30), card(1, 'Tarjeta A', 300.40, 0, 50.01), card(2, 'Tarjeta B', 5000, 0, 50.01)],
              payments=[quitada(100)], budget=300, method='snowball'),
    # Control fuera de P1 (sin deudas quitadas, sin modo corto): una sola tarjeta que el pago del mes deja en ₡0.30 al céntimo.
    'S': dict(debts=[card(0, 'Tarjeta S', 1000.30, 0, 50)], payments=[], budget=1000, method='snowball'),
    # Como V, pero T queda debiendo ₡1.60 después de su mínimo (₡1 o más: «Ya pagué» no lo borra, 6y.2): ahí «en 1 mes» es lo cierto.
    'V3': dict(debts=[card(0, 'Tarjeta T', 101.60, 0, 99.30), card(1, 'Tarjeta C1', 50.01, 0, 60), card(2, 'Tarjeta C2', 50.01, 0, 60), card(3, 'Tarjeta C3', 50.01, 0, 60)],
               payments=[quitada(100)], budget=300, method='snowball'),
}

def estado(c, lang='es'):
    return {'lang': lang, 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': '', 'nameAsked': True, 'salary': 900000, 'hours': 173, 'essentials': 400000, 'payday': 30,
            'budget': c['budget'], 'method': c['method'], 'planDone': True, 'debts': c['debts'], 'fund': {'balance': 0, 'monthly': 0}, 'yearly': [], 'aguinaldo': 0,
            'payments': c['payments'], 'toured': True, 'tips': {'today': True, 'debts': True, 'money': True, 'progress': True}}
