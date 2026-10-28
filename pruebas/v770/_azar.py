"""_azar.py · el corredor de escenarios al azar de las pruebas de la cuenta del PRO (B). No es una prueba.
Cada prueba le pasa su comparación: fn(est, hoy, app) -> lista de diferencias (vacía si cuadra)."""
import datetime, os, random
from _v770 import azar, leer_con

DIAS = [datetime.date(2026, 10, d) for d in (1, 2, 5, 10, 14, 15, 16, 19, 20, 24, 25, 26, 29, 30, 31)] + \
       [datetime.date(2026, 11, d) for d in (1, 15, 16, 29, 30)] + [datetime.date(2027, 2, d) for d in (1, 14, 15, 16, 27, 28)] + [datetime.date(2026, 12, 31)]


async def al_azar(pg, semilla, comparar, n=None):
    n = int(os.environ.get('N') or n or 150)
    rng = random.Random(semilla)
    malos, vistos = [], 0
    for i in range(n):
        hoy = rng.choice(DIAS)
        est = azar(rng, hoy)
        app = await leer_con(pg, est, hoy)
        d = comparar(est, hoy, app)
        vistos += 1
        if d:
            malos.append({'i': i, 'hoy': hoy.isoformat(), 'dif': d[:4]})
    return vistos, malos
