# d05 · confirma por la pantalla: (1) «Pegar lo del banco» con espacio fino y con «₡2.500 300 puntos»; (2) pegar en «Anotar a mano» textos con letras o punto final;
# (3) el nombre de un grupo con invisibles que cleanName no quita (U+2060, U+FEFF, U+3164) escrito en «Cuánto va a cada grupo»
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _d import *
sys.path.insert(0, os.path.join(W, 'pruebas', 'v789'))
from _e789 import esperar, tu_plata, abrir_split, guardar
PEGAR_BANCO = ['Compra ₡12 500 en SODA LA ESQUINA', 'Compra en SODA ₡12 500', 'Compra ₡2.500 300 puntos ganados en SODA', 'Compra ₡1.000 500 en SODA', 'Compra ₡12,500 300 en SODA']
PEGAR_MANO = ['CRC 12 500,00', 'CRC 12.500,00', '12.500,00 colones', 'Total: 12.500,00', '₡12.500.', '12.500.', 'USD 15,50', '₡12.500,00.']
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME); nueva = hacer_nueva(b)
        base = est_base(grp=grp_de(MAQUETA_A))
        ctx, pg, errs = await nueva(est=base)
        await ctx.grant_permissions(['clipboard-read', 'clipboard-write'])
        await tu_plata(pg)
        for s in PEGAR_BANCO:
            await pg.evaluate("()=>{try{closeSheet(true)}catch(_){}}"); await esperar(pg, 300)
            await pg.locator('[data-action=pf-paste]').first.scroll_into_view_if_needed(); await pg.click('[data-action=pf-paste]'); await esperar(pg, 500)
            await pg.click('#pfTxt'); await pg.evaluate("(s)=>navigator.clipboard.writeText(s)", s); await pg.keyboard.press('Control+V'); await esperar(pg, 150)
            n0 = await pg.evaluate("()=>S.pro.g.length")
            await pg.click('#sheet [data-action=pf-paste-add]'); await esperar(pg, 600)
            r = await pg.evaluate("(n)=>{const L=S.pro.g;const h=document.querySelector('#sheet.open h3'),bg=document.querySelector('#sheet.open .pf-big');return {g:L.length>n?L[L.length-1]:null,hoja:h?h.innerText:null,monto_hoja:bg?bg.innerText:null}}", n0)
            out(parte='pegar lo del banco', texto=s, anotado=r['g'] and r['g']['a'], comercio=r['g'] and r['g']['m'], hoja=r['hoja'], monto_en_hoja=r['monto_hoja'])
        for s in PEGAR_MANO:
            await pg.evaluate("()=>{try{closeSheet(true)}catch(_){}}"); await esperar(pg, 300)
            await pg.evaluate("()=>shHand()"); await esperar(pg, 500); await pg.click('#pfAmt')
            await pg.evaluate("(s)=>navigator.clipboard.writeText(s)", s); await pg.keyboard.press('Control+V'); await esperar(pg, 150)
            v = await pg.input_value('#pfAmt'); n0 = await pg.evaluate("()=>S.pro.g.length")
            await pg.click('#sheet [data-action=pf-hand-add]'); await esperar(pg, 400)
            a = await pg.evaluate("(n)=>{const L=S.pro.g;return L.length>n?L[L.length-1].a:null}", n0)
            out(parte='pegar en Anotar a mano', pegado=s, campo=v, anotado=a)
        # nombres con invisibles, escritos en «Cuánto va a cada grupo»
        await pg.evaluate("()=>{try{closeSheet(true)}catch(_){}}"); await esperar(pg, 300)
        await abrir_split(pg)
        nombres = await pg.evaluate("()=>[...document.querySelectorAll('#sheet .bg-sp input:not([data-amt])')].map(i=>i.id||i.name||i.className)")
        INV = {'casa': '⁠', 'comida': '﻿', 'pasajes': 'ㅤ', 'familia': '⁠⁠Fam'}
        for gid, s in INV.items():
            loc = pg.locator(f'#sheet .bg-sp[data-g={gid}] input:not([data-amt])')
            if await loc.count():
                await loc.first.click(); await pg.keyboard.insert_text(s)
        await guardar(pg); await tu_plata(pg)
        r = await pg.evaluate("()=>({grp:S.pro.grp.map(g=>[g.id,[...g.n].map(c=>c.codePointAt(0).toString(16))]),caj:[...document.querySelectorAll('#bgCard [data-g]')].map(e=>[e.dataset.g,e.innerText.split('\\n')[0]])})")
        out(parte='nombres invisibles', campos_nombre=nombres, guardado=r['grp'], cajitas=r['caj'])
        out(errores=errs)
        await ctx.close(); await b.close()
asyncio.run(main())
