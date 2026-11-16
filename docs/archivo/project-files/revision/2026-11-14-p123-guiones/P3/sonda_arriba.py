# P3-v · sonda con assert para la dirección que la sonda del juez no cubre: pago con céntimos < .50 (k=140 de barrido.py semilla 12, ₡79,283.45, bola de nieve).
# 1) la parte de F5 A de cada deuda = la de «Cuánto va» (F5 A, línea 1299; 6bh.3, 7841). 2) pagar por la interfaz ₡1 más que la fila de D0 cuenta ese ₡1 como plata extra (xc = 1), como base_f5a del modelo (sobra = 1).
# Uso: APP=/ruta/index.html python3 sonda_arriba.py  → exit 1 si falla
import asyncio, json, os, sys
from decimal import Decimal as D
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import h
sys.path.insert(0, os.environ.get('RONDA5', 'pruebas/rev761/ronda5')); import modelo as M   # RONDA5=<carpeta pruebas/rev761/ronda5 del árbol>
from playwright.async_api import async_playwright
APP = os.path.abspath(os.environ.get('APP', h.APP_ORIG)); e = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'k140.json'))); YM = h.HOY[:7]
async def main():
    base, key, _ = h.servir(APP); fallas = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=h.CHROME); ctx, pg = await h.abrir(b, base, key, h.estado(e['ds'], e['bud'], e['met'], []))
        o = await pg.evaluate(h.PARTES); plan = {r['id']: r['plan'] for r in o['rows']}
        pm = M.partes_mes(M.base_f1(e['ds'], [], YM), e['bud'], e['met'])
        for i, d in enumerate(e['ds']):
            if o['f5'][i] != plan[d['id']] or o['f5'][i] != int(pm[i]): fallas.append(f"1 · {d['name']}: F5 A ₡{o['f5'][i]:,}, «Cuánto va» ₡{plan[d['id']]:,}, modelo ₡{int(pm[i]):,}")
        fila = plan['q0']; await pg.evaluate("([id,a])=>shPay(id,a)", ['q0', fila + 1]); await pg.wait_for_timeout(400)
        await pg.click('[data-action=pay-confirm]'); await pg.wait_for_timeout(900); await h.recargar(pg)
        st = await pg.evaluate("k=>JSON.parse(localStorage.getItem(k))", key); o2 = await pg.evaluate(h.PARTES)
        pt = M.partes_mes(M.base_f1(st['debts'], st['payments'], YM), st['budget'], st['method'], int1=M.anotado(st['debts'], st['payments'], YM), orden1=M.saldos_inicio(st['debts'], st['payments'], YM))
        sobra = sum(D(str(p['total'])) for p in st['payments'] if p['debt'] == 'q0').quantize(D(1)) - pt[0]
        xc = D(str(o2['E'][0]['xc']))
        if xc != sobra: fallas.append(f"2 · D0 pagó ₡{fila + 1:,} (fila ₡{fila:,}): F5 A cuenta ₡{xc} como plata extra; con la parte de «Cuánto va» y del modelo son ₡{sobra}")
        errs = pg.errs; await ctx.close(); await b.close()
    if errs: fallas.append('consola: ' + '; '.join(errs))
    [print(x) for x in fallas]; print(json.dumps(dict(app=APP, fallas=len(fallas)))); assert not fallas
asyncio.run(main())
