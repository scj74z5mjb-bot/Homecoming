# v7.61 (W23): con una A guardada en localStorage 'homecoming.proto.resalte' (antes dibujaba la raya) la etiqueta D sale igual; A, B, C y E dejaron de esperarse. Falla con la v7.60.2.
# spec 6l J (Wilmer, 2026-10-02): en el recorrido de Tu plan, la forma D pone la etiqueta «Esto pagás / al mes» («Your monthly / payment»)
# a la DERECHA del número, en dos líneas, y la tarjeta ya no lleva la balanza. A 320 no cabe (medido): la etiqueta baja con la flecha arriba.
# spec 6l N (Wilmer, 3 oct, etiqueta D opción C): la etiqueta queda a la MITAD del número (antes ~4 px alta): se mide el centro de la etiqueta contra el centro del texto del número
# (dy_centro, en px; vale ≤ 1,5; con la versión anterior daba -4,3). A 320 no cambia (la etiqueta va debajo).
# Revisa a 320, 375, 390 y 430, español e inglés, monto corto y largo: dónde quedó la etiqueta, que no se salga de la tarjeta ni de la pantalla,
# que esté dentro de lo iluminado (medido: no vale si no hay marco), que a 320 la línea «al mes, a tus deudas» se esconda (repetiría la etiqueta) y en los demás se vea, que la tarjeta no tenga dibujo y que no haya errores. Falla con la versión anterior (etiqueta siempre abajo, con balanza).
import asyncio, json, os, sys
from playwright.async_api import async_playwright
APP = 'file://' + os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'app', 'index.html'))
CHROME = os.environ.get('CHROME') or None
SHOTS = os.environ.get('SHOTS')
MIDE = """(()=>{const c=document.getElementById('planCard'),big=c.querySelector('.big'),tg=c.querySelector('.tour-tag');
  if(!tg)return {etiqueta:null};const b=big.getBoundingClientRect(),g=tg.getBoundingClientRect(),cb=c.getBoundingClientRect(),h=document.getElementById('tourHole');
  const hb=h?h.getBoundingClientRect():null;
  return {texto:tg.innerText,lineas:(()=>{const st=getComputedStyle(tg);return Math.round((g.height-parseFloat(st.paddingTop)-parseFloat(st.paddingBottom))/parseFloat(st.lineHeight));})(),
    al_lado:g.left>=b.right-1&&Math.abs((g.top+g.bottom)/2-(b.top+b.bottom)/2)<12,abajo:g.top>=b.bottom-2,
    dentro_tarjeta:g.left>=cb.left&&g.right<=cb.right+0.5,dentro_pantalla:g.right<=innerWidth,
    dentro_iluminado:hb?(g.left>=hb.left-1&&g.right<=hb.right+1&&g.top>=hb.top-1&&g.bottom<=hb.bottom+1):null,
    dy_centro:(()=>{const rg=document.createRange();rg.selectNodeContents(big);const t=rg.getBoundingClientRect();return Math.round(((g.top+g.bottom)/2-(t.top+t.bottom)/2)*100)/100;})(),
    con_dibujo:!!c.querySelector('.card-art'),linea_abajo_visible:(()=>{const mo=c.querySelector('.money');return !!mo&&getComputedStyle(mo).display!=='none';})(),desborde:document.documentElement.scrollWidth>innerWidth}})()"""
async def main():
    R = {}; ok = True
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for W in (320, 375, 390, 430):
            for lang in ('es', 'en'):
                for presu in (520000, 1250000):
                    ctx = await b.new_context(viewport={'width': W, 'height': 844}, device_scale_factor=2)
                    pg = await ctx.new_page(); errs = []
                    pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
                    await pg.add_init_script("try{localStorage.setItem('homecoming.proto.resalte','A')}catch(e){}")   # v7.61 (W23): un A guardado en el teléfono (la raya) ya no se lee: sale la etiqueta D de todas formas
                    await pg.goto(APP); await pg.wait_for_timeout(400)
                    await pg.evaluate(f"S=sample();S.lang='{lang}';S.budget={presu};S.onboarded=true;S.toured=true;save();startTour('debts',0)")
                    await pg.wait_for_timeout(1500)
                    r = await pg.evaluate(MIDE); r['errores'] = errs
                    esperado = 'abajo' if W == 320 else 'al_lado'
                    # v8 (6v8.4, el monto más chico): la regla de 6l J es «a la derecha si cabe; si no, abajo». En la 7.114 a 320 nunca cabía;
                    # en la v8 un monto corto cabe a la derecha a 320. Se acepta cualquiera de las dos formas a 320, cada una completa.
                    if W == 320 and r.get('al_lado') and not r.get('abajo'): esperado = 'al_lado'
                    abajo_ = esperado == 'abajo'
                    r['ok'] = bool(r.get('texto')) and r.get(esperado) and r['lineas'] == 2 and r['dentro_tarjeta'] and r['dentro_pantalla'] and r['dentro_iluminado'] is True and (abajo_ or abs(r['dy_centro']) <= 1.5) and not r['con_dibujo'] and r['linea_abajo_visible'] == (not abajo_) and not r['desborde'] and not errs
                    if SHOTS: os.makedirs(SHOTS, exist_ok=True); await pg.screenshot(path=f'{SHOTS}/d-{W}-{lang}-{presu}.png')
                    k = f'{W}-{lang}-{presu}'; R[k] = r; ok &= bool(r['ok'])
                    await ctx.close()
        await b.close()
    for k, v in R.items(): print(k, json.dumps(v, ensure_ascii=False))
    print('TODO_OK' if ok else 'FALLA'); sys.exit(0 if ok else 1)
asyncio.run(main())
