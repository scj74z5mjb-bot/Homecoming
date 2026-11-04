"""v795/aop.py · prueba independiente de la v7.95 (spec «## 6ao, v7.95» y «## 6ap, v7.95»).

Regla 12: la escribió un agente que NO construyó la v7.95, solo desde el texto de 6ao y 6ap, sin leer el código nuevo. De la app se usa solo lo que
ya existía en la v7.94 para LLEGAR y LEER: el estado en localStorage, sample() (datos de ejemplo como datos propios: S.demo en false), las pestañas
(`#nav [data-tab]`), `hoursFloor()`, `hrs()`, `I18N` (el spec nombra las claves `ms_*`, `name_ph`), `wizOpen()`, `shDebt('')` y los ids `#dName` /
`#wName` (los campos de nombre de la hoja de deuda y de Armá tu plan, que ya estaban). Los textos esperados van escritos aquí, copiados del spec.

Casos (SOLO=meta,ejemplo,nombre elige):
  ejemplo  6ao: con los datos de ejemplo, en Progreso, la frase bajo el tarrito dice «… h para un mes de trabajo.» (ES) y «… h to go for a month of
           work.» (EN): la meta en minúscula; no queda «para Un» ni «for A».
  meta     6ao: para CADA clave `ms_*` del diccionario (se leen de I18N, no se enumeran a mano) y para cada idioma: se arman pagos para que esa sea la
           siguiente meta (hoursFloor() justo debajo de la anterior... y también a 1 h de ella, para «Falta 1 h para …»), y la frase lleva el nombre con la
           primera letra en minúscula y el resto igual. La cajita «Siguiente logro» / «Next milestone» sigue con el nombre en mayúscula.
  nombre   6ap: el campo de nombre de una deuda nueva (hoja de Deudas y Armá tu plan) tiene de ejemplo gris «Tarjeta, préstamo, carro…» (ES) y
           «Card, loan, car…» (EN); ya no sale «BAC» ahí; la deuda de los datos de ejemplo sigue llamándose «Tarjeta BAC» (así en la v7.95;
           desde la v7.96, spec 6as, se llama «Tarjeta»: estas comprobaciones dicen «Tarjeta», exacto).
Todo caso también exige cero errores de consola. ok_control_* pasan con la v7.94 y con la v7.95 (el montaje es el correcto); los demás ok_* son lo
nuevo y fallan con la v7.94.
Uso:  cd pruebas && CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python v795/aop.py [carpeta de la app]   (por defecto ../app; o APP=carpeta)
"""
import asyncio, copy, json, os, re, sys, traceback

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v790'))
from _v790 import (esperar, cerrar_recorrido, ok, resultado, es_control, async_playwright, vigilar,  # noqa: E402
                   CHROME, SOLO, FUENTE, LETRA, BASE, KEY_POR_DEFECTO)

TEMAS = ['light', 'dark']
LANGS = ['es', 'en']
RELOJ = '2026-11-15T10:00:00-06:00'

# ---------------------------------------------------------------- lo que dice el spec, escrito a mano
FRASE_MES = {'es': 'h para un mes de trabajo.', 'en': 'h to go for a month of work.'}
MALA_MES = {'es': 'para Un mes', 'en': 'for A month'}
PH = {'es': 'Tarjeta, préstamo, carro…', 'en': 'Card, loan, car…'}
PH_VIEJO = {'es': 'Tarjeta BAC, préstamo', 'en': 'BAC card, loan'}
SIGUIENTE = {'es': 'Siguiente logro', 'en': 'Next milestone'}


def minus(s):
    """La primera letra en minúscula y el resto igual (6ao)."""
    return s[:1].lower() + s[1:]


def N(s):
    return re.sub(r'\s+', ' ', (s or '').replace(' ', ' ').replace(' ', ' ')).strip()


# ---------------------------------------------------------------- abrir
_MUESTRA = {}
MUESTRA_JS = """()=>{const s=sample();s.onboarded=true;s.toured=true;s.tips={today:1,debts:1,savings:1,progress:1,progress2:1,money:1,pro:1};
  s.name='';s.nameAsked=true;s.demo=false;return JSON.stringify(s)}"""


async def abrir(b, W, H, e, tema, lang, r=RELOJ):
    o = dict(viewport={'width': W, 'height': H}, device_scale_factor=2, is_mobile=True, has_touch=True,
             locale='en-US' if lang == 'en' else 'es-CR', timezone_id='America/Costa_Rica', service_workers='block',
             reduced_motion='reduce', color_scheme=tema)
    ctx = await b.new_context(**o)
    ctx.set_default_timeout(10000); ctx.set_default_navigation_timeout(60000)
    pg = await ctx.new_page(); errs = []; vigilar(pg, errs)
    await pg.clock.set_fixed_time(r)
    e = dict(e); e['theme'] = tema; e['lang'] = lang
    await pg.goto(BASE + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY_POR_DEFECTO, json.dumps(e, ensure_ascii=False)])
    await pg.goto(BASE + '/index.html')
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await esperar(pg, 600)
    await cerrar_recorrido(pg)
    return ctx, pg, errs


async def muestra(b):
    """sample() de la app como datos propios (S.demo false), una sola vez."""
    if 'e' not in _MUESTRA:
        ctx = await b.new_context(viewport={'width': 390, 'height': 844}, locale='es-CR', timezone_id='America/Costa_Rica', service_workers='block')
        pg = await ctx.new_page(); await pg.clock.set_fixed_time(RELOJ)
        await pg.goto(BASE + '/index.html')
        await pg.wait_for_function("()=>typeof sample==='function'")
        _MUESTRA['e'] = json.loads(await pg.evaluate(MUESTRA_JS))
        await ctx.close()
    return copy.deepcopy(_MUESTRA['e'])


async def ir_tab(pg, t_):
    await pg.click(f'#nav [data-tab={t_}]'); await esperar(pg, 550)


def fin(R, errs, nombre):
    if errs:
        R.setdefault('errores_' + nombre, []).extend(errs[:3])


def con_pagos(e, lista):
    e = copy.deepcopy(e)
    e['payments'] = [{'id': f'k{100 + i}', 'debt': d, 'date': f, 'total': a, 'interest': 0, 'ins': 0} for i, (d, f, a) in enumerate(lista)]
    return e


def pagos_por_horas(e, horas):
    """Pagos (sin intereses) que valen `horas` horas de trabajo con el salario de e: varios, de ≤ 600,000, para no pasarse de ningún saldo grande."""
    hora = e['salary'] / (e.get('hours') or 173)
    total = horas * hora + hora * 0.3          # + 0.3 h: el piso queda en `horas` aunque haya redondeos
    d1 = e['debts'][0]['id']
    lista, k = [], 0
    while total > 1:
        a = min(600000, total); total -= a
        lista.append((d1, f'2026-{["08", "09", "10"][k % 3]}-{5 + (k // 3) % 20:02d}', round(a))); k += 1
    return con_pagos(e, lista)


# ---------------------------------------------------------------- leer
LEER_JS = r"""()=>{const N=s=>(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
  const v=document.getElementById('view');
  const m=x=>/ h (para|to go for) /.test(N(x.textContent));
  const todos=[...v.querySelectorAll('*')].filter(x=>m(x)&&![...x.children].some(m));
  let n=null;try{n=hoursFloor()}catch(e){}
  return {frases:todos.map(x=>N(x.textContent)),n,tab:document.querySelector('#nav .on,#nav [aria-current],#nav .active')?1:0}}"""
CAJITA_JS = r"""(lbl)=>{const N=s=>(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
  const v=document.getElementById('view');
  const hit=[...v.querySelectorAll('*')].filter(x=>N(x.textContent).startsWith(lbl)&&![...x.children].some(c=>N(c.textContent).startsWith(lbl)));
  return hit.map(x=>{const c=x.closest('.card,.cajita,.focus-card')||x.parentElement;return N(c.innerText)})}"""


ALBUM_JS = r"""()=>{const s=document.getElementById('sheet');return (s?s.innerText:'').replace(/[\u00a0\u202f]/g,' ').replace(/\s+/g,' ')}"""


async def nombre_solo(pg, lang, nombre):
    """Los nombres solos siguen con mayúscula. La cajita «Siguiente logro» (ns_ms_t) no sale en ninguna pestaña de la v7.94 ni de la v7.95 con estos
    datos (se buscó en las 4); el nombre solo vive en el álbum de logros (Progreso › Tus logros): se mira ahí. Devuelve (cajita_vista, en_album)."""
    caja = []
    for t_ in ('progress', 'today'):
        await ir_tab(pg, t_)
        caja = await pg.evaluate(CAJITA_JS, SIGUIENTE[lang])
        if caja:
            break
    await ir_tab(pg, 'progress')
    await pg.evaluate("()=>shAlbum()"); await esperar(pg, 800)
    txt = await pg.evaluate(ALBUM_JS)
    await pg.evaluate("()=>{try{closeSheet()}catch(e){}}"); await esperar(pg, 500)
    return caja, nombre in txt


async def leer_frase(pg):
    await ir_tab(pg, 'progress')
    return await pg.evaluate(LEER_JS)


# ================================================================ 6ao · datos de ejemplo
async def c_ejemplo(b):
    R = {}
    e = await muestra(b)
    for lang in LANGS:
        for tema in TEMAS:
            ctx, pg, errs = await abrir(b, 390, 844, e, tema, lang)
            d = await leer_frase(pg)
            fr = d['frases']
            ok(R, f'control_ejemplo_{lang}_{tema}_hay_una_frase', len(fr) == 1, fr)
            f = fr[0] if fr else ''
            ok(R, f'control_ejemplo_{lang}_{tema}_empieza_con_el_numero',
               bool(re.match(r'^(Faltan [\d,]+|[\d,]+) h ' if lang == 'es' else r'^[\d,]+ h to go', f)) or lang == 'es' and f.startswith('Falta'), f)
            ok(R, f'ejemplo_{lang}_{tema}_meta_en_minuscula', f.endswith(FRASE_MES[lang]), [f, FRASE_MES[lang]])
            ok(R, f'ejemplo_{lang}_{tema}_sin_mayuscula_a_media_frase', MALA_MES[lang] not in f and not re.search(r'(para|for) (Un|A) ', f), f)
            if lang == 'es':
                ok(R, f'ejemplo_{lang}_{tema}_frase_completa', bool(re.match(r'^Falta(n [\d,]+| 1) h para un mes de trabajo\.$', f)), f)
            else:
                ok(R, f'ejemplo_{lang}_{tema}_frase_completa', bool(re.match(r'^[\d,]+ h to go for a month of work\.$', f)), f)
            # el nombre solo sigue con mayúscula (cajita si existe; si no, el álbum)
            nom = 'Un mes de trabajo' if lang == 'es' else 'A month of work'
            caja, en_album = await nombre_solo(pg, lang, nom)
            R.setdefault('info_cajita_siguiente_logro_vista', {})[f'{lang}_{tema}'] = bool(caja)
            if caja:
                ok(R, f'ejemplo_{lang}_{tema}_cajita_nombre_con_mayuscula', any(nom in c for c in caja), [nom, caja])
            ok(R, f'control_ejemplo_{lang}_{tema}_nombre_solo_con_mayuscula_en_el_album', en_album, nom)
            fin(R, errs, f'ejemplo_{lang}_{tema}')
            await ctx.close()
    # 320 px: la frase sigue ahí y no hay scroll horizontal
    for lang in LANGS:
        ctx, pg, errs = await abrir(b, 320, 568, e, 'light', lang)
        d = await leer_frase(pg)
        sw = await pg.evaluate("()=>[document.documentElement.scrollWidth,document.documentElement.clientWidth]")
        ok(R, f'ejemplo_{lang}_320_frase', len(d['frases']) == 1 and d['frases'][0].endswith(FRASE_MES[lang]), d['frases'])
        ok(R, f'ejemplo_{lang}_320_sin_scroll_horizontal', sw[0] <= sw[1], sw)
        fin(R, errs, f'ejemplo_{lang}_320')
        await ctx.close()
    return R


# ================================================================ 6ao · cada meta
async def metas(b, e):
    """(clave numérica, nombre ES, nombre EN) de cada `ms_<número>` del diccionario, de menor a mayor."""
    ctx = await b.new_context(viewport={'width': 390, 'height': 844}, locale='es-CR', timezone_id='America/Costa_Rica', service_workers='block')
    pg = await ctx.new_page(); await pg.clock.set_fixed_time(RELOJ)
    await pg.goto(BASE + '/index.html')
    await pg.wait_for_function("()=>typeof I18N!=='undefined'")
    d = await pg.evaluate("()=>({es:I18N.es,en:I18N.en})")
    await ctx.close()
    claves = sorted([k for k in d['es'] if re.fullmatch(r'ms_\d+', k)], key=lambda k: int(k[3:]))
    return [(int(k[3:]), d['es'][k], d['en'].get(k)) for k in claves], sorted(k for k in d['es'] if k.startswith('ms_') and not re.fullmatch(r'ms_\d+', k))


async def c_meta(b):
    R = {}
    e = await muestra(b)
    lista, otras = await metas(b, e)
    R['info_metas'] = [m[0] for m in lista]; R['info_ms_no_numericas_sin_probar'] = otras
    ok(R, 'control_meta_hay_metas', len(lista) >= 5 and all(m[2] for m in lista), lista)
    sin_alcanzar = []
    for i, (ms, es_, en_) in enumerate(lista):
        previa = lista[i - 1][0] if i else 0
        for lang, nombre in (('es', es_), ('en', en_)):
            for tag, h in (('lejos', max(previa, ms - 5) if ms - 5 > previa or previa == 0 else previa), ('una_hora', ms - 1)):
                if h < 0:
                    continue
                ctx, pg, errs = await abrir(b, 390, 844, pagos_por_horas(e, h), 'light', lang)
                d = await leer_frase(pg)
                n = d['n']; fr = d['frases']
                siguiente = next((m for m in lista if m[0] > (n or 0)), None)
                llego = siguiente is not None and siguiente[0] == ms
                if not llego:
                    sin_alcanzar.append([lang, ms, tag, n])
                ok(R, f'control_meta_{lang}_{ms}_{tag}_es_la_siguiente', llego, [n, fr])
                if llego:
                    izq = ms - n
                    esp_fin = f'{minus(nombre)}.'
                    ok(R, f'control_meta_{lang}_{ms}_{tag}_hay_una_frase', len(fr) == 1, fr)
                    f = fr[0] if fr else ''
                    ok(R, f'meta_{lang}_{ms}_{tag}_nombre_en_minuscula', f.endswith(' ' + esp_fin), [f, esp_fin])
                    pre = {'es': 'para', 'en': 'for'}[lang]
                    ok(R, f'meta_{lang}_{ms}_{tag}_el_resto_igual', f.endswith(f'{pre} {esp_fin}'), [f, esp_fin])
                    if nombre[:1] != nombre[:1].lower():
                        ok(R, f'meta_{lang}_{ms}_{tag}_sin_la_mayuscula_del_diccionario', f'{pre} {nombre}' not in f, [f, nombre])
                    if izq == 1:
                        ok(R, f'meta_{lang}_{ms}_{tag}_falta_1_h', f.startswith('Falta 1 h ' if lang == 'es' else '1 h to go'), f)
                    else:
                        ok(R, f'meta_{lang}_{ms}_{tag}_muchas_h', f.startswith('Faltan ' if lang == 'es' else ''), f)
                    if tag == 'lejos':
                        caja, en_album = await nombre_solo(pg, lang, nombre)
                        if caja:
                            ok(R, f'meta_{lang}_{ms}_cajita_con_mayuscula', any(nombre in c for c in caja), [nombre, caja])
                        ok(R, f'control_meta_{lang}_{ms}_nombre_solo_con_mayuscula_en_el_album', en_album, nombre)
                fin(R, errs, f'meta_{lang}_{ms}_{tag}')
                await ctx.close()
    R['info_metas_no_alcanzadas'] = sin_alcanzar
    return R


# ================================================================ 6ap · el ejemplo gris del nombre
async def ph_hoja_deuda(pg):
    await pg.evaluate("()=>shDebt('')"); await esperar(pg, 700)
    return await pg.evaluate("()=>{const i=document.getElementById('dName');return i?{ph:i.getAttribute('placeholder'),v:i.value}:null}")


async def ph_armar_plan(pg):
    await pg.evaluate("()=>wizOpen()"); await esperar(pg, 700)
    paso = await pg.evaluate("()=>typeof wiz!=='undefined'&&wiz?wiz.step:null")
    if paso == 0:
        await pg.click('.wiz [data-action=wiz-next]'); await esperar(pg, 500)
    return await pg.evaluate("()=>{const i=document.getElementById('wName');return i?{ph:i.getAttribute('placeholder'),v:i.value}:null}")


async def c_nombre(b):
    R = {}
    e = await muestra(b)
    ok(R, 'control_nombre_la_deuda_de_ejemplo', e['debts'][0]['name'] == 'Tarjeta', e['debts'][0]['name'])   # v7.96 · spec 6as: «Tarjeta» (antes «Tarjeta BAC», 6ap)
    sin = copy.deepcopy(e); sin['debts'] = []; sin['payments'] = []; sin['planDone'] = False
    for lang in LANGS:
        for tema in TEMAS:
            # hoja de Deudas · con los datos de ejemplo
            ctx, pg, errs = await abrir(b, 390, 844, e, tema, lang)
            await ir_tab(pg, 'debts')
            txt = N(await pg.evaluate("()=>document.getElementById('view').innerText"))
            # v7.96 · spec 6as: «Tarjeta» sola (no seguida de otra palabra: ni «Tarjeta BAC» ni «Tarjeta Uno»)
            ok(R, f'nombre_{lang}_{tema}_la_deuda_de_ejemplo_se_llama_tarjeta', bool(re.search(r'(^|\W)Tarjeta(?![ \u00a0]*\w)', txt)), txt[:200])
            h = await ph_hoja_deuda(pg)
            ok(R, f'control_nombre_{lang}_{tema}_hoja_campo_vacio', h is not None and h['v'] == '', h)
            ok(R, f'nombre_{lang}_{tema}_hoja_ejemplo_gris', h is not None and h['ph'] == PH[lang], [h, PH[lang]])
            ok(R, f'nombre_{lang}_{tema}_hoja_sin_bac', h is not None and 'BAC' not in (h['ph'] or ''), h)
            # la hoja de una deuda que ya existe: el nombre queda y la tarjeta de ejemplo sigue con su nombre
            await pg.evaluate("()=>{try{closeSheet()}catch(e){}}"); await esperar(pg, 500)
            await pg.evaluate("(id)=>shDebt(id)", e['debts'][0]['id']); await esperar(pg, 700)
            v = await pg.evaluate("()=>{const i=document.getElementById('dName');return i?i.value:null}")
            ok(R, f'nombre_{lang}_{tema}_hoja_de_la_existente_sigue_tarjeta', v == 'Tarjeta', v)   # v7.96 · spec 6as
            fin(R, errs, f'nombre_{lang}_{tema}_hoja')
            await ctx.close()
            # Armá tu plan · sin deudas (la primera es nueva)
            ctx, pg, errs = await abrir(b, 390, 844, sin, tema, lang)
            await ir_tab(pg, 'debts')
            w = await ph_armar_plan(pg)
            ok(R, f'control_nombre_{lang}_{tema}_wiz_campo_vacio', w is not None and w['v'] == '', w)
            ok(R, f'nombre_{lang}_{tema}_wiz_ejemplo_gris', w is not None and w['ph'] == PH[lang], [w, PH[lang]])
            ok(R, f'nombre_{lang}_{tema}_wiz_sin_bac', w is not None and 'BAC' not in (w['ph'] or ''), w)
            fin(R, errs, f'nombre_{lang}_{tema}_wiz')
            await ctx.close()
    # Armá tu plan con los datos de ejemplo, ES y EN: si abre con una deuda ya escrita no hay campo vacío que mirar; si abre vacío, el ejemplo es el nuevo
    for lang in LANGS:
        ctx, pg, errs = await abrir(b, 390, 844, e, 'light', lang)
        await ir_tab(pg, 'debts')
        w = await ph_armar_plan(pg)
        R.setdefault('info_wiz_con_ejemplo', {})[lang] = w
        if w is not None and w['v'] == '':
            ok(R, f'nombre_{lang}_wiz_con_ejemplo_gris', w['ph'] == PH[lang], w)
        fin(R, errs, f'nombre_{lang}_wiz_con_ejemplo')
        await ctx.close()
    # 320 px: el ejemplo gris no se corta (cabe en el campo)
    for lang in LANGS:
        ctx, pg, errs = await abrir(b, 320, 568, e, 'light', lang)
        await ir_tab(pg, 'debts')
        h = await ph_hoja_deuda(pg)
        cab = await pg.evaluate("()=>{const i=document.getElementById('dName');if(!i)return null;const r=i.getBoundingClientRect();"
                                "const c=document.createElement('canvas').getContext('2d');const cs=getComputedStyle(i);c.font=cs.fontSize+' '+cs.fontFamily;"
                                "return {w:c.measureText(i.getAttribute('placeholder')||'').width,campo:i.clientWidth-parseFloat(cs.paddingLeft)-parseFloat(cs.paddingRight),"
                                "sw:document.documentElement.scrollWidth,cw:document.documentElement.clientWidth}}")
        ok(R, f'nombre_{lang}_320_ejemplo_gris', h is not None and h['ph'] == PH[lang], h)
        ok(R, f'control_nombre_{lang}_320_sin_scroll_horizontal', cab is not None and cab['sw'] <= cab['cw'], cab)
        ok(R, f'nombre_{lang}_320_el_ejemplo_cabe_en_el_campo', cab is not None and cab['w'] <= cab['campo'] + 1, cab)
        fin(R, errs, f'nombre_{lang}_320')
        await ctx.close()
    return R


# ================================================================ correr
CASOS = [('ejemplo', c_ejemplo), ('meta', c_meta), ('nombre', c_nombre)]


async def correr():
    fallan, resumen = [], {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for nombre, fn in CASOS:
            if SOLO and nombre not in SOLO:
                continue
            t0 = asyncio.get_event_loop().time()
            try:
                R = await fn(b)
            except Exception as ex:
                R = {'excepcion': (type(ex).__name__ + ': ' + (str(ex).splitlines() or [''])[0])[:400],
                     'traza': [l.strip() for l in traceback.format_exc().splitlines() if 'v795' in l][-4:]}
            malos = resultado(R)
            ctl = [k for k in malos if es_control(k)]
            arr = [k for k in malos if not es_control(k)]
            R['_resultado'] = 'PASA' if not malos else 'FALLA: ' + ', '.join(malos[:40]) + (f' (y {len(malos) - 40} más)' if len(malos) > 40 else '')
            R['_controles'] = 'pasan' if not ctl else 'FALLAN: ' + ', '.join(ctl[:40])
            R['_comprobaciones'] = sum(1 for k in R if k.startswith('ok_'))
            R['_nuevas_que_fallan'] = len(arr)
            R['_segundos'] = round(asyncio.get_event_loop().time() - t0, 1)
            salida = {k: v for k, v in R.items() if not (k.startswith('ok_') and v is True) and not (k.startswith('errores') and not v)}
            infos = [k for k in salida if k.startswith('info_ok') or (k.startswith('info_') and k not in ('info_metas', 'info_metas_no_alcanzadas',
                     'info_ms_no_numericas_sin_probar', 'info_wiz_con_ejemplo', 'info_cajita_siguiente_logro_vista'))]
            for k in infos[12:]:
                del salida[k]
            for k in infos[:12]:
                salida[k] = json.dumps(salida[k], ensure_ascii=False, default=str)[:300]
            print(json.dumps({'caso': nombre, 'app': FUENTE, 'letra': LETRA, **salida}, ensure_ascii=False, default=str)); sys.stdout.flush()
            resumen[nombre] = {'nuevo': 'pasa' if not arr else 'falla', 'controles': 'pasan' if not ctl else 'fallan',
                               'errores_consola': 'errores de consola' in malos, 'excepcion': 'excepcion' in R}
            if malos:
                fallan.append(nombre)
        await b.close()
    print(json.dumps({'resumen': 'v795/aop.py (spec 6ao y 6ap)', 'casos': resumen, 'fallan': fallan}, ensure_ascii=False)); sys.stdout.flush()
    assert not fallan, 'v795/aop.py falla: ' + ', '.join(fallan)


if __name__ == '__main__':
    asyncio.run(correr())
