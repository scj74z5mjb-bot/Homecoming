# La medida de desborde tiene que poder fallar: con letra de 2.6rem en las cajitas de la bienvenida a 320, tiene que dar problema.
import sys, asyncio
sys.path.insert(0, '.')
from escenas import *
JS = """()=>{const W=innerWidth,bad=[],small=[];
 document.querySelectorAll('#view *').forEach(e=>{const r=e.getBoundingClientRect();if(r.width>0&&r.height>0&&(r.right>W+.5||r.left<-.5))bad.push((e.className&&e.className.baseVal===undefined?e.className:e.tagName).toString().slice(0,30)+'@'+Math.round(r.left)+'-'+Math.round(r.right));
  if(e.children.length===0&&e.textContent.trim()&&r.width>0&&!e.closest('.sr,[hidden],.house-r')){const f=parseFloat(getComputedStyle(e).fontSize);if(f<14)small.push(e.tagName+':'+f)}});
 const btn=[...document.querySelectorAll('#view button,#view .btn')].filter(b=>b.getBoundingClientRect().width>0).map(b=>Math.round(b.getBoundingClientRect().height)).filter(h=>h<44);
 return {sw:document.documentElement.scrollWidth,W,bad:[...new Set(bad)].slice(0,6),small:[...new Set(small)].slice(0,4),btnBajos:btn.length,numOver:[...document.querySelectorAll('.mini .num')].filter(e=>e.scrollWidth>e.clientWidth+1).length,
  chev:[...document.querySelectorAll('#view .chev')].filter(e=>e.getBoundingClientRect().width>0).map(e=>Math.round(e.getBoundingClientRect().right*10)/10)}}"""
async def main():
    async with async_playwright() as p:
        for extra in ['', '.mini .num,.mini .num.lg,.mini .num.xl{font-size:2.6rem!important}']:
            b, ctx, pg, errs = await abrir(p, NUEVA, 320, 'light', 568, 'bienv-2')
            await escena(pg, 'bienv0')
            if extra: await pg.add_style_tag(content=extra); await pg.wait_for_timeout(200)
            m = await pg.evaluate(JS)
            print('con estilo roto' if extra else 'como está', '-> sw', m['sw'], 'W', m['W'], 'numOver', m['numOver'], 'bad', m['bad'][:3], '=>', 'FALLA' if (m['sw'] > m['W'] or m['numOver'] or m['bad']) else 'pasa')
            await b.close()
asyncio.run(main())
