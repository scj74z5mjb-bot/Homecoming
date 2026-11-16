"""sonda.py · revisión 2 de la v7.91 (delta e3388c18..c978930c). Solo lee; no cambia la app.
Uso: cd /tmp/claude-0/w791/pruebas && python /tmp/claude-0/rev791b/sonda.py ../app
Casos (SOLO=a,b): pintura (la copia que sale se pinta encima de lo de al lado, con y sin isolation), safari (la rama @supports not emulada en Chromium),
saldo_entero (pagar todo el saldo desde la tarjeta sí anima; dos pagos parciales que juntan la fila sí animan), compacta_bordes (bordes a 320×568 y 375×667).
"""
import asyncio, json, os, sys
sys.path.insert(0, '/tmp/claude-0/w791/pruebas/v791')
sys.path.insert(0, '/tmp/claude-0/w791/pruebas/v790')
import pila as P  # noqa: E402
from _v790 import abrir, esperar, async_playwright, CHROME  # noqa: E402

E33 = '/tmp/claude-0/rev791b/e33/app'
SAF = '/tmp/claude-0/rev791b/saf/app'
ACT = None  # la app actual (BASE)
OUT = '/tmp/claude-0/rev791b/out'
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]

PAUSAR = """(t)=>{const as=document.getAnimations();as.forEach(a=>{a.pause();a.currentTime=t});return as.length}"""

PINTURA = """()=>{const h=document.querySelector('#view .pila'),k=h&&h.querySelector('.pila-out'),c=h&&h.querySelector('.focus-card:not(.pila-out)');
 if(!h||!k)return {hay:false};
 const hr=h.getBoundingClientRect(),kr=k.getBoundingClientRect(),lead=document.querySelector('#view .lead'),h1=document.querySelector('#view h1'),ex=document.getElementById('extraCard');
 const res={hay:true,pila:[hr.top,hr.bottom,hr.left,hr.right],copia:[kr.top,kr.bottom,kr.left,kr.right],lead:lead?[lead.getBoundingClientRect().top,lead.getBoundingClientRect().bottom]:null,
  extra:ex?[ex.getBoundingClientRect().top]:null,tf:getComputedStyle(k).transform,iso:getComputedStyle(h).isolation,ovx:getComputedStyle(h).overflowX,ovy:getComputedStyle(h).overflowY,
  sw:Math.max(document.documentElement.scrollWidth,document.body.scrollWidth),iw:innerWidth};
 // rejilla de puntos sobre la caja de la copia: dónde la copia recibe el toque (está pintada) y si es lo de más arriba
 // la copia es inert y pointer-events:none: para el hit test se le quita eso un instante (el orden de pintura no cambia)
 const inert0=k.inert;k.inert=false;k.style.setProperty('pointer-events','auto','important');
 let tocados=0,arriba=0,tapados=[],fuera=0,fueraTocados=0;
 for(let y=Math.floor(kr.top)+1;y<kr.bottom;y+=6)for(let x=Math.floor(kr.left)+1;x<kr.right;x+=6){
   if(x<0||y<0||x>=innerWidth||y>=innerHeight)continue;
   const L=document.elementsFromPoint(x,y);const i=L.findIndex(e=>e===k||k.contains(e));
   const esFuera=y<hr.top||y>hr.bottom||x<hr.left||x>hr.right;
   if(esFuera)fuera++;
   if(i<0)continue;tocados++;if(esFuera)fueraTocados++;
   if(i===0)arriba++;else{const e=L[0];tapados.push([x,y,(e.tagName+'#'+(e.id||'')+'.'+(typeof e.className==='string'?e.className:'')).slice(0,50)]);}
 }
 k.inert=inert0;k.style.removeProperty('pointer-events');
 res.puntos={tocados,arriba,tapados:tapados.length,ejemplos:tapados.slice(0,6),fueraDeLaPila:fuera,fueraTocados};
 // puntos del borde de arriba de la copia que quedan por encima del borde de arriba de la pila (la esquina que sube)
 res.subeSobrePila=+(hr.top-kr.top).toFixed(1);
 return res}"""

BORDES = """()=>{const h=document.querySelector('#view .pila'),c=h&&h.querySelector('.focus-card:not(.pila-out)');if(!h||!c)return null;
 const g=getComputedStyle(h),hr=h.getBoundingClientRect(),cr=c.getBoundingClientRect(),ex=document.getElementById('extraCard');
 const padB=parseFloat(g.paddingBottom),clipB=hr.bottom; // el padding box termina en hr.bottom (sin borde)
 const E=[...h.querySelectorAll('.pila-e')].map(e=>{const q=e.getBoundingClientRect();const vis=g.overflowY==='hidden'||g.overflowY==='clip'?Math.min(q.bottom,clipB):q.bottom;
   return {cls:e.className,asoma:+(q.bottom-cr.bottom).toFixed(1),asomaVisible:+(vis-cr.bottom).toFixed(1),izq:+(q.left-cr.left).toFixed(1)}});
 const k=h.querySelector('.pila-out');const kr=k?k.getBoundingClientRect():null;
 return {anim:h.classList.contains('pila-anim'),ov:[g.overflowX,g.overflowY],padB,marB:g.marginBottom,pilaBottom:+hr.bottom.toFixed(1),cardBottom:+cr.bottom.toFixed(1),
  extraTop:ex?+ex.getBoundingClientRect().top.toFixed(1):null,hueco:ex?+(ex.getBoundingClientRect().top-cr.bottom).toFixed(1):null,bordes:E,
  copiaTop:kr?+kr.top.toFixed(1):null,copiaSobrePila:kr?+(hr.top-kr.top).toFixed(1):null,sw:Math.max(document.documentElement.scrollWidth,document.body.scrollWidth),iw:innerWidth,
  compacta:document.body.classList.contains('compacta')}}"""


async def pagar_y_pausar(pg, t=200, monto=None, pe=False):
    await pg.emulate_media(reduced_motion='no-preference')
    if pe:
        await pg.add_style_tag(content='.pila-out{pointer-events:auto!important}')
    await P.pagar_tarjeta(pg, monto)
    await P.guardar_pago(pg)
    await esperar(pg, 260 + 150)   # el commit anima a los 260 ms
    n = await pg.evaluate(PAUSAR, t)
    return n


async def c_pintura(b):
    R = {}
    for nombre, carpeta in (('actual', ACT), ('e33', E33), ('safari_emulado', SAF)):
        for W, H in ((440, 956), (390, 844), (320, 568)):
            for t in (200,):
                ctx, pg, errs = await abrir(b, W, H, P.est_n(3), carpeta=carpeta)
                n = await pagar_y_pausar(pg, t, pe=True)
                m = await pg.evaluate(PINTURA)
                k = f'{nombre}_{W}x{H}_t{t}'
                await pg.screenshot(path=f'{OUT}/pintura_{k}.png')
                await ctx.close()
                R[k] = {'animaciones': n, 'errores': errs, **m}
    return R


async def c_safari(b):
    R = {}
    for nombre, carpeta in (('actual', ACT), ('safari_emulado', SAF)):
        for W, H in ((390, 844), (320, 568)):
            ctx, pg, errs = await abrir(b, W, H, P.est_n(3), carpeta=carpeta)
            antes = await pg.evaluate(BORDES)
            await pagar_y_pausar(pg, 200)
            durante = await pg.evaluate(BORDES)
            await pg.screenshot(path=f'{OUT}/safari_{nombre}_{W}x{H}_t200.png')
            await pg.evaluate("()=>document.getAnimations().forEach(a=>{a.play();a.finish()})")
            await esperar(pg, 1500)
            despues = await pg.evaluate(BORDES)
            await ctx.close()
            R[f'{nombre}_{W}x{H}'] = {'errores': errs, 'antes': antes, 'durante': durante, 'despues': despues}
    return R


async def c_saldo_entero(b):
    """Pagar TODO el saldo (₡50,000; la fila del mes pide ₡25,000) desde la tarjeta: ¿sale la copia con «Pagado ✓» y sube la siguiente?
    Y dos pagos parciales que juntos pagan la fila (₡15,000 «No, me falta» y después ₡10,000): el segundo sí anima."""
    R = {}
    ctx, pg, errs = await abrir(b, 440, 956, P.est_n(3))
    await pg.emulate_media(reduced_motion='no-preference')
    a = await P.leer(pg)
    await P.pagar_tarjeta(pg, 50000)
    await P.muestrear(pg, 3000)
    await P.guardar_pago(pg); await esperar(pg, 700)
    preg = await pg.locator('[data-action=pay-all][data-v="0"]').count()
    D = await P.muestras(pg, 3000)
    d = await P.leer(pg)
    pagos = await pg.evaluate("()=>S.payments.map(p=>[p.debt,p.total,!!p.all])")
    saldo = await pg.evaluate("()=>S.debts.map(x=>[x.id,x.balance])")
    await ctx.close()
    R['saldo_entero'] = {'errores': errs, 'pregunta': preg, 'antes': [a['nombre'], a['big'], len(a['bordes'])], 'despues': [d['nombre'], d['big'], len(d['bordes'])],
                         'mp': d['mp'], 'copia': P.resumen_copia(D['m']), 'pagos': pagos, 'saldos': saldo}
    # dos parciales
    ctx, pg, errs = await abrir(b, 440, 956, P.est_n(3))
    await pg.emulate_media(reduced_motion='no-preference')
    await P.pagar_tarjeta(pg, 15000)
    await P.muestrear(pg, 3000)
    await P.guardar_pago(pg); await esperar(pg, 700)
    if await pg.locator('[data-action=pay-all][data-v="0"]').count():
        await pg.click('[data-action=pay-all][data-v="0"]')
    D1 = await P.muestras(pg, 3000)
    m1 = await P.leer(pg)
    await P.pagar_tarjeta(pg, 10000)
    await P.muestrear(pg, 3000)
    await P.guardar_pago(pg); await esperar(pg, 700)
    preg2 = await pg.locator('[data-action=pay-all][data-v="0"]').count()
    D2 = await P.muestras(pg, 3000)
    m2 = await P.leer(pg)
    pagos = await pg.evaluate("()=>S.payments.map(p=>[p.debt,p.total,!!p.all])")
    await ctx.close()
    R['dos_parciales'] = {'errores': errs, 'tras_15000': {'copia': P.resumen_copia(D1['m']), 'arriba': [m1['nombre'], m1['big'], len(m1['bordes'])], 'mp': m1['mp']},
                          'tras_10000': {'pregunta': preg2, 'copia': P.resumen_copia(D2['m']), 'arriba': [m2['nombre'], m2['big'], len(m2['bordes'])], 'mp': m2['mp']}, 'pagos': pagos}
    return R


async def c_compacta_bordes(b):
    R = {}
    for nombre, carpeta in (('actual', ACT), ('e33', E33)):
        for W, H in ((320, 568), (375, 667), (390, 844)):
            ctx, pg, errs = await abrir(b, W, H, P.est_n(3), carpeta=carpeta)
            m = await pg.evaluate(BORDES)
            L = await P.leer(pg)
            await ctx.close()
            R[f'{nombre}_{W}x{H}'] = {'errores': errs, 'compacta': m['compacta'], 'hueco_a_extra': m['hueco'], 'bordes': [(e['asoma'], e['izq']) for e in m['bordes']],
                                      'banda_dy': round(L['banda']['y'] - L['card']['y'], 1), 'banda_h': L['banda']['h'], 'sobra_ya_pague': round(L['tabsTop'] - L['bot']['bottom'], 1)}
    return R


CASOS = [('pintura', c_pintura), ('safari', c_safari), ('saldo_entero', c_saldo_entero), ('compacta_bordes', c_compacta_bordes)]


async def correr():
    os.makedirs(OUT, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for nombre, fn in CASOS:
            if SOLO and nombre not in SOLO:
                continue
            try:
                R = await fn(b)
            except Exception as ex:
                import traceback
                R = {'excepcion': repr(ex)[:300], 'traza': traceback.format_exc().splitlines()[-4:]}
            print(json.dumps({'caso': nombre, **R}, ensure_ascii=False, default=str)); sys.stdout.flush()
        await b.close()


if __name__ == '__main__':
    asyncio.run(correr())
