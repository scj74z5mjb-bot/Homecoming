"""_azar780.py · estados al azar (semilla fija) para las pruebas de la v7.80. No es una prueba.

Cada estado es un `S` completo con la forma que guarda la app (lista6l/_comun.estado), con el PRO prendido o no, grupos buenos o no (B0), sin
salario o sin lo básico (B1b), gastos de antes, de dentro y de después del período, y nombres y colores de todo tipo.
"""
import datetime, os, random, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v780 import IDS, OTROS, COLORES, deuda, estado, periodo  # noqa: E402

NOMBRES_RAROS = ['<b>negrita</b>', 'a&amp;b', '"><img src=x onerror=alert(1)>', "O'Brien", 'Gastos del carro y la moto 123', 'Súper', '🍎 Frutas',
                 'x' * 30, '<script>1</script>']


def partir(rng, total, n=5, ceros=0.2):
    """Parte `total` en n enteros ≥ 0 que suman total; algunos en 0 con probabilidad `ceros`."""
    if total <= 0:
        return [0] * n
    vivos = [i for i in range(n) if rng.random() > ceros] or [rng.randrange(n)]
    cortes = sorted(rng.randint(0, total) for _ in range(len(vivos) - 1))
    partes = [b - a for a, b in zip([0] + cortes, cortes + [total])]
    out = [0] * n
    for i, p in zip(vivos, partes):
        out[i] = p
    return out


def estado_azar(rng, i):
    """Devuelve (estado, reloj ISO, hoy)."""
    dolar = rng.random() < 0.10
    k = 1000 if not dolar else 2
    lang = 'en' if rng.random() < 0.25 else 'es'
    tema = 'dark' if rng.random() < 0.4 else 'light'
    payday = rng.choice([15, 15, 24, 24, 30, 30, 31, 1, 5, 10, 28, 29, rng.randint(1, 31)])
    hoy = datetime.date(2026, 9, 1) + datetime.timedelta(days=rng.randint(0, 220))
    reloj = f'{hoy.isoformat()}T10:00:00-06:00'
    salary = 0 if rng.random() < 0.04 else rng.randint(500, 3200) * k + rng.choice([0, 0, 0, 137, 500])
    if salary and rng.random() < 0.5:
        salary = (salary // k) * k
    ess = 0 if (rng.random() < 0.04 or salary == 0) else int(salary * rng.choice([rng.uniform(0.25, 0.9), rng.uniform(0.25, 0.9), rng.uniform(0.9, 1.2)]))
    if ess and rng.random() < 0.5:
        ess = max(1, (ess // k) * k)
    debts, budget = [], 0
    if rng.random() < 0.35 and salary:
        nd = rng.randint(1, 3)
        for j in range(nd):
            bal = rng.randint(50, 3000) * k
            mn = max(1, int(bal * rng.uniform(0.03, 0.06)))
            debts.append(deuda(f'd{j}', f'Deuda {j}', rng.choice(['card', 'loan']), bal, mn, rng.randint(1, 28), apr=rng.choice([0, 12, 24, 36])))
        budget = sum(d['min'] for d in debts) + rng.choice([0, 0, rng.randint(1, 60) * k])
    else:
        budget = rng.choice([0, rng.randint(0, 200) * k])
    fund = rng.choice([0, 0, rng.randint(1, 15) * 10 * (k // 10 if k >= 10 else 1) if not dolar else rng.randint(1, 100)])
    yearly = [{'id': f'y{j}', 'name': f'Gasto {j}', 'amount': rng.randint(12, 360) * k, 'month': rng.randint(1, 12)} for j in range(rng.choice([0, 0, 1, 2]))]
    e = estado(debts, [], fund={'balance': 0, 'monthly': fund, 'log': []}, yearly=yearly, salary=salary, essentials=ess, payday=payday,
               budget=budget, name='Ana', lang=lang, theme=tema, cur='$' if dolar else '₡')
    e['tips'] = {'today': True, 'debts': True, 'money': True, 'pro': True, 'savings': True, 'progress': True, 'progress2': True}
    e['toured'] = True
    # el PRO
    on = rng.random() < 0.85
    pro = {'on': on, 'g': [], 'q': {'on': False, 'a': 0}}
    forma = rng.random()
    if forma < 0.62 and ess > 0:
        a = partir(rng, ess, 5, 0.2)
        pro['grp'] = _grupos(rng, a)
    elif forma < 0.80 and ess > 0:                                       # los montos no suman lo básico (B0)
        a = partir(rng, max(1, int(ess * rng.choice([0.5, 0.9, 1.1, 1.5]))), 5, 0.2)
        if sum(a) == ess:
            a[0] += 1
        pro['grp'] = _grupos(rng, a)
    elif forma < 0.88:
        pro['grp'] = _grupos(rng, [0, 0, 0, 0, 0])                       # Σ a = 0 (B0)
    elif forma < 0.94 and ess > 0:
        pro['grp'] = _grupos(rng, partir(rng, ess, 5, 0.2))              # buenos, también sin salario
    # forma >= 0.94: sin grp, como un S.pro de la v7.70
    L, N, dias = periodo(hoy, payday)
    base = max(ess, 1000 * (1 if not dolar else 1))
    n = rng.choice([0, 0, 3, 8, 15, 25])
    for j in range(n):
        r = rng.random()
        if r < 0.68:
            d = L + datetime.timedelta(days=rng.randint(0, max(0, (hoy - L).days)))
        elif r < 0.88:
            d = L - datetime.timedelta(days=rng.randint(1, 38))
        else:
            d = hoy + datetime.timedelta(days=rng.randint(1, 8))
        k_ = rng.choice(IDS + IDS + [OTROS]) if rng.random() > 0.15 else OTROS
        a_ = max(1, int(base / 5 * rng.uniform(0.02, 1.8)))
        pro['g'].append({'id': f'x{j}', 'd': d.isoformat(), 'a': a_, 'k': k_, 'm': rng.choice(['', 'AUTOMERCADO', 'Súper', 'Taxi']), 'src': rng.choice(['mano', 'pegado'])})
    if rng.random() < 0.3 and salary > 1:
        pro['q'] = {'on': True, 'a': rng.randint(1, max(1, salary - 1))}
    e['pro'] = pro
    return e, reloj, hoy


def _grupos(rng, a):
    nombres = rng.random() < 0.25
    out = []
    for j, i in enumerate(IDS):
        out.append({'id': i, 'n': rng.choice(NOMBRES_RAROS) if nombres and rng.random() < 0.5 else '', 'a': a[j], 'c': rng.choice(COLORES)})
    return out


def lote(semilla, n):
    rng = random.Random(semilla)
    return [estado_azar(rng, i) for i in range(n)]
