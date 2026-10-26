# Copia de trabajo: pone un arte en la tarjeta de la app (Hoy, Deudas o Tu plata) a 440x956, DPR 3, sin tocar index.html.
# Uso: python3 swap.py app/index.html salida.png tab key variante [imagen]  -> captura de la tarjeta a 440x956 DPR3
# Cambia WEBP[key][variante] en la pagina cargada (no toca index.html). Sin imagen = la actual.
import asyncio, os, sys, json, base64, io
from PIL import Image
from playwright.async_api import async_playwright
APP='file://'+os.path.abspath(sys.argv[1]); OUT,TAB,KEY,VAR=sys.argv[2:6]; IMG=sys.argv[6] if len(sys.argv)>6 else None; CSS=sys.argv[7] if len(sys.argv)>7 else ''
CH='/opt/pw-browsers/chromium-1194/chrome-linux/chrome'
SEL={'today':'.focus-card.franja','savings':'#moneyCard','debts':'#totalCard'}[TAB]
async def main():
  data=None
  if IMG:
    im=Image.open(IMG).convert('RGBA'); b=io.BytesIO(); im.save(b,'WEBP',quality=92,method=6,exact=True)
    data='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
  async with async_playwright() as p:
    br=await p.chromium.launch(executable_path=CH)
    ctx=await br.new_context(viewport={'width':440,'height':956},device_scale_factor=3,locale='es-CR',color_scheme='dark' if VAR=='night' else 'light')
    pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto(APP); await pg.wait_for_timeout(400)
    if data: await pg.evaluate("([k,v,d])=>{WEBP[k][v]=d}",[KEY,VAR,data])
    if CSS: await pg.add_style_tag(content=CSS)
    await pg.evaluate(f"S=sample();S.toured=true;S.tips={{today:true,debts:true,savings:true,progress:true}};loadDemo('cards');save();tab='{TAB}';render()"); await pg.wait_for_timeout(1500)
    el=await pg.query_selector(SEL); await el.scroll_into_view_if_needed(); await pg.wait_for_timeout(300)
    nat=await pg.evaluate("(s)=>{const i=document.querySelector(s+' .fr-art img');return i?[i.naturalWidth,i.naturalHeight,i.src.slice(0,40)]:null}",SEL)
    await el.screenshot(path=OUT); await br.close()
  print(json.dumps({'out':OUT,'nat':nat,'errs':errs}))
asyncio.run(main())
