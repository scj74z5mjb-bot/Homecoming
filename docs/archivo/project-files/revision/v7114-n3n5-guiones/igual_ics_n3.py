"""igual_ics_n3.py · Revisión (matemática), 12 nov · 6bs.3 punto 6: sin mes a medias y con el último pago igual a la cuota, el .ics sale byte por byte igual que
antes (DTSTAMP aparte). Aquí: el calendario ENTERO (tarjetas, préstamos, compras a cuotas y el día de pago) en estados de varias deudas, en la app de antes y
la nueva. python3 igual_ics_n3.py <app antes> <app nueva>"""
import asyncio, json, os, re, sys
sys.path.insert(0, '/tmp/claude-0/wn3/pruebas/v7114'); sys.path.insert(0, '/tmp/claude-0/wn3/pruebas/v7114/p006')
from _p006 import *  # noqa

ANTES, NUEVA = sys.argv[1], sys.argv[2]


def estados():
    out = []
    for hoy in ('2026-11-11', '2026-11-30', '2026-12-01', '2027-02-27'):
        M0 = hoy[:7]
        for due_v in (1, 20, 31):
            for pv in (0, 25000, 10000):          # tarjeta: sin pagar, pagada, a medias (no es cuota: no se parte)
                for pt in (0, 20000):              # la compra a cuotas: sin pagar o pagada entera
                    for pl in (0, 60000):
                        ds = [deuda('v', 'Visa', 'card', 300000, 25000, due_v, apr=36), deuda('p', 'Préstamo', 'loan', 1200000, 60000, 10, apr=20),
                              deuda('t', 'Tele', 'cuotas', 100000, 20000, due_v, apr=0), deuda('r', 'Refri', 'cuotas', 240000, 30000, 28, apr=0)]
                        P = []
                        if pv: P.append(pago_mes('pv', 'v', M0 + '-01', pv))
                        if pt: P.append(pago_mes('pt', 't', M0 + '-01', pt))
                        if pl: P.append(pago_mes('pl', 'p', M0 + '-01', pl))
                        out.append((hoy, est(ds, P, payday=15)))
    return out


async def correr(app):
    import _comun
    R = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        nueva = hacer_nueva(b)
        E = estados()
        por_dia = {}
        for h, e in E:
            por_dia.setdefault(h, []).append(e)
        for h, L in por_dia.items():
            ctx, pg, errs = await abrir(nueva, L[0], h)
            try:
                for e in L:
                    r = await pg.evaluate("(e)=>{S.debts=e.debts;S.payments=e.payments;S.budget=e.budget;return [remindersICS(false),remindersICS(true)]}", e)
                    R.append([re.sub(r'DTSTAMP:\S+', '', x) for x in r])
            finally:
                await ctx.close()
        await b.close()
    return R


if __name__ == '__main__':
    # _comun sirve una sola carpeta (sys.argv[1]); para la otra, cambiamos sys.argv y recargamos
    import importlib
    A = asyncio.run(correr(ANTES))
    print(json.dumps({'n': len(A)}))
    json.dump(A, open(sys.argv[3], 'w'))
