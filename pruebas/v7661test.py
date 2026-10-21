"""v7661test.py · v7.66.1 (spec 6p, 21 oct): la página no se sube bajo la barra de estado del iPhone.
Simula el inset de arriba con CDP (Emulation.setSafeAreaInsetsOverride; solo Chromium, no hay WebKit con esto), 62 px como el iPhone 17 Pro Max,
a 440x956 (y 402x874 en H), de noche y de día. Imprime JSON con cada valor y usa assert.

  B  sin salto: con una hoja abierta (arriba del todo y con la página corrida 200 px), con una confirmación y con el recorrido, el encabezado
     queda donde estaba; al cerrar, también.                                    falla con ab39654: salta -62 (el body fijo pierde el padding de :root)
  C  ningún antepasado del encabezado (html, body, .app, header) tiene filter, backdrop-filter, transform ni will-change (guarda; lo borroso de la
     captura de Wilmer no viene de la página)
  D  en la bienvenida no hay nada de la página en el borde derecho a media pantalla (y 290–360): la pestaña gris con «<» de la captura es de iOS (guarda)
  E  sin inset (compu, Android) el encabezado queda igual que en la v7.66: arriba en 0 y los controles a 12 px (guarda)
  F  el hueco del recorrido calza con lo que ilumina, con inset (guarda)
  G  sin errores de consola
  H  a 402x874 con inset, cuando el recorrido corre la página, lo iluminado no queda bajo la barra   falla con ab39654: el hueco arranca en y=5

No mide lo borroso de arriba (el desenfoque de iOS 26; Chromium no lo dibuja) ni cuánto aire va arriba: eso espera la decisión de Wilmer (spec 6p).
No comprobado en iPhone.

Uso (desde pruebas/):  CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome python v7661test.py [carpeta-de-la-app o index.html]   (o APP=...)
                       INSET=59 python v7661test.py    otro inset
Las escribió quien construye la v7.66.1 (regla 12): se vieron fallar con ab39654 y con copias rotas a propósito de C, D, E y F.
"""
import asyncio, json, os, sys
from playwright.async_api import async_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
_a = (sys.argv[1] if len(sys.argv) > 1 else os.environ.get('APP')) or os.path.join(AQUI, '..', 'app')
_a = os.path.abspath(_a)
APP = 'file://' + (os.path.join(_a, 'index.html') if os.path.isdir(_a) else _a)
INSET = int(os.environ.get('INSET', '62'))
W, H = 440, 956
UA = 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1'
LISTO = "S.onboarded=true;S.toured=true;S.tips={today:1,debts:1,savings:1,progress:1,money:1};"
LIMPIO = "S=sample();" + LISTO + "save(true);render();"
MED = r"""()=>{const R=e=>{const r=e.getBoundingClientRect();return [+r.left.toFixed(1),+r.top.toFixed(1),+r.right.toFixed(1),+r.bottom.toFixed(1)]};
 const vis=e=>e&&e.offsetParent!==null&&getComputedStyle(e).display!=='none';
 const c={};for(const [k,s] of [['logo','.brand i'],['tema','[data-action=theme]'],['idioma','#langPill'],['ajustes','[data-action=settings]']]){const e=document.querySelector(s);if(vis(e))c[k]=R(e);}
 return {encabezado:R(document.querySelector('.brand-bar')),controles:c,arribaDeControles:Math.min(...Object.values(c).map(r=>r[1]))};}"""
ANC = r"""()=>{const o=[];for(let e=document.querySelector('.brand-bar');e;e=e.parentElement){const s=getComputedStyle(e),m={};
 if(s.filter!=='none')m.filter=s.filter;const bd=s.backdropFilter||s.webkitBackdropFilter;if(bd&&bd!=='none')m.backdrop=bd;
 if(s.transform!=='none')m.transform=s.transform;if(s.willChange!=='auto')m.willChange=s.willChange;
 if(Object.keys(m).length)o.push([e.tagName+'.'+e.className,m]);}return o;}"""
DER = r"""()=>{const o=new Set();for(let y=290;y<=360;y+=10)for(const e of document.elementsFromPoint(innerWidth-8,y)){const s=getComputedStyle(e);
 if(s.position!=='static'||/^(BUTTON|A|IMG|svg|INPUT)$/.test(e.tagName))o.add((e.id||e.className||e.tagName).toString().slice(0,30)+':'+s.position);}return [...o];}"""
HUECO = r"""()=>{if(tourI<0)return null;const el=tourEl(),h=document.getElementById('tourHole');if(!el||!h)return null;const a=el.getBoundingClientRect(),b=h.getBoundingClientRect();
 return {objetivo:[+a.top.toFixed(1),+a.bottom.toFixed(1)],hueco:[+b.top.toFixed(1),+b.bottom.toFixed(1)],dCentro:+(((b.top+b.bottom)-(a.top+a.bottom))/2).toFixed(1)};}"""
INS = "()=>{const d=document.createElement('div');d.style.cssText='position:fixed;top:0;height:env(safe-area-inset-top,0px);width:1px';document.body.appendChild(d);const h=d.getBoundingClientRect().height;d.remove();return h}"


async def abrir(b, tema, inset, w=W, h=H):
    ctx = await b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=3, is_mobile=True, has_touch=True, user_agent=UA, locale='es-CR', color_scheme=tema)
    pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:160]))
    pg.on('console', lambda m: errs.append('console:' + m.text[:160]) if m.type == 'error' else None)
    cdp = await ctx.new_cdp_session(pg)
    await cdp.send('Emulation.setSafeAreaInsetsOverride', {'insets': {'top': inset, 'topMax': inset, 'left': 0, 'right': 0, 'bottom': 34 if inset else 0, 'bottomMax': 34 if inset else 0}})
    await pg.goto(APP); await pg.wait_for_timeout(400)
    await pg.evaluate("localStorage.clear()"); await pg.reload(); await pg.wait_for_timeout(500)
    return ctx, pg, errs


async def tema_(pg, t):
    await pg.evaluate("t=>{S.theme=t;save(true);applyTheme();}", t); await pg.wait_for_timeout(150)


async def main():
    R = {'app': APP, 'inset': INSET}; F = []

    def chk(k, ok, v):
        R[k] = {'ok': bool(ok), **(v if isinstance(v, dict) else {'v': v})}
        if not ok: F.append(k)

    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ.get('CHROME') or None)
        for tema in ('dark', 'light'):
            ctx, pg, errs = await abrir(b, tema, INSET)
            R[f'{tema}-inset-medido'] = await pg.evaluate(INS)
            await tema_(pg, tema)
            anc = await pg.evaluate(ANC); chk(f'C-{tema}-antepasados-bienvenida', not anc, {'v': anc})
            d = await pg.evaluate(DER); chk(f'D-{tema}-borde-derecho-bienvenida', not d, {'v': d})
            await pg.evaluate(LIMPIO); await tema_(pg, tema); await pg.wait_for_timeout(300)
            anc = await pg.evaluate(ANC); chk(f'C-{tema}-antepasados-hoy', not anc, {'v': anc})
            # B · hoja, arriba del todo y con la página corrida
            for y in (0, 200):
                await pg.evaluate(f"closeSheet(true);window.scrollTo(0,{y})"); await pg.wait_for_timeout(250)
                antes = (await pg.evaluate(MED))['encabezado'][1]
                await pg.evaluate("shPay('d1')"); await pg.wait_for_timeout(500)
                con = (await pg.evaluate(MED))['encabezado'][1]
                chk(f'B-{tema}-hoja-scroll{y}', abs(con - antes) <= 1, {'sinHoja': antes, 'conHoja': con, 'salto': round(con - antes, 1)})
                await pg.evaluate("closeSheet(true)"); await pg.wait_for_timeout(400)
                despues = (await pg.evaluate(MED))['encabezado'][1]
                chk(f'B-{tema}-hoja-scroll{y}-al-cerrar', abs(despues - antes) <= 1, {'antes': antes, 'alCerrar': despues})
            # B · confirmación
            await pg.evaluate("closeSheet(true);window.scrollTo(0,120)"); await pg.wait_for_timeout(250)
            antes = (await pg.evaluate(MED))['encabezado'][1]
            await pg.evaluate("()=>{ask('¿Seguro?','Sí',true,'No');}")  # sin esperar la promesa de ask(); await pg.wait_for_timeout(500)
            con = (await pg.evaluate(MED))['encabezado'][1]; abierta = await pg.evaluate("askOpen()")
            chk(f'B-{tema}-confirmacion-scroll120', abierta and abs(con - antes) <= 1, {'abierta': abierta, 'sinConfirmacion': antes, 'conConfirmacion': con, 'salto': round(con - antes, 1)})
            await pg.evaluate("document.getElementById('confirmNo').click()"); await pg.wait_for_timeout(400)
            despues = (await pg.evaluate(MED))['encabezado'][1]
            chk(f'B-{tema}-confirmacion-al-cerrar', abs(despues - antes) <= 1, {'antes': antes, 'alCerrar': despues})
            # B y F · recorrido
            await pg.evaluate("window.scrollTo(0,0)"); await pg.wait_for_timeout(200)
            antes = (await pg.evaluate(MED))['encabezado'][1]
            await pg.evaluate("S.toured=false;S.tips={};save(true);startTour('today')"); await pg.wait_for_timeout(1500)
            con = (await pg.evaluate(MED))['encabezado'][1]; y = await pg.evaluate("pgY()")
            chk(f'B-{tema}-recorrido', abs(con - (antes - y)) <= 1, {'sinRecorrido': antes, 'pgY': y, 'esperado': antes - y, 'conRecorrido': con, 'salto': round(con - (antes - y), 1)})
            hu = await pg.evaluate(HUECO); chk(f'F-{tema}-hueco-recorrido', hu is not None and abs(hu['dCentro']) <= 2, {'v': hu})
            chk(f'G-{tema}-errores', not errs, {'v': errs})
            await ctx.close()
            # H · recorrido a 402x874
            ctx, pg, e2 = await abrir(b, tema, INSET, 402, 874)
            await pg.evaluate("S=sample();S.onboarded=true;S.toured=false;S.tips={};save(true);render();startTour('today')"); await pg.wait_for_timeout(1500)
            pasos = []
            for i in range(6):
                r = await pg.evaluate("()=>{if(tourI<0)return null;const h=document.getElementById('tourHole').getBoundingClientRect(),a=tourEl().getBoundingClientRect();return {paso:tourI,objetivoArriba:Math.round(a.top),huecoArriba:Math.round(h.top),pgY:pgY()}}")
                if not r: break
                pasos.append(r); await pg.evaluate("tourStep(1)"); await pg.wait_for_timeout(1600)
            chk(f'H-{tema}-recorrido-402-bajo-la-barra', bool(pasos) and all(x['huecoArriba'] >= INSET for x in pasos), {'pasos': pasos, 'errores': e2})
            await ctx.close()
            # E · sin inset
            ctx, pg, e3 = await abrir(b, tema, 0); await tema_(pg, tema)
            m = await pg.evaluate(MED)
            chk(f'E-{tema}-sin-inset', m['encabezado'][1] == 0 and abs(m['arribaDeControles'] - 12) <= 0.5 and not e3, {**m, 'errores': e3})
            await ctx.close()
        await b.close()
    R['FALLAS'] = F
    print(json.dumps(R, ensure_ascii=False, indent=1))
    assert not F, 'falla: ' + ', '.join(F)

asyncio.run(main())
