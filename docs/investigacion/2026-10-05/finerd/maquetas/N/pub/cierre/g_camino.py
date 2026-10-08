# Copia para el repo: la carpeta scratchpad de la sesión va en la variable de entorno SP (los guiones importan SP/rev-N/comun.py, copia en cierre/comun.py).
# Mide el camino (shWay) con caja-2: columnas, sangría y líneas, 320/360/390/414, día y noche, es/en; guarda capturas si SHOTS
import sys,os; sys.path.insert(0,os.environ['SP']+'/rev-N')
from comun import *
M=os.environ.get('M','N')
JS="""()=>{const d=document.querySelector('#sheet .e1-duo'),dr=d.getBoundingClientRect(),cs=[...d.children].filter(c=>c.classList.contains('card'));
 return cs.map(c=>{const r=c.getBoundingClientRect(),s=getComputedStyle(c),e=c.querySelector('.eyebrow').getBoundingClientRect();return {w:c.classList.contains('wide'),l:+(r.left-dr.left).toFixed(1),top:Math.round(r.top),wd:+r.width.toFixed(1),txtL:+(e.left-dr.left).toFixed(1),br:s.borderRightWidth,bb:s.borderBottomWidth,pl:s.paddingLeft}})}"""
async def f(b):
    mal=0;n=0
    for W in (320,360,390,414):
      for tema in ('light','dark'):
        for lang in ('es','en'):
            ctx,pg=await abrir(b,M,W,844,tema,lang,extra="document.body.className='menos-texto caja-2'")
            await pg.evaluate("shWay()"); await pg.wait_for_timeout(500)
            c=await pg.evaluate(JS); n+=1
            ok=True; why=''
            if W>=360:
                a,b2=c[1],c[2]
                if a['top']!=b2['top']: ok=False; why+='no están en la misma fila; '
                if a['txtL']!=c[0]['txtL']: ok=False; why+=f"izq. con sangría {a['txtL']} vs {c[0]['txtL']}; "
                if a['br']!='1px': ok=False; why+='sin línea vertical; '
                if b2['br']!='0px': ok=False; why+='línea de más a la derecha; '
                if b2['txtL']<=a['txtL']+a['wd']-20: ok=False; why+='la derecha no tiene aire; '
            else:
                if any(x['br']!='0px' or x['txtL']!=c[0]['txtL'] for x in c): ok=False; why+='en columna con sangría o línea; '
            ov=await pg.evaluate("document.documentElement.scrollWidth-innerWidth")
            if ov>0: ok=False; why+=f'desborde {ov}; '
            mal+=not ok
            print(f"{W} {tema:5s} {lang} {'ok' if ok else 'MAL '+why} {[(x['l'],x['txtL'],x['wd'],x['br']) for x in c]}")
            sh=os.environ.get('SHOTS')
            if sh and lang=='es' and W in (390,320): await pg.locator('#sheet').screenshot(path=f"{sh}/camino-{M}-{W}-{tema}.png")
            await ctx.close()
    print(f'{n} casos, {mal} mal')
asyncio.run(con(f,os.environ.get('MOTOR','chromium')))  # MOTOR=webkit usa el WebKit de Playwright para Linux (no es Safari)
