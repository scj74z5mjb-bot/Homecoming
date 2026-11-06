"""v7103test.py · prueba de aceptación de la v7.103 (spec 6bc: la barra de cada grupo con su color y «Lo que anotaste» con los grupos armados).

Regla 12: la escribió un agente que NO construyó la v7.103, desde el texto de 6bc (6bc.4 dice qué probar). Usa la armazón de v7101test.py (estado
sembrado, reloj fijo 28 oct 2026, Chromium, un JSON por caso, assert al final). Oráculos que no salen del código nuevo:
  · el color esperado de la barra es var(--g-{color}) con el color SEMBRADO del grupo (resuelto en la página), y además el del puntito del grupo en
    Tu plata; en un estado con colores cambiados por la persona (Comida rosado, Familia y salud verde), para ver que no es el de fábrica;
  · lo anotado se suma aquí desde los gastos sembrados, y se cruza con «de {amount} que gastaste en total» de cada hoja de grupo.

Casos (SOLO=id,id):
  barra-color     6bc.2  en shBgList(k) de los cinco grupos con color, el relleno de la barra = var(--g-{color sembrado}) = el puntito del grupo en
                         Tu plata; con los colores de fábrica y con dos cambiados
  otros-gris      6bc.2  en «Otros» la barra sigue en --muted
  fila-anotaste   6bc.3  con los grupos armados, en Tu plata la fila «Lo que anotaste {total} ›» va justo debajo de «Otros, hasta tu día de pago»
                         (dentro de la tarjeta); {total} = la suma de los gastos = el total de las hojas de grupo; tocarla abre «Lo que anotaste» con
                         ese número. Sin gastos en Otros, la fila sale igual (debajo de las cajitas)
  aire-anotaste   6bc.3  el aire: sin Otros, #bgAll a 12 ±1 px bajo .bg-caj; con Otros, #bgOther a 12 ±1 px bajo .bg-caj y #bgAll pegado a #bgOther (0 ±1);
                         a 320 y 390, día y noche, ES y EN
  fila-sin-nada   6bc.3  con los grupos armados y nada anotado en el período, la fila no sale
  desborde        6bc    a 320 × 568, día y noche, ES y EN: Tu plata y las hojas de grupo sin nada fuera de la pantalla ni de la hoja
  consola         —      sin errores de consola ni de página
(La caché homecoming-v7.103 de 6bc.4 no se prueba aquí: sw.js no viaja con el index.html que se prueba.)

Uso (desde pruebas/):
  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome MOTORES=chromium
  python v7103test.py                         (la app de ../app)
  V7103_HTML=/ruta/index.html python v7103test.py     (otra versión; o el primer argumento)
  FONTCONFIG_FILE=$PWD/letra-angosta.conf python v7103test.py
No comprobado en iPhone (letra SF Pro) ni en WebKit.
"""
import asyncio, json, os, sys, traceback

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import v7101test as T  # noqa: E402  (la armazón)
from v7101test import ok, cifra, money, norm, hoja, V, i18n, async_playwright  # noqa: E402

_h = os.environ.get('V7103_HTML') or (sys.argv[1] if len(sys.argv) > 1 else os.path.join(T.REPO, 'app', 'index.html'))
HTML = os.path.join(_h, 'index.html') if os.path.isdir(_h) else os.path.abspath(_h)
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]
GRUPOS = ['casa', 'comida', 'pasajes', 'familia', 'gustos']

# ---------------------------------------------------------------- estados nuevos (sobre los de v7101test)
_estado = T.estado
MAS = [('x7', '2026-10-05', 50000, 'casa', ''), ('x8', '2026-10-06', 10000, 'pasajes', ''), ('x9', '2026-10-07', 8000, 'familia', '')]
CAMBIADOS = {'comida': 'rosado', 'familia': 'verde'}   # colores que la persona cambió (los de fábrica: comida verde, familia rosado)


def estado(v='base', lang='es'):
    if v in ('fabrica', 'colores', 'sinotros', 'nada'):
        e = _estado('base', lang)
        g = e['pro']['g'] + [{'id': i, 'd': d, 'a': a, 'k': k, 'm': m, 'src': 'mano'} for i, d, a, k, m in MAS]
        if v == 'colores':
            for x in e['pro']['grp']:
                x['c'] = CAMBIADOS.get(x['id'], x['c'])
        if v == 'sinotros':
            g = [x for x in g if x['k'] != 'otros']
        if v == 'nada':
            g = []
        e['pro']['g'] = g
        return e
    return _estado(v, lang)


T.estado = estado   # Sesion.pagina lo busca en el módulo al abrir cada página


def gastos(v):
    return estado(v)['pro']['g']


def total(v, k=None):
    return sum(x['a'] for x in gastos(v) if k in (None, x['k']))


def color_sembrado(v, k):
    return next(x['c'] for x in estado(v)['pro']['grp'] if x['id'] == k)


BARRA_JS = r"""()=>{const b=document.querySelector('#sheetBody .big');if(!b)return null;const h=b.parentElement;
  for(const e of h.querySelectorAll('*')){const r=e.getBoundingClientRect();if(e.children.length===1&&r.width>100&&r.height>=3&&r.height<=12){const i=e.children[0];
    return {ratio:i.getBoundingClientRect().width/r.width,bg:getComputedStyle(i).backgroundColor,h:r.height};}}return null;}"""


async def tu_plata(pg):
    await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}"); await pg.wait_for_timeout(150)
    await pg.click('.tabs [data-tab=savings]'); await pg.wait_for_timeout(500)


async def puntos(pg):
    """El color del puntito de cada grupo en Tu plata (#bgCard [data-g=…]): el primer elemento redondo y vacío de 5 a 24 px."""
    return await pg.evaluate(r"""(ids)=>{const o={};for(const id of ids){const c=document.querySelector('#bgCard [data-g="'+id+'"]');if(!c){o[id]=null;continue;}
      const p=[...c.querySelectorAll('*')].find(e=>{const r=e.getBoundingClientRect(),q=getComputedStyle(e);return r.width>=5&&r.width<=24&&Math.abs(r.width-r.height)<1.5
        &&parseFloat(q.borderTopLeftRadius)>=r.width/2-1&&!__V.N(e.textContent)&&q.backgroundColor!=='rgba(0, 0, 0, 0)'});o[id]=p?getComputedStyle(p).backgroundColor:null;}return o;}""", GRUPOS)


async def fila(pg):
    """La fila «Lo que anotaste» de Tu plata, buscada por su texto (no por su id) en #view."""
    lab = await i18n(pg, 'bg_all_row', await pg.evaluate("()=>S.lang"))
    return await pg.evaluate(r"""(lab)=>{const v=document.getElementById('view');const c=[...v.querySelectorAll('button,[data-action],.row-btn')].filter(e=>__V.N(e.innerText).startsWith(lab));
      if(!c.length)return {n:0};const f=c[0],r=f.getBoundingClientRect(),o=document.getElementById('bgOther'),card=document.getElementById('bgCard'),prev=f.previousElementSibling;
      const caj=card?[...card.querySelectorAll('[data-g]')].map(x=>x.getBoundingClientRect().bottom):[];
      return {n:c.length,t:__V.N(f.innerText),id:f.id,top:r.top,right:r.right,enCard:!!card&&card.contains(f),
        trasOtros:!!o&&prev===o,otrosB:o?o.getBoundingClientRect().bottom:null,hayOtros:!!o,cajB:caj.length?Math.max(...caj):null};}""", lab)


# ---------------------------------------------------------------- casos
async def c_barra_color(S, R):
    for v in ('fabrica', 'colores'):
        for lang, tema, W, H in (('es', 'light', 390, 844), ('en', 'dark', 320, 568)):
            pg = await S.pagina(v, lang=lang, tema=tema, W=W, H=H, caso='barra-color')
            await tu_plata(pg)
            pts = await puntos(pg)
            for k in GRUPOS:
                tg = f'{v}_{k}_{lang}_{tema}'
                esp = await pg.evaluate("(c)=>__V.res('backgroundColor','var(--g-'+c+')')", color_sembrado(v, k))
                await hoja(pg, f'shBgList({json.dumps(k)})')
                b = await pg.evaluate(BARRA_JS)
                ok(R, f'barra_{tg}', b and b['bg'] == esp and b['bg'] == pts.get(k) and abs(b['ratio'] - total(v, k) / total(v)) < 0.012,
                   {'barra': b, 'esperado_var_g': esp, 'puntito': pts.get(k), 'color_sembrado': color_sembrado(v, k), 'ratio_esperado': total(v, k) / total(v)})
            if v == 'colores':
                fab = await pg.evaluate("()=>__V.res('backgroundColor','var(--g-verde)')")
                ok(R, f'control_comida_no_es_el_de_fabrica_{lang}_{tema}', pts.get('comida') and pts.get('comida') != fab, {'comida': pts.get('comida'), 'verde': fab})


async def c_otros_gris(S, R):
    for lang, tema in (('es', 'light'), ('en', 'dark')):
        pg = await S.pagina('colores', lang=lang, tema=tema, caso='otros-gris')
        await hoja(pg, "shBgList('otros')")
        b = await pg.evaluate(BARRA_JS); m = await pg.evaluate("()=>__V.res('backgroundColor','var(--muted)')")
        ok(R, f'{lang}_{tema}', b and b['bg'] == m and abs(b['ratio'] - total('colores', 'otros') / total('colores')) < 0.012, {'barra': b, 'muted': m})


async def c_fila_anotaste(S, R):
    for v in ('fabrica', 'sinotros'):
        for lang, tema, W, H in (('es', 'light', 390, 844), ('en', 'dark', 320, 568)):
            tg = f'{v}_{lang}_{tema}'
            pg = await S.pagina(v, lang=lang, tema=tema, W=W, H=H, caso='fila-anotaste')
            await tu_plata(pg)
            f = await fila(pg); tot = total(v)
            ok(R, f'una_fila_{tg}', f['n'] == 1, f)
            ok(R, f'monto_{tg}', f['n'] and cifra(f['t'][len(await i18n(pg, 'bg_all_row', lang)):]) == tot and f['t'].endswith('›'), {'fila': f.get('t'), 'suma_gastos': tot})
            if v == 'fabrica':
                ok(R, f'debajo_de_otros_{tg}', f['n'] and f['enCard'] and f['trasOtros'] and f['top'] >= f['otrosB'] - 1, f)
            else:
                ok(R, f'sin_otros_debajo_de_las_cajitas_{tg}', f['n'] and f['enCard'] and not f['hayOtros'] and f['cajB'] is not None and f['top'] >= f['cajB'] - 1, f)
            # el mismo total que dicen las hojas de grupo («de {amount} que gastaste en total»)
            linea = norm((await i18n(pg, 'bg_de_total', lang)).replace('{amount}', money(tot)))
            malas = []
            for k in [g for g in GRUPOS if total(v, g) > 0]:
                await hoja(pg, f'shBgList({json.dumps(k)})')
                if linea not in await V(pg, 'texto()'):
                    malas.append(k)
            ok(R, f'igual_al_total_de_las_hojas_{tg}', not malas, {'sin_la_linea': malas, 'linea': linea})
            # tocarla abre «Lo que anotaste» con ese número
            await tu_plata(pg)
            if f['n']:
                lab = await i18n(pg, 'bg_all_row', lang)
                loc = pg.locator('#view button, #view .row-btn').filter(has_text=lab).first
                await loc.scroll_into_view_if_needed(); await loc.click(); await pg.wait_for_timeout(600)
                abierta = await V(pg, 'abierta()')
                tit = await V(pg, 'titulo()') if abierta else None
                big = await pg.evaluate("()=>{const b=document.querySelector('#sheetBody .big');return b?__V.N(b.innerText):null}") if abierta else None
                ok(R, f'abre_lo_que_anotaste_{tg}', abierta and tit == lab and cifra(big) == tot, {'titulo': tit, 'big': big})
            else:
                ok(R, f'abre_lo_que_anotaste_{tg}', False, 'no hay fila')


async def c_aire_anotaste(S, R):
    """Spec 6bc.3: sin Otros, #bgAll va 12 px (±1) bajo .bg-caj; con Otros, #bgOther va 12 px bajo .bg-caj y #bgAll pegado a #bgOther (sin aire extra)."""
    for v in ('sinotros', 'fabrica'):
        for W, H in ((320, 568), (390, 844)):
            for tema in ('light', 'dark'):
                for lang in ('es', 'en'):
                    tg = f'{v}_{W}_{tema}_{lang}'
                    pg = await S.pagina(v, lang=lang, tema=tema, W=W, H=H, caso='aire-anotaste')
                    await tu_plata(pg)
                    m = await pg.evaluate(r"""()=>{const c=document.querySelector('#bgCard .bg-caj'),a=document.getElementById('bgAll'),o=document.getElementById('bgOther');
                      const b=e=>e?e.getBoundingClientRect():null;const C=b(c),A=b(a),O=b(o);
                      return {hayCaj:!!c,hayAll:!!a,hayOtros:!!o,cajaB:C&&C.bottom,gapCajAll:C&&A?A.top-C.bottom:null,gapCajOtros:C&&O?O.top-C.bottom:null,gapOtrosAll:O&&A?A.top-O.bottom:null,
                        allSigueAOtros:!!o&&!!a&&a.previousElementSibling===o,allSigueACaj:!!c&&!!a&&a.previousElementSibling===c};}""")
                    if v == 'sinotros':
                        ok(R, f'sin_otros_12px_bajo_las_cajitas_{tg}', m['hayCaj'] and m['hayAll'] and not m['hayOtros'] and m['allSigueACaj'] and m['gapCajAll'] is not None and abs(m['gapCajAll'] - 12) <= 1,
                           {**m, 'esperado': '#bgAll a 12 ±1 px del fondo de .bg-caj'})
                    else:
                        ok(R, f'con_otros_12px_y_all_pegado_{tg}', m['hayCaj'] and m['hayAll'] and m['hayOtros'] and m['allSigueAOtros'] and m['gapCajOtros'] is not None and abs(m['gapCajOtros'] - 12) <= 1
                           and m['gapOtrosAll'] is not None and abs(m['gapOtrosAll']) <= 1,
                           {**m, 'esperado': '#bgOther a 12 ±1 px de .bg-caj; #bgAll a 0 ±1 px de #bgOther'})


async def c_fila_sin_nada(S, R):
    for lang, tema in (('es', 'light'), ('en', 'dark')):
        pg = await S.pagina('nada', lang=lang, tema=tema, caso='fila-sin-nada')
        await tu_plata(pg)
        hay = await pg.evaluate("()=>!!document.querySelector('#bgCard [data-g]')")
        ok(R, f'control_grupos_armados_{lang}_{tema}', hay)
        f = await fila(pg)
        ok(R, f'sin_fila_{lang}_{tema}', f['n'] == 0 and not await pg.evaluate("()=>!!document.getElementById('bgAll')"), f)


async def c_desborde(S, R):
    for tema in ('light', 'dark'):
        for lang in ('es', 'en'):
            malos = []
            pg = await S.pagina('colores', W=320, H=568, tema=tema, lang=lang, caso='desborde')
            await tu_plata(pg)
            d = await pg.evaluate(r"""()=>{const W=innerWidth,out=[];for(const e of document.querySelectorAll('#bgCard *, #bgCard')){const r=e.getBoundingClientRect();
              if(r.width<0.5||r.height<0.5)continue;if(r.right>W+0.5||r.left<-0.5)out.push(e.tagName+'.'+e.className+' '+__V.N(e.innerText).slice(0,20));}
              return {sw:document.documentElement.scrollWidth,W,out:out.slice(0,5)}}""")
            if d['sw'] > d['W'] + 1 or d['out']:
                malos.append(('tu_plata', d))
            f = await fila(pg)
            if f['n'] and f['right'] > 320.5:
                malos.append(('fila', f))
            for k in GRUPOS + ['otros', 'all']:
                await hoja(pg, f'shBgList({json.dumps(k)})')
                x = await V(pg, 'desborde()')
                if x['sw'] > x['cw'] + 1 or x['out']:
                    malos.append((k, x))
            ok(R, f'320_{tema}_{lang}', not malos, malos[:6])


CASOS = [('barra-color', c_barra_color), ('otros-gris', c_otros_gris), ('fila-anotaste', c_fila_anotaste), ('aire-anotaste', c_aire_anotaste), ('fila-sin-nada', c_fila_sin_nada),
         ('desborde', c_desborde), ('consola', None)]


async def main():
    assert os.path.isfile(HTML), HTML
    base = T.servir_html(HTML)
    resumen, fallan = {}, []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=T.CHROME) if T.CHROME else await p.chromium.launch()
        S = T.Sesion(b, base, base)
        try:
            for nom, fn in CASOS:
                if SOLO and nom not in SOLO:
                    continue
                R = {'caso': nom}
                if fn is None:
                    ok(R, 'sin_errores', not T.ERRS, T.ERRS[:8])
                else:
                    n0 = len(T.ERRS)
                    try:
                        await fn(S, R)
                    except Exception as ex:
                        R['ok_sin_excepcion'] = False; R['excepcion'] = (type(ex).__name__ + ': ' + str(ex))[:400]; R['traza'] = traceback.format_exc()[-600:]
                    await S.cerrar()
                    if len(T.ERRS) > n0:
                        R['errores_consola'] = [e[1:] for e in T.ERRS[n0:n0 + 5]]
                pasa = all(v for k, v in R.items() if k.startswith('ok_')) and any(k.startswith('ok_') for k in R)
                R['pasa'] = pasa
                print(json.dumps(R, ensure_ascii=False, default=str)); sys.stdout.flush()
                resumen[nom] = 'pasa' if pasa else 'falla'
                if not pasa:
                    fallan.append(nom)
        finally:
            await S.cerrar(); await b.close()
    print(json.dumps({'resumen': 'v7103test', 'html': HTML, 'motor': os.environ.get('MOTORES', 'chromium'), 'letra': T.LETRA, 'casos': resumen, 'fallan': fallan},
                     ensure_ascii=False))
    assert resumen and not fallan, f'fallan: {fallan}'


if __name__ == '__main__':
    asyncio.run(main())
