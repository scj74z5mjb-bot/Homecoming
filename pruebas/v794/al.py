"""v794/al.py · prueba independiente de la v7.94 (spec «## 6al, v7.94», 6al.1 a 6al.4; el texto de 6al.5 dice cómo se prueba).

Regla 12: la escribió un agente que NO construyó la v7.94, solo desde el texto de 6al.1 a 6al.5, sin leer el código nuevo. De la app se usa solo lo que
ya existía en la v7.93 para LLEGAR y LEER: el estado en localStorage, sample() (datos de ejemplo cargados como datos propios: S.demo en false), las
pestañas (`#nav [data-tab]`), `hoursFloor()` y `hrs()` (el spec las nombra: «{n} = hoursFloor()… con el formato de las horas (hrs)»), shAlbum() y
shStk() (las hojas donde viven `.ach-g` y `.stk-meta`), closeSheet(). Los textos nuevos (h_down) van escritos aquí, copiados de la tabla del spec.

Casos (SOLO=rotulos,montos,tinta,ritmo,horas elige):
  rotulos  6al.1: en las 4 pestañas, a 440 px, día y noche, ES y EN: cada `.eyebrow`, `.ach-g`, `.stk-meta` y `.tl-n small` visible tiene
           text-transform none, letter-spacing normal, el peso del spec (650; `.tl-n small` 700), y su innerText no está todo en mayúscula si en el
           DOM (textContent) tiene minúsculas. `.ach-g` y `.stk-meta` no viven en una pestaña sino en la hoja del álbum y en la del sticker de cerca:
           se miden ahí (shAlbum(), shStk()).
  montos   6al.2 (con la corrección del revisor, 75930a68): márgenes calculados: `.card .big` 9px / 10px (salvo `#intCard .big`, 0 / 0, de la maqueta Y2 de 6cb.2);
           `.focus-card .big` 3px / 5px;
           `.focus-card .eyebrow` margin-bottom 5px; `.cajita .num+.sub` margin-top 7px.
  tinta    6al.2 y 6al.5 «por tinta»: a 440, día, ES, con los datos de ejemplo, el aire entre el rótulo y el monto y entre el monto y lo que sigue, medido en
           una captura (píxeles distintos del fondo; misma lógica que la herramienta de Diseño montos.py/tinta.py, copiada aquí). «Tu plan», «Debés en
           total», «Lo que te queda», «Lo básico hasta tu día de pago» y «Ahorro de emergencia» (tarjeta de Progreso): arriba y abajo dentro de 2 px de
           16, el borde adentro (|x − 16| <= 2; 13,5 falla; la medida es de a 0,5 px); «Tu próximo pago»: arriba y abajo parejos dentro de 1 px.
           Las cajitas no entran. Se mide con la letra del contenedor (Inter): con FONTCONFIG_FILE puesto (la angosta) el caso no mide, lo dice en su JSON
           («se salta…») y no cuenta como falla (spec 6al.5, 5a833d0d).
  ritmo    6al.3: `#jarHero` margin-bottom 18px; `.doors.pf-doors` margin-top 18px.
  horas    6al.4: `#hoursCard .sub` dice exactamente «{hrs(hoursFloor())} h menos desde que empezaste» (EN «… h down since you started»); el {n} es el del
           tarrito; con otro salario cambia con hoursFloor(); con n = 1 dice «1 h…»; sin pagos, con menos de una hora pagada y sin salario no sale esa
           línea; a 320 no hay scroll horizontal y la línea cabe.
           6al.4 (c3f80f56): sin pagos, «unos {m} meses de trabajo» / «about {m} months of work» con {m} = round(horas de la cajita ÷ 173), solo si {m} >= 2:
           datos de ejemplo sin pagos (1,935 h → 11), el borde (m = 0 y 1 no sacan nada; m = 2 sale), sin salario y sin saldo no salen, 320 px.
Todo caso también exige cero errores de consola.

ok_control_* pasan con la v7.93 y con la v7.94 (prueban que el montaje es el correcto: la pestaña, el elemento, los datos); los demás ok_* son lo nuevo
y fallan con la v7.93.
Uso:  cd pruebas && CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python v794/al.py [carpeta de la app]   (por defecto ../app; o APP=carpeta)
      Las medidas se corren también con FONTCONFIG_FILE=$PWD/letra-angosta.conf.
"""
import asyncio, copy, json, os, re, sys, traceback

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v790'))
from _v790 import (esperar, cerrar_recorrido, ok, resultado, es_control, async_playwright, vigilar,  # noqa: E402
                   CHROME, SOLO, FUENTE, LETRA, BASE, KEY_POR_DEFECTO)

TEMAS = ['light', 'dark']
LANGS = ['es', 'en']
RELOJ = '2026-11-15T10:00:00-06:00'
PESTANAS = ['today', 'debts', 'savings', 'progress']

# ---------------------------------------------------------------- lo que dice el spec (6al.4), escrito a mano
H_DOWN = {'es': '{n} h menos desde que empezaste', 'en': '{n} h down since you started'}
SIN_LINEA = {'es': 'desde que empezaste', 'en': 'since you started'}
H_MONTHS = {'es': 'unos {m} meses de trabajo', 'en': 'about {m} months of work'}   # 6al.4 (c3f80f56): sin pagos, {m} = round(horas de la cajita ÷ 173), solo si {m} >= 2
MESES = {'es': 'meses de trabajo', 'en': 'months of work'}


def esperado(lang, n):
    return H_DOWN[lang].replace('{n}', n)


def meses(lang, m):
    return H_MONTHS[lang].replace('{m}', str(m))


def redondeo(x):
    """Math.round de JavaScript (la mitad hacia arriba); round() de Python redondea la mitad al par."""
    return int(x + 0.5)


def hrs_py(x):
    """hrs(n) del spec: horas redondeadas con coma de miles. Solo para armar casos; la comparación usa hrs() de la página."""
    return f'{int(round(x)):,}'


# ---------------------------------------------------------------- abrir
_MUESTRA = {}
MUESTRA_JS = """()=>{const s=sample();s.onboarded=true;s.toured=true;s.tips={today:1,debts:1,savings:1,progress:1,money:1};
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


async def cerrar_hoja(pg):
    await pg.evaluate("()=>{try{closeSheet()}catch(e){}}"); await esperar(pg, 500)


def fin(R, errs, nombre):
    """Cero errores de consola en este montaje."""
    if errs:
        R.setdefault('errores_' + nombre, []).extend(errs[:3])


# ================================================================ 6al.1 · rótulos en minúscula
ROTULOS_JS = r"""()=>{const N=s=>(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
  const vis=x=>{const r=x.getBoundingClientRect(),c=getComputedStyle(x);return r.width>0&&r.height>0&&c.visibility!=='hidden'&&c.display!=='none'};
  const out={};
  for(const s of ['.eyebrow','.ach-g','.stk-meta','.tl-n small']){
    out[s]=[...document.querySelectorAll(s)].filter(vis).map(e=>{const cs=getComputedStyle(e),tc=N(e.textContent),it=N(e.innerText);
      return {tc:tc.slice(0,50),it:it.slice(0,50),tt:cs.textTransform,ls:cs.letterSpacing,fw:cs.fontWeight,fs:cs.fontSize,
              lower:/[a-záéíóúñ]/.test(tc),upper:it===it.toUpperCase()}})}
  return out}"""
PESO = {'.eyebrow': '650', '.ach-g': '650', '.stk-meta': '650', '.tl-n small': '700'}


def juzgar(R, clave, datos, donde):
    """Falla si algún rótulo visible sigue en mayúscula por CSS, con espaciado extra o con otro peso. Devuelve cuántos vio."""
    total = 0
    for sel, lista in datos.items():
        total += len(lista)
        mal_tt = [x for x in lista if x['tt'] != 'none']
        mal_up = [x for x in lista if x['lower'] and x['upper']]
        mal_ls = [x for x in lista if x['ls'] != 'normal']
        mal_fw = [x for x in lista if x['fw'] != PESO[sel]]
        mal_fs = [x for x in lista if x['fs'] != '14px']
        ok(R, f'{clave}_{sel}_text_transform_none', not mal_tt, [donde, len(lista), mal_tt[:3]])
        ok(R, f'{clave}_{sel}_innerText_no_todo_en_mayuscula', not mal_up, [donde, mal_up[:3]])
        ok(R, f'{clave}_{sel}_sin_espaciado_extra', not mal_ls, [donde, mal_ls[:3]])
        ok(R, f'{clave}_{sel}_peso_{PESO[sel]}', not mal_fw, [donde, mal_fw[:3]])
        ok(R, f'{clave}_{sel}_14px', not mal_fs, [donde, mal_fs[:3]])
    return total


async def c_rotulos(b):
    R = {}
    e = await muestra(b)
    for lang in LANGS:
        for tema in TEMAS:
            ctx, pg, errs = await abrir(b, 440, 956, e, tema, lang)
            vistos = {s: 0 for s in PESO}
            por_tab = {}
            for t_ in PESTANAS:
                await ir_tab(pg, t_)
                d = await pg.evaluate(ROTULOS_JS)
                for s, l in d.items():
                    vistos[s] += len(l)
                por_tab[t_] = len(d['.eyebrow'])
                juzgar(R, f'rotulos_{lang}_{tema}_{t_}', d, f'{lang}/{tema}/{t_}')
            # la hoja del álbum (.ach-g) y la del sticker de cerca (.stk-meta): una ganada y una vacía
            await ir_tab(pg, 'progress')
            await pg.evaluate("()=>shAlbum()"); await esperar(pg, 800)
            d = await pg.evaluate(ROTULOS_JS)
            for s, l in d.items():
                vistos[s] += len(l)
            juzgar(R, f'rotulos_{lang}_{tema}_album', d, f'{lang}/{tema}/album')
            await cerrar_hoja(pg)
            ids = await pg.evaluate("()=>{const L=achievements();const g=L.find(a=>a.ok),v=L.find(a=>!a.ok);return [g?g.id:null,v?v.id:null]}")
            for i, aid in enumerate(ids):
                if not aid:
                    continue
                await pg.evaluate("(id)=>shStk(id)", aid); await esperar(pg, 800)
                d = await pg.evaluate(ROTULOS_JS)
                for s, l in d.items():
                    vistos[s] += len(l)
                juzgar(R, f'rotulos_{lang}_{tema}_sticker{"_ganado" if i == 0 else "_vacio"}', d, f'{lang}/{tema}/sticker {aid}')
                await cerrar_hoja(pg)
            # controles: el montaje encontró rótulos de cada clase y `.eyebrow` en las 4 pestañas
            for s, n in vistos.items():
                ok(R, f'control_rotulos_{lang}_{tema}_hay_{s}', n > 0, vistos)
            ok(R, f'control_rotulos_{lang}_{tema}_eyebrow_en_cada_pestana', all(v > 0 for v in por_tab.values()), por_tab)
            fin(R, errs, f'rotulos_{lang}_{tema}')
            await ctx.close()
    return R


# ================================================================ 6al.2 · montos centrados
MONTOS_JS = r"""()=>{const vis=x=>{const r=x.getBoundingClientRect(),c=getComputedStyle(x);return r.width>0&&r.height>0&&c.visibility!=='hidden'&&c.display!=='none'};
  const m=(x,l)=>{const c=getComputedStyle(x);return l.map(k=>c['margin'+k])};
  const q=(s,f)=>[...document.querySelectorAll(s)].filter(vis).filter(f||(()=>true));
  return {
    cardBig:q('.card .big',x=>!x.closest('.focus-card')&&!x.closest('#intCard')).map(x=>({t:x.textContent.trim().slice(0,20),m:m(x,['Top','Bottom'])})),
    intBig:q('#intCard .big').map(x=>({t:x.textContent.trim().slice(0,20),m:m(x,['Top','Bottom'])})),
    focusBig:q('.focus-card .big').map(x=>({t:x.textContent.trim().slice(0,20),m:m(x,['Top','Bottom'])})),
    focusEy:q('.focus-card .eyebrow').map(x=>({t:x.textContent.trim().slice(0,20),m:m(x,['Bottom'])})),
    cajSub:q('.cajita .num+.sub').map(x=>({t:x.textContent.trim().slice(0,20),m:m(x,['Top'])}))}}"""


async def c_montos(b):
    R = {}
    e = await muestra(b)
    esp = {'cardBig': ['9px', '10px'], 'focusBig': ['3px', '5px'], 'focusEy': ['5px'], 'cajSub': ['7px']}   # 6al.2 corregido por el revisor: 9 y 5 (no 7 y 3)
    # v7.111 · spec 6cb y 6cb.2 (Y2, elegida por Wilmer el 6 nov 17:36:26Z): la tarjeta «Tus intereses» (#intCard) es nueva, con el espacio de la maqueta Y2
    # (rótulo, el total «un tamaño más chico», 1.625rem, pegado, y «pagaste este año» debajo): su .big va sin margen, 0 / 0. Las demás .card .big siguen en 9 / 10.
    # El número 0 no está escrito en el texto de 6cb: es el de la maqueta que Wilmer eligió, como quedó en la app (K063, 7 nov).
    esp['intBig'] = ['0px', '0px']
    nombre = {'cardBig': '.card .big (arriba 9 / abajo 10)', 'intBig': '#intCard .big (6cb Y2: 0 / 0)', 'focusBig': '.focus-card .big (3 / 5)', 'focusEy': '.focus-card .eyebrow (abajo 5)',
              'cajSub': '.cajita .num+.sub (arriba 7)'}
    for lang in LANGS:
        ctx, pg, errs = await abrir(b, 440, 956, e, 'light', lang)
        vistos = {k: 0 for k in esp}
        mal = {k: [] for k in esp}
        for t_ in PESTANAS:
            await ir_tab(pg, t_)
            d = await pg.evaluate(MONTOS_JS)
            for k, lista in d.items():
                vistos[k] += len(lista)
                mal[k] += [[t_, x['t'], x['m']] for x in lista if x['m'] != esp[k]]
        for k in esp:
            ok(R, f'control_montos_{lang}_hay_{k}', vistos[k] > 0, vistos)
            ok(R, f'montos_{lang}_{k}_{nombre[k]}', not mal[k], mal[k][:4])
        fin(R, errs, f'montos_{lang}')
        await ctx.close()
    return R


# ================================================================ 6al.2 / 6al.5 · montos por tinta
def tinta_caja(img, rect, dpr=2):
    """Caja de la tinta (píxeles que difieren del fondo, el de la esquina de arriba a la derecha del recuadro) dentro de un rectángulo de la captura.
    Misma lógica que tinta.py de Diseño."""
    if not rect:
        return None
    x0, y0, x1, y1 = [round(v * dpr) for v in rect]
    c = img.crop((max(0, x0), max(0, y0), x1, y1)).convert('RGB'); w, h = c.size
    if w < 2 or h < 2:
        return None
    bg = c.getpixel((w - 1, 0)); px = c.load(); ys = []; xs = []
    for y in range(h):
        for x in range(w):
            p = px[x, y]
            if sum(abs(p[i] - bg[i]) for i in range(3)) > 90:
                ys.append(y); xs.append(x)
    if not ys:
        return None
    return [(x0 + min(xs)) / dpr, (y0 + min(ys)) / dpr, (x0 + max(xs) + 1) / dpr, (y0 + max(ys) + 1) / dpr]


TINTA_JS = r"""()=>{const out=[];const all=[...document.querySelectorAll('#view *')].filter(e=>e.offsetParent);
  for(const e of all){const own=[...e.childNodes].filter(n=>n.nodeType===3).map(n=>n.textContent).join('').trim();
    const fs=parseFloat(getComputedStyle(e).fontSize); if(fs<20||!/\d/.test(own))continue;
    const prev=e.previousElementSibling,next=e.nextElementSibling;
    const R=x=>x&&x.offsetParent?(()=>{const g=document.createRange();g.selectNodeContents(x);const q=g.getBoundingClientRect();return [q.left,q.top+scrollY,q.right,q.bottom+scrollY]})():null;
    const box=e.closest('.card,.cajita,.focus-card,.jar-hero,.pila-e');
    out.push({txt:e.textContent.trim().slice(0,30),me:R(e),prev:R(prev),prevTxt:prev?prev.textContent.trim().slice(0,40):'',next:R(next),boxCls:box?box.className:''})}
  return out}"""
# (pestaña, rótulo que va justo encima del monto, si es «parejo» en vez de 16)
TINTA_TARJETAS = [('today', 'Tu próximo pago', True), ('debts', 'Debés en total', False), ('debts', 'Tu plan', False),
                  ('savings', 'Lo que te queda', False), ('savings', 'Lo básico hasta tu día de pago', False), ('progress', 'Ahorro de emergencia', False)]


async def c_tinta(b):
    from PIL import Image
    import io
    R = {}
    if os.environ.get('FONTCONFIG_FILE'):
        R['se_salta'] = 'se salta: la tinta se mide con la letra del contenedor, spec 6al.5'
        return R
    e = await muestra(b)
    ctx, pg, errs = await abrir(b, 440, 956, e, 'light', 'es')
    medidas = {}
    for t_ in PESTANAS:
        await pg.evaluate("t=>document.querySelector('#nav [data-tab=' + t + ']').click()", t_)   # la barra queda escondida (como en montos.py): se toca por código
        await esperar(pg, 1800)
        await pg.evaluate("()=>{let s=document.getElementById('hidenav');if(!s){s=document.createElement('style');s.id='hidenav';document.head.appendChild(s)}"
                          "s.textContent='nav.tabs{display:none!important}'}")
        await esperar(pg, 250)
        lista = await pg.evaluate(TINTA_JS)
        img = Image.open(io.BytesIO(await pg.screenshot(full_page=True)))
        for m in lista:
            mi, pi, ni = tinta_caja(img, m['me']), tinta_caja(img, m['prev']), tinta_caja(img, m['next'])
            m['arriba'] = round(mi[1] - pi[3], 1) if mi and pi and pi[3] <= mi[1] + 1 else None
            m['abajo'] = round(ni[1] - mi[3], 1) if mi and ni and ni[1] >= mi[3] - 1 else None
        medidas[t_] = lista
    for t_, rotulo, parejo in TINTA_TARJETAS:
        # la tarjeta (no la cajita) cuyo monto trae ese rótulo encima
        c = [m for m in medidas[t_] if m['prevTxt'].startswith(rotulo) and 'cajita' not in m['boxCls']]
        k = f'{t_}_{rotulo}'
        ok(R, f'control_tinta_{k}_se_midio_arriba', len(c) == 1 and c[0]['arriba'] is not None, [m['prevTxt'] + '|' + m['boxCls'] for m in medidas[t_] if rotulo[:6] in m['prevTxt']])
        if len(c) != 1:
            continue
        a, d = c[0]['arriba'], c[0]['abajo']
        R.setdefault('medidas', {})[k] = [a, d]
        if rotulo != 'Lo que te queda':   # esa tarjeta no tiene nada debajo del monto que se pueda medir
            ok(R, f'control_tinta_{k}_se_midio_abajo', d is not None, c[0])
        if parejo:
            ok(R, f'tinta_{k}_parejo_1px', a is not None and d is not None and abs(a - d) <= 1, [a, d])
        else:
            ok(R, f'tinta_{k}_arriba_16_mas_menos_2', a is not None and abs(a - 16) <= 2, a)
            if d is not None:
                ok(R, f'tinta_{k}_abajo_16_mas_menos_2', abs(d - 16) <= 2, d)
    fin(R, errs, 'tinta')
    await ctx.close()
    return R


# ================================================================ 6al.3 · ritmo
RITMO_JS = r"""()=>{const vis=x=>{const r=x.getBoundingClientRect(),c=getComputedStyle(x);return r.width>0&&r.height>0&&c.visibility!=='hidden'&&c.display!=='none'};
  const jar=[...document.querySelectorAll('#jarHero')].filter(vis).map(x=>getComputedStyle(x).marginBottom);
  const doors=[...document.querySelectorAll('.doors.pf-doors')].filter(vis).map(x=>getComputedStyle(x).marginTop);
  return {jar,doors}}"""


async def c_ritmo(b):
    R = {}
    e = await muestra(b)
    for lang in LANGS:
        for tema in TEMAS:
            ctx, pg, errs = await abrir(b, 440, 956, e, tema, lang)
            jar, doors, donde = [], [], {}
            for t_ in PESTANAS:
                await ir_tab(pg, t_)
                d = await pg.evaluate(RITMO_JS)
                jar += d['jar']; doors += d['doors']
                if d['jar']:
                    donde['jarHero'] = t_
                if d['doors']:
                    donde['pf-doors'] = t_
            ok(R, f'control_ritmo_{lang}_{tema}_hay_jarHero', len(jar) > 0, donde)
            ok(R, f'control_ritmo_{lang}_{tema}_hay_pf_doors', len(doors) > 0, donde)
            ok(R, f'ritmo_{lang}_{tema}_jarHero_abajo_18', len(jar) > 0 and all(x == '18px' for x in jar), [jar, donde])
            ok(R, f'ritmo_{lang}_{tema}_pf_doors_arriba_18', len(doors) > 0 and all(x == '18px' for x in doors), [doors, donde])
            R.setdefault('donde', {}).update({f'{lang}_{tema}': donde})
            fin(R, errs, f'ritmo_{lang}_{tema}')
            await ctx.close()
    return R


# ================================================================ 6al.4 · las horas con propósito
HORAS_JS = r"""()=>{const N=s=>(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
  const vis=x=>{const r=x.getBoundingClientRect(),c=getComputedStyle(x);return r.width>0&&r.height>0&&c.visibility!=='hidden'&&c.display!=='none'};
  const hc=document.getElementById('hoursCard');
  const subs=hc?[...hc.querySelectorAll('.sub')].filter(vis).map(x=>({t:N(x.textContent),r:x.getBoundingClientRect().right,l:x.getBoundingClientRect().left,
        corta:x.scrollWidth>x.clientWidth+1})).filter(x=>x.t):[];
  const de=document.documentElement;
  let n=null,h=null;try{n=hoursFloor();h=hrs(n)}catch(e){}
  const rl=hc?hc.querySelector('[data-roll]'):null;
  return {hay:!!hc&&vis(hc),subs,n,roll:rl?+rl.getAttribute('data-roll'):null,hrs:h,textoCaja:hc?N(hc.innerText).slice(0,200):null,sw:de.scrollWidth,cw:de.clientWidth,
          cardR:hc?hc.getBoundingClientRect().right:null}}"""
JAR_JS = r"""()=>{const j=document.getElementById('jarHero');const t=j?j.textContent.replace(/\s+/g,' ').trim():'';const m=t.match(/^([\d,]+)/);return {t:t.slice(0,60),n:m?m[1]:null}}"""


def con_pagos(e, lista):
    e = copy.deepcopy(e)
    e['payments'] = [{'id': f'k{100 + i}', 'debt': d, 'date': f, 'total': a, 'interest': 0, 'ins': 0} for i, (d, f, a) in enumerate(lista)]
    return e


async def lee_horas(b, e, lang, tema='light', W=440, H=956):
    ctx, pg, errs = await abrir(b, W, H, e, tema, lang)
    await ir_tab(pg, 'today')
    h = await pg.evaluate(HORAS_JS)
    await ir_tab(pg, 'progress')
    j = await pg.evaluate(JAR_JS)
    await ir_tab(pg, 'today')
    return ctx, pg, errs, h, j


def meses_lineas(h, lang):
    """Las líneas `.sub` de la cajita que dicen «meses de trabajo»."""
    return [x['t'] for x in h['subs'] if MESES[lang] in x['t']]


def con_horas(e, horas):
    """Los datos de ejemplo sin pagos y con los saldos escalados para que la cajita muestre ~`horas` h (deuda ÷ hora de trabajo)."""
    e = con_pagos(e, [])
    hora = e['salary'] / (e.get('hours') or 173)
    f = horas * hora / sum(d['balance'] for d in e['debts'])
    for d in e['debts']:
        d['balance'] = d['balance'] * f
        for k in ('orig', 'original', 'start', 'principal'):
            if k in d and isinstance(d[k], (int, float)):
                d[k] = d[k] * f
    return e


def linea(h, lang):
    """Las líneas `.sub` de la cajita que traen el texto nuevo."""
    return [x['t'] for x in h['subs'] if SIN_LINEA[lang] in x['t'] or x['t'].startswith(('h menos', 'h down'))]


async def c_horas(b):
    R = {}
    e = await muestra(b)
    d1 = e['debts'][0]['id']
    hora = e['salary'] / (e.get('hours') or 173)
    ok(R, 'control_horas_montaje', e['salary'] > 0 and len(e['payments']) > 0, [e['salary'], e.get('hours'), len(e['payments'])])

    # --- los datos de ejemplo, ES y EN, día y noche: la línea dice el mismo {n} que el tarrito
    for lang in LANGS:
        for tema in TEMAS:
            ctx, pg, errs, h, j = await lee_horas(b, e, lang, tema)
            ok(R, f'control_horas_{lang}_{tema}_cajita_a_la_vista', h['hay'] and h['n'] is not None and h['n'] >= 1, h)
            esp = esperado(lang, h['hrs'] or '?')
            ok(R, f'horas_{lang}_{tema}_sample_linea_exacta', esp in linea(h, lang) and len(h['subs']) == 1, [esp, h['subs']])
            ok(R, f'control_horas_{lang}_{tema}_mismo_n_que_el_tarrito', j['n'] == h['hrs'], [j, h['hrs']])
            ok(R, f'horas_{lang}_{tema}_sample_n_del_tarrito', (esperado(lang, j['n']) in linea(h, lang)) if j['n'] else False, [esperado(lang, j['n']), h['subs']])
            fin(R, errs, f'horas_{lang}_{tema}')
            await ctx.close()

    # --- otro salario: el {n} sale de hoursFloor(), no está puesto a mano
    for lang in LANGS:
        e2 = copy.deepcopy(e); e2['salary'] = e['salary'] * 2
        ctx, pg, errs, h, j = await lee_horas(b, e2, lang)
        ok(R, f'control_horas_{lang}_doble_salario_n_distinto', h['n'] is not None and h['n'] >= 1, h)
        ok(R, f'horas_{lang}_doble_salario_linea_exacta', esperado(lang, h['hrs'] or '?') in linea(h, lang), [h['hrs'], h['subs']])
        fin(R, errs, f'horas_{lang}_doble_salario')
        await ctx.close()

    # --- exactamente 1 h: «1 h menos desde que empezaste» (sin plural)
    e1 = con_pagos(e, [(d1, '2026-10-05', round(hora * 1.5))])
    for lang in LANGS:
        ctx, pg, errs, h, j = await lee_horas(b, e1, lang)
        ok(R, f'control_horas_{lang}_una_hora_hoursFloor_1', h['n'] == 1, h)
        ok(R, f'horas_{lang}_una_hora_linea', esperado(lang, '1') in linea(h, lang), [h['n'], h['subs']])
        fin(R, errs, f'horas_{lang}_una_hora')
        await ctx.close()

    # --- sin pagos y con menos de una hora pagada: no sale la línea de «h menos» (la de meses se prueba aparte, abajo)
    for nombre, ee in (('sin_pagos', con_pagos(e, [])), ('menos_de_una_hora', con_pagos(e, [(d1, '2026-10-05', round(hora * 0.4))]))):
        for lang in LANGS:
            ctx, pg, errs, h, j = await lee_horas(b, ee, lang)
            ok(R, f'control_horas_{lang}_{nombre}_hoursFloor_0', h['n'] == 0 and h['hay'], h)
            ok(R, f'horas_{lang}_{nombre}_no_sale', h['hay'] and not linea(h, lang), [h['subs'], h['textoCaja']])
            fin(R, errs, f'horas_{lang}_{nombre}')
            await ctx.close()

    # --- 6al.4 (c3f80f56) · sin pagos: «unos {m} meses de trabajo», {m} = round(horas de la cajita ÷ 173), solo con {m} >= 2
    for lang in LANGS:
        ctx, pg, errs, h, j = await lee_horas(b, con_pagos(e, []), lang)
        ok(R, f'control_meses_{lang}_sin_pagos_cajita', h['hay'] and h['n'] == 0 and h['roll'] is not None, h)
        ok(R, f'meses_{lang}_sin_pagos_1935_h', h['roll'] == 1935, h['roll'])           # el spec dice que los datos de ejemplo sin pagos dan 1,935 h
        ok(R, f'meses_{lang}_sin_pagos_unos_11_meses', h['subs'] and [x['t'] for x in h['subs']] == [meses(lang, 11)], [meses(lang, 11), h['subs']])
        ok(R, f'meses_{lang}_sin_pagos_no_sale_h_menos', not linea(h, lang), h['subs'])
        fin(R, errs, f'meses_{lang}_sin_pagos')
        await ctx.close()
    # con pagos (n >= 1) sale la línea de h menos, no la de meses
    for lang in LANGS:
        ctx, pg, errs, h, j = await lee_horas(b, e, lang)
        ok(R, f'control_meses_{lang}_con_pagos_n_1_o_mas', h['n'] >= 1, h)
        ok(R, f'meses_{lang}_con_pagos_no_sale_meses', not meses_lineas(h, lang) and bool(linea(h, lang)), h['subs'])
        fin(R, errs, f'meses_{lang}_con_pagos')
        await ctx.close()
    # menos de una hora pagada (n = 0): también meses (de las horas que quedan en la cajita)
    ee = con_pagos(e, [(d1, '2026-10-05', round(hora * 0.4))])
    for lang in LANGS:
        ctx, pg, errs, h, j = await lee_horas(b, ee, lang)
        m = redondeo(h['roll'] / 173) if h['roll'] is not None else None
        ok(R, f'control_meses_{lang}_menos_de_una_hora_n_0', h['n'] == 0 and m is not None and m >= 2, h)
        ok(R, f'meses_{lang}_menos_de_una_hora_dice_meses', [x['t'] for x in h['subs']] == [meses(lang, m)], [meses(lang, m), h['subs']])
        fin(R, errs, f'meses_{lang}_menos_de_una_hora')
        await ctx.close()
    # el borde: {m} 0, 1 (no sale nada), 2 (sale; 262 h = 1.51 meses) y más; 256 h = 1.48 meses dan 1. Cada caso lee las horas que la cajita muestra
    # y calcula {m} de ahí (no del objetivo); el "sale / no sale" depende de ese {m}.
    for horas in (0, 50, 86, 120, 200, 256, 262, 300, 520, 2500):
        for lang in LANGS:
            ctx, pg, errs, h, j = await lee_horas(b, con_horas(e, horas), lang)
            roll = h['roll']
            ok(R, f'control_meses_{lang}_{horas}h_cajita', h['hay'] and h['n'] == 0 and roll is not None and abs(roll - horas) <= 1, [roll, h])
            if roll is None or horas == 0:
                m = 0
            else:
                m = redondeo(roll / 173)
            if m >= 2:
                ok(R, f'meses_{lang}_{horas}h_m{m}_sale', [x['t'] for x in h['subs']] == [meses(lang, m)], [meses(lang, m), roll, h['subs']])
            else:
                ok(R, f'meses_{lang}_{horas}h_m{m}_no_sale_nada', not h['subs'], [m, roll, h['subs']])
            fin(R, errs, f'meses_{lang}_{horas}h')
            await ctx.close()
    # los tres bordes que pide el spec tienen que haberse dado de verdad (m = 0, m = 1 y m = 2): si los saldos escalados no los dieron, falla acá
    for lang in LANGS[:1]:
        vistos = set()
        for horas in (50, 200, 262):
            ctx, pg, errs, h, j = await lee_horas(b, con_horas(e, horas), lang)
            vistos.add(redondeo(h['roll'] / 173) if h['roll'] is not None else -1)
            await ctx.close()
        ok(R, 'control_meses_bordes_m0_m1_m2_armados', vistos == {0, 1, 2}, sorted(vistos))
    # sin deudas con saldo: no sale
    sd = con_pagos(e, [])
    for d in sd['debts']:
        d['balance'] = 0
    for lang in LANGS:
        ctx, pg, errs, h, j = await lee_horas(b, sd, lang)
        ok(R, f'control_meses_{lang}_sin_saldo_cajita', h['hay'], h)
        ok(R, f'meses_{lang}_sin_saldo_no_sale', not meses_lineas(h, lang) and not linea(h, lang), h['subs'])
        fin(R, errs, f'meses_{lang}_sin_saldo')
        await ctx.close()
    # sin pagos y sin salario: no sale
    ssp = con_pagos(e, []); ssp['salary'] = 0
    for lang in LANGS:
        ctx, pg, errs, h, j = await lee_horas(b, ssp, lang)
        ok(R, f'control_meses_{lang}_sin_salario_cajita', h['hay'] and '—' in (h['textoCaja'] or ''), h)
        ok(R, f'meses_{lang}_sin_pagos_sin_salario_no_sale', not meses_lineas(h, lang) and not linea(h, lang), h['subs'])
        fin(R, errs, f'meses_{lang}_sin_pagos_sin_salario')
        await ctx.close()
    # 320 px, sin pagos: la línea de meses cabe y no hay scroll horizontal
    for lang in LANGS:
        for tema in TEMAS:
            ctx, pg, errs, h, j = await lee_horas(b, con_pagos(e, []), lang, tema, 320, 568)
            ok(R, f'control_meses_{lang}_{tema}_320_cajita', h['hay'], h)
            ok(R, f'meses_{lang}_{tema}_320_linea', [x['t'] for x in h['subs']] == [meses(lang, 11)], h['subs'])
            ok(R, f'meses_{lang}_{tema}_320_sin_scroll_horizontal', h['sw'] <= 320, [h['sw'], h['cw']])
            ok(R, f'meses_{lang}_{tema}_320_linea_dentro_de_la_cajita', bool(h['subs']) and all(x['r'] <= h['cardR'] + .5 and x['l'] >= 0 and not x['corta']
                                                                                               for x in h['subs']), [h['subs'], h['cardR']])
            fin(R, errs, f'meses_{lang}_{tema}_320')
            await ctx.close()

    # --- sin salario: no sale (la cajita muestra «—»)
    es_ = copy.deepcopy(e); es_['salary'] = 0
    for lang in LANGS:
        ctx, pg, errs, h, j = await lee_horas(b, es_, lang)
        ok(R, f'control_horas_{lang}_sin_salario_cajita_a_la_vista', h['hay'] and '—' in (h['textoCaja'] or ''), h)
        ok(R, f'horas_{lang}_sin_salario_no_sale', h['hay'] and not linea(h, lang), [h['subs'], h['textoCaja']])
        fin(R, errs, f'horas_{lang}_sin_salario')
        await ctx.close()

    # --- 320 px: sin scroll horizontal, la línea a la vista y dentro de su cajita
    for lang in LANGS:
        for tema in TEMAS:
            ctx, pg, errs, h, j = await lee_horas(b, e, lang, tema, 320, 568)
            ok(R, f'control_horas_{lang}_{tema}_320_cajita', h['hay'], h)
            ok(R, f'horas_{lang}_{tema}_320_linea_exacta', esperado(lang, h['hrs'] or '?') in linea(h, lang), [h['hrs'], h['subs']])
            ok(R, f'horas_{lang}_{tema}_320_sin_scroll_horizontal', h['sw'] <= 320, [h['sw'], h['cw']])
            ok(R, f'horas_{lang}_{tema}_320_linea_dentro_de_la_cajita', bool(h['subs']) and all(x['r'] <= h['cardR'] + .5 and x['l'] >= 0 and not x['corta']
                                                                                               for x in h['subs']), [h['subs'], h['cardR']])
            fin(R, errs, f'horas_{lang}_{tema}_320')
            await ctx.close()
    return R


# ================================================================ correr
CASOS = [('rotulos', c_rotulos), ('montos', c_montos), ('tinta', c_tinta), ('ritmo', c_ritmo), ('horas', c_horas)]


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
                     'traza': [l.strip() for l in traceback.format_exc().splitlines() if 'v794' in l][-4:]}
            malos = resultado(R)
            ctl = [k for k in malos if es_control(k)]
            arr = [k for k in malos if not es_control(k)]
            R['_resultado'] = 'PASA' if not malos else 'FALLA: ' + ', '.join(malos[:60]) + (f' (y {len(malos) - 60} más)' if len(malos) > 60 else '')
            R['_controles'] = 'pasan' if not ctl else 'FALLAN: ' + ', '.join(ctl)
            R['_comprobaciones'] = sum(1 for k in R if k.startswith('ok_'))
            R['_nuevas_que_fallan'] = len(arr)
            R['_segundos'] = round(asyncio.get_event_loop().time() - t0, 1)
            salida = {k: v for k, v in R.items() if not (k.startswith('ok_') and v is True) and not (k.startswith('errores') and not v)}
            # info_* de los que fallan: solo los primeros 12, recortados, para que el JSON se pueda leer
            infos = [k for k in salida if k.startswith('info_')]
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
    print(json.dumps({'resumen': 'v794/al.py (spec 6al.1 a 6al.4)', 'casos': resumen, 'fallan': fallan}, ensure_ascii=False)); sys.stdout.flush()
    assert not fallan, 'v794/al.py falla: ' + ', '.join(fallan)


if __name__ == '__main__':
    asyncio.run(correr())
