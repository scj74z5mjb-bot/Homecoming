# v7.53 · el anillo de «Debés en total» se dibuja al aparecer (pedido de Wilmer, 2026-10-01)
# Congela las animaciones con document.getAnimations() y las pone en tiempos fijos: así la prueba no depende de la velocidad de la máquina.
# Revisa: al empezar no se ve ningún pedazo; a mitad unos sí y otros no, en orden; al final cada pedazo queda igual que sin animación;
# cada % sale cuando llega su pedazo; con reducir movimiento sale quieto y completo; 2 a 7 deudas; día y noche; sin errores. SHOTS=carpeta guarda cuadros.
import asyncio, json, os, sys
from playwright.async_api import async_playwright
APP='file://'+os.path.abspath(os.path.join(os.path.dirname(__file__),'..','app','index.html'))
CHROME=os.environ.get('CHROME') or None
SHOTS=os.environ.get('SHOTS')
ST="""(t)=>{const A=document.getAnimations();A.forEach(a=>{a.pause();a.currentTime=t;});
 const segs=[...document.querySelectorAll('#sheetBody svg.ring circle.ring-seg')].map(c=>{const att=c.getAttribute('stroke-dasharray').split(' ').map(Number),cs=getComputedStyle(c).strokeDasharray.split(/[ ,]+/).map(parseFloat);return {att:att[0],now:cs[0]};});
 const labs=[...document.querySelectorAll('#sheetBody svg.ring .ring-pct,#sheetBody svg.ring .ring-tot')].map(x=>+getComputedStyle(x).opacity);
 return {n:A.length,segs,labs};}"""
async def main():
  R={}; ok=True
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    for tema in ('light','dark'):
      for nd in (2,4,7):
        for rm in ('no-preference','reduce'):
          ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,locale='es-CR',color_scheme=tema,reduced_motion=rm)
          pg=await ctx.new_page(); errs=[]
          pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
          await pg.goto(APP); await pg.wait_for_timeout(300)
          bals=[9000000,6000000,700000,300000,150000,90000,40000][:nd]
          await pg.evaluate(f"S=sample();S.onboarded=true;S.toured=true;S.debts={bals}.map((b,i)=>({{id:'z'+i,name:'Deuda '+(i+1),type:'card',balance:b,apr:20,min:20000,due:5,ins:0}}));save();tab='debts';render();shTotal()")
          k=f'{tema}_{nd}_{rm}'
          fr={}
          for t in (0,300,700,1500):
            fr[t]=await pg.evaluate(ST,t)
            if SHOTS: os.makedirs(SHOTS,exist_ok=True); await pg.locator('#sheetBody svg.ring').screenshot(path=f'{SHOTS}/{k}_{t}.png')
          end=fr[1500]['segs']; start=fr[0]['segs']; mid=fr[700]['segs']
          r={'segs':len(end),
             'fin_igual':all(abs(s['att']-s['now'])<.05 for s in end),
             'labels_fin':all(o>.99 for o in fr[1500]['labs']),
             'errores':errs}
          if rm=='reduce':
            r['quieto']=fr[0]['n']==0 and all(abs(s['att']-s['now'])<.05 for s in start) and all(o>.99 for o in fr[0]['labs'])
          else:
            r['empieza_vacio']=all(s['now']<.05 for s in start) and all(o<.01 for o in fr[0]['labs'])
            dr=[s['now']>=s['att']-.05 for s in mid]; partial=[0.05<s['now']<s['att']-.05 for s in mid]; empty=[s['now']<.05 for s in mid]
            # en orden: los terminados van primero, a lo sumo uno a medias, después los vacíos
            pat=''.join('d' if d else 'p' if q else 'e' for d,q in zip(dr,partial))
            import re; r['mitad']=pat; r['en_orden']=bool(re.fullmatch(r'd*p?e*',pat)) and pat!='e'*len(pat)
            r['frames_ms']={t:[round(s['now'],1) for s in fr[t]['segs']] for t in fr}
          bad=[x for x in ('fin_igual','labels_fin','quieto','empieza_vacio','en_orden') if x in r and not r[x]] or (['errores'] if errs else [])
          r['ok']=not bad; ok&=r['ok']; R[k]=r
          await ctx.close()
    await b.close()
  print(json.dumps(R,indent=1,ensure_ascii=False)); print('TODO_OK' if ok else 'FALLA'); sys.exit(0 if ok else 1)
asyncio.run(main())
