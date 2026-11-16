"""m4_pegar.py · revisor 2, v7.100 (6az.8): sin window.HC_PEGAR no hay forma visible de llegar a la hoja de pegar; con HC_PEGAR=true
el del PRO tiene 4 pasos y el 4 cumple la regla de 24 px a 320/375/390/440."""
import asyncio, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rv import *
from m3_pro_vida import nueva, guarda, recorre, MONT
PEG = re.compile(r'peg[aá]|paste', re.I)

async def textos_visibles(pg):
    return await pg.evaluate("()=>document.body.innerText")

async def sin_bandera(b):
    out = {}
    for nombre, k in (('pro_con_grupos', {'grp': grp_de(MAQUETA_A)}), ('pro_sin_grupos', {}), ('sin_pro', {'on': False}), ('dolares', {'grp': grp_de(MAQUETA_A), 'cur': '$'})):
        ctx, pg, errs = await nueva(b, **k)
        vistos = {}
        for tb in ('today', 'debts', 'savings', 'progress'):
            await pg.click(f'.tabs [data-tab={tb}]'); await esperar(pg, 600)
            t = await textos_visibles(pg)
            vistos[tb] = PEG.findall(t)
        # Ajustes, «Más» y «Presupuesto PRO»
        await pg.click('[data-action=settings]'); await esperar(pg, 800)
        vistos['ajustes'] = PEG.findall(await textos_visibles(pg))
        try:
            await pg.click('[data-action=pf-pro]', timeout=2500); await esperar(pg, 800); vistos['pro'] = PEG.findall(await textos_visibles(pg))
        except Exception:
            vistos['pro'] = 'sin fila pf-pro en Ajustes'
        await pg.evaluate("()=>closeSheet(true)"); await esperar(pg, 500)
        await pg.click('.tabs [data-tab=savings]'); await esperar(pg, 500)
        botones = await pg.evaluate("()=>document.querySelectorAll('[data-action=pf-paste],.pf-paste,#pfTxt').length")
        # llamar las funciones directo y un botón viejo pegado a mano (un DOM de antes)
        directo = await pg.evaluate("""()=>{const r={};try{pfPaste();r.pfPaste=!!document.querySelector('#sheet.open')}catch(e){r.pfPaste='err '+e}closeSheet(true);
          try{shPaste();r.shPaste=!!document.querySelector('#pfTxt')}catch(e){r.shPaste='err '+e}closeSheet(true);
          try{pfPasteAdd();r.pfPasteAdd=!!document.querySelector('#sheet.open')}catch(e){r.pfPasteAdd='err '+e}closeSheet(true);return r}""")
        await pg.evaluate("()=>{const b=document.createElement('button');b.dataset.action='pf-paste';b.id='viejo';b.textContent='x';document.getElementById('view').appendChild(b)}")
        await pg.click('#viejo'); await esperar(pg, 700)
        viejo = await pg.evaluate("()=>({hoja:!!document.querySelector('#sheet.open'),txt:!!document.querySelector('#pfTxt'),h3:(document.querySelector('#sheet.open h3')||{}).textContent||''})")
        # el recorrido del PRO, 3 pasos sin «pegar»
        tour = None
        if k.get('grp'):
            await pg.evaluate("()=>{const b=document.getElementById('viejo');if(b)b.remove();closeSheet(true)}"); await esperar(pg, 300)
            await pg.evaluate("()=>startTour('pro',0)"); x = await espera_tour(pg)
            ps = await recorre(pg, x)
            tour = [(p['n'], p['t']) for p in ps]
        out[nombre] = {'textos_con_pegar': vistos, 'botones': botones, 'directo': directo, 'boton_viejo': viejo, 'tour': tour, 'errores': errores_utiles(errs)}
        await ctx.close()
    return out

async def con_bandera(b):
    out = {}
    for W, H in ((320, 568), (375, 667), (390, 844), (440, 956)):
        for tema in ('light', 'dark'):
            ctx, pg, errs, BASE, KEY = await abrir1(b, W, H, tema, 'es', pegar=True)
            from _v7100 import est_base
            await poner(pg, BASE, KEY, est_base(theme=tema))
            await guarda(pg); x = await espera_tour(pg, 4)
            ps = await recorre(pg, x, f'm4_{W}_{tema}')
            out[f'{W}_{tema}'] = {'pasos': [(p['n'], p['sel'], p['prob']) for p in ps], 'errores': errores_utiles(errs)}
            await ctx.close()
    # la hoja de pegar abierta con la bandera, después la misma página sin la bandera (otra pestaña del navegador con los mismos datos)
    ctx, pg, errs, BASE, KEY = await abrir1(b, 390, 844, 'light', 'es', pegar=True)
    from _v7100 import est_base
    await poner(pg, BASE, KEY, est_base(grp=grp_de(MAQUETA_A)))
    await pg.click('.tabs [data-tab=savings]'); await esperar(pg, 500)
    await pg.click('#view [data-action=pf-paste]'); await esperar(pg, 800)
    abierta = await pg.evaluate("()=>!!document.querySelector('#pfTxt')")
    ls = await pg.evaluate("()=>JSON.stringify(Object.assign({},localStorage))")
    await ctx.close()
    ctx, pg, errs2, BASE, KEY = await abrir1(b, 390, 844, 'light', 'es', pegar=False)
    await pg.goto(BASE + '/manifest.webmanifest'); await pg.evaluate("(s)=>{const o=JSON.parse(s);localStorage.clear();for(const k in o)localStorage.setItem(k,o[k])}", ls)
    await pg.goto(BASE + '/index.html'); await pg.wait_for_function("()=>document.getElementById('view').children.length>0"); await esperar(pg, 800)
    await pg.evaluate("()=>{history.back()}"); await esperar(pg, 500); await pg.evaluate("()=>{history.forward()}"); await esperar(pg, 800)
    out['luego_sin_bandera'] = {'con_bandera_abierta': abierta, 'hoja': await pg.evaluate("()=>!!document.querySelector('#pfTxt')||!!document.querySelector('#sheet.open')"),
                                'boton': await pg.evaluate("()=>document.querySelectorAll('[data-action=pf-paste]').length"), 'errores': errores_utiles(errs) + errores_utiles(errs2)}
    await ctx.close()
    return out

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        print(json.dumps({'sin_bandera': await sin_bandera(b)}, ensure_ascii=False), flush=True)
        print(json.dumps({'con_bandera': await con_bandera(b)}, ensure_ascii=False), flush=True)
        await b.close()
asyncio.run(main())
