# Ronda 2: el caso 12 de quitadas_azar.py (F4 se mueve un mes) con y sin la deuda quitada, para ver si viene de 8d.1 o de F5 A. APP=... CHROME=... python3 caso12.py
import asyncio, os, sys, json, importlib.util
def carga(n):
    s = importlib.util.spec_from_file_location(n, os.path.join(os.path.dirname(os.path.abspath(__file__)), n + '.py')); m = importlib.util.module_from_spec(s)
    src = open(s.origin, encoding='utf8').read().replace('asyncio.run(main())', ''); exec(compile(src, s.origin, 'exec'), m.__dict__); return m
F = carga('flujos_vieja'); d = F.deuda
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ['CHROME'])
        V = d('d0', 'Tarjeta Roja', 'card', 228925.0, 16000, 30); A = d('d1', 'Banco Azul', 'card', 0.0, 5000, 30)
        pv = dict(id='p1', debt='d0', date='2026-10-05', total=96000, interest=7925.0, ins=0, extra=False); pa = dict(id='p2', debt='d1', date='2026-10-05', total=126075, interest=3075.0, ins=0, extra=False)
        q = dict(id='g1', debt='q0', name='Quitada 1', date='2026-10-04', total=250000, interest=0, ins=0, extra=False)
        await F.caso(b, 'caso 12 (con la quitada)', [V, A], [q, pv, pa], 26000)
        await F.caso(b, 'caso 12 sin la quitada', [V, A], [pv, pa], 26000)
        await F.caso(b, 'caso 12 sin la quitada ni el pago de más a Banco Azul', [V], [pv], 26000)
        await F.caso(b, 'caso 12 sin la quitada; Banco Azul pagada justo (₡5,000) y Tarjeta Roja de más', [V, dict(A, balance=121075.0)], [pv, dict(pa, total=5000)], 26000)
        # lo mismo con «Me cayó plata extra»: pago normal de ₡26,000 el 5 oct (interés ₡7,925) y ₡70,000 de plata extra el 8 oct
        V2 = d('d0', 'Tarjeta Roja', 'card', 228925.0, 16000, 30); pn = dict(id='p1', debt='d0', date='2026-10-05', total=26000, interest=7925.0, ins=0, extra=False); px = dict(id='p2', debt='d0', date='2026-10-08', total=70000, interest=0, ins=0, extra=True)
        await F.caso(b, 'una tarjeta: pago normal de ₡26,000 y ₡70,000 de plata extra', [V2], [pn, px], 26000)
        await F.caso(b, 'control: la misma tarjeta sin la plata extra (saldo ₡298,925)', [dict(V2, balance=298925.0)], [pn], 26000)
        await b.close()
asyncio.run(main())
