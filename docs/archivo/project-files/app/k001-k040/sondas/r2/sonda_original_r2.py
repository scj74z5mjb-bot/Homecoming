"""K001, caso original de la Revisión 3 (revision/v780-revision-presupuesto-pro-2026-10-28.md §6, `alquiler_el_30`). Fuera del repo.
Corre una app por proceso (APPDIR). ROTULO = texto de la franja de la foto. SALIDA = json. FOTO = png de la hoja.

Datos: ₡1,300,000 al mes, ₡650,000 del 1 al 15; lo básico ₡800,000 en los 5 grupos de la maqueta (casa 300,000, comida 250,000, pasajes 100,000,
familia 60,000, gustitos 90,000); un préstamo con cuota de ₡200,000 que vence el 20 (sin interés, saldo ₡2,000,000); ahorro ₡50,000.
Gastos: ₡150,000 del 1 al 15 (comida, el 5); del 16 al 30, ₡590,000: comida 100,000 el 18, pasajes 60,000 el 20, gustitos 50,000 el 22 y el
alquiler ₡380,000 (casa) el 30. Día de pago 1 (el período es el mes de calendario: así «del 1 al 15» y «del 16 al 30» son las dos mitades). Reloj: 30 nov 2026.

Esperado por el spec (escrito aquí, sin la app):
  free = 1,300,000 − 800,000 − 200,000 − 50,000 = 250,000. Sg = 740,000 <= M = 800,000 y O = 0 → G = 0 → «Lo que te queda» ₡250,000.
  q1 = 650,000 − 400,000 − 0 (la cuota vence el 20) = 250,000; q2 = 650,000 − 400,000 − 200,000 − 50,000 = 0.
  · v7.114 (6ad.2, «que sumen siempre igual»): caja 1 ₡250,000, caja 2 ₡0; sin «Pasá…» ni «no alcanza».
  · Regla vieja (B9/N7: Gh = máx(0, Bh − eh) + Oh desde el 16): Bh = 590,000, eh = 400,000 → Gh = 190,000 → caja 2 −₡190,000; con
    q1' = 250,000 >= 190,000 la frase de 6ad.2 desde el 16 es «Pasá ₡190,000 de la otra quincena.» y la suma da ₡60,000, no ₡250,000.
"""
import asyncio, json, os, sys
W = '/tmp/claude-0/wbeta/pruebas'
sys.path.insert(0, W + '/v7113'); sys.path.insert(0, W + '/lista6l'); sys.path.insert(0, W + '/v780')
from _k import abrir, ir, esperar, async_playwright, CHROME, est_base, gasto, cifra  # noqa: E402
from _comun import deuda  # noqa: E402
from _v780 import grp_de, MAQUETA_A  # noqa: E402

LEER = r"""()=>{const N=s=>(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
 const mc=document.getElementById('moneyCard'),q=document.getElementById('pfQNow');
 const caja=k=>{const x=document.getElementById('pfQB'+k);if(!x)return null;return [...x.querySelectorAll('.runway')].map(r=>[N(r.children[0]&&r.children[0].textContent),N(r.children[1]&&r.children[1].textContent)])};
 const s=document.getElementById('sheet');
 return {mc:mc?N(mc.innerText):null,big:mc?N((mc.querySelector('.big')||{}).textContent):null,cajita:q?N(q.innerText):null,c1:caja(1),c2:caja(2),hoja:N(s&&s.innerText),
   frases:{mn:t('mn_short'),pq:t('pf_q_short',{amount:'@@'}).split('@@')[0].trim(),mv:t('pp_move',{amount:'@@'}).split('@@')[0].trim()}}}"""


def estado(pro):
    gs = [(150000, '2026-11-05', 'comida'), (100000, '2026-11-18', 'comida'), (60000, '2026-11-20', 'pasajes'), (50000, '2026-11-22', 'gustos'), (380000, '2026-11-30', 'casa')]
    if os.environ.get('SOLO_ALQUILER'):   # control del revisor: solo el alquiler, sin lo gastado del 16 al 29
        gs = [(380000, '2026-11-30', 'casa')]
    kw = dict(on=pro, gastos=[gasto(i + 1, d, m, k) for i, (m, d, k) in enumerate(gs)], q={'on': True, 'a': 650000}, payday=1, salary=1300000, essentials=800000)
    e = est_base(grp=grp_de(MAQUETA_A), **kw) if pro else est_base(**kw)
    e['fund'] = {'balance': 0, 'monthly': 50000}
    e['debts'] = [deuda('p', 'Préstamo', 'loan', 2000000, 200000, 20, apr=0)]
    e['budget'] = 200000
    e['lang'] = 'es'
    return e


async def uno(b, pro, foto=None):
    for i in range(4):
        try:
            ctx, pg, errs = await abrir(b, 440, 956, estado(pro), 'light', 'es', reloj='2026-11-30T10:00:00-06:00'); break
        except Exception as ex:
            print('reintento', str(ex)[:60], flush=True)
    ctx.set_default_timeout(45000)
    hoyv = await pg.evaluate("()=>(document.getElementById('view')||document.body).innerText.replace(/\\s+/g,' ')")
    await ir(pg, 'savings'); await esperar(pg, 7000)          # que se vaya cualquier aviso de logro antes de la foto
    vista = await pg.evaluate("()=>document.getElementById('view').innerText.replace(/\\s+/g,' ')")
    await pg.evaluate("()=>shQuin()"); await esperar(pg, 900)
    L = await pg.evaluate(LEER)
    F = L.pop('frases')
    L['pp_move_en_hoja'] = F['mv'] in L['hoja']; L['pf_q_short_en_hoja'] = F['pq'] in L['hoja']
    L['no_alcanza_en_hoy'] = F['mn'] in hoyv; L['no_alcanza_en_tu_plata'] = F['mn'] in vista
    L['q1_queda'] = cifra(L['c1'][-1][1]) if L['c1'] else None; L['q2_queda'] = cifra(L['c2'][-1][1]) if L['c2'] else None
    L['lo_que_te_queda'] = cifra(L['big']); L['errs'] = errs[:3]
    if foto:
        cap = os.environ.get('ROTULO', '')
        await pg.evaluate("""(c)=>{document.querySelector('#sheet').scrollTop=0;const d=document.createElement('div');d.innerHTML=c;
          d.style.cssText='position:fixed;left:0;right:0;top:0;z-index:2147483647;background:#252B3A;color:#fff;font:700 26px/1.3 system-ui,sans-serif;padding:16px';
          document.body.appendChild(d)}""", cap)
        await esperar(pg, 300)
        await pg.screenshot(path=foto)
    await ctx.close()
    return L


async def main():
    out = {'app': os.environ.get('APPDIR')}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        out['pro_con_grupos'] = await uno(b, True, os.environ.get('FOTO'))
        out['pro_apagado'] = await uno(b, False)
        await b.close()
    json.dump(out, open(os.environ['SALIDA'], 'w'), ensure_ascii=False, indent=1)
    for k in ('pro_con_grupos', 'pro_apagado'):
        L = out[k]
        print(k, json.dumps({x: L[x] for x in ('big', 'cajita', 'c1', 'c2', 'pp_move_en_hoja', 'pf_q_short_en_hoja', 'no_alcanza_en_hoy', 'no_alcanza_en_tu_plata', 'errs')}, ensure_ascii=False))
        print('   cola de la hoja:', L['hoja'][-160:])

asyncio.run(main())
