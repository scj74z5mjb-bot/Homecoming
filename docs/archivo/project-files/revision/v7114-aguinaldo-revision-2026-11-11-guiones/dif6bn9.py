"""Revisión · control de 6bn.7 («restando») y 6bn.9 («Lo que sobra») con estados reales, leído en la hoja.
Uso: python3 dif6bn9.py <app_vieja> <app_nueva> <salida.jsonl> [desde] [hasta]
Estados: los 1,032 del control de 6bn.2 (dif6bn2.py, 500 al azar con semilla 6202), 300 más al azar (semilla 9909),
y 120 sin deudas (los mismos datos de 120 de esos, sin deudas ni pagos).
Por estado guarda: la hoja en la app vieja; en la nueva, la hoja sin elegir, y la hoja después de TOCAR «A tu ahorro» si sale
«Lo que sobra» (si no sale, con S.aguiSobra='fund' puesto a mano y la hoja abierta otra vez); y de la nueva, la deuda de la sugerencia
y su wiNeed. Solo lee la app."""
import sys, json, asyncio, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r9base import *

def casos():
    if os.environ.get('MANO'):   # los 21 casos armados a mano de r9casos.py
        g = {'__file__': os.path.join(os.path.dirname(os.path.abspath(__file__)), 'r9casos.py')}; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'r9casos.py')).read().split('async def main')[0], g)
        return [dict(id='mano_' + cid, hoy='2026-12-05', est=est) for cid, est in g['CASOS']]
    out = fijos()
    rng = random.Random(6202); out += [gen(rng, i) for i in range(500)]
    rng = random.Random(9909); extra = [gen(rng, i) for i in range(300)]
    for c in extra: c['id'] = 'b9' + c['id']
    out += extra
    for c in extra[:120]:
        e = json.loads(json.dumps(c['est'])); e['debts'] = []; e['payments'] = []; e['budget'] = 0
        out.append(dict(id='sd' + c['id'], hoy=c['hoy'], est=e))
    return out

async def uno(pv, pn, bv, bn, c):
    r = {'id': c['id'], 'hoy': c['hoy'], 'est': c['est']}
    await cargar(pv, bv, c['hoy'], c['est']); r['vieja'] = await hoja(pv)
    await cargar(pn, bn, c['hoy'], c['est']); r['col'] = await pn.evaluate(COL); r['R'] = await hoja(pn)
    if r['R'] and r['R']['pick']:
        r['T'] = await tocar(pn, 'fund'); r['T_modo'] = 'tocado'
    else:
        await pn.evaluate("()=>{S.aguiSobra='fund';save()}")
        r['T'] = await hoja(pn); r['T_modo'] = 'puesto'
    return r

async def trabajador(br, bv, bn, cs, sal, lock):
    pv, ev = await nueva(br); pn, en = await nueva(br)
    for c in cs:
        ev.clear(); en.clear()
        try:
            r = await uno(pv, pn, bv, bn, c)
        except Exception as ex:
            r = {'id': c['id'], 'excepcion': repr(ex)[:300], 'est': c['est']}
        r['err'] = [e for e in ev + en if '404' not in e]
        r['err404'] = sum('404' in e for e in ev + en)
        async with lock:
            sal.write(json.dumps(r, ensure_ascii=False) + '\n'); sal.flush()

async def main():
    av, an, out = sys.argv[1:4]
    cs = casos()
    d0 = int(sys.argv[4]) if len(sys.argv) > 4 else 0
    d1 = int(sys.argv[5]) if len(sys.argv) > 5 else len(cs)
    cs = cs[d0:d1]
    bv, bn = servir(av), servir(an)
    par = int(os.environ.get('PAR', '2')); lock = asyncio.Lock()
    with open(out, 'a') as sal:
        async with async_playwright() as p:
            br = await p.chromium.launch(executable_path=CHROME, args=['--no-sandbox'])
            await asyncio.gather(*[trabajador(br, bv, bn, cs[k::par], sal, lock) for k in range(par)])
            await br.close()
    print('casos', len(cs))
asyncio.run(main())
