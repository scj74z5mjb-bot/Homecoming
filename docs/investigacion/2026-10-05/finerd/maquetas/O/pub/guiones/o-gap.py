# El hueco de arriba del monto en las cuatro cajitas de Tu plata (de la última línea del rótulo al monto), a 360/375/390/414, es/en, día y noche. --romper vuelve a alinear las filas de las dos cajitas (como en N) y tiene que fallar.
import sys, os, asyncio, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o_comun import *
async def main(b):
    mx = {}; vistos = 0
    for lang in ('es', 'en'):
        for W in (360, 375, 390, 414):
            for tema in ('light', 'dark'):
                ctx, pg = await abrir(b, 'O', W, 844, tema, lang); await ir(pg, 'savings', 600)
                if '--romper' in sys.argv: await pg.add_style_tag(content='.px-duo>.card{display:grid!important;grid-row:span 3!important;grid-template-rows:subgrid!important}')
                g = await pg.evaluate("""()=>[...document.querySelectorAll('#mnDuo .mini,#fundCard .mini')].map(c=>{const e=c.querySelector('.eyebrow'),rg=document.createRange();rg.selectNodeContents(e);const n=c.querySelector('.num').getBoundingClientRect(),cr=c.getBoundingClientRect();const cs=getComputedStyle(c),rr=rg.getBoundingClientRect();return {id:c.id,gap:Math.round(n.top-cr.top-parseFloat(cs.paddingTop)-rr.height)}})""")
                vistos += len(g)
                for x in g: mx[x['id']] = max(mx.get(x['id'], 0), x['gap'])
                await ctx.close()
    print('cajitas medidas:', vistos, '| espacio sobrante arriba del monto por cajita (px):', json.dumps(mx), '| límite 14 (lo de siempre son 12; una línea de rótulo de más suma 21) →', 'FALLA' if max(mx.values()) > 14 else 'pasa')
asyncio.run(con_navegador(main))
