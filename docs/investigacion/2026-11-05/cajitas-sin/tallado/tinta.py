import asyncio, os, io
import numpy as np
from PIL import Image
from playwright.async_api import async_playwright
APP=os.path.abspath('app/index.html'); MOCK=open('mock.js').read()
# (dónde, cómo abrir, texto de arriba, texto de abajo)
CASOS=[('Hoy · Tu próximo pago',"tab='today';render(true)",'Tu próximo pago','₡140,000'),
 ('Hoy · número → Tarjeta',"tab='today';render(true)",'₡140,000','Tarjeta'),
 ('Deudas · Debés en total',"tab='debts';render(true)",'Debés en total','₡16,220,000'),
 ('Deudas · tarjeta Tarjeta',"tab='debts';render(true)",'Tarjeta','₡620,000'),
 ('Deudas · ₡620,000 → toca pagar',"tab='debts';render(true)",'₡620,000','toca pagar el 5'),
 ('Tu plata · Lo que te queda',"tab='savings';render(true)",'Lo que te queda','₡'),
 ('Progreso · 56 h → horas a casa',"tab='progress';render(true)",'56','horas a casa'),
 ('Progreso · Ahorro de emergencia',"tab='progress';render(true)",'Ahorro de emergencia','₡1,800,000'),
 ('Hoja · Siguiente paso título → número',"shSavNext()",'Siguiente paso: tres meses','₡2,400,000'),
 ('Hoja · Siguiente paso número → fila',"shSavNext()",'₡2,400,000','Tenés hoy'),
 ('Maqueta · Pagos «Por pagar» → número',"window.MV=1;shMonth()",'Por pagar','₡520,000'),
 ('Maqueta · Pagos número → «Pagaste»',"window.MV=1;shMonth()",'₡520,000','Pagaste ₡0'),
 ('Maqueta · Préstamo título → número',"window.HV=3;shHist(S.payments[0].debt)",'Historial de pagos','₡330,000'),
 ('Maqueta · Préstamo número → «Pagaste en total»',"window.HV=3;shHist(S.payments[0].debt)",'₡330,000','Pagaste en total'),
 ('Maqueta · Por día rótulo → número',"shPerDay()",'Redondeado','₡1,'),
]
JS="""([a,b])=>{const root=sheetOpen()?document.getElementById('sheet'):document.getElementById('view');const f=t=>[...root.querySelectorAll('*')].filter(x=>x.getBoundingClientRect().height>0).find(x=>[...x.childNodes].some(n=>n.nodeType===3&&n.textContent.trim().startsWith(t)));
 const A=f(a),B=f(b);if(!A||!B)return null;B.scrollIntoView({block:'center'});const r1=A.getBoundingClientRect(),r2=B.getBoundingClientRect();return [r1.left,r1.top,r1.right,r1.bottom,r2.left,r2.top,r2.right,r2.bottom];}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome')
    pg=await (await b.new_context(viewport={'width':440,'height':956},device_scale_factor=2,reduced_motion='reduce')).new_page()
    await pg.goto('file://'+APP); await pg.wait_for_timeout(1500)
    await pg.evaluate("()=>{S=sample();S.tourDone=true;save();render(true);}")
    await pg.add_script_tag(content=MOCK); await pg.evaluate("()=>{window.FILAS=1;window.HERO=1;}")
    if os.environ.get('ARREGLO'):
      await pg.add_style_tag(content=open('tallado-arreglo.css').read())
    for nombre,abrir,ta,tb in CASOS:
      await pg.evaluate("()=>{if(sheetOpen())closeSheet(true);}"); await pg.wait_for_timeout(300)
      await pg.evaluate(f"()=>{{{abrir};}}"); await pg.wait_for_timeout(700)
      r=await pg.evaluate(JS,[ta,tb])
      if not r: print(nombre,'no encontrado'); continue
      await pg.wait_for_timeout(200); r=await pg.evaluate(JS,[ta,tb])
      png=await pg.screenshot(); im=np.asarray(Image.open(io.BytesIO(png)).convert('L')).astype(int)
      def ink(x0,y0,x1,y1):
        s=im[int(y0*2):int(y1*2),int(x0*2):int(x1*2)]
        if s.size==0: return None
        bg=np.median(s); rows=np.where((np.abs(s-bg)>60).any(axis=1))[0]
        return (rows.min()/2+y0, rows.max()/2+y0) if len(rows) else None
      ia=ink(*r[:4]); ib=ink(*r[4:])
      if not ia or not ib: print(nombre,'sin tinta'); continue
      print(f'{nombre:48s} tinta: {ib[0]-ia[1]:5.1f} px   cajas: {r[5]-r[3]:5.1f} px')
    await b.close()
asyncio.run(main())
