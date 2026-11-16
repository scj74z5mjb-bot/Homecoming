import asyncio, json, os, sys
sys.argv=[sys.argv[0], '/tmp/claude-0/wprep2/app']
sys.path.insert(0,'/tmp/claude-0/wprep2/pruebas/v764')
from _v764 import *  # noqa
async def main():
    R={}
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME); nueva=hacer_nueva(b)
        ctx,pg,errs=await nueva(reloj='2026-11-11T10:00:00-06:00')
        await pg.evaluate("()=>{loadDemo('base');S.toured=true;S.tips={today:true,debts:true,money:true,savings:true,progress:true};S.diaOk=true;S.nudge=Object.assign({},S.nudge||{},{yp:'2099-01-01'});save();render()}"); await esperar(pg,400)
        e0=await pg.evaluate("()=>(S.earned||[]).slice()")
        # camino real: Deudas → fila de Tarjeta → Cambiar → borrar el saldo → Guardar
        await pg.click('.tabs [data-tab=debts]'); await esperar(pg,500)
        await pg.locator('#view [data-action=dhist]').first.click(); await esperar(pg,600)
        R['hoja_deuda_botones']=await pg.evaluate("()=>[...document.querySelectorAll('#sheet button')].map(b=>(b.getAttribute('data-action')||'')+'|'+(b.innerText||'').trim().slice(0,30))")
        cb=pg.locator('#sheet button', has_text='Cambiar').first
        await cb.click(); await esperar(pg,600)
        R['campos']=await pg.evaluate("()=>[...document.querySelectorAll('#sheet input')].map(i=>[i.id,i.value])")
        f=pg.locator('#dBal'); await f.click(); await pg.keyboard.press('Control+a'); await pg.keyboard.press('Delete'); await esperar(pg,200)
        R['campo_saldo']=await f.input_value()
        await pg.click('#sheet [data-action=debt-save]'); await esperar(pg,900)
        R['confirm_abierto']=await pg.evaluate("()=>{const c=document.getElementById('confirm');return !!c&&c.classList.contains('open')?c.innerText:null}")
        R['guardado']=await pg.evaluate("()=>S.debts.map(d=>[d.name,d.balance])")
        e1=await pg.evaluate("()=>(S.earned||[]).slice()"); R['stickers_nuevos']=[x for x in e1 if x not in e0]
        await pg.evaluate("()=>closeSheet(true)"); await pg.click('.tabs [data-tab=debts]'); await esperar(pg,3500)
        R['deudas']=[l.strip() for l in (await pg.evaluate("()=>document.getElementById('view').innerText")).split('\n') if l.strip()][:16]
        await pg.click('.tabs [data-tab=today]'); await esperar(pg,500)
        R['hoy']=[l.strip() for l in (await pg.evaluate("()=>document.getElementById('view').innerText")).split('\n') if l.strip()][2:10]
        R['errores']=errs[:5]; await ctx.close(); await b.close()
    json.dump(R,open('salida_saldo_vacio.json','w'),ensure_ascii=False,indent=1); print(json.dumps(R,ensure_ascii=False,indent=0))
asyncio.run(main())
