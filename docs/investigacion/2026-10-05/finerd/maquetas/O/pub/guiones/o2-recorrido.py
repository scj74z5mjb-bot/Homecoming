# Arreglo 6 (9 oct): el paso 1 del recorrido de Tu plata ilumina la tarjeta y la cajita de «Por semana»/«Hasta que te paguen».
# Mide (a) que el diseño no se movió (rects de las piezas) y (b) que el marco del recorrido contiene a #moneyCard y a #mnDuo. Uso: python o2-recorrido.py [--guardar-diseno]
import sys, os, asyncio, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o_comun import *
DIS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'diseno-tuplata.json')
J_DIS = "()=>{const o={};for(const id of ['moneyCard','mnDuo','payOrder','fundCard']){const e=$(id);if(!e){o[id]=null;continue}const b=e.getBoundingClientRect();o[id]=[b.left,b.top+scrollY,b.width,b.height].map(x=>Math.round(x*10)/10)}return o}"
J_TOUR = """()=>{const h=$('tourHole').getBoundingClientRect(),r=id=>{const e=$(id);if(!e)return null;const b=e.getBoundingClientRect();return [b.left,b.top,b.right,b.bottom]};
const dentro=a=>a&&a[0]>=h.left-1&&a[1]>=h.top-1&&a[2]<=h.right+1&&a[3]<=h.bottom+1;const A=r('moneyCard'),B=r('mnDuo');return {hole:[h.left,h.top,h.right,h.bottom].map(Math.round),card:A&&A.map(Math.round),duo:B&&B.map(Math.round),cardDentro:dentro(A),duoDentro:dentro(B),paso:tourI}}"""
async def main(b):
    res = {'dis': {}, 'tour': {}}
    for W in (320, 360, 390, 414):
        for ej in ('base', 'tight'):
            ctx, pg = await abrir(b, 'O', W, 844, 'light', extra=f"loadDemo('{ej}');S.toured=true;S.tips={{debts:1,progress:1,money:1}};save();render()")
            await ir(pg, 'savings', 600); res['dis'][f'{W}/{ej}'] = await pg.evaluate(J_DIS)
            await pg.evaluate("S.tips={debts:1,progress:1};save();startTour('savings',0)"); await pg.wait_for_timeout(1500)
            res['tour'][f'{W}/{ej}'] = await pg.evaluate(J_TOUR)
            res.setdefault('errs', []).extend(pg.errs); await ctx.close()
    if '--guardar-diseno' in sys.argv: json.dump(res['dis'], open(DIS, 'w'))
    else:
        ant = json.load(open(DIS)); res['diseno_igual'] = ant == res['dis']
        if ant != res['dis']: res['diferencias'] = {k: [ant[k], res['dis'][k]] for k in ant if ant[k] != res['dis'][k]}
    res['paso1_contiene_los_dos'] = all(v['cardDentro'] and v['duoDentro'] for k, v in res['tour'].items() if not k.endswith('tight') or v['duo'])
    print(json.dumps(res, ensure_ascii=False)[:3500])
asyncio.run(con_navegador(main))
