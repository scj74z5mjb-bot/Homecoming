"""v793/ak.py · prueba independiente de la v7.93 (spec «## 6ak, v7.93», 6ak.2 y 6ak.3; 6ak.1 lo prueba v793/pagodemas.py).

Regla 12: la escribió un agente que NO construyó la v7.93, desde el texto de 6ak.2, 6ak.3 y 6ak.4. Los textos nuevos (k36_1, k36_n, k36_see1,
k36_seen, focus_body) van escritos aquí, copiados de la tabla del spec: no se leen de la app. De la app se usa solo lo que ya existía en la v7.92
para LLEGAR y LEER: el estado en localStorage, sample() (los datos de ejemplo, cargados como datos propios: S.demo en false), las pestañas
`.tabs [data-tab]`, `tab`, `S`, el botón «Ya pagué» (`button[data-action=pay]`) para ubicar la tarjeta del pago, `.card.nudge` (el aspecto de las
tarjetas de instalar y de copia, que el spec nombra), las filas de Deudas (`[data-action=dhist]`, la hoja de la deuda), «Revisar mi plan paso a paso»
(`[data-action=wiz-open]`), «¿Cómo funciona esta pantalla?» (`[data-action=tour]`, `#tourNext`), «Ver con datos de ejemplo» de la bienvenida,
y #sheet / #sheetBody para leer la hoja.

Casos (SOLO=varias,una,entendido,excluidas,donde_no,escape,tarjetas,medidas,toca_pagar elige):
  varias      1 nov, octubre sin anotar en las tres deudas: texto k36_n exacto (ES y EN, con «y» / «and»), botones «Ver las deudas» y «Entendido»,
              arriba de la tarjeta del pago; el 2 nov y el 15 nov sin cerrarlo sigue; «Ver las deudas» lleva a Deudas y lo cierra por este mes.
  una         1 nov, solo la Tarjeta sin octubre: texto k36_1 exacto, «Ver la deuda» abre la hoja de esa deuda (la misma que abre su fila en Deudas)
              y lo cierra.
  entendido   «Entendido» lo cierra, guarda S.nudge.k36 = hoy; no vuelve al recargar, ni el 2, 15 ni 30 nov; vuelve el 1 dic si falta noviembre
              (con «noviembre»); con noviembre anotado, el 1 dic no sale.
  excluidas   deuda agregada este mes (sin pagos, o con un pago solo de noviembre), deuda con octubre anotado (también el 31 oct), saldo de ₡0.99:
              no salen; saldo de ₡1, octubre solo con un pago «extra», o un pago el 1 nov sin octubre: sí salen. Todo anotado: no sale.
  donde_no    no sale con S.demo, con «Ver con datos de ejemplo» de la bienvenida, en la bienvenida, en Armá tu plan (y al recargar ahí),
              ni en la página con un recorrido abierto (el de «¿Cómo funciona esta pantalla?» y el de Hoy retomado); al terminarlo no vuelve
              y la página no salta, vuelve al dibujar Hoy otra vez (pestaña o recargar) y no cuenta como «Entendido».
  escape      nombres con HTML (<b id=…>, <svg onload=…>) en k36_1 y en k36_n: se ven como texto, ningún elemento nuevo, nada se ejecuta.
  tarjetas    con el aviso no salen la de copia (bkAt viejo) ni la de instalar (iPhone): sin el aviso, sí (control); no espera los 7 días (nudgeGate);
              al cerrarlo el 1 nov, ellas sí: no el 1, 2 ni 7 nov, sí el 8 nov.
  medidas     320×568 y 440×956, día y noche, ES y EN, una y varias: sin desborde, el aviso y sus botones dentro de la pantalla y sin cortar.
  toca_pagar  6ak.3: «Toca pagar el 5 de noviembre.» el 2 nov, «Toca pagar el 5 de octubre.» el 21 oct, EN «Due on November 5th.» (y el 15, el 22
              con «22nd» y el 31 que en noviembre es el 30); Deudas sigue sin el mes.

Cada caso imprime un JSON con lo que falla (los ok_* que pasan solo se cuentan) y termina con assert. ok_control_* pasan con la v7.92 y con la
v7.93 (prueban que el montaje es el correcto); los demás ok_* son lo nuevo y fallan con la v7.92. Los «no sale» se piden junto con el «sí sale»
del mismo montaje sin la condición (si no, pasarían solos con la v7.92, que no tiene aviso).
Uso:  cd pruebas && CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python v793/ak.py [carpeta de la app]   (por defecto ../app)
      Las medidas se corren también con FONTCONFIG_FILE=$PWD/letra-angosta.conf.
"""
import asyncio, copy, json, os, re, sys, traceback

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v790'))
from _v790 import (est, esperar, cerrar_recorrido, ok, resultado, es_control, async_playwright, vigilar,  # noqa: E402
                   CHROME, SOLO, FUENTE, LETRA, BASE, KEY_POR_DEFECTO)
from _comun import cerrar_hoja  # noqa: E402

# ---------------------------------------------------------------- relojes (America/Costa_Rica, -06:00)
def reloj(d, h='10:00'):
    return f'{d}T{h}:00-06:00'


R1N, R2N, R15N, R30N, R1D, R21O = (reloj('2026-11-01'), reloj('2026-11-02'), reloj('2026-11-15'), reloj('2026-11-30'),
                                     reloj('2026-12-01'), reloj('2026-10-21'))
TEMAS = ['light', 'dark']

# ---------------------------------------------------------------- lo que dice el spec (6ak.2 y 6ak.3), escrito a mano
TXT = {
    'es': {'k36_1': 'No anotaste lo de {month} de {debt}. Revisá su saldo con tu estado de cuenta.',
           'k36_n': 'No anotaste lo de {month} de {debts}. Revisá sus saldos con tu estado de cuenta.',
           'see1': 'Ver la deuda', 'seen': 'Ver las deudas', 'ok': 'Entendido',
           'oct': 'octubre', 'nov': 'noviembre', 'sep': 'setiembre', 'y': ' y ',
           'prefijo': 'No anotaste lo de '},
    'en': {'k36_1': "You didn't log {month} for {debt}. Check its balance against your statement.",
           'k36_n': "You didn't log {month} for {debts}. Check their balances against your statements.",
           'see1': 'See the debt', 'seen': 'See the debts', 'ok': 'Got it',
           'oct': 'October', 'nov': 'November', 'sep': 'September', 'y': ' and ',
           'prefijo': "You didn't log "},
}
MESES_EN = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
FOCUS = {'es': 'Toca pagar el {date}.', 'en': 'Due on {date}.'}


def lista_y(nombres, lang):
    """andList: «A, B y C» / «A, B and C» (list_and de la v7.92: «{a} y {b}», «{a} and {b}», con ', ' entre los demás)."""
    if len(nombres) < 2:
        return nombres[0] if nombres else ''
    return ', '.join(nombres[:-1]) + TXT[lang]['y'] + nombres[-1]


def aviso_esperado(lang, mes, nombres):
    t = TXT[lang]
    if len(nombres) == 1:
        return t['k36_1'].replace('{month}', t[mes]).replace('{debt}', nombres[0])
    return t['k36_n'].replace('{month}', t[mes]).replace('{debts}', lista_y(nombres, lang))


def ordinal_en(d):
    return str(d) + ('th' if 10 <= d % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(d % 10, 'th'))


def focus_esperado(lang, dia, mes):
    if lang == 'es':
        return FOCUS['es'].replace('{date}', f'{dia} de {TXT["es"][mes]}')
    return FOCUS['en'].replace('{date}', f'{TXT["en"][mes]} {ordinal_en(dia)}')


def n(s):
    return re.sub(r'\s+', ' ', (s or '').replace(' ', ' ').replace(' ', ' ')).strip()


# ---------------------------------------------------------------- estados: sample() de la app como datos propios
TRES = ['Tarjeta', 'Préstamo del banco', 'Carro']   # los nombres de sample() (d1 el 5, d2 el 15, d3 el 20); se comprueba en cada montaje
OCT = [('d1', '2026-10-05', 140000), ('d2', '2026-10-15', 165000), ('d3', '2026-10-20', 215000)]
NOV = [('d1', '2026-11-05', 140000), ('d2', '2026-11-15', 165000), ('d3', '2026-11-20', 215000)]
_MUESTRA = {}
MUESTRA_JS = """()=>{const s=sample();s.onboarded=true;s.toured=true;s.tips={today:1,debts:1,savings:1,progress:1,money:1};
  s.name='';s.nameAsked=true;s.demo=false;return JSON.stringify(s)}"""


async def muestra(b, r):
    """sample() con el reloj r, como datos propios (S.demo false). Se calcula una vez por reloj en una página aparte."""
    if r not in _MUESTRA:
        ctx, pg, errs = await abrir(b, 390, 844, est(), 'light', 'es', r)
        _MUESTRA[r] = json.loads(await pg.evaluate(MUESTRA_JS))
        await ctx.close()
    return copy.deepcopy(_MUESTRA[r])


def pagos(e, lista, extra=False):
    for i, (d, f, a) in enumerate(lista):
        p = {'id': f'k{len(e["payments"]) + i + 100}', 'debt': d, 'date': f, 'total': a, 'interest': 0, 'ins': 0}
        if extra:
            p['extra'] = True
        e['payments'].append(p)
    return e


def deuda_de(e, i):
    return next(d for d in e['debts'] if d['id'] == i)


def montaje_info(e):
    return {'deudas': [[d['id'], d['name'], d['balance'], d['due']] for d in e['debts']],
            'pagos': sorted([p['debt'], p['date'], p.get('extra', False)] for p in e['payments'])}


# ---------------------------------------------------------------- abrir
_IOS = 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko)'
UA_IPHONE = _IOS + ' Version/17.5 Mobile/15E148 Safari/604.1'


async def abrir(b, W, H, e, tema, lang, r, ua=None, cerrar=True, rm='reduce'):
    o = dict(viewport={'width': W, 'height': H}, device_scale_factor=2, is_mobile=True, has_touch=True,
             locale='en-US' if lang == 'en' else 'es-CR', timezone_id='America/Costa_Rica', service_workers='block',
             reduced_motion=rm, color_scheme=tema)
    if ua:
        o['user_agent'] = ua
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
    if cerrar:
        await cerrar_recorrido(pg)
    return ctx, pg, errs


async def con_reloj(pg, r):
    """Mismo teléfono (mismo localStorage), otro día: reloj nuevo y recargar."""
    await pg.clock.set_fixed_time(r)
    await pg.reload()
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await esperar(pg, 600)
    await cerrar_recorrido(pg)


async def ir_tab(pg, t_):
    await pg.click(f'.tabs [data-tab={t_}]'); await esperar(pg, 550)


# ---------------------------------------------------------------- leer
AVISO_JS = r"""()=>{const N=s=>(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
  const de=document.documentElement,W=de.clientWidth,H=innerHeight;
  const re=/^(No anotaste lo de |You didn't log )/;
  const todos=[...document.querySelectorAll('.card.nudge')].filter(x=>x.id!=='tour'&&!x.closest('#tour'));
  const vis=x=>{const r=x.getBoundingClientRect();return r.width>0&&r.height>0&&getComputedStyle(x).visibility!=='hidden'};
  const c=todos.find(x=>re.test(N(x.textContent)));
  const otras=todos.filter(x=>x!==c&&vis(x)).map(x=>N(x.innerText).slice(0,120));
  // también un aviso con otro aspecto (sin .card.nudge), para decir dónde está si no está donde el spec dice
  const suelto=[...document.querySelectorAll('#view *')].filter(x=>re.test(N(x.textContent))&&![...x.children].some(k=>re.test(N(k.textContent)))).map(x=>x.tagName+'.'+x.className)[0]||null;
  const pay=document.querySelector('#view button[data-action=pay]');let pc=pay;while(pc&&pc.parentElement&&pc.parentElement.id!=='view')pc=pc.parentElement;
  const pr=pc?pc.getBoundingClientRect():null;
  const linea=pay?(()=>{const box=pc;const ls=(box.innerText||'').split('\n').map(N).filter(x=>/^(Toca pagar|Due on)/.test(x));return ls[0]||null})():null;
  const base={sw:de.scrollWidth,cw:W,H,otras,suelto,payTop:pr?pr.top:null,payBottom:pr?pr.bottom:null,linea,tab:typeof tab!=='undefined'?tab:null,
              k36:(S&&S.nudge&&S.nudge.k36)||null};
  if(!c||!vis(c))return {...base,hay:false,enDom:!!c};
  const r=c.getBoundingClientRect(),k=c.cloneNode(true);k.querySelectorAll('button').forEach(x=>x.remove());
  const bts=[...c.querySelectorAll('button')].map(x=>{const q=x.getBoundingClientRect();return {t:N(x.innerText),l:q.left,r:q.right,top:q.top,b:q.bottom,
     corta:x.scrollWidth>x.clientWidth+1||x.scrollHeight>x.clientHeight+1,a:x.getAttribute('data-action')}});
  const ps=[...c.querySelectorAll('*')].filter(x=>!x.closest('button')&&x.children.length===0&&N(x.textContent)).map(x=>({corta:x.scrollWidth>x.clientWidth+1}));
  const cs=getComputedStyle(c);
  return {...base,hay:true,texto:N(k.textContent),botones:bts,izq:r.left,der:r.right,top:r.top,bottom:r.bottom,cls:c.className,
          textoCorta:ps.some(x=>x.corta),inj:!!c.querySelector('#k36inj,#k36svg,#k36i'),injDoc:!!document.querySelector('#k36inj,#k36svg,#k36i'),
          ejecutado:!!window.__k36,bg:cs.backgroundColor,color:cs.color}}"""


async def aviso(pg):
    return await pg.evaluate(AVISO_JS)


def ve(a):
    return bool(a.get('hay'))


async def tocar(pg, texto):
    """Toca el botón del aviso con ese texto (exacto)."""
    loc = pg.locator('.card.nudge').filter(has_text=re.compile(r"No anotaste lo de|You didn't log")).get_by_role('button', name=texto, exact=True)
    await loc.first.click(); await esperar(pg, 650)


HOJA_JS = r"""()=>{const N=s=>(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();const s=document.getElementById('sheet'),b=document.getElementById('sheetBody');
  const h=b&&b.querySelector('h2,h3');return {abierta:!!s&&s.classList.contains('open'),titulo:h?N(h.innerText):'',texto:b?N(b.innerText).slice(0,300):''}}"""


async def hoja(pg):
    return await pg.evaluate(HOJA_JS)


async def ls_k36(pg):
    """S.nudge.k36 como quedó guardado en localStorage."""
    return await pg.evaluate("(k)=>{try{const s=JSON.parse(localStorage.getItem(k));return (s&&s.nudge&&s.nudge.k36)||null}catch(e){return 'error'}}", KEY_POR_DEFECTO)


def es_hoy(v, f):
    return isinstance(v, str) and v[:10] == f


# ================================================================ varias
async def c_varias(b):
    R = {}
    for lang in ('es', 'en'):
        e = await muestra(b, R1N)
        ok(R, f'control_varias_{lang}_montaje', [d['name'] for d in e['debts']] == TRES and not any(p['date'].startswith('2026-10') for p in e['payments'])
           and all(any(p['debt'] == d and p['date'] < '2026-10-01' for p in e['payments']) for d in ('d1', 'd2', 'd3')), montaje_info(e))
        ctx, pg, errs = await abrir(b, 390, 844, e, 'light', lang, R1N)
        a = await aviso(pg)
        esp = aviso_esperado(lang, 'oct', TRES)
        ok(R, f'varias_{lang}_1nov_sale', ve(a), a)
        ok(R, f'varias_{lang}_1nov_texto_exacto', ve(a) and a['texto'] == esp, [a.get('texto'), esp, a.get('suelto')])
        ok(R, f'varias_{lang}_botones', ve(a) and sorted(x['t'] for x in a['botones']) == sorted([TXT[lang]['seen'], TXT[lang]['ok']]), a.get('botones'))
        ok(R, f'varias_{lang}_arriba_de_la_tarjeta_del_pago', ve(a) and a['payTop'] is not None and a['bottom'] <= a['payTop'] + .5, [a.get('bottom'), a.get('payTop')])
        ok(R, f'varias_{lang}_aspecto_card_nudge', ve(a) and {'card', 'nudge'} <= set(a['cls'].split()), a.get('cls'))
        ok(R, f'control_varias_{lang}_tarjeta_del_pago', a['payTop'] is not None, a)
        # el 2 nov y el 15 nov, sin cerrarlo: sigue («hasta que lo cerrás»)
        await con_reloj(pg, R2N); a2 = await aviso(pg)
        ok(R, f'varias_{lang}_2nov_sigue', ve(a2) and a2['texto'] == esp, [a2.get('texto'), esp])
        await con_reloj(pg, R15N); a15 = await aviso(pg)
        ok(R, f'varias_{lang}_15nov_sin_cerrar_sigue', ve(a15) and a15['texto'] == esp, [a15.get('texto'), esp])
        # «Ver las deudas»: la pestaña Deudas, y lo cierra por este mes
        if ve(a15):
            await tocar(pg, TXT[lang]['seen'])
        d = await aviso(pg)
        ok(R, f'varias_{lang}_ver_las_deudas_lleva_a_deudas', ve(a15) and d['tab'] == 'debts', d.get('tab'))
        ok(R, f'varias_{lang}_ver_las_deudas_guarda_hoy', es_hoy(await ls_k36(pg), '2026-11-15'), await ls_k36(pg))
        await ir_tab(pg, 'today'); h = await aviso(pg)
        ok(R, f'varias_{lang}_ver_las_deudas_lo_cierra', ve(a15) and not ve(h) and not h.get('enDom'), h)
        await con_reloj(pg, R30N); h30 = await aviso(pg)
        ok(R, f'varias_{lang}_ver_las_deudas_no_vuelve_el_30nov', ve(a15) and not ve(h30), h30)
        R[f'errores_varias_{lang}'] = errs
        await ctx.close()
    return R


# ================================================================ una
NOMBRES_FILAS_JS = """()=>[...document.querySelectorAll('#view [data-action=dhist]')].map(b=>{const n=b.querySelector('.name');if(!n)return null;
  return [...n.childNodes].filter(c=>c.nodeType===3).map(c=>c.textContent).join('').replace(/[\\u00a0\\s]+/g,' ').trim()})"""


async def nombres_filas_deudas(pg):
    """El nombre de cada fila de «Tus deudas», en el orden de `#view [data-action=dhist]`: el texto propio de `.name`, sin el <small> de abajo."""
    return await pg.evaluate(NOMBRES_FILAS_JS)


def una_sola(e):
    """Préstamo del banco y Carro con octubre anotado: falta solo la Tarjeta."""
    return pagos(e, OCT[1:])


async def c_una(b):
    R = {}
    for lang in ('es', 'en'):
        e = una_sola(await muestra(b, R1N))
        ctx, pg, errs = await abrir(b, 390, 844, e, 'light', lang, R1N)
        # la hoja de referencia: la que abre la fila de la Tarjeta en Deudas (la de «Cambiar» y el historial)
        await ir_tab(pg, 'debts')
        # v7.114 · spec 6bq.5b 1 (M1) y 7: «Tus deudas» es siempre la lista, y en la fila el nombre y su renglón de abajo van pegados en el textContent
        # («Tarjetamínimo ₡55,500 + …»): un regex sobre el texto de la fila ya no la encuentra. La fila se busca por sus elementos: el nombre es el texto
        # propio de `.name` (sin su <small>), y tiene que ser «Tarjeta» exacto, en una sola fila.
        filas = await nombres_filas_deudas(pg)
        cuales = [k for k, n in enumerate(filas) if n == 'Tarjeta']
        ok(R, f'control_una_{lang}_una_sola_fila_Tarjeta_en_deudas', len(cuales) == 1, filas)
        if len(cuales) == 1:
            await pg.locator('#view [data-action=dhist]').nth(cuales[0]).click()
        await esperar(pg, 700)
        ref = await hoja(pg)
        await cerrar_hoja(pg); await ir_tab(pg, 'today')
        ok(R, f'control_una_{lang}_hoja_de_la_deuda_desde_deudas', ref['abierta'] and (ref['titulo'] == 'Tarjeta' or bool(re.search(r'(^|\W)Tarjeta(?![ \u00a0]*\w)', ref['texto']))), ref)
        a = await aviso(pg)
        esp = aviso_esperado(lang, 'oct', ['Tarjeta'])
        ok(R, f'una_{lang}_sale', ve(a), a)
        ok(R, f'una_{lang}_texto_exacto', ve(a) and a['texto'] == esp, [a.get('texto'), esp, a.get('suelto')])
        ok(R, f'una_{lang}_botones', ve(a) and sorted(x['t'] for x in a['botones']) == sorted([TXT[lang]['see1'], TXT[lang]['ok']]), a.get('botones'))
        ok(R, f'una_{lang}_arriba_de_la_tarjeta_del_pago', ve(a) and a['payTop'] is not None and a['bottom'] <= a['payTop'] + .5, [a.get('bottom'), a.get('payTop')])
        if ve(a):
            await tocar(pg, TXT[lang]['see1'])
        hj = await hoja(pg)
        ok(R, f'una_{lang}_ver_la_deuda_abre_su_hoja', ve(a) and hj['abierta'] and hj['titulo'] == ref['titulo'] and hj['texto'] == ref['texto'], [hj, ref])
        ok(R, f'una_{lang}_ver_la_deuda_guarda_hoy', es_hoy(await ls_k36(pg), '2026-11-01'), await ls_k36(pg))
        if hj['abierta']:
            await cerrar_hoja(pg)
        h = await aviso(pg)
        ok(R, f'una_{lang}_ver_la_deuda_lo_cierra', ve(a) and not ve(h) and h['tab'] == 'today', h)
        await con_reloj(pg, R1N); h2 = await aviso(pg)
        ok(R, f'una_{lang}_ver_la_deuda_no_vuelve_al_recargar', ve(a) and not ve(h2), h2)
        R[f'errores_una_{lang}'] = errs
        await ctx.close()
    return R


# ================================================================ entendido
async def c_entendido(b):
    R = {}
    for lang in ('es', 'en'):
        e = await muestra(b, R1N)
        ctx, pg, errs = await abrir(b, 390, 844, e, 'light', lang, R1N)
        a = await aviso(pg)
        ok(R, f'entendido_{lang}_sale', ve(a), a)
        ok(R, f'control_entendido_{lang}_sin_k36_antes', (await ls_k36(pg)) is None, await ls_k36(pg))
        if ve(a):
            await tocar(pg, TXT[lang]['ok'])
        h = await aviso(pg)
        ok(R, f'entendido_{lang}_lo_cierra', ve(a) and not ve(h) and h['tab'] == 'today', h)
        ok(R, f'entendido_{lang}_guarda_k36_hoy', es_hoy(await ls_k36(pg), '2026-11-01') and es_hoy(h.get('k36'), '2026-11-01'), [await ls_k36(pg), h.get('k36')])
        for etq, r in (('recargar', R1N), ('2nov', R2N), ('15nov', R15N), ('30nov', R30N)):
            await con_reloj(pg, r); x = await aviso(pg)
            ok(R, f'entendido_{lang}_no_vuelve_{etq}', ve(a) and not ve(x), x)
        # 1 dic: noviembre tampoco está anotado → vuelve, con noviembre (y octubre sigue sin anotar: la regla mira solo el mes anterior)
        await con_reloj(pg, R1D); x = await aviso(pg)
        esp = aviso_esperado(lang, 'nov', TRES)
        ok(R, f'entendido_{lang}_1dic_vuelve', ve(x), x)
        ok(R, f'entendido_{lang}_1dic_texto_noviembre', ve(x) and x['texto'] == esp, [x.get('texto'), esp])
        ls = await pg.evaluate("(k)=>localStorage.getItem(k)", KEY_POR_DEFECTO)
        R[f'errores_entendido_{lang}'] = errs
        await ctx.close()
        # 1 dic con noviembre anotado en las tres (mismo teléfono: el k36 del 1 nov guardado): no sale
        e2 = json.loads(ls); pagos(e2, NOV)
        ctx, pg, errs = await abrir(b, 390, 844, e2, 'light', lang, R1D)
        y = await aviso(pg)
        ok(R, f'entendido_{lang}_1dic_con_noviembre_anotado_no_sale', ve(x) and not ve(y), y)
        R[f'errores_entendido_{lang}_b'] = errs
        await ctx.close()
    return R


# ================================================================ excluidas
def m_nueva_sin_pagos(e):
    e['debts'].append({**copy.deepcopy(deuda_de(e, 'd1')), 'id': 'd4', 'name': 'Tarjeta nueva', 'balance': 200000, 'min': 10000, 'due': 10})
    return e


def m_nueva_pago_nov(e):
    m_nueva_sin_pagos(e)
    return pagos(e, [('d4', '2026-11-01', 10000)])


def m_d2_oct(e):
    return pagos(e, [OCT[1]])


def m_d1_31oct(e):
    return pagos(e, [('d1', '2026-10-31', 140000)])


def m_d1_30sep_y_1nov(e):
    """Tarjeta: un pago el 30 set y otro el 1 nov, ninguno en octubre (los dos bordes del mes)."""
    return pagos(e, [('d1', '2026-09-30', 1000), ('d1', '2026-11-01', 140000)])


def m_d3_099(e):
    deuda_de(e, 'd3')['balance'] = 0.99
    return e


def m_d3_1(e):
    deuda_de(e, 'd3')['balance'] = 1
    return e


def m_d1_extra_oct(e):
    return pagos(e, [('d1', '2026-10-05', 140000)], extra=True)


def m_todo_oct(e):
    return pagos(e, OCT)


def m_todo_oct_mas_nueva(e):
    pagos(e, OCT)
    return m_nueva_sin_pagos(e)


EXCLUIDAS = [   # (clave, mods, nombres esperados en el aviso; [] = no sale)
    ('nueva_sin_pagos', m_nueva_sin_pagos, TRES),
    ('nueva_pago_solo_noviembre', m_nueva_pago_nov, TRES),
    ('prestamo_con_octubre', m_d2_oct, ['Tarjeta', 'Carro']),
    ('tarjeta_pago_31oct', m_d1_31oct, ['Préstamo del banco', 'Carro']),
    ('tarjeta_30sep_y_1nov_sin_octubre', m_d1_30sep_y_1nov, TRES),
    ('carro_saldo_0_99', m_d3_099, ['Tarjeta', 'Préstamo del banco']),
    ('carro_saldo_1', m_d3_1, TRES),
    ('tarjeta_octubre_solo_extra', m_d1_extra_oct, TRES),
    ('todo_octubre_anotado', m_todo_oct, []),
    ('todo_octubre_y_una_nueva', m_todo_oct_mas_nueva, []),
]


async def c_excluidas(b):
    R = {}
    base = await muestra(b, R1N)
    ctx, pg, errs = await abrir(b, 390, 844, base, 'light', 'es', R1N)
    a0 = await aviso(pg); R['errores_excluidas_base'] = errs; await ctx.close()
    ok(R, 'excluidas_base_sale_con_las_tres', ve(a0) and a0['texto'] == aviso_esperado('es', 'oct', TRES), a0.get('texto'))
    for clave, mods, nombres in EXCLUIDAS:
        e = mods(await muestra(b, R1N))
        ctx, pg, errs = await abrir(b, 390, 844, e, 'light', 'es', R1N)
        a = await aviso(pg)
        R[f'info_excluidas_{clave}_saldos_en_S'] = await pg.evaluate("()=>S.debts.map(d=>d.balance)")   # ₡0.99 ya se lee como 0 al cargar (v7.92)
        R[f'errores_excluidas_{clave}'] = errs
        await ctx.close()
        ok(R, f'control_excluidas_{clave}_tarjeta_del_pago', a['payTop'] is not None or not nombres, montaje_info(e))
        if nombres:
            esp = aviso_esperado('es', 'oct', nombres)
            ok(R, f'excluidas_{clave}', ve(a) and a['texto'] == esp, [a.get('texto'), esp])
        else:
            ok(R, f'excluidas_{clave}_no_sale', ve(a0) and not ve(a) and not a.get('suelto'), a)
    return R


# ================================================================ donde_no
async def c_donde_no(b):
    R = {}
    base = await muestra(b, R1N)
    esp = aviso_esperado('es', 'oct', TRES)
    ctx, pg, errs = await abrir(b, 390, 844, base, 'light', 'es', R1N)
    a0 = await aviso(pg)
    pos = ve(a0) and a0['texto'] == esp
    ok(R, 'donde_no_sin_demo_sale', pos, a0)
    # Armá tu plan: Deudas › «Revisar mi plan paso a paso»
    await ir_tab(pg, 'debts')
    await pg.click('#view [data-action=wiz-open]'); await esperar(pg, 800)
    w = await pg.evaluate("()=>({wiz:!!document.querySelector('#wiz.open,#wizard.open,.wiz.open')||/(ARMÁ TU PLAN|Armá tu plan)/.test(document.body.innerText),"
                          "texto:/No anotaste lo de/.test(document.body.innerText)})")
    ok(R, 'control_donde_no_arma_abierto', w['wiz'], w)
    ok(R, 'donde_no_arma_tu_plan_no_se_ve', pos and not w['texto'], w)
    await pg.reload(); await esperar(pg, 1000)
    w2 = await pg.evaluate("()=>({wiz:/(ARMÁ TU PLAN|Armá tu plan)/.test(document.body.innerText),texto:/No anotaste lo de/.test(document.body.innerText)})")
    R['info_donde_no_arma_recargar'] = w2
    ok(R, 'donde_no_arma_tu_plan_al_recargar_no_se_ve', pos and not w2['texto'], w2)
    R['errores_donde_no_arma'] = errs
    await ctx.close()
    # los recorridos (spec 6ak.2 de 13c5f18f y 6l G): mientras hay un recorrido abierto, el aviso no está en la página; al terminarlo con «Listo»
    # o «Saltar» NO vuelve y la página no salta («Ya pagué» queda donde queda Hoy sin el aviso, y quieto); vuelve la próxima vez que se dibuja
    # Hoy (otra pestaña y Hoy, o recargar), sin que cuente como «Entendido» (k36 vacío). El de «¿Cómo funciona esta pantalla?» y el de Hoy que
    # quedó a medias para retomarlo (S.toured false, S.tourStep {t:'today'}), que sale solo al abrir. 390 y 320, con y sin reducir movimiento.
    for W, H, rm, fin_con, como, vuelta in RECORRIDOS:
        await recorrido(b, R, base, esp, pos, W, H, rm, fin_con, como, vuelta)
    # S.demo (los datos de ejemplo de Ajustes): no sale
    e = copy.deepcopy(base); e['demo'] = 'base'
    ctx, pg, errs = await abrir(b, 390, 844, e, 'light', 'es', R1N)
    a = await aviso(pg); d = await pg.evaluate("()=>S.demo")
    ok(R, 'control_donde_no_demo_puesto', bool(d), d)
    ok(R, 'donde_no_con_demo_no_sale', pos and not ve(a) and not a.get('suelto'), a)
    R['errores_donde_no_demo'] = errs
    await ctx.close()
    # la bienvenida, y «Ver con datos de ejemplo» desde ella
    e = copy.deepcopy(base); e['onboarded'] = False
    ctx, pg, errs = await abrir(b, 390, 844, e, 'light', 'es', R1N)
    bi = await pg.evaluate("()=>({onb:!S.onboarded,body:document.body.innerText})")
    ok(R, 'control_donde_no_bienvenida_abierta', bi['onb'] and 'Ver con datos de ejemplo' in bi['body'], bi['body'][:200])
    ok(R, 'donde_no_bienvenida_no_sale', pos and 'No anotaste lo de' not in bi['body'], None)
    await pg.get_by_text('Ver con datos de ejemplo', exact=True).first.click(); await esperar(pg, 1000)
    await cerrar_recorrido(pg)
    if (await pg.evaluate("()=>tab")) != 'today':
        await ir_tab(pg, 'today')
    a = await aviso(pg); d = await pg.evaluate("()=>({demo:S.demo,onb:S.onboarded,oct:S.payments.filter(p=>p.date.startsWith('2026-10')).length,"
                                               "antes:S.debts.map(x=>S.payments.some(p=>p.debt===x.id&&p.date<'2026-10-01'))})")
    ok(R, 'control_donde_no_ejemplo_de_la_bienvenida', bool(d['demo']) and d['onb'] and d['oct'] == 0 and all(d['antes']), d)
    ok(R, 'donde_no_ejemplo_de_la_bienvenida_no_sale', pos and not ve(a) and not a.get('suelto'), a)
    R['errores_donde_no_bienvenida'] = errs
    await ctx.close()
    return R


RECORRIDOS = [   # (ancho, alto, reducir movimiento, cómo termina, cuál recorrido, cómo se vuelve a dibujar Hoy)
    (390, 844, 'reduce', 'listo', 'boton', 'pestana'), (390, 844, 'no-preference', 'listo', 'boton', 'pestana'),
    (320, 568, 'reduce', 'listo', 'boton', 'recargar'), (320, 568, 'no-preference', 'listo', 'boton', 'pestana'),
    (390, 844, 'reduce', 'saltar', 'boton', 'recargar'), (390, 844, 'no-preference', 'saltar', 'boton', 'pestana'),
    (320, 568, 'reduce', 'saltar', 'boton', 'pestana'), (320, 568, 'no-preference', 'saltar', 'boton', 'recargar'),
    (390, 844, 'reduce', 'listo', 'retomado0', 'pestana'), (390, 844, 'no-preference', 'saltar', 'retomado2', 'recargar'),
    (320, 568, 'reduce', 'saltar', 'retomado0', 'pestana'), (320, 568, 'no-preference', 'listo', 'retomado2', 'pestana'),
]
_REF = {}
PAY_JS = r"""()=>{const p=document.querySelector('#view button[data-action=pay]');const t=document.getElementById('tour');
  const enPagina=[...document.querySelectorAll('.card.nudge,#view *')].some(x=>/^(No anotaste lo de)/.test((x.textContent||'').trim()));
  return {sy:Math.round(scrollY),pay:p?Math.round(p.getBoundingClientRect().top*10)/10:null,enPagina,abierto:!!t&&getComputedStyle(t).display!=='none',
          paso:(document.getElementById('tourT')||{}).innerText||null,boton:(document.getElementById('tourNext')||{}).innerText||null}}"""


async def ref_sin_aviso(b, W, H, rm):
    """Dónde queda «Ya pagué» en Hoy sin el aviso (mismos datos con octubre anotado), arriba de todo."""
    if (W, rm) not in _REF:
        e = await muestra(b, R1N); pagos(e, OCT)
        ctx, pg, errs = await abrir(b, W, H, e, 'light', 'es', R1N, rm=rm)
        _REF[(W, rm)] = (await pg.evaluate(PAY_JS), await aviso(pg))
        await ctx.close()
    return _REF[(W, rm)]


async def recorrido(b, R, base, esp, pos, W, H, rm, fin_con, como, vuelta):
    pref = f'{como}_{W}_{"rm" if rm == "reduce" else "mov"}_{fin_con}'
    ref, ref_aviso = await ref_sin_aviso(b, W, H, rm)
    ok(R, f'control_donde_no_rec_{pref}_referencia_sin_aviso', ref['pay'] is not None and not ve(ref_aviso) and ref['sy'] == 0, [ref, ref_aviso.get('texto')])
    e = copy.deepcopy(base)
    if como == 'boton':
        ctx, pg, errs = await abrir(b, W, H, e, 'light', 'es', R1N, rm=rm)
        antes = await aviso(pg)
        await pg.click('#view [data-action=tour]'); await esperar(pg, 1300)
        salta_en = 2
    else:
        e['toured'] = False; e['tips'] = {}; e['tourStep'] = {'t': 'today', 'i': int(como[-1])}
        ctx, pg, errs = await abrir(b, W, H, e, 'light', 'es', R1N, rm=rm, cerrar=False)
        await esperar(pg, 900)
        antes = {'hay': pos}   # al abrir ya está el recorrido: el «sí sale» es el del montaje de 390 sin recorrido
        salta_en = 1
    pasos = []
    for _ in range(12):
        v = await pg.evaluate(PAY_JS)
        if not v['abierto']:
            break
        pasos.append(v)
        if fin_con == 'saltar' and len(pasos) == salta_en:
            await pg.click('#tourSkip')
            break
        nx = pg.locator('#tourNext')
        if not (await nx.count() and await nx.is_visible()):
            break
        if (v['boton'] or '').strip() in ('Listo', 'Done'):
            await nx.click()
            break
        await nx.click(); await esperar(pg, 1100)
    tras = []
    for ms in (150, 450, 900):   # a los 150, 600 y 1500 ms de tocar «Listo» o «Saltar»
        await esperar(pg, ms); tras.append(await pg.evaluate(PAY_JS))
    k36_fin = await ls_k36(pg)
    R[f'info_donde_no_rec_{pref}'] = {'ultimo_boton': pasos[-1]['boton'] if pasos else None, 'pasos': len(pasos), 'tras': tras, 'ref': ref['pay']}
    ok(R, f'control_donde_no_rec_{pref}_abre_y_termina', len(pasos) >= 1 and not tras[-1]['abierto'], [pasos[-1:], tras[-1]])
    ok(R, f'donde_no_rec_{pref}_no_esta_en_la_pagina', ve(antes) and not any(p['enPagina'] for p in pasos), pasos)
    ok(R, f'donde_no_rec_{pref}_al_terminar_no_vuelve', ve(antes) and not any(t['enPagina'] for t in tras), tras)
    ok(R, f'donde_no_rec_{pref}_al_terminar_no_salta', ve(antes) and tras[-1]['sy'] == 0 and tras[1]['pay'] is not None
       and abs(tras[1]['pay'] - tras[2]['pay']) <= 1 and abs(tras[2]['pay'] - ref['pay']) <= 2, [tras, ref['pay']])
    ok(R, f'donde_no_rec_{pref}_terminar_no_es_entendido', ve(antes) and k36_fin is None, k36_fin)
    if vuelta == 'pestana':
        await ir_tab(pg, 'debts'); await ir_tab(pg, 'today')
    else:
        await con_reloj(pg, R1N)
    otra = await aviso(pg)
    ok(R, f'donde_no_rec_{pref}_vuelve_al_dibujar_hoy_{vuelta}', ve(otra) and otra['texto'] == esp and otra['tab'] == 'today', otra)
    ok(R, f'donde_no_rec_{pref}_sigue_sin_k36', ve(otra) and (await ls_k36(pg)) is None, await ls_k36(pg))
    R[f'errores_donde_no_rec_{pref}'] = errs
    await ctx.close()


# ================================================================ escape
# los nombres se cortan a 40 caracteres al cargar (ya en la v7.92): los dos caben enteros
INJ = ['<b id=k36inj>Visa</b> & "co" <i id=k36i>', '<svg onload=__k36=1 id=k36svg></svg>P']


async def c_escape(b):
    R = {}
    for etq, nombres in (('una', INJ[:1]), ('varias', INJ)):
        e = await muestra(b, R1N)
        deuda_de(e, 'd1')['name'] = INJ[0]
        deuda_de(e, 'd2')['name'] = INJ[1]
        if etq == 'una':
            pagos(e, OCT[1:])
            esp = aviso_esperado('es', 'oct', [INJ[0]])
        else:
            pagos(e, OCT[2:])
            esp = aviso_esperado('es', 'oct', INJ)
        ctx, pg, errs = await abrir(b, 390, 844, e, 'light', 'es', R1N)
        a = await aviso(pg)
        R[f'errores_escape_{etq}'] = errs
        await ctx.close()
        ok(R, f'escape_{etq}_sale_con_el_nombre_como_texto', ve(a) and a['texto'] == esp, [a.get('texto'), esp])
        ok(R, f'escape_{etq}_ningun_elemento_inyectado', ve(a) and not a['inj'], a.get('inj'))
        ok(R, f'escape_{etq}_nada_se_ejecuta', ve(a) and not a['ejecutado'], a.get('ejecutado'))
        R[f'info_escape_{etq}_en_toda_la_pagina'] = {'inyectado': a.get('injDoc'), 'ejecutado': a.get('ejecutado')}
    return R


# ================================================================ tarjetas
TARJETA = {'bk': 'Guardá una copia de tus datos.', 'inst': 'Ponela en tu inicio para que tus datos estén más seguros.'}   # bk_card, inst_card (v7.62)


def marca_yp(e):
    """6bo.9 punto 3 (v7.114): mientras sale «¿Ya pagaste?» (desde el 1 con las filas del mes), las tarjetas de instalar y de copia esperan. Para probar solo el aviso del 1 y las dos tarjetas,
    el estado ya contestó «¿Ya pagaste?» en este período: S.nudge.yp = el próximo día de pago (como lo guarda «Sí»)."""
    d = int(e.get('payday') or 30)
    return f'2026-11-{min(d, 30):02d}' if d > 1 else '2026-12-01'


def tiene(otras, k):
    return any(TARJETA[k] in o for o in otras)


async def c_tarjetas(b):
    R = {}
    esp = aviso_esperado('es', 'oct', TRES)
    for k, extra, ua in (('bk', {'bkAt': '2026-09-01'}, None), ('inst', {'bkAt': '2026-10-25'}, UA_IPHONE)):
        # control: con octubre anotado (sin aviso), la otra tarjeta sale
        e = await muestra(b, R1N); pagos(e, OCT); e.update(extra); e['nudge'] = dict(e.get('nudge') or {}, yp=marca_yp(e))
        ctx, pg, errs = await abrir(b, 390, 844, e, 'light', 'es', R1N, ua=ua)
        a = await aviso(pg); R[f'errores_tarjetas_{k}_control'] = errs; await ctx.close()
        ok(R, f'control_tarjetas_{k}_sin_aviso_sale_la_tarjeta', tiene(a['otras'], k) and not ve(a), a)
        # con octubre sin anotar: el aviso, y la otra no
        e = await muestra(b, R1N); e.update(extra); e['nudge'] = dict(e.get('nudge') or {}, yp=marca_yp(e))
        ctx, pg, errs = await abrir(b, 390, 844, e, 'light', 'es', R1N, ua=ua)
        a = await aviso(pg)
        ok(R, f'tarjetas_{k}_sale_el_aviso', ve(a) and a['texto'] == esp, a.get('texto'))
        ok(R, f'tarjetas_{k}_mientras_sale_la_otra_no', ve(a) and not a['otras'], a.get('otras'))
        # al cerrarlo el 1 nov, la otra espera 7 días desde ese día (nudgeGate, spec 6ak.2, 7f63ade9): no el 1 (al tocar y al recargar), 2 ni
        # 7 nov; sí el 8 nov. Con la v7.92 (sin aviso) sale todos esos días; con 3e0130d1 sale el 1 nov apenas se toca «Entendido».
        if ve(a):
            await tocar(pg, TXT['es']['ok'])
        dias = {'1nov_al_tocar': (await aviso(pg))['otras']}
        for etq, r in (('1nov_recargar', R1N), ('2nov', R2N), ('7nov', reloj('2026-11-07')), ('8nov', reloj('2026-11-08'))):
            await con_reloj(pg, r); dias[etq] = (await aviso(pg))['otras']
        R[f'info_tarjetas_{k}_despues_de_entendido'] = dias
        for etq in ('1nov_al_tocar', '1nov_recargar', '2nov', '7nov'):
            ok(R, f'tarjetas_{k}_cerrado_el_1nov_no_sale_el_{etq}', ve(a) and not tiene(dias[etq], k), dias[etq])
        ok(R, f'tarjetas_{k}_cerrado_el_1nov_sale_el_8nov', ve(a) and tiene(dias['8nov'], k), dias['8nov'])
        R[f'errores_tarjetas_{k}'] = errs
        await ctx.close()
    # no espera los 7 días entre tarjetas: la de instalar se cerró ayer y la de copia también
    e = await muestra(b, R1N); e['nudge'] = {'inst': '2026-10-31', 'bk': '2026-10-31', 'yp': marca_yp(e)}; e['bkAt'] = '2026-10-31'
    ctx, pg, errs = await abrir(b, 390, 844, e, 'light', 'es', R1N, ua=UA_IPHONE)
    a = await aviso(pg); g = await pg.evaluate("()=>S.nudge")
    R['errores_tarjetas_puerta'] = errs; await ctx.close()
    ok(R, 'control_tarjetas_puerta_nudge_de_ayer', isinstance(g, dict) and g.get('inst') == '2026-10-31', g)
    ok(R, 'tarjetas_no_espera_los_7_dias', ve(a) and a['texto'] == esp and not a['otras'], a)
    return R


# ================================================================ medidas
async def c_medidas(b):
    R = {}
    for W, H in ((320, 568), (440, 956)):
        for tema in TEMAS:
            for lang in ('es', 'en'):
                for etq in ('una', 'varias'):
                    e = await muestra(b, R1N)
                    if etq == 'una':
                        una_sola(e)
                    nombres = ['Tarjeta'] if etq == 'una' else TRES
                    ctx, pg, errs = await abrir(b, W, H, e, tema, lang, R1N)
                    a = await aviso(pg)
                    oscuro = await pg.evaluate("()=>({S:S.theme,dark:typeof isDark==='function'?isDark():null})")
                    R[f'errores_medidas_{W}_{tema}_{lang}_{etq}'] = errs
                    await ctx.close()
                    pref = f'{W}_{"n" if tema == "dark" else "d"}_{lang}_{etq}'
                    ok(R, f'control_medidas_{pref}_tema', oscuro['S'] == tema, oscuro)
                    ok(R, f'control_medidas_{pref}_sin_desborde', a['sw'] <= a['cw'], [a['sw'], a['cw']])
                    ok(R, f'medidas_{pref}_texto', ve(a) and a['texto'] == aviso_esperado(lang, 'oct', nombres), [a.get('texto')])
                    ok(R, f'medidas_{pref}_aviso_dentro', ve(a) and a['izq'] >= 0 and a['der'] <= a['cw'] + .5 and not a['textoCorta'], a)
                    bt = a.get('botones') or []
                    ok(R, f'medidas_{pref}_botones_dentro_y_sin_cortar', ve(a) and len(bt) == 2 and all(x['l'] >= 0 and x['r'] <= a['cw'] + .5 and x['top'] >= 0
                       and x['b'] <= a['H'] + .5 and not x['corta'] for x in bt), bt)
                    ok(R, f'medidas_{pref}_texto_y_fondo_distintos', ve(a) and a['color'] != a['bg'], [a.get('color'), a.get('bg')])
    return R


# ================================================================ toca_pagar (6ak.3)
def m_nov(ids):
    def f(e):
        return pagos(e, [x for x in NOV if x[0] in ids])
    return f


def m_due(i, dia, ids):
    def f(e):
        deuda_de(e, i)['due'] = dia
        return pagos(e, [x for x in NOV if x[0] in ids])
    return f


TOCA = [   # (clave, reloj, mods, día, mes)
    ('2nov_el_5', R2N, lambda e: e, 5, 'nov'),
    ('21oct_el_5', R21O, lambda e: e, 5, 'oct'),
    ('2nov_el_15', R2N, m_nov({'d1'}), 15, 'nov'),
    ('2nov_el_22', R2N, m_due('d1', 22, {'d2', 'd3'}), 22, 'nov'),
    ('2nov_el_31_es_30', R2N, m_due('d1', 31, {'d2', 'd3'}), 30, 'nov'),
]


async def c_toca_pagar(b):
    R = {}
    for clave, r, mods, dia, mes in TOCA:
        for lang in ('es', 'en'):
            e = mods(await muestra(b, r))
            if r == R21O:
                ok(R, f'control_toca_{clave}_{lang}_sin_octubre', not any(p['date'].startswith('2026-10') for p in e['payments']), montaje_info(e))
            ctx, pg, errs = await abrir(b, 390, 844, e, 'light', lang, r)
            a = await aviso(pg)
            await ir_tab(pg, 'debts')
            deudas = await pg.evaluate("()=>document.getElementById('view').innerText")
            R[f'errores_toca_{clave}_{lang}'] = errs
            await ctx.close()
            esp = focus_esperado(lang, dia, mes)
            ok(R, f'toca_{clave}_{lang}', a['linea'] == esp, [a.get('linea'), esp])
            # «Solo cambia la tarjeta de Hoy»: Deudas sigue sin el mes
            con_mes = re.findall(r'(?i)toca pagar el \d+ de \w+|due on (?:%s) \d+' % '|'.join(MESES_EN), deudas)
            ok(R, f'control_toca_{clave}_{lang}_deudas_sin_mes', not con_mes, con_mes)
    return R


# ================================================================ correr
CASOS = [('varias', c_varias), ('una', c_una), ('entendido', c_entendido), ('excluidas', c_excluidas), ('donde_no', c_donde_no),
         ('escape', c_escape), ('tarjetas', c_tarjetas), ('medidas', c_medidas), ('toca_pagar', c_toca_pagar)]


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
                     'traza': [l.strip() for l in traceback.format_exc().splitlines() if 'v793' in l][-4:]}
            malos = resultado(R)
            ctl = [k for k in malos if es_control(k)]
            arr = [k for k in malos if not es_control(k)]
            R['_resultado'] = 'PASA' if not malos else 'FALLA: ' + ', '.join(malos[:40]) + (f' (y {len(malos) - 40} más)' if len(malos) > 40 else '')
            R['_controles'] = 'pasan' if not ctl else 'FALLAN: ' + ', '.join(ctl)
            R['_comprobaciones'] = sum(1 for k in R if k.startswith('ok_'))
            R['_nuevas_que_fallan'] = len(arr)
            R['_segundos'] = round(asyncio.get_event_loop().time() - t0, 1)
            salida = {k: v for k, v in R.items() if not (k.startswith('ok_') and v is True) and not (k.startswith('errores') and not v)}
            print(json.dumps({'caso': nombre, 'app': FUENTE, 'letra': LETRA, **salida}, ensure_ascii=False, default=str)); sys.stdout.flush()
            resumen[nombre] = {'nuevo': 'pasa' if not arr else 'falla', 'controles': 'pasan' if not ctl else 'fallan',
                               'errores_consola': 'errores de consola' in malos, 'excepcion': 'excepcion' in R}
            if malos:
                fallan.append(nombre)
        await b.close()
    print(json.dumps({'resumen': 'v793/ak.py (spec 6ak.2 y 6ak.3)', 'casos': resumen, 'fallan': fallan}, ensure_ascii=False)); sys.stdout.flush()
    assert not fallan, 'v793/ak.py falla: ' + ', '.join(fallan)


if __name__ == '__main__':
    asyncio.run(correr())
