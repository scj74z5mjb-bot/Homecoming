# El doble toque no acerca la pantalla (v7.12, spec «Doble toque hacía zoom en iPhone»; Wilmer lo vio otra vez el 8 oct en beta-prueba,
# en el recorrido de Tu plan: la pantalla quedó acercada sobre la etiqueta «Esto pagás / al mes»).
# Hipótesis (no confirmada en iPhone): Safari acerca con dos toques seguidos donde el elemento tocado no dice touch-action:manipulation (o pan-y);
# en teoría Safari cruza el valor de html con los de adentro, así que la prueba vigila las dos defensas, no el acercamiento mismo.
# Chromium y WebKit de escritorio no acercan con doble toque, así que la prueba no puede ver el acercamiento: mira las dos causas.
#   a) touch-action de cada elemento visible (Hoy, Deudas, Tu plata, Progreso y el paso del recorrido de Tu plan; no abre hojas):
#      tiene que ser manipulation o pan-y. touch-action no se hereda: con la regla solo en html, los demás quedan en auto.
#   b) el segundo toque rápido (< 350 ms) sobre algo que no es botón, enlace ni campo se cancela (preventDefault en touchend),
#      que es lo que en iPhone evita el acercamiento; sobre un botón no se cancela (el botón tiene que seguir funcionando).
# Falla con la versión anterior (bee9a6e): a) cientos de elementos en auto; b) el segundo toque no se cancela.
import asyncio, json, os, sys
from playwright.async_api import async_playwright
APP = 'file://' + os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'app', 'index.html'))
CHROME = os.environ.get('CHROME') or None
MALOS = """(()=>{const ok=new Set(['manipulation','pan-y']),m=[];
  for(const el of document.querySelectorAll('body *')){const r=el.getBoundingClientRect();if(!r.width||!r.height)continue;
    const st=getComputedStyle(el);if(st.display==='none'||st.visibility==='hidden')continue;
    if(!ok.has(st.touchAction))m.push((el.id?'#'+el.id:el.tagName.toLowerCase()+'.'+[...el.classList].join('.'))+' '+st.touchAction);}
  return m;})()"""
TOQUES = """(sel)=>{const el=document.querySelector(sel);if(!el)return null;const r=el.getBoundingClientRect(),x=r.left+r.width/2,y=r.top+r.height/2;
  const t=()=>new Touch({identifier:1,target:el,clientX:x,clientY:y});const res=[];
  for(let i=0;i<2;i++){el.dispatchEvent(new TouchEvent('touchstart',{bubbles:true,cancelable:true,touches:[t()],targetTouches:[t()],changedTouches:[t()]}));
    const e=new TouchEvent('touchend',{bubbles:true,cancelable:true,touches:[],targetTouches:[],changedTouches:[t()]});el.dispatchEvent(e);res.push(e.defaultPrevented);}
  return res;}"""
async def main():
    R = {}; ok = True
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for tema in ('light', 'dark'):
            ctx = await b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2, has_touch=True, is_mobile=True)
            pg = await ctx.new_page(); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
            await pg.goto(APP); await pg.wait_for_timeout(400)
            await pg.evaluate(f"S=sample();S.theme='{tema}';S.onboarded=true;S.toured=true;S.tips={{today:true,money:true,pro:true,progress:true,progress2:true,debts:true}};save();render()")
            await pg.wait_for_timeout(500)
            malos = {}
            for tab in ('today', 'debts', 'savings', 'progress'):
                await pg.evaluate(f"tab='{tab}';render()"); await pg.wait_for_timeout(400)
                malos[tab] = await pg.evaluate(MALOS)
            await pg.evaluate("startTour('debts',0)"); await pg.wait_for_timeout(1500)
            malos['recorrido_tu_plan'] = await pg.evaluate(MALOS)
            tag = await pg.evaluate("!!document.querySelector('#planCard .tour-tag')")
            toque_etiqueta = await pg.evaluate(TOQUES, '#planCard .tour-tag') if tag else await pg.evaluate(TOQUES, '#planCard .big')
            toque_boton = await pg.evaluate(TOQUES, '.tour button, .tour .btn')
            r = {'malos': {k: v[:6] for k, v in malos.items()}, 'n_malos': {k: len(v) for k, v in malos.items()},
                 'toque_etiqueta': toque_etiqueta, 'toque_boton': toque_boton, 'errores': errs}
            r['ok'] = all(n == 0 for n in r['n_malos'].values()) and toque_etiqueta == [False, True] and toque_boton is not None and toque_boton[1] is False and not errs
            R[tema] = r; ok &= r['ok']
            await ctx.close()
        await b.close()
    print(json.dumps(R, ensure_ascii=False, indent=1))
    print('TODO_OK' if ok else 'FALLA'); sys.exit(0 if ok else 1)
asyncio.run(main())
