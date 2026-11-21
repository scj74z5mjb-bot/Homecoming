"""v798/pct.py · prueba de lo que SE VE: ningún porcentaje lleva espacio antes del «%» (spec 6n.2 a y la nota del 4 nov, d102043e).
En español y en inglés el porcentaje va pegado al número: «36%», nunca «36 %» (ni con espacio duro, fino o angosto). Las excepciones son el rótulo
f_apr «Tasa anual %» / «Annual rate %», que no tiene número, y los `.tp-pct` de Tu plata en español: 6v8.1 fila 35 aprueba «{pct} %» y «<1 %».
Esos nodos se quitan de esta lectura solo en español; `v8/tuplata.cjs` comprueba su formato y su cuenta. En inglés siguen prohibidos con espacio.

Complementa a v765/t65-p31.py, que revisa el diccionario I18N: esta lee la pantalla ya dibujada (document.body.innerText, el texto de los <text> de los SVG
y aria-label/title/placeholder), así que también agarra porcentajes armados en el código (pctTxt del anillo, way_pct, la barra del progreso, etc.).

Qué demuestra que mide algo: ok_control_* (la pantalla trae al menos un «\\d%» pegado; al menos 3 pantallas lo traen) y que la prueba falla con un mutante.
Pantallas que no se alcanzan se anotan en «info_no_alcanzada_*» (no fallan).
Uso:  cd pruebas && CHROME=... python v798/pct.py ../app    (HC_PCT_VER=1 imprime también los fragmentos con porcentaje)
"""
import asyncio, json, os, re, sys, traceback

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v790'))
sys.path.insert(0, os.path.join(AQUI, '..', 'v780'))
from _v790 import (esperar, ok, resultado, es_control, async_playwright, CHROME, FUENTE, LETRA, abrir, est, deuda, BASE, vigilar)  # noqa: E402
from _v780 import RELOJ  # noqa: E402

MAL = re.compile(r'\d[\s     ]+%')
BIEN = re.compile(r'\d%')

LEE_JS = r"""()=>{const out=[];
  out.push(document.body.innerText||'');
  document.querySelectorAll('svg text, svg title, svg desc').forEach(e=>out.push(e.textContent||''));
  document.querySelectorAll('[aria-label],[title],[placeholder]').forEach(e=>{for(const a of ['aria-label','title','placeholder']){const v=e.getAttribute(a);if(v)out.push(v)}});
  return out.join('\n')}"""


def estado(lang):
    e = est(lang)
    e['debts'] = [deuda('d1', 'Tarjeta BAC', 'card', 300000, 25000, 15, apr=42),
                  deuda('d2', 'Préstamo carro', 'loan', 900000, 60000, 5, apr=18),
                  deuda('d3', 'Tienda', 'card', 150000, 12000, 20, apr=0, aprUnknown=True),
                  deuda('d4', 'Tarjeta Visa', 'card', 40000, 5000, 10, apr=36),
                  deuda('d5', 'Cuotas celular', 'cuotas', 120000, 20000, 8),
                  deuda('d6', 'Amigo', 'loan', 6000, 2000, 12, apr=0)]
    e['fund'] = {'balance': 80000, 'monthly': 50000}
    e['budget'] = 200000
    e['payments'] = [{'id': 'p1', 'debt': 'd1', 'date': '2026-10-05', 'total': 30000, 'interest': 9000, 'ins': 0},
                     {'id': 'p2', 'debt': 'd2', 'date': '2026-10-06', 'total': 60000, 'interest': 12000, 'ins': 0}]
    e['pro'] = {'on': False, 'g': [], 'q': {'on': True, 'a': 600000}}
    e['startDebt'] = 1500000
    return e


async def leer(pg, R, nombre, ctl=None):
    """Lee la pantalla; ok_<nombre> = sin «\\d %»; anota si trae «\\d%»."""
    txt = await pg.evaluate(LEE_JS)
    if nombre.startswith('es_'):
        permitidos = await pg.evaluate("()=>[...document.querySelectorAll('.tp-pct')].filter(e=>e.checkVisibility()).map(e=>e.textContent||'')")
        for texto in permitidos:
            txt = txt.replace(texto, '', 1)
    malos = [txt[max(0, m.start() - 25):m.end() + 12].replace('\n', ' ') for m in MAL.finditer(txt)]
    buenos = len(BIEN.findall(txt))
    ok(R, nombre, not malos, malos[:4])
    R['_pct_' + nombre] = buenos
    if os.environ.get('HC_PCT_VER'):
        R['ver_' + nombre] = [txt[max(0, m.start() - 20):m.end() + 6].replace('\n', ' ') for m in BIEN.finditer(txt)][:5]
    return buenos


async def hoja(pg, R, nombre, codigo):
    """Abre una hoja con su función; si no se abre, lo anota (no falla)."""
    try:
        await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}"); await esperar(pg, 250)
        await pg.evaluate(codigo); await esperar(pg, 700)
        abierta = await pg.evaluate("()=>{const s=document.getElementById('sheet');return !!s&&s.classList.contains('open')&&document.getElementById('sheetBody').innerText.trim().length>0}")
    except Exception as ex:
        R['info_no_alcanzada_' + nombre] = str(ex)[:120]; return 0
    if not abierta:
        R['info_no_alcanzada_' + nombre] = 'la hoja no se abrió'; return 0
    n = await leer(pg, R, nombre)
    await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}"); await esperar(pg, 300)
    return n


async def caso_app(b, lang, R):
    ctx, pg, errs = await abrir(b, W=390, H=844, est_=estado(lang), lang=lang)
    for tab, nom in (('today', 'hoy'), ('debts', 'deudas'), ('savings', 'tuplata'), ('progress', 'progreso')):
        await pg.click(f'.tabs [data-tab={tab}]'); await esperar(pg, 700)
        await leer(pg, R, f'{lang}_{nom}')
    hojas = [('anillo_debes_en_total', "shTotal()"), ('deuda_detalle', "shDebt('d1')"), ('deuda_sin_tasa', "shDebt('d3')"),
             ('camino_llevas', "shWay()"), ('y_si', "shWhatIf('extra')"), ('y_si_raise', "shWhatIf('raise')"),
             ('historial_deuda', "shHist('d1')"), ('pagos', "shPays()"), ('pago_extra', "shExtra()"), ('presupuesto', "shBudget()"),
             ('quincena', "shQuin()"), ('ajustes', "document.querySelector('.icons [data-action=settings]').click()")]
    for nom, cod in hojas:
        await hoja(pg, R, f'{lang}_hoja_{nom}', cod)
    # anillo: tocar un pedazo (cambia el centro)
    try:
        await pg.evaluate("()=>{tab='debts';render(true);shTotal()}"); await esperar(pg, 700)
        await pg.evaluate("()=>{try{RING.sel=0}catch(e){}}")
        tocado = await pg.evaluate("()=>{const e=document.querySelector('.ring [data-i], .ring path, .ring circle');if(!e)return false;e.dispatchEvent(new MouseEvent('click',{bubbles:true}));return true}")
        await esperar(pg, 500); await leer(pg, R, f'{lang}_hoja_anillo_tocado')
        await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}"); await esperar(pg, 300)
    except Exception as ex:
        R[f'info_no_alcanzada_{lang}_anillo_tocado'] = str(ex)[:100]
    # Armá tu plan, paso 4
    try:
        await pg.evaluate("()=>{tab='debts';render(true);wizOpen()}"); await esperar(pg, 600)
        await pg.evaluate("()=>{wiz.step=4;render(true)}"); await esperar(pg, 800)
        paso = await pg.evaluate("()=>wiz?wiz.step:null")
        if paso == 4:
            await leer(pg, R, f'{lang}_armatuplan_paso4')
        else:
            R[f'info_no_alcanzada_{lang}_armatuplan_paso4'] = f'paso={paso}'
        for p in (1, 2, 3, 5):
            await pg.evaluate("(p)=>{if(wiz){wiz.step=p;render(true)}}", p); await esperar(pg, 500)
            await leer(pg, R, f'{lang}_armatuplan_paso{p}')
        await pg.evaluate("()=>{wiz=null;render(true)}"); await esperar(pg, 300)
    except Exception as ex:
        R[f'info_no_alcanzada_{lang}_armatuplan'] = str(ex)[:100]
    if errs:
        R.setdefault('errores_' + lang, []).extend(errs[:3])
    await ctx.close()


async def caso_bienvenida(b, lang, R):
    o = dict(viewport={'width': 390, 'height': 844}, device_scale_factor=2, is_mobile=True, has_touch=True,
             locale='en-US' if lang == 'en' else 'es-CR', timezone_id='America/Costa_Rica', service_workers='block', reduced_motion='reduce')
    ctx = await b.new_context(**o); ctx.set_default_timeout(10000); ctx.set_default_navigation_timeout(60000)
    pg = await ctx.new_page(); errs = []; vigilar(pg, errs)
    await pg.clock.set_fixed_time(RELOJ)
    await pg.goto(BASE + '/index.html')
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}"); await esperar(pg, 600)
    if lang == 'en':
        if await pg.evaluate("()=>S.lang") != 'en':
            await pg.evaluate("()=>{S.lang='en';render(true)}"); await esperar(pg, 400)
    elif await pg.evaluate("()=>S.lang") != 'es':
        await pg.evaluate("()=>{S.lang='es';render(true)}"); await esperar(pg, 400)
    await leer(pg, R, f'{lang}_bienvenida')
    for i in range(1, 7):                       # los pasos de la bienvenida, con el teclado fuera de juego: se salta con onbStep
        try:
            await pg.evaluate("(i)=>{onbStep=i;render(true)}", i); await esperar(pg, 400)
            await leer(pg, R, f'{lang}_bienvenida_paso{i}')
        except Exception as ex:
            R[f'info_no_alcanzada_{lang}_bienvenida_paso{i}'] = str(ex)[:100]; break
    if errs:
        R.setdefault('errores_' + lang, []).extend(errs[:3])
    await ctx.close()


async def caso_estaticas(b, lang, R):
    for pag in ('guia', 'encuesta'):
        o = dict(viewport={'width': 390, 'height': 844}, device_scale_factor=2, is_mobile=True, has_touch=True,
                 locale='en-US' if lang == 'en' else 'es-CR', service_workers='block', reduced_motion='reduce')
        ctx = await b.new_context(**o); ctx.set_default_timeout(10000)
        pg = await ctx.new_page(); errs = []; vigilar(pg, errs)
        try:
            await pg.goto(f'{BASE}/{pag}.html'); await esperar(pg, 800)
            # cambiar el idioma de la página si tiene selector; si no, queda el del navegador
            if lang == 'en':
                await pg.evaluate("""()=>{const b=[...document.querySelectorAll('button,a,[data-lang],[data-action]')].find(x=>/^(EN|English)$/i.test((x.textContent||'').trim())||x.getAttribute('data-lang')==='en');if(b)b.click()}""")
                await esperar(pg, 400)
            await leer(pg, R, f'{lang}_{pag}')
            await pg.evaluate("window.scrollTo(0,document.body.scrollHeight)"); await esperar(pg, 200)
        except Exception as ex:
            R[f'info_no_alcanzada_{lang}_{pag}'] = str(ex)[:120]
        if errs:
            R.setdefault('errores_' + lang + '_' + pag, []).extend(errs[:3])
        await ctx.close()


async def main():
    R = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for lang in ('es', 'en'):
            for fn in (caso_app, caso_bienvenida, caso_estaticas):
                try:
                    await fn(b, lang, R)
                except Exception as ex:
                    R[f'excepcion_{fn.__name__}_{lang}'] = (type(ex).__name__ + ': ' + str(ex).splitlines()[0])[:300]
                    R.setdefault('errores_exc', []).append(traceback.format_exc().splitlines()[-1][:200])
        await b.close()
    pantallas = {k[5:]: v for k, v in R.items() if k.startswith('_pct_')}
    con_pct = [k for k, v in pantallas.items() if v > 0]
    ok(R, 'control_hay_al_menos_3_pantallas_con_porcentaje_pegado', len(con_pct) >= 3, con_pct)
    ok(R, 'control_el_anillo_trae_porcentaje', any('hoja_anillo' in k for k in con_pct), con_pct)
    ok(R, 'control_se_leyeron_al_menos_30_pantallas', len(pantallas) >= 30, len(pantallas))
    ok(R, 'control_las_cuatro_pestañas_en_los_dos_idiomas', all(f'{l}_{n}' in pantallas for l in ('es', 'en') for n in ('hoy', 'deudas', 'tuplata', 'progreso')))
    malos = resultado(R)
    exc = [k for k in R if k.startswith('excepcion')]
    salida = {k: v for k, v in R.items() if not (k.startswith('ok_') and v is True) and not k.startswith('_pct_') and not (k.startswith('errores') and not v)}
    salida['_pantallas_leidas'] = len(pantallas); salida['_con_porcentaje_pegado'] = con_pct
    salida['_sin_porcentaje'] = [k for k, v in pantallas.items() if v == 0]
    salida['_no_alcanzadas'] = sorted(k[len('info_no_alcanzada_'):] for k in R if k.startswith('info_no_alcanzada_'))
    salida['_resultado'] = 'PASA' if not malos and not exc else 'FALLA: ' + ', '.join(malos + exc)
    print(json.dumps({'prueba': 'v798/pct.py (spec 6n.2 a)', 'app': FUENTE, 'letra': LETRA, **salida}, ensure_ascii=False, default=str))
    assert not malos and not exc, 'v798/pct.py falla: ' + ', '.join(malos + exc)


if __name__ == '__main__':
    asyncio.run(main())
