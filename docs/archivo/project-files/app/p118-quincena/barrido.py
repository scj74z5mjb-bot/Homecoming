"""P118 · comprueba en la app real lo que la regla A da por hecho: desde el 16, «primera + segunda» de la hoja (q1' + q2') es
al colón «Lo que te queda» (leftNow) y lo que dice Hoy; del 1 al 15 la cajita nunca pasa del mes. Estados al azar con deudas,
pagos, gastos del año, gastos anotados en grupos y «Otros», día de pago al azar. No cambia la app.
Uso: CHROME=... python3 barrido.py [carpeta-de-la-app] [n por fecha]"""
import asyncio, json, os, random, sys
WT = os.environ.get('WT', '/tmp/claude-0/wt118')
APPDIR = sys.argv[1] if len(sys.argv) > 1 else os.path.join(WT, 'app')
N = int(sys.argv[2]) if len(sys.argv) > 2 else 40
sys.argv[1:] = [APPDIR]
sys.path.insert(0, os.path.join(WT, 'pruebas', 'v780'))
from _v780 import hacer_nueva, est_base, gasto, esperar, CHROME, deuda, KEY_POR_DEFECTO  # noqa: E402
from playwright.async_api import async_playwright  # noqa: E402

FECHAS = ['2026-10-03', '2026-10-15', '2026-10-16', '2026-10-24', '2026-10-31']
KS = ['casa', 'comida', 'pasajes', 'familia', 'gustos', 'otros']


def estado_al_azar(rnd, hoy):
    inc = rnd.choice([400000, 650000, 1000000, 1250000, 2300000])
    ess = rnd.randrange(100000, inc, 5000)
    e = est_base(on=rnd.random() < .5, q={'on': True, 'a': rnd.randrange(50000, inc - 1, 25000) if inc > 100000 else 1},
                 salary=inc, essentials=ess, payday=rnd.choice([1, 5, 15, 16, 24, 30, 31]))
    e['fund'] = {'balance': 0, 'monthly': rnd.choice([0, 25000, 100000, 200000])}
    nd = rnd.choice([0, 0, 1, 2, 3])
    e['debts'] = [deuda(f'd{i}', f'Deuda {i}', rnd.choice(['tarjeta', 'prestamo']), rnd.randrange(100000, 3000000, 1000),
                        rnd.randrange(10000, 90000, 1000), rnd.randint(1, 31)) for i in range(nd)]
    e['budget'] = sum(d['min'] for d in e['debts']) + rnd.choice([0, 20000, 50000])
    e['yearly'] = [{'id': 'y1', 'name': 'Marchamo', 'amount': rnd.choice([0, 120000, 360000]), 'month': rnd.randint(1, 12)}] if rnd.random() < .4 else []
    y, mth = hoy[:4], hoy[5:7]
    gs = []
    for i in range(rnd.randint(0, 6)):
        d = f'{y}-{mth}-{rnd.randint(1, int(hoy[8:10])):02d}' if rnd.random() < .8 else f'{y}-09-{rnd.randint(1, 30):02d}'
        gs.append(gasto(i, d, rnd.randrange(1000, 400000, 500), rnd.choice(KS)))
    e['pro']['g'] = gs
    return e


async def main():
    rnd = random.Random(118); out = {'casos': 0, 'sin_quincena': 0, 'mal_A_igual_mes': [], 'mal_hoy_pantalla': [], 'mal_h1_no_pasa_mes': [], 'errores': [], 'control_regla_de_hoy_distinta_del_mes_desde_16': 0, 'control_te_falta_con_mes_alcanza_desde_16': 0}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ.get('CHROME') or CHROME); nueva = hacer_nueva(b)
        for f in FECHAS:
            ctx, pg, errs = await nueva(W=440, H=956, est=estado_al_azar(rnd, f), reloj=f + 'T10:00:00-06:00')
            for i in range(N):
                e = estado_al_azar(rnd, f)
                await pg.evaluate("([k,v])=>{localStorage.setItem(k,v)}", [KEY_POR_DEFECTO, json.dumps(e)])
                await pg.reload(); await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
                v = await pg.evaluate(r"""()=>{const Q=proQuin();if(!Q)return null;tab='today';render(true);
                  const u=document.getElementById('untilCard');const N=s=>String(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
                  return {h:Q.h,q1p:Q.q1p,q2p:Q.q2p,left:leftNow(),hoy:u?N(u.innerText):'',m:money(Math.abs(leftNow()))}}""")
                out['casos'] += 1
                if v is None:
                    out['sin_quincena'] += 1; continue
                if v['h'] == 2 and abs(v['q1p'] + v['q2p'] - v['left']) > 1e-9:
                    out['mal_A_igual_mes'].append((f, v))
                if v['h'] == 2 and v['q2p'] + min(0, v['q1p']) != v['left']:
                    out['control_regla_de_hoy_distinta_del_mes_desde_16'] += 1
                if v['h'] == 2 and v['q2p'] + min(0, v['q1p']) < 0 <= v['left']:
                    out['control_te_falta_con_mes_alcanza_desde_16'] += 1
                if v['m'] not in v['hoy']:
                    out['mal_hoy_pantalla'].append((f, v))
                if v['h'] == 1 and v['q1p'] + min(0, v['q2p']) > v['left'] + 1e-9:
                    out['mal_h1_no_pasa_mes'].append((f, v))
            out['errores'] += errs
            await ctx.close()
        await b.close()
    print(json.dumps(out, ensure_ascii=False, indent=1)[:4000])

asyncio.run(main())
