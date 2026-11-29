"""K182 (spec 6v8.105, 6l G «Sin saltos al soltar»), 29 nov 2026: encoger() de v8/js/01-corredor.js no vuelve a medir una cifra que
no cambió. Esta prueba mide que ningún tamaño final cambia contra la misma app con el arreglo apagado (window.__v8K182=false).
El salto mismo lo mide tourtest.py (SOLO=final: 3 de 35 fallaban a 390 × 664 con 1e53c335).

Por ejemplo (base, cards, cuotas, split, small, tight, house), a 440×956, 390×664 y 320×568, de día y de noche, en las 4 pestañas:
  - ok_igual_apagado: cada cifra que encoger() ajusta ([data-fit]) tiene el mismo tamaño de letra y de renglón, el mismo texto y el mismo
    ancho que con el arreglo apagado;
  - ok_cabe: ninguna se sale de su caja (scrollWidth ≤ clientWidth + 0,5) salvo las que llegaron al tope de abajo, igual que apagado;
  - ok_girar: en Deudas, girar 390 → 320 → 390 deja los tamaños de 320 y después los de 390 (el ancho cambia la llave y se mide otra vez);
  - ok_texto_nuevo: en Deudas, una deuda que pasa a ₡99,999,999,999 (dato guardado, render()) se mide otra vez y da lo mismo que apagado;
  - control_llave: con el arreglo prendido hay cifras con data-fit-k; apagado, ninguna;
  - sin errores de consola.
Casos de la llave (Revisión 2, 29 nov: lo de arriba casi siempre compara la primera medida, porque render() hace cifras nuevas), por ejemplo
a 390 × 664 de día, en Deudas, en la MISMA página (sin render()), con el arreglo prendido y apagado:
  - llave_igual: correr fit() dos veces sin cambiar nada no toca el estilo de ninguna cifra (0 cambios de style); apagado sí lo toca (control);
  - llave_texto: el número grande cambia de texto sin render() (como al terminar el carrete) y se mide otra vez: mismo tamaño que apagado
    y distinto del de antes (control);
  - llave_ancho: el número grande cambia de ancho sin render() y se mide otra vez: mismo tamaño que apagado y distinto del de antes.
  MUTANTE=2 deja la llave igual al cambiar el texto (como si la llave no tuviera el texto) y MUTANTE=3 al cambiar el ancho: tienen que fallar.
  La letra que carga tarde la mide v8/k182_letra.cjs (6v8.105 punto 5).
Uso (desde pruebas/): python3 v8/k182_tamanos.py [carpeta app]   APP=…  CHROME=…  EJ=base,cards
MUTANTE=1 cambia el tamaño guardado de una cifra antes de volver a correr fit() (la llave ya no deja medir): tiene que fallar.
Usa assert; imprime un JSON por caso.
"""
import asyncio, json, os, sys
from playwright.async_api import async_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
APP = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.environ.get('APP', os.path.join(AQUI, '..', '..', 'app')))
if APP.endswith('.html'):
    APP = os.path.dirname(APP)
CHROME = os.environ.get('CHROME') or '/opt/pw-browsers/chromium'
EJ = [x for x in os.environ.get('EJ', 'base,cards,cuotas,split,small,tight,house').split(',') if x]
MUT = os.environ.get('MUTANTE') == '1'
MUT_N = os.environ.get('MUTANTE') or ''
TAMANOS = [(440, 956), (390, 664), (320, 568)]
TABS = ['today', 'debts', 'savings', 'progress']
HOY = '2026-11-29T10:00:00-06:00'

LEER = """()=>[...document.querySelectorAll('#view [data-fit]')].map(e=>{const c=getComputedStyle(e);
  return [e.id||e.className, e.textContent.replace(/\\s+/g,' ').trim(), c.fontSize, c.lineHeight, e.clientWidth, e.scrollWidth<=e.clientWidth+0.5||e.dataset.fit==='20'||e.dataset.fit==='17'||e.dataset.fit==='36']})"""
LLAVES = "()=>document.querySelectorAll('#view [data-fit-k]').length"


async def abrir(b, W, H, tema, apagado):
    ctx = await b.new_context(viewport={'width': W, 'height': H}, device_scale_factor=1, color_scheme=tema, service_workers='block',
                              reduced_motion='reduce', locale='es-CR', timezone_id='America/Costa_Rica')
    if apagado:
        await ctx.add_init_script('window.__v8K182=false')
    pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
    pg.on('console', lambda m: errs.append('console: ' + m.text) if m.type == 'error' and 'favicon' not in m.text else None)
    await pg.clock.set_fixed_time(HOY)
    await pg.goto('file://' + os.path.join(APP, 'index.html')); await pg.wait_for_timeout(400)
    return ctx, pg, errs


async def tab(pg, t):
    await pg.evaluate(f"tab='{t}';render()"); await pg.wait_for_timeout(250)
    await pg.evaluate("()=>{(window.__v8runs||[]).forEach(f=>f())}"); await pg.wait_for_timeout(120)


async def correr(b, ej, W, H, tema, apagado):
    ctx, pg, errs = await abrir(b, W, H, tema, apagado)
    try:
        await pg.evaluate(f"loadDemo('{ej}');S.onboarded=true;S.toured=true;S.tips={{today:1,debts:1,money:1,savings:1,progress:1}};S.theme='{tema}';save();tab='today';render()")
        await pg.wait_for_timeout(500)
        R = {'tabs': {}, 'llaves': 0}
        for t in TABS:
            await tab(pg, t)
            if MUT and not apagado and t == 'debts':
                # el mutante: otro tamaño guardado en el número grande; con la llave igual, fit() no lo corrige
                await pg.evaluate("()=>{const e=document.querySelector('#view .cr-heroe .big');if(e){e.style.fontSize='30px'}}")
                await pg.evaluate("()=>{(window.__v8runs||[]).forEach(f=>f())}"); await pg.wait_for_timeout(120)
            R['tabs'][t] = await pg.evaluate(LEER)
            R['llaves'] += await pg.evaluate(LLAVES)
        await tab(pg, 'debts')
        if W == 390:
            gir = []
            for w2, h2 in [(320, 568), (390, 664)]:
                await pg.set_viewport_size({'width': w2, 'height': h2}); await pg.wait_for_timeout(250)
                await pg.evaluate("()=>{(window.__v8runs||[]).forEach(f=>f())}"); await pg.wait_for_timeout(150)
                gir.append(await pg.evaluate(LEER))
            R['girar'] = gir
        await pg.evaluate("()=>{const d=S.debts.find(x=>x.balance>0);if(d){d.balance=99999999999;save();render()}}"); await pg.wait_for_timeout(300)
        await pg.evaluate("()=>{(window.__v8runs||[]).forEach(f=>f())}"); await pg.wait_for_timeout(150)
        R['texto_nuevo'] = await pg.evaluate(LEER)
        R['errores'] = errs
        return R
    finally:
        await ctx.close()


HEROE = '#view .cr-heroe .big'
CIFRAS = '#view .cr-heroe .big,#view .cr-hoja .card>.big,#view .cr-hoja #planHead>.big,#view .cr-hoja #fundTop>.big,#view .cr-hoja .cajita .num:not(.txt)'
CORRER = "()=>{(window.__v8runs||[]).forEach(f=>f())}"
TAM = "(s)=>{const e=document.querySelector(s);const c=getComputedStyle(e);return [e.textContent.trim(),c.fontSize,c.lineHeight,e.clientWidth]}"


async def llave_casos(b, ej, apagado):
    ctx, pg, errs = await abrir(b, 390, 664, 'light', apagado)
    try:
        await pg.evaluate(f"loadDemo('{ej}');S.onboarded=true;S.toured=true;S.tips={{today:1,debts:1,money:1,savings:1,progress:1}};save();tab='debts';render()")
        await pg.wait_for_timeout(500); await pg.evaluate(CORRER); await pg.wait_for_timeout(150)
        R = {}
        # igual: cuántas veces cambia el atributo style de una cifra al correr fit() dos veces sin cambiar nada
        await pg.evaluate("(s)=>{window.__cambios=0;const mo=new MutationObserver(l=>{window.__cambios+=l.length});document.querySelectorAll(s).forEach(e=>mo.observe(e,{attributes:true,attributeFilter:['style']}));window.__mo=mo}", CIFRAS)
        await pg.evaluate(CORRER); await pg.wait_for_timeout(80); await pg.evaluate(CORRER); await pg.wait_for_timeout(80)
        R['cambios_igual'] = await pg.evaluate("()=>{window.__mo.disconnect();return window.__cambios}")
        # texto: el número grande cambia de texto en la misma página
        R['antes'] = await pg.evaluate(TAM, HEROE)
        mut2 = 'true' if (MUT_N == '2' and not apagado) else 'false'
        await pg.evaluate(f"(s)=>{{const e=document.querySelector(s);const k=e.dataset.fitK;e.textContent='₡999,999,999,999';if({mut2}&&k){{const p=k.split('|');p[4]=e.textContent;e.dataset.fitK=p.join('|')}}}}", HEROE)
        await pg.wait_for_timeout(150); await pg.evaluate(CORRER); await pg.wait_for_timeout(150)
        R['texto'] = await pg.evaluate(TAM, HEROE)
        # ancho: el número grande cambia de ancho en la misma página
        mut3 = 'true' if (MUT_N == '3' and not apagado) else 'false'
        await pg.evaluate(f"(s)=>{{const e=document.querySelector(s);const k=e.dataset.fitK;e.style.maxWidth=Math.round(e.clientWidth*0.6)+'px';if({mut3}&&k){{const p=k.split('|');p[2]=String(e.clientWidth);e.dataset.fitK=p.join('|')}}}}", HEROE)
        await pg.wait_for_timeout(150); await pg.evaluate(CORRER); await pg.wait_for_timeout(150)
        R['ancho'] = await pg.evaluate(TAM, HEROE)
        R['errores'] = errs
        return R
    finally:
        await ctx.close()


async def main():
    fallan = []; n = 0; giro = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME, args=['--no-sandbox'])
        for ej in EJ:
            for W, H in TAMANOS:
                for tema in ('light', 'dark'):
                    quien = f'{ej}@{W}-{tema}'; n += 1
                    on = await correr(b, ej, W, H, tema, False)
                    off = await correr(b, ej, W, H, tema, True)
                    R = {}
                    R['ok_hay_cifras'] = sum(len(v) for v in on['tabs'].values()) > 0
                    R['ok_igual_apagado'] = on['tabs'] == off['tabs']
                    if not R['ok_igual_apagado']:
                        R['dif'] = {t: [[a, c] for a, c in zip(on['tabs'][t], off['tabs'][t]) if a != c][:3] for t in TABS if on['tabs'][t] != off['tabs'][t]}
                    R['ok_cabe'] = [x[5] for t in TABS for x in on['tabs'][t]] == [x[5] for t in TABS for x in off['tabs'][t]]
                    R['ok_texto_nuevo'] = on['texto_nuevo'] == off['texto_nuevo'] and on['texto_nuevo'] != on['tabs']['debts']
                    if not R['ok_texto_nuevo']:
                        R['texto_nuevo'] = [on['texto_nuevo'][:4], off['texto_nuevo'][:4]]
                    R['control_llave'] = on['llaves'] > 0 and off['llaves'] == 0
                    if W == 390:
                        R['ok_girar_igual_apagado'] = on['girar'] == off['girar']
                        giro[(ej, tema)] = on['girar']
                    R['errores'] = on['errores'] + off['errores']
                    malos = [k for k, v in R.items() if (k.startswith('ok_') or k.startswith('control_')) and not v] + (['errores de consola'] if R['errores'] else [])
                    R['_resultado'] = 'PASA' if not malos else 'FALLA: ' + ', '.join(malos)
                    print(json.dumps({'caso': quien, 'mutante': MUT, **R}, ensure_ascii=False)); sys.stdout.flush()
                    if malos:
                        fallan.append(quien)
        # girar 390 → 320 da los tamaños de 320 que se miden al abrir a 320 (Deudas, con el arreglo prendido)
        for ej in EJ:
            for tema in ('light', 'dark'):
                a320 = await correr(b, ej, 320, 568, tema, False)
                ok = (ej, tema) in giro and giro[(ej, tema)][0] == a320['tabs']['debts']
                n += 1; print(json.dumps({'caso': f'girar_{ej}_{tema}', 'ok_girar_320_como_abrir_320': ok}, ensure_ascii=False))
                if not ok:
                    fallan.append(f'girar_{ej}_{tema}')
        # la llave en la misma página (sin render())
        for ej in EJ:
            on = await llave_casos(b, ej, False); off = await llave_casos(b, ej, True)
            R = {'on': on, 'off': off}
            R['ok_llave_igual'] = on['cambios_igual'] == 0
            R['control_igual_apagado_mide'] = off['cambios_igual'] > 0
            R['ok_llave_texto'] = on['texto'] == off['texto']
            R['control_texto_cambia'] = on['texto'][1] != on['antes'][1] or off['texto'][1] != off['antes'][1]
            R['ok_llave_ancho'] = on['ancho'] == off['ancho']
            R['control_ancho_cambia'] = off['ancho'][1] != off['texto'][1]
            R['errores'] = on['errores'] + off['errores']
            malos = [k for k, v in R.items() if (k.startswith('ok_') or k.startswith('control_')) and not v] + (['errores de consola'] if R['errores'] else [])
            n += 1; print(json.dumps({'caso': f'llave_{ej}', 'mutante': MUT_N, '_resultado': 'PASA' if not malos else 'FALLA: ' + ', '.join(malos), **R}, ensure_ascii=False)); sys.stdout.flush()
            if malos:
                fallan.append(f'llave_{ej}')
        await b.close()
    print(json.dumps({'resumen': 'v8/k182_tamanos', 'app': APP, 'casos': n, 'pasan': n - len(fallan), 'fallan': fallan}, ensure_ascii=False))
    assert not fallan, 'k182_tamanos falla: ' + ', '.join(fallan)


if __name__ == '__main__':
    asyncio.run(main())
