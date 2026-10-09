#!/usr/bin/env python3
# Capturas reales de la maqueta O para la página «Preguntas de la maqueta O». Solo lectura: abre
# $SP/maq-O/app/index.html (nunca imprime la línea WEBP) y las variantes se hacen inyectando CSS o texto
# en la página que se captura. Salida: $SP/preguntas-O/img/*.webp (390 de ancho lógico, día, ~50 KB).
#   SP=... CHROME=... python capturar.py
import os, asyncio, json, io
from playwright.async_api import async_playwright
from PIL import Image
SP = os.environ['SP']; CHROME = os.environ.get('CHROME', '/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
OUT = f'{SP}/preguntas-O/img'; os.makedirs(OUT, exist_ok=True)
O = 'file://' + SP + '/maq-O/app/index.html'
N = 'file://' + SP + '/maq-N/app/index.html'
HIDE = 'nav.tabs,#moreCue,.toast{display:none!important}'
BOX = ('.pq-box{position:absolute;z-index:99;border:3px solid var(--apricot);border-radius:10px;pointer-events:none}'
       '.pq-tag{position:absolute;z-index:99;background:var(--apricot);color:var(--on-apricot);font:700 12px/1 var(--ui);padding:4px 8px;border-radius:8px;pointer-events:none}')
pesos = {}

def guardar(png_bytes, nombre, calidad=70):
    im = Image.open(io.BytesIO(png_bytes)).convert('RGB')
    b = io.BytesIO(); im.save(b, 'WEBP', quality=calidad, method=6)
    open(f'{OUT}/{nombre}.webp', 'wb').write(b.getvalue())
    pesos[nombre] = (im.width, im.height, len(b.getvalue()))

async def abrir(b, url, demo, tab, extra=''):
    ctx = await b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2, locale='es-CR', color_scheme='light')
    pg = await ctx.new_page(); pg.errs = []
    pg.on('pageerror', lambda e: pg.errs.append(str(e)))
    pg.on('console', lambda x: pg.errs.append(x.text) if x.type == 'error' else None)
    await pg.clock.set_fixed_time('2026-10-05T15:00:00')
    await pg.goto(url); await pg.add_style_tag(content=HIDE + BOX); await pg.wait_for_timeout(400)
    await pg.evaluate("loadDemo('%s');S.lang='es';S.name='Wilmer';S.toured=true;S.tips={debts:1,progress:1,money:1};S.theme='light';save();applyTheme();tab='%s';render();%s" % (demo, tab, extra))
    await pg.wait_for_timeout(1600)
    return ctx, pg

async def rect(pg, sel, n=0):
    return await pg.evaluate("""([s,n])=>{const e=document.querySelectorAll(s)[n];if(!e)return null;const r=e.getBoundingClientRect();return {x:r.left+scrollX,y:r.top+scrollY,w:r.width,h:r.height}}""", [sel, n])

async def recorte(pg, nombre, y0, y1, calidad=70):
    png = await pg.screenshot(full_page=True, clip={'x': 0, 'y': y0, 'width': 390, 'height': y1 - y0})
    guardar(png, nombre, calidad)

async def caja(pg, r, texto=None, pad=4, dy=0):
    await pg.evaluate("""([r,t,pad,dy])=>{const d=document.createElement('div');d.className='pq-box';d.style.cssText+=`left:${r.x-pad}px;top:${r.y-pad+dy}px;width:${r.w+2*pad}px;height:${r.h+2*pad}px`;document.body.appendChild(d);
      if(t){const g=document.createElement('div');g.className='pq-tag';g.textContent=t;g.style.left=(r.x-pad)+'px';g.style.top=(r.y-pad+dy-22)+'px';document.body.appendChild(g)}}""", [r, texto, pad, dy])

async def hoja(pg, js, nombre):
    await pg.evaluate(js); await pg.wait_for_timeout(1000)
    png = await pg.locator('#sheet').first.screenshot()
    guardar(png, nombre)

async def main():
    info = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        # ---------- 1. «Siguiente paso» (Tu plata, ejemplo base)
        ctx, pg = await abrir(b, O, 'base', 'savings')
        d = await rect(pg, '.px-fduo'); card = await rect(pg, '#fundCard')
        info['o1'] = {'duo': d, 'dosRenglones': await pg.evaluate("document.querySelector('.px-mw').classList.contains('px-two')"), 'texto': await pg.evaluate("document.querySelector('#goalMini').innerText")}
        await recorte(pg, 'o1a', d['y'] - 14, d['y'] + d['h'] + 14)
        await pg.add_style_tag(content='.px-mw .px-w,.px-mw .px-dot{display:none!important}')
        await pg.wait_for_timeout(300)
        d = await rect(pg, '.px-fduo'); await recorte(pg, 'o1b', d['y'] - 14, d['y'] + d['h'] + 14)
        info['o1b_texto'] = await pg.evaluate("document.querySelector('#goalMini').innerText")
        await ctx.close()
        ctx, pg = await abrir(b, O, 'base', 'savings')
        await pg.add_style_tag(content='.px-fduo{grid-template-columns:minmax(0,1fr)!important}.px-fduo>.card:last-child:nth-child(odd){grid-column:auto}')
        await pg.evaluate('pxFitDuo()'); await pg.wait_for_timeout(500)
        d = await rect(pg, '.px-fduo'); await recorte(pg, 'o1c', d['y'] - 14, d['y'] + d['h'] + 14)
        info['o1c'] = {'dosRenglones': await pg.evaluate("document.querySelector('.px-mw').classList.contains('px-two')"), 'texto': await pg.evaluate("document.querySelector('#goalMini').innerText")}
        await ctx.close()

        # ---------- 5. espacio (mismo ejemplo)
        ctx, pg = await abrir(b, O, 'base', 'savings')
        g = await rect(pg, '#goalMini'); eb = await pg.evaluate("""()=>{const m=document.querySelector('#goalMini');const e=m.querySelector('.eyebrow'),n=m.querySelector('.num'),r=m.getBoundingClientRect(),a=e.getBoundingClientRect(),c=n.getBoundingClientRect();return {topPad:a.top-r.top,eyebrowToNum:c.top-a.bottom}}""")
        info['o5a_medidas'] = eb
        d = await rect(pg, '.px-fduo'); fc = await rect(pg, '#fundCard')
        await caja(pg, {'x': g['x'], 'y': g['y'], 'w': g['w'], 'h': (await pg.evaluate("document.querySelector('#goalMini .num').getBoundingClientRect().top-document.querySelector('#goalMini').getBoundingClientRect().top")) - 3}, 'espacio dentro de la cajita', pad=0)
        await recorte(pg, 'o5a', d['y'] - 36, d['y'] + d['h'] + 14)
        await ctx.close()
        ctx, pg = await abrir(b, O, 'base', 'savings')
        fc = await rect(pg, '#fundCard')
        m = await pg.evaluate("""()=>{const c=document.querySelector('#fundCard');const e=c.querySelector('.eyebrow'),n=c.querySelector('.big,.num,.e3-num')||c.querySelector('[class*=big]');const a=e.getBoundingClientRect(),cc=n.getBoundingClientRect(),r=c.getBoundingClientRect();return {cardTop:r.top+scrollY,eyeBottom:a.bottom+scrollY,numTop:cc.top+scrollY,numBottom:cc.bottom+scrollY,numCls:n.className}}""")
        info['o5b_medidas'] = m
        await caja(pg, {'x': fc['x'] + 6, 'y': fc['y'] + 6, 'w': fc['w'] - 12, 'h': m['numTop'] - fc['y'] - 10}, 'espacio arriba de \u20a11,800,000', pad=0)
        await recorte(pg, 'o5b', fc['y'] - 34, m['numBottom'] + 70)
        await ctx.close()

        # ---------- 2. Por semana
        ctx, pg = await abrir(b, O, 'base', 'savings')
        d = await rect(pg, '#mnDuo')
        await recorte(pg, 'o2-cajitas', d['y'] - 12, d['y'] + d['h'] + 12)
        info['o2'] = await pg.evaluate("""()=>{const f=freeCash(),pd=paydays();return {free:f,cycleDays:pd.days,perDay:Math.floor(f/pd.days),raw:7*Math.floor(f/pd.days),week:weekAmount(),daysToPay:daysToPay(),payday:S.payday}}""")
        await hoja(pg, 'shWeek()', 'o2a')
        # o2b: la misma hoja con el texto nuevo y la cuenta con los números
        await pg.evaluate("""()=>{const I=info=>info;const f=freeCash(),pd=paydays(),pdia=Math.floor(f/pd.days),raw=7*pdia,wk=weekAmount(),m=money;
          const s=document.querySelector('#sheet');const body=s.querySelector('p.body');
          body.textContent='Lo que te queda en el mes, repartido entre los días de un pago al siguiente y multiplicado por 7.';
          const fila=(a,b,c)=>`<div style="display:flex;justify-content:space-between;gap:12px;padding:10px 0;border-top:1px solid var(--hair);font-size:.9375rem"><span>${a}</span><b style="font-variant-numeric:tabular-nums;white-space:nowrap">${b}</b></div>`;
          const w=document.createElement('div');w.style.margin='10px 0 4px';
          w.innerHTML=fila('Lo que te queda',m(f))+fila('Entre '+pd.days+' días, de un pago al siguiente',m(pdia)+' por día')+fila('Por 7 días',m(raw))+fila('Redondeado hacia abajo','unos '+m(wk));
          body.after(w);}""")
        await pg.wait_for_timeout(300)
        png = await pg.locator('#sheet').first.screenshot(); guardar(png, 'o2b')
        await ctx.close()
        # o2c: la cuenta con los días que faltan (la cajita «19 días»)
        ctx, pg = await abrir(b, O, 'base', 'savings')
        await pg.evaluate("weekAmount=function(){const free=freeCash(),st=(S.cur||'₡')==='₡'?1000:1;return free>0?Math.floor(7*Math.floor(free/daysToPay())/st)*st:0;};tab='savings';render()")
        await pg.wait_for_timeout(1200)
        d = await rect(pg, '#mnDuo'); await recorte(pg, 'o2c-cajitas', d['y'] - 12, d['y'] + d['h'] + 12)
        info['o2c'] = await pg.evaluate("({week:weekAmount(),days:daysToPay()})")
        await hoja(pg, 'shWeek()', 'o2c')
        await ctx.close()

        # ---------- 3. Stickers en Progreso
        ctx, pg = await abrir(b, N, 'base', 'progress')
        info['n_slot'] = await pg.evaluate("(()=>{const e=document.querySelector('#stkCard .ach-slot');return e?e.getBoundingClientRect().width:null})()")
        info['n_tira'] = await pg.evaluate("document.querySelector('#stkCard .stk-tira')?getComputedStyle(document.querySelector('#stkCard .stk-tira')).display:null")
        await ctx.close()
        ctx, pg = await abrir(b, O, 'base', 'progress')
        s = await rect(pg, '#stkCard'); info['o_slot'] = await pg.evaluate("document.querySelector('#stkCard .ach-slot').getBoundingClientRect().width")
        await recorte(pg, 'o3a', s['y'] - 8, s['y'] + s['h'] + 8)
        await ctx.close()
        for nom, css in (('o3b', '.stk-tira{display:grid!important;grid-template-columns:repeat(3,minmax(0,1fr));overflow:visible!important;margin:6px 0 4px!important;padding:0!important}.stk-tira figure{flex:none!important}.stk-tira figure:nth-child(n+4){display:none!important}'),
                         ('o3c', '.stk-tira figure{flex:0 0 %dpx!important}' % round(info['n_slot'] or 94))):
            ctx, pg = await abrir(b, O, 'base', 'progress')
            await pg.add_style_tag(content=css); await pg.wait_for_timeout(400)
            s = await rect(pg, '#stkCard'); info[nom + '_slot'] = await pg.evaluate("document.querySelector('#stkCard .ach-slot').getBoundingClientRect().width")
            if nom == 'o3c':  # B2 · un recuadro marca el pedacito del cuarto sticker que asoma (como el de O5)
                a = await pg.evaluate("""()=>{const t=document.querySelector('.stk-tira').getBoundingClientRect(),f=document.querySelectorAll('.stk-tira figure')[3].getBoundingClientRect();const w=Math.min(f.right,innerWidth)-f.left;return {x:f.left+scrollX,y:f.top+scrollY,w:w,h:f.height,vis:w}}""")
                info['o3c_asoma'] = a
                await caja(pg, a, None, pad=3)
                await pg.evaluate("""(a)=>{const g=document.createElement('div');g.className='pq-tag';g.textContent='asoma el cuarto';g.style.left=Math.round(innerWidth-110)+'px';g.style.top=Math.round(a.y-24)+'px';document.body.appendChild(g)}""", a)
            await recorte(pg, nom, s['y'] - 8 - (28 if nom == 'o3c' else 0), s['y'] + s['h'] + 8)
            await ctx.close()

        # ---------- 4. «Por pagar» en Tu mes (ejemplo que no alcanza)
        for nom, txt in (('o4a', None), ('o4b', 'En otra cuenta o en un bolsillo de tu banco'), ('o4c', 'Por apartar')):
            ctx, pg = await abrir(b, O, 'tight', 'savings')
            row = await pg.evaluate("""(txt)=>{const rows=[...document.querySelectorAll('.row-btn')];const r=rows.find(x=>/Ahorro de emergencia/.test(x.innerText));if(!r)return null;
              const sm=r.querySelector('small');const antes=sm?sm.textContent:null;if(txt!==null&&sm)sm.textContent=txt;const rr=r.getBoundingClientRect();return {antes,y:rr.top+scrollY,h:rr.height}}""", txt)
            info[nom] = row
            first = await rect(pg, '.row-btn', 0); last = row
            sm = await pg.evaluate("(()=>{const r=[...document.querySelectorAll('.row-btn')].find(x=>/Ahorro de emergencia/.test(x.innerText));const s=r.querySelector('small').getBoundingClientRect();const t=r.nextElementSibling?r.nextElementSibling.getBoundingClientRect():r.getBoundingClientRect();return {x:s.left+scrollX,y:s.top+scrollY,w:s.width,h:s.height,bot:r.getBoundingClientRect().bottom+scrollY}})()")
            await caja(pg, sm, None, pad=4)
            top = await pg.evaluate("(()=>{const r=[...document.querySelectorAll('.row-btn')].find(x=>/Tus deudas/.test(x.innerText)).getBoundingClientRect();return r.top+scrollY-4})()")
            await recorte(pg, nom, top, sm['bot'] + 105)
            await ctx.close()
        # ---------- 6. «Lo de más, al mes»: el campo de la hoja «Cuánto pago al mes» (Deudas, «Cambiar mi pago»); el texto de cada opción se inyecta solo en la captura
        for nom, txt in (('o6', None), ('o6a', 'Lo de m\u00e1s, al inter\u00e9s'), ('o6b', 'Lo de m\u00e1s, al plan'), ('o6c', 'Lo de m\u00e1s, a tus deudas')):
            ctx, pg = await abrir(b, O, 'base', 'debts', extra='shBudget()')
            info[nom] = await pg.evaluate("""(txt)=>{const l=document.querySelector('#sheet label[for=bAmt]');if(!l)return null;const antes=l.textContent;if(txt!==null)l.textContent=txt;return {antes,ahora:l.textContent}}""", txt)
            await pg.wait_for_timeout(300)
            png = await pg.locator('#sheet').first.screenshot(); guardar(png, nom)
            await ctx.close()
        await b.close()
    info['pesos'] = pesos
    open(f'{SP}/preguntas-O/medidas.json', 'w').write(json.dumps(info, indent=1, ensure_ascii=False))
    print(json.dumps(info, indent=1, ensure_ascii=False))
asyncio.run(main())
