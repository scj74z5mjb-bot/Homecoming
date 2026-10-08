# Captura las maquetas a 390 px (entrega) y a 320 px (revisión) y mide:
#  - nada fuera de pantalla (ningún elemento pasa del borde derecho ni del izquierdo; sin scroll de lado)
#  - ningún texto cortado (scrollWidth > clientWidth en un elemento con texto)
#  - letra de 14 px o más en todo lo visible
#  - alto de cada tarjeta «Tu plan»
# Uso: python3 -I capturar.py <carpeta-html> <carpeta-png> [SABOTAJE]
#   SABOTAJE=1 mete a propósito una palabra larga sin cortes y una letra de 12 px, para ver que la revisión falla.
import asyncio, json, os, sys
from playwright.async_api import async_playwright
SRC = os.path.abspath(sys.argv[1]); DST = os.path.abspath(sys.argv[2]); os.makedirs(DST, exist_ok=True)
SAB = len(sys.argv) > 3
CHROME = '/opt/pw-browsers/chromium-1194/chrome-linux/chrome'

CHECK = r"""()=>{
 const vw=document.documentElement.clientWidth, out=[], cut=[], small=[], hidden=[];
 const all=[...document.querySelectorAll('main *')];
 for(const e of all){const cs0=getComputedStyle(e);if((cs0.visibility==='hidden'||cs0.display==='none'||+cs0.opacity===0)&&e.textContent.trim())hidden.push((e.className||e.tagName)+' «'+e.textContent.trim().slice(0,30)+'»');
   const r=e.getBoundingClientRect();if(!r.width&&!r.height)continue;const cs=cs0;if(cs.visibility==='hidden'||cs.display==='none')continue;
   if(r.right>vw+0.5||r.left<-0.5)out.push((e.className||e.tagName)+' '+Math.round(r.left)+'..'+Math.round(r.right));
   const txt=[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim());
   if(txt&&e.scrollWidth>e.clientWidth+1&&cs.overflow!=='visible')cut.push((e.className||e.tagName)+' '+e.scrollWidth+'>'+e.clientWidth);
   if(txt&&e.scrollWidth>e.clientWidth+1&&cs.whiteSpace==='nowrap')cut.push('nowrap '+(e.className||e.tagName)+' '+e.scrollWidth+'>'+e.clientWidth);
   if(txt&&parseFloat(cs.fontSize)<14-0.01)small.push((e.className||e.tagName)+' '+cs.fontSize+' «'+e.textContent.trim().slice(0,30)+'»');}
 const hs=document.documentElement.scrollWidth>vw+0.5;
 const cards=[...document.querySelectorAll('#planCard')].map(c=>Math.round(c.getBoundingClientRect().height));
 return {vw,hscroll:hs,out:out.slice(0,10),cut:cut.slice(0,10),small:small.slice(0,10),hidden:hidden.slice(0,10),cards};
}"""

async def main():
    res = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for f in sorted(os.listdir(SRC)):
            if not f.endswith('.html'): continue
            for W in (390, 320):
                ctx = await b.new_context(viewport={'width': W, 'height': 300}, device_scale_factor=2, reduced_motion='reduce')
                pg = await ctx.new_page(); errs = []
                pg.on('pageerror', lambda x: errs.append(str(x)))
                pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
                await pg.goto('file://' + os.path.join(SRC, f)); await pg.wait_for_timeout(250)
                if SAB:
                    await pg.evaluate("()=>{const p=document.querySelector('#planCard .brk-row span');p.textContent='Superlargonombresinespaciosquenocabeenningúnlado';p.style.whiteSpace='nowrap';p.style.overflow='hidden';const h=document.querySelector('.hint');if(h)h.style.fontSize='12px';}")
                r = await pg.evaluate(CHECK); r['errs'] = errs
                res[f'{f}@{W}'] = r
                name = f.replace('.html', '') + ('' if W == 390 else '-320') + '.png'
                await pg.screenshot(path=os.path.join(DST, name), full_page=True)
                await ctx.close()
        await b.close()
    json.dump(res, open(os.path.join(DST, 'revision.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    malos = {k: v for k, v in res.items() if v['hscroll'] or v['out'] or v['cut'] or v['small'] or v['hidden'] or v['errs']}
    for k, v in res.items(): print(k, 'tarjetas', v['cards'], 'MAL' if k in malos else 'bien')
    for k, v in malos.items(): print('MAL', k, json.dumps({x: v[x] for x in ('hscroll', 'out', 'cut', 'small', 'hidden', 'errs')}, ensure_ascii=False))
    print('total', len(res), 'con problemas', len(malos))

asyncio.run(main())
