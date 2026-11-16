"""Revisión · 6bn.9 en pantalla: «Lo que sobra» y sus dos botones a 320, 390 y 440 px, día y noche, ES y EN.
Mide que nada salga de la pantalla ni quede cortado, que los dos botones tengan el mismo alto, ≥ 44 px, y anota los 404 de la carga.
Uso: python3 r9ancho.py <app>"""
import sys, json, asyncio, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r9base import *
T = lambda: deuda('c', 'Tarjeta de crédito del banco', 'card', 104500, 10000, 20, apr=0)
MIDE = r"""()=>{const vw=document.documentElement.clientWidth,g=document.getElementById('ingSug');if(!g)return null;const pk=g.querySelector('.ing-pick');
 const bs=[...pk.querySelectorAll('button')].map(b=>{const r=b.getBoundingClientRect();return {t:b.innerText.trim(),x0:Math.round(r.left),x1:Math.round(r.right),h:Math.round(r.height),w:Math.round(r.width),corta:b.scrollWidth>b.clientWidth+1,lineas:Math.round(r.height/parseFloat(getComputedStyle(b).lineHeight||20))}});
 const fuera=[...g.querySelectorAll('*')].filter(e=>{const r=e.getBoundingClientRect();return r.width>0&&(r.left<-0.5||r.right>vw+0.5)}).map(e=>e.className||e.tagName);
 const rr=[...g.querySelectorAll('.ing-r')].map(r=>{const a=r.querySelector('span').getBoundingClientRect(),b=r.querySelector('strong').getBoundingClientRect();return Math.round(b.left-a.right)});
 return {vw,bs,fuera,hueco_filas:rr,docW:document.documentElement.scrollWidth}}"""
async def main():
    base = servir(sys.argv[1]); out = []
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=CHROME, args=['--no-sandbox'])
        for w in (320, 390, 440):
            for lang in ('es', 'en'):
                for th in ('light', 'dark'):
                    pg, errs = await nueva(br, w, lang)
                    n404 = []
                    pg.on('response', lambda r, n404=n404: n404.append(r.url.split('/')[-1]) if r.status == 404 else None)
                    est = estado([T()], [], essentials=300000, fund={'balance': 0, 'monthly': 0}, aguinaldo=600000, aguiYear=2026, budget=10000, lang=lang, theme=th)
                    await cargar(pg, base, '2026-12-05', est); await hoja(pg)
                    m = await pg.evaluate(MIDE)
                    await pg.click('#ingSug [data-action=agui-sobra][data-v=fund]'); await pg.wait_for_timeout(150)
                    m2 = await pg.evaluate(MIDE)
                    ok = m and not m['fuera'] and m['docW'] <= m['vw'] and all(not b['corta'] and b['h'] >= 44 for b in m['bs']) and len({b['h'] for b in m['bs']}) == 1 and m2 and not m2['fuera']
                    print(json.dumps({'ancho': w, 'lang': lang, 'tema': th, 'ok': bool(ok), 'antes': m, 'tocado': m2, '404': n404, 'err': [e for e in errs if '404' not in e]}, ensure_ascii=False), flush=True)
                    await pg.context.close()
        await br.close()
asyncio.run(main())
