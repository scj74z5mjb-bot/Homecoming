import os as _os
APP='file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.51 · R7-06 (docs/investigacion/2026-09-30/revision-codigo/R7.md): con la confirmación abierta,
# la hoja de abajo queda tapada: no se escribe, no se arrastra y no se toca. Tocar el fondo responde «no».
# Falla con v7.50: el fondo (.shade) quedaba debajo de la hoja (.sheet) y la hoja seguía viva.
import asyncio,json
from playwright.async_api import async_playwright

async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    async def nueva(W=390,H=844,clock='2026-09-30T10:00:00-06:00'):
      ctx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=2,locale='es-CR',has_touch=True); pg=await ctx.new_page(); errs=[]
      await pg.clock.install(time=clock)
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      await pg.goto(APP); await pg.wait_for_timeout(400); return ctx,pg,errs
    async def ejemplo(pg):
      await pg.evaluate("loadDemo('base');S.toured=true;save();render()"); await pg.wait_for_timeout(300)
    async def centro(pg,sel):
      return await pg.evaluate("s=>{const r=document.querySelector(s).getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2,r.top]}",sel)
    async def estado(pg):
      return await pg.evaluate("({ask:askOpen(),sheet:sheetOpen(),shade:$('shade').classList.contains('open'),n:S.debts.length,focus:(document.activeElement||{}).id||document.activeElement.tagName,z:getComputedStyle($('shade')).zIndex})")
    async def arrastrar(cdp,x,y,dy):
      await cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y}]})
      for i in range(1,13):
        await cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x,'y':y+dy*i/12}]})
      await cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
    async def quitar(pg):
      await pg.click('[data-action=debt-remove]'); await pg.wait_for_timeout(400)
      assert await pg.evaluate("askOpen()&&sheetOpen()"),'la confirmación no abrió sobre la hoja'
    allerr=[]

    ctx,pg,errs=await nueva(); await ejemplo(pg); cdp=await ctx.new_cdp_session(pg)
    n0=await pg.evaluate("S.debts.length")
    await pg.evaluate("shDebt('d1')"); await pg.wait_for_timeout(450)
    nombre=await pg.evaluate("$('dName').value"); assert nombre,'la hoja de la deuda no trae nombre'
    await quitar(pg)

    # b1 · el punto donde está «Nombre» ya no es el campo: es el fondo
    x,y,_=await centro(pg,'#dName')
    R['b1']={'punto':[round(x),round(y)],'elemento':await pg.evaluate("([x,y])=>{const e=document.elementFromPoint(x,y);return e?(e.id||e.className):null}",[x,y]),**await estado(pg)}
    assert R['b1']['elemento']!='dName',R['b1']

    # b2 · tocar el campo y teclear «XX»: no escribe; el toque responde «no», la hoja y la deuda siguen
    await pg.mouse.click(x,y); await pg.wait_for_timeout(250); await pg.keyboard.type('XX'); await pg.wait_for_timeout(150)
    R['b2']={'valor':await pg.evaluate("$('dName').value"),'antes':nombre,**await estado(pg)}
    assert R['b2']['valor']==nombre and R['b2']['sheet'] and not R['b2']['ask'] and R['b2']['n']==n0 and R['b2']['focus']!='dName',R['b2']

    # b3 · arrastrar la hoja hacia abajo con la confirmación abierta: la hoja no se cierra ni queda la confirmación sola
    await quitar(pg)
    xs,_,top=await centro(pg,'#sheet')
    await arrastrar(cdp,xs,top+8,240); await pg.wait_for_timeout(600)
    R['b3']={'desde':[round(xs),round(top+8)],**await estado(pg)}
    assert R['b3']['sheet'] and R['b3']['ask'] and R['b3']['n']==n0,R['b3']

    # b4 · tocar el fondo arriba de la hoja responde «no»: la confirmación se cierra y la hoja queda (como antes)
    await pg.touchscreen.tap(195,90); await pg.wait_for_timeout(400)
    R['b4']=await estado(pg)
    assert not R['b4']['ask'] and R['b4']['sheet'] and R['b4']['shade'] and R['b4']['n']==n0,R['b4']

    # b5 · control: «Quitar» en la confirmación sigue funcionando y todo se cierra; el fondo vuelve a su nivel
    await quitar(pg)
    await pg.click('#confirmYes'); await pg.wait_for_timeout(600)
    R['b5']={**await estado(pg),'body':await pg.evaluate("document.body.className")}
    assert R['b5']['n']==n0-1 and not R['b5']['ask'] and not R['b5']['sheet'] and not R['b5']['shade'] and R['b5']['z']=='20',R['b5']

    # b6 · control sin hoja: una confirmación sola tapa la pantalla y, al responder, el fondo se va
    await pg.evaluate("void ask('¿?','Sí')"); await pg.wait_for_timeout(300)
    R['b6_abierta']={**await estado(pg),'centro':await pg.evaluate("(document.elementFromPoint(195,300)||{}).id")}
    assert R['b6_abierta']['ask'] and R['b6_abierta']['shade'] and R['b6_abierta']['centro']=='shade',R['b6_abierta']
    await pg.touchscreen.tap(195,300); await pg.wait_for_timeout(400)
    R['b6_cerrada']=await estado(pg)
    assert not R['b6_cerrada']['ask'] and not R['b6_cerrada']['shade'] and R['b6_cerrada']['z']=='20',R['b6_cerrada']

    # b7 · lo mismo a 320×568, donde la hoja y la confirmación quedan más juntas
    ctx2,pg2,e2=await nueva(320,568); await ejemplo(pg2)
    await pg2.evaluate("shDebt('d1')"); await pg2.wait_for_timeout(450); await quitar(pg2)
    x2,y2,_=await centro(pg2,'#dName')
    await pg2.mouse.click(x2,y2); await pg2.wait_for_timeout(250); await pg2.keyboard.type('XX'); await pg2.wait_for_timeout(150)
    R['b7']={'valor':await pg2.evaluate("$('dName').value"),**await estado(pg2)}
    assert R['b7']['valor']==nombre and R['b7']['sheet'] and R['b7']['focus']!='dName',R['b7']

    allerr+=errs+e2; await ctx.close(); await ctx2.close()
    R['errores_consola']=allerr
    assert not allerr,allerr
    await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=1))
asyncio.run(main())
