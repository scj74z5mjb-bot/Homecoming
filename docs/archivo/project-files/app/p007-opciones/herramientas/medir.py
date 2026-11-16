"""P007 · contraste medido en Chromium (colores calculados por el navegador en la copia) y cifras iguales copia/original."""
import asyncio, sys, json, re
sys.path.insert(0, '/tmp/claude-0/sp-p007')
from base import *
def lin(c): c/=255; return c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4
def L(t): r,g,b=map(lin,t); return .2126*r+.7152*g+.0722*b
def cr(a,b): x,y=sorted([L(a),L(b)]); return (y+.05)/(x+.05)
def rgb(s): return tuple(int(x) for x in re.findall(r'\d+', s)[:3])
COLS = {'W': {'d1':'var(--ring-4)','d2':'var(--ring-2)','d3':'var(--ring-1)'}, 'X': None,
        'Y': {'d1':'var(--ring-3)','d2':'var(--ring-2)','d3':'var(--ring-1)'}, 'Z': {'d1':'var(--g-rosado)','d2':'var(--g-verde)','d3':'var(--g-celeste)'}}
PAL = {'W/X/Y (anillo)': ['ring-1','ring-2','ring-3','ring-4','ring-5','ring-6'], 'Z (grupos sin Violeta)': ['g-dorado','g-verde','g-celeste','g-rosado'], 'Violeta (fuera de Z)': ['g-violeta']}
TOK = "(ks)=>{const d=document.createElement('div');document.body.appendChild(d);const o={};for(const k of ks){d.style.color='var(--'+k+')';o[k]=getComputedStyle(d).color;}d.remove();return o}"
TEXTO = """async()=>{const out={};tab='debts';render(true);await new Promise(r=>setTimeout(r,500));out.deudas=document.getElementById('view').innerText;
  shTotal();await new Promise(r=>setTimeout(r,500));out.anillo=document.getElementById('sheet').innerText;closeSheet&&closeSheet();await new Promise(r=>setTimeout(r,400));
  tab='progress';render(true);await new Promise(r=>setTimeout(r,600));out.progreso=document.getElementById('view').innerText;return out}"""
async def main():
    res = {'paleta': {}, 'barras': {}, 'cifras': {}}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CH)
        for tema in ('light', 'dark'):
            T = 'dia' if tema == 'light' else 'noche'
            ctx, pg, errs = await abrir(b, COPIA, tema)
            ks = sum(PAL.values(), []) + ['card', 'hair', 'ink']
            tk = {k: rgb(v) for k, v in (await pg.evaluate(TOK, ks)).items()}
            await ir(pg, 'debts')
            await pg.evaluate("shTotal()"); await pg.wait_for_timeout(500)
            sheet = rgb(await pg.evaluate("getComputedStyle(document.getElementById('sheet')).backgroundColor"))
            for nom, cs in PAL.items():
                res['paleta'][f'{nom} · {T}'] = {c: {'tarjeta': round(cr(tk[c], tk['card']), 2), 'riel': round(cr(tk[c], tk['hair']), 2), 'hoja': round(cr(tk[c], sheet), 2)} for c in cs}
            res['paleta'][f'riel contra tarjeta · {T}'] = round(cr(tk['hair'], tk['card']), 2)
            await ctx.close()
            for op, col in COLS.items():
                ctx, pg, errs = await abrir(b, COPIA, tema)
                if col: await pg.evaluate("([c,g])=>P007(c,g)", [col, True])
                await ir(pg, 'debts')
                bars = await pg.evaluate("""()=>[...document.querySelectorAll('.dcar-card')].map(c=>{const i=c.querySelector('.dcar-bar i'),r=c.querySelector('.dcar-bar');
                   return {id:c.dataset.id,relleno:getComputedStyle(i).backgroundColor,tarjeta:getComputedStyle(c).backgroundColor,riel:getComputedStyle(r).backgroundColor,sombra:getComputedStyle(i).boxShadow}})""")
                res['barras'][f'{op} · {T}'] = [{'id': x['id'], 'relleno/tarjeta': round(cr(rgb(x['relleno']), rgb(x['tarjeta'])), 2),
                                                'relleno/riel': round(cr(rgb(x['relleno']), rgb(x['riel'])), 2), 'hueco': x['sombra'][:40]} for x in bars]
                txc = await pg.evaluate(TEXTO); res['barras'][f'{op} · {T}'].append({'errores': errs})
                await ctx.close()
                ctx, pg, errs2 = await abrir(b, ORIG, tema)
                txo = await pg.evaluate(TEXTO); await ctx.close()
                res['cifras'][f'{op} · {T}'] = {k: ('iguales' if txc[k] == txo[k] else 'DISTINTAS') + f" ({len(re.findall(r'₡[0-9,]+|[0-9]+ ?%', txo[k]))} cifras)" for k in txo}
        await b.close()
    print(json.dumps(res, ensure_ascii=False, indent=1))
if __name__ == "__main__": asyncio.run(main())
