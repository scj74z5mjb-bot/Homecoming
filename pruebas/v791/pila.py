"""v791/pila.py · prueba independiente de la v7.91 (spec «## 6ai, v7.91», 6ai.1 a 6ai.6): la pila de pagos de Hoy.

Regla 12: la escribió un agente que NO construyó la v7.91, desde el texto de 6ai. Del código solo se tomaron nombres para LLEGAR y LEER
(clases .pila, .pila-e, .pila-band, .pila-out; data-action pay, pay-confirm, pay-all, month, undo-pay; #mpPay, .sw-pay, #confirmYes; S, I18N,
WEBP y monthPayments() para leer). La regla de rotación (mes 0–11 % n) y la de cuotas por nombre están escritas aquí de nuevo, con una tabla
de casos a mano; el recorte se comprueba contra los dibujos ORIGINALES de Diseño (1200×896, rama claude/investigacion-finerd @ 904d35f9),
puestos con object-position como dice 6ai.5, píxel por píxel contra la captura de la banda: no se leen los números de recorte de la app.

Uso:  cd pruebas && CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python v791/pila.py ../app
      SOLO=bordes,anotar   corre esos casos.   SHOTS=carpeta   guarda las fotos de Hoy (320, 390, 440, día y noche, normal y compacta).
      PILA_ORIG=carpeta    la carpeta final de Diseño (dia/, noche/); sin eso se saca con git archive 904d35f9.
Cada caso imprime un JSON con ok_* (lo nuevo: fallan con la v7.90) y ok_control_* (pasan con las dos). Termina con assert.
"""
import asyncio, io, json, math, os, re, shutil, subprocess, sys, tempfile, traceback, unicodedata, atexit

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v790'))
from _v790 import (abrir, est, esperar, cerrar_recorrido, deuda, ok, resultado, es_control, async_playwright,  # noqa: E402
                   CHROME, SOLO, FUENTE, LETRA, BASE, KEY_POR_DEFECTO)
from PIL import Image  # noqa: E402

SHOTS = os.environ.get('SHOTS')
RELOJ = '2026-10-28T10:00:00-06:00'   # octubre: mes 9

# ---------------------------------------------------------------- lo que dice el spec, escrito a mano (6ai.3 y 6ai.5)
# v7.95 · spec 6aq: 27 dibujos, 9 por tipo (los 11 nuevos: t10, t11, t12, p7, p8, p9, c5, c6, c7, c8, c9); las cuotas sin nombre que mande rotan solo
# entre los dibujos sin aparato (SIN_APARATO), así que una «Lavadora» ya no sale con la tele, el refri ni la compu.
LISTA = {'card': ['t3', 't5', 't6', 't7', 't8', 't9b', 't10', 't11', 't12'],
         'loan': ['p2', 'p3', 'p4', 'j', 'k2', 'l2', 'p7', 'p8', 'p9'],
         'cuotas': ['cuotas', 'c2', 'c3', 'c4', 'c5', 'c6', 'c7', 'c8', 'c9']}
SIN_APARATO = ['cuotas', 'c5', 'c6', 'c7', 'c8', 'c9']
# recortes de /tmp/claude-0/pila27/all/recortes.json (v7.95 · spec 6aq: «los 11 nuevos usan el mismo de día y de noche»)
REC_DIA = {'t3': .78, 't5': .62, 't6': .60, 't7': .64, 't8': .66, 't9b': .80, 'p2': .70, 'p3': .75, 'p4': .72, 'j': .50, 'k2': .50,
           'l2': .52, 'cuotas': .60, 'c2': .62, 'c3': .52, 'c4': .75,
           'c5': .66, 'c6': .88, 'c7': .62, 'c8': .72, 'c9': .55, 't10': .68, 't11': .50, 't12': .55, 'p7': .30, 'p8': .72, 'p9': .38}
REC_NOCHE = dict(REC_DIA, t3=.56, t5=.45, t8=.30)   # «De noche cambian 3»


def esperado_mes(tipo, mes0):
    """6ai.4.1 con 9 por tipo (6aq): índice = mes % n, con el mes de 0 (enero) a 11. Para una sola deuda del tipo; las cuotas son sin nombre que mande
    (rotan entre SIN_APARATO, 6 dibujos)."""
    L = SIN_APARATO if tipo == 'cuotas' else LISTA[tipo]
    return L[mes0 % len(L)]


def cuota_por_nombre(nombre):
    """6ai.4.3, escrita desde el texto: minúsculas, sin tildes, palabras de letras y números, de izquierda a derecha, gana la primera."""
    s = unicodedata.normalize('NFD', nombre.lower())
    s = ''.join(c for c in s if not unicodedata.combining(c))
    for w in re.findall(r'[a-z0-9]+', s):
        if w == 'tele' or w == 'tv' or w.startswith('televis'):
            return 'c2'
        if w == 'refri' or w.startswith('refrigerad'):
            return 'c3'
        if w == 'compu' or w == 'laptop' or w.startswith('computador'):
            return 'c4'
    return None


# nombre → lo que tiene que salir en ENERO (el dibujo del mes de cuotas en enero es «cuotas», la cocina). Tabla a mano.
NOMBRES = [
    ('Tele', 'c2'), ('tv', 'c2'), ('TV Samsung', 'c2'), ('Televisor LG', 'c2'), ('Televisión', 'c2'), ('Televisora', 'c2'),
    ('tele-samsung', 'c2'), ('Tele y refri', 'c2'), ('Refri y tele', 'c3'), ('Refri', 'c3'), ('Refrí', 'c3'), ('Refrigeradora Mabe', 'c3'),
    ('refrigerador', 'c3'), ('Compu', 'c4'), ('LAPTOP HP', 'c4'), ('Computadora', 'c4'), ('computador nuevo', 'c4'), ('Compra de compu, tele', 'c4'),
    ('Ñandú tele', 'c2'), ('téle', 'c2'),
    ('Teléfono', 'cuotas'), ('Telecable', 'cuotas'), ('Refrigerio', 'cuotas'), ('Cómputo', 'cuotas'), ('Celular', 'cuotas'),
    ('Licuadora', 'cuotas'), ('Tele2', 'cuotas'), ('Mueble de sala', 'cuotas'), ('Retele', 'cuotas'), ('Computación', 'cuotas'),
]
XSS = '<img src=x onerror="window.__xss=1">tele<script>window.__xss=2</script>'

# ---------------------------------------------------------------- estados
def est_n(n, **k):
    """n pagos pendientes, uno por deuda, en orden de día de cobro. La primera es una tarjeta (la de menor saldo: le toca lo de más)."""
    base = [deuda('a', 'Tarjeta Uno', 'card', 50000, 10000, 3), deuda('b', 'Préstamo Dos', 'loan', 400000, 20000, 6),
            deuda('c', 'Mueble', 'cuotas', 90000, 15000, 9), deuda('d', 'Tarjeta Cuatro', 'card', 300000, 12000, 12),
            deuda('e', 'Préstamo Cinco', 'loan', 600000, 25000, 15)]
    e = est(**k)
    e['debts'] = base[:n]
    e['budget'] = sum(d['min'] for d in e['debts']) + 15000
    return e


def est_uno(tipo, nombre):
    e = est()
    e['debts'] = [deuda('x', nombre, tipo, 200000, 20000, 20)]
    e['budget'] = 20000
    return e


async def poner(pg, e, reloj=None):
    """Otro estado (y otro reloj) en la misma página: localStorage desde una página del mismo origen que no es la app, y abrir la app.
    El tema y el idioma siguen los de la página (abrir() los puso)."""
    e = dict(e)
    try:
        e['theme'], e['lang'] = await pg.evaluate("()=>[S.theme,S.lang]")
    except Exception:
        pass
    if reloj:
        await pg.clock.set_fixed_time(reloj)
    await pg.goto(BASE + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY_POR_DEFECTO, json.dumps(e, ensure_ascii=False)])
    await pg.goto(BASE + '/index.html')
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await esperar(pg, 400)
    await cerrar_recorrido(pg)


# ---------------------------------------------------------------- leer la pila
LEER = """()=>{const v=document.getElementById('view');const esCopia=c=>c.classList.contains('pila-out')||c.getAttribute('aria-hidden')==='true'||c.inert;
 const cs=[...v.querySelectorAll('.focus-card')];const c=cs.find(x=>!esCopia(x));if(!c)return {hay:false};
 const r=c.getBoundingClientRect(),g=getComputedStyle(c);const band=c.querySelector('.pila-band');const im=(band&&band.querySelector('img'))||c.querySelector('img');const src=im?(im.currentSrc||im.src):'';
 let id=null,tema=null;if(typeof WEBP!=='undefined')for(const k in WEBP){if(k.indexOf('pila_')!==0)continue;const w=WEBP[k];
   if(w&&w.day===src){id=k.slice(5);tema='day'}else if(w&&w.night===src){id=k.slice(5);tema='night'}}
 const br=band?band.getBoundingClientRect():null;
 const l=c.querySelector('.linea'),ttl=c.querySelector('.focus-title'),btn=c.querySelector('[data-action=pay]'),door=c.querySelector('[data-action=month]');
 const E=[...v.querySelectorAll('.pila-e')].filter(e=>{const s=getComputedStyle(e);return s.display!=='none'&&s.visibility!=='hidden'}).map(e=>{const q=e.getBoundingClientRect(),s=getComputedStyle(e);
   return {izq:+(q.left-r.left).toFixed(2),der:+(r.right-q.right).toFixed(2),asoma:+(q.bottom-r.bottom).toFixed(2),alto:q.height,ah:e.getAttribute('aria-hidden'),
     bg:s.backgroundColor,bc:s.borderTopColor,bw:s.borderTopWidth,fil:s.filter,z:s.zIndex}});
 const tabs=document.querySelector('.tabs')||document.getElementById('nav');const fr=c.querySelector('.fr-art');
 return {hay:true,copias:cs.length-1,nombre:l?l.innerText.split('\\n')[0].trim():'',titulo:ttl?ttl.innerText.trim():'',eyebrow:(c.querySelector('.eyebrow')||{}).textContent||'',
  big:(c.querySelector('.big')||{}).innerText||'',boton:btn?btn.innerText.trim():null,botonId:btn?btn.dataset.id:null,
  bot:btn?(b=>({top:b.top,bottom:b.bottom}))(btn.getBoundingClientRect()):null,tabsTop:tabs?tabs.getBoundingClientRect().top:null,
  puerta:door?door.innerText.replace(/\\s+/g,' ').replace('›','').trim():null,
  id,tema,imgs:c.querySelectorAll('img').length,srcCorto:src.slice(0,40),alt:im?im.getAttribute('alt'):null,
  banda:br?{x:br.left,y:br.top,w:br.width,h:br.height,ah:band.getAttribute('aria-hidden'),txt:band.textContent,title:band.getAttribute('title')||(im&&im.getAttribute('title')),
    lab:band.getAttribute('aria-label')||(im&&im.getAttribute('aria-label'))}:null,
  card:{x:r.left,y:r.top,w:r.width,h:r.height,cw:c.clientWidth,cl:c.clientLeft,bg:g.backgroundColor,bc:g.borderTopColor},
  ventana:fr?(q=>({h:q.height,w:q.width}))(fr.getBoundingClientRect()):null,bordes:E,
  sw:Math.max(document.documentElement.scrollWidth,document.body.scrollWidth),iw:innerWidth,compacta:document.body.classList.contains('compacta'),
  mp:monthPayments().map(x=>[x.d.id,!!x.paid])}}"""


async def leer(pg):
    return await pg.evaluate(LEER)


# muestrea la pila en cada cuadro durante `dur` ms (la copia que sale, la pila de debajo, el desborde, las llamadas a startViewTransition)
MUESTREO = """(dur)=>{window.__m=[];window.__vt=0;if(document.startViewTransition&&!document.__vtw){const o=document.startViewTransition.bind(document);
  document.startViewTransition=function(f){window.__vt++;return o(f)};document.__vtw=1;}
 const t0=performance.now(),PAG=[I18N.es.yv_row_paid,I18N.en.yv_row_paid];
 const f=()=>{const v=document.getElementById('view');const cs=[...v.querySelectorAll('.focus-card')];
  const cl=cs.filter(c=>c.classList.contains('pila-out')||c.getAttribute('aria-hidden')==='true'||c.inert);const re=cs.filter(c=>!cl.includes(c));
  const tf=[...v.querySelectorAll('.focus-card,.focus-card *,.pila,.pila *')].filter(x=>!cl.some(c=>c===x||c.contains(x))).some(x=>getComputedStyle(x).transform!=='none');
  const an=document.getAnimations().filter(a=>a.effect&&a.effect.target&&v.contains(a.effect.target)).length;
  const s={t:Math.round(performance.now()-t0),nc:cl.length,real:re.map(c=>{const l=c.querySelector('.linea');return l?l.innerText.split('\\n')[0].trim():(c.querySelector('.focus-title')||{}).innerText||''}),
   sw:Math.max(document.documentElement.scrollWidth,document.body.scrollWidth),iw:innerWidth,sx:scrollX,tfReal:tf,anim:an,hoja:document.getElementById('sheet').classList.contains('open')};
  if(cl.length){const c=cl[0],g=getComputedStyle(c),q=c.getBoundingClientRect();s.tf=g.transform;s.op=+g.opacity;s.sh=g.boxShadow;s.ids=(c.id?1:0)+c.querySelectorAll('[id]').length;
   s.da=c.querySelectorAll('[data-action]').length+(c.hasAttribute('data-action')?1:0);s.inert=!!c.inert;s.ah=c.getAttribute('aria-hidden');s.live=!!c.closest('[aria-live]');
   s.pill=[...c.querySelectorAll('*')].filter(x=>!x.children.length).map(x=>x.textContent.trim()).filter(x=>PAG.includes(x));
   s.nom=(c.querySelector('.linea')||{}).innerText||'';s.l=q.left;s.r=q.right;
   const ids=[...document.querySelectorAll('[id]')].map(x=>x.id);s.dup=ids.length-new Set(ids).size;}
  window.__m.push(s);if(performance.now()-t0<dur)requestAnimationFrame(f);};requestAnimationFrame(f);}"""


async def muestrear(pg, dur=2400):
    await pg.evaluate(MUESTREO, dur)


async def muestras(pg, dur=2400):
    await pg.wait_for_function("(d)=>window.__m&&window.__m.length&&window.__m[window.__m.length-1].t>=d", arg=dur, timeout=dur + 8000)
    return await pg.evaluate("()=>({m:window.__m,vt:window.__vt})")


def angulo_tx(tf):
    """'matrix(a, b, c, d, e, f)' → (grados, tx). El giro positivo de CSS es el sentido del reloj."""
    m = re.match(r'matrix\(([^)]*)\)', tf or '')
    if not m:
        return 0.0, 0.0
    a, b, c, d, e, f = [float(x) for x in m.group(1).split(',')]
    return math.degrees(math.atan2(b, a)), e


def resumen_copia(M):
    """Lo que hizo la copia que sale, de las muestras."""
    con = [s for s in M if s['nc']]
    if not con:
        return {'vista': False}
    ang = [angulo_tx(s.get('tf'))[0] for s in con]
    tx = [angulo_tx(s.get('tf'))[1] for s in con]
    return {'vista': True, 'desde': con[0]['t'], 'hasta': con[-1]['t'], 'dura': con[-1]['t'] - con[0]['t'], 'ang_max': round(max(ang), 2),
            'ang_min': round(min(ang), 2), 'tx_max': round(max(tx), 1), 'tx_min': round(min(tx), 1), 'tx_ultimo': round(tx[-1], 1),
            'ids': max(s['ids'] for s in con), 'da': max(s['da'] for s in con), 'inerte': all(s['inert'] for s in con),
            'aria': all(s['ah'] == 'true' for s in con), 'live': any(s['live'] for s in con), 'pill': sorted({p for s in con for p in s['pill']}),
            'sombra': all(s['sh'] and s['sh'] != 'none' for s in con), 'dup': max(s['dup'] for s in con), 'nom_copia': con[0]['nom'][:40],
            'debajo': con[0]['real'], 'n_max': max(s['nc'] for s in con)}


def desborde(M):
    return [s['t'] for s in M if s['sw'] > s['iw'] + 0.5 or s['sx'] != 0]


async def pagar_tarjeta(pg, monto=None):
    """«Ya pagué» de la tarjeta grande de Hoy (en la v7.90 no hay .pila: se usa la tarjeta) y la hoja del pago. Devuelve si la hoja abrió."""
    await pg.click('#view .focus-card [data-action=pay]'); await esperar(pg, 650)
    if monto is not None:
        await pg.fill('#pTotal', str(monto))
    return await pg.locator('[data-action=pay-confirm]').count() > 0


async def guardar_pago(pg):
    await pg.click('[data-action=pay-confirm]')


async def foto(pg, nombre):
    if SHOTS:
        os.makedirs(SHOTS, exist_ok=True)
        await pg.screenshot(path=os.path.join(SHOTS, nombre + '.png'))


async def ir(pg, tab):
    await pg.click(f'.tabs [data-tab={tab}]'); await esperar(pg, 600)


async def cerrar_hojas(pg):
    for _ in range(5):
        if not await pg.evaluate("document.getElementById('sheet').classList.contains('open')"):
            return
        await pg.keyboard.press('Escape'); await esperar(pg, 500)


def bordes_bien(R, k, L, esperado, oscuro):
    """6ai.1.2: el 1.º 12 px adentro y asoma 9; el 2.º 24 y 18; fondo y borde de la tarjeta; brillo 97/94 % (día) y 88/78 % (noche)."""
    E = sorted(L['bordes'], key=lambda e: e['izq'])
    ok(R, f'{k}_cuantos', len(E) == esperado, len(E))
    ok(R, f'{k}_aria_hidden', all(e['ah'] == 'true' for e in E), [e['ah'] for e in E])
    geo = [(12, 9), (24, 18)]
    fil = [('0.88', '0.78') if oscuro else ('0.97', '0.94')][0]
    for i, e in enumerate(E[:2]):
        gi, ga = geo[i]
        ok(R, f'{k}_borde{i + 1}_adentro', abs(e['izq'] - gi) < .6 and abs(e['der'] - gi) < .6, [e['izq'], e['der']])
        ok(R, f'{k}_borde{i + 1}_asoma', abs(e['asoma'] - ga) < .6, e['asoma'])
        ok(R, f'{k}_borde{i + 1}_fondo_y_borde', e['bg'] == L['card']['bg'] and e['bc'] == L['card']['bc'], [e['bg'], L['card']['bg'], e['bc'], L['card']['bc']])
        ok(R, f'{k}_borde{i + 1}_brillo', re.fullmatch(r'brightness\(' + re.escape(fil[i]) + r'\)', e['fil'] or '') is not None, e['fil'])


# ---------------------------------------------------------------- casos
async def c_bordes(b):
    """Bordes con 1, 2, 3 y 5 pendientes y con todo pagado: 0, 1, 2, 2, 0; aria-hidden; geometría y color; de noche el brillo de noche."""
    R = {}
    ctx, pg, errs = await abrir(b, 440, 956, est_n(1))
    for n, quiero in ((1, 0), (2, 1), (3, 2), (5, 2)):
        await poner(pg, est_n(n))
        L = await leer(pg)
        R[f'info_{n}'] = {'bordes': L['bordes'], 'nombre': L['nombre'], 'puerta': L['puerta']}
        bordes_bien(R, f'pend{n}', L, quiero, False)
        es = await pg.evaluate("()=>I18N.es")
        ok(R, f'control_pend{n}_tarjeta', L['nombre'] == 'Tarjeta Uno' and L['boton'] == es['paid_btn'] and L['eyebrow'].strip() == es['eb_next'], [L['nombre'], L['boton']])
        if n > 1:
            ok(R, f'control_pend{n}_puerta', L['puerta'] == es['focus_list'].replace('{n}', str(n)).replace('›', '').strip(), L['puerta'])
    # de noche, con 3
    await ctx.close()
    ctx, pg, errs2 = await abrir(b, 390, 844, est_n(3), tema='dark')
    L = await leer(pg)
    bordes_bien(R, 'noche3', L, 2, True)
    # todo pagado: con 2 pendientes, se pagan las dos desde la tarjeta (reducir movimiento)
    await ctx.close()
    ctx, pg, errs3 = await abrir(b, 440, 956, est_n(2))
    for _ in range(2):
        await pagar_tarjeta(pg); await guardar_pago(pg); await esperar(pg, 900); await cerrar_hojas(pg)
    L = await leer(pg)
    es = await pg.evaluate("()=>I18N.es")
    R['info_todo'] = {k: L.get(k) for k in ('titulo', 'bordes', 'ventana', 'imgs', 'mp')}
    ok(R, 'control_todo_pagado_titulo', L['titulo'] == es['focus_done_t'], L['titulo'])
    # spec 6bq.5b 6 (M5-1, Wilmer 11 nov 06:31:55Z): «Tu próximo pago» sin dibujo. Antes aquí se pedía la ventana (.fr-art) de más de 20 × 100; ahora, que no se vea.
    ok(R, 'todo_pagado_sin_ventana', not L['ventana'] or (L['ventana']['h'] == 0 and L['ventana']['w'] == 0), L['ventana'])
    ok(R, 'todo_pagado_sin_bordes', L['bordes'] == [] and L['banda'] is None, [L['bordes'], L['banda']])
    ok(R, 'todo_pagado_sin_dibujo', L['imgs'] == 0 or L['id'] is None, L['srcCorto'])
    await ctx.close()
    R['errores'] = errs + errs2 + errs3
    return R


async def anotar(b, lang='es', W=440, H=956, tema='light'):
    """Paga desde la tarjeta con movimiento: devuelve (R, ctx, pg, errs) con la página después del pago."""
    R = {}
    e = est_n(3, lang=lang)
    ctx, pg, errs = await abrir(b, W, H, e, tema=tema, lang=lang)
    await pg.emulate_media(reduced_motion='no-preference')
    antes = await leer(pg)
    R['info_antes'] = {k: antes.get(k) for k in ('nombre', 'id', 'tema', 'bordes')}
    ok(R, 'antes_dibujo_tarjeta_octubre', antes['id'] == esperado_mes('card', 9), antes['id'])
    abrio = await pagar_tarjeta(pg)
    ok(R, 'control_ya_pague_abre_la_hoja', abrio)
    tocar = await leer(pg)
    await muestrear(pg, 500)
    m0 = (await muestras(pg, 500))['m']
    ok(R, 'no_se_mueve_al_tocar', all(s['nc'] == 0 for s in m0) and tocar['copias'] == 0 and tocar['nombre'] == antes['nombre'] and len(tocar['bordes']) == len(antes['bordes']),
       [tocar['copias'], tocar['nombre']])
    await muestrear(pg, 2400)
    await guardar_pago(pg)
    D = await muestras(pg, 2400)
    M, vt = D['m'], D['vt']
    cp = resumen_copia(M)
    R['info_copia'] = cp
    R['info_vt'] = vt
    I = await pg.evaluate("(l)=>I18N[l].yv_row_paid", lang)
    ok(R, 'copia_sale', cp['vista'], 'no apareció ninguna copia de la tarjeta')
    if cp['vista']:
        ok(R, 'copia_es_la_pagada', 'Tarjeta Uno' in cp['nom_copia'], cp['nom_copia'])
        ok(R, 'copia_sin_ids', cp['ids'] == 0 and cp['dup'] == 0, [cp['ids'], cp['dup']])
        ok(R, 'copia_quieta', cp['inerte'] and cp['da'] == 0, [cp['inerte'], cp['da']])
        ok(R, 'copia_aria_hidden', cp['aria'] and not cp['live'], [cp['aria'], cp['live']])
        ok(R, 'copia_dice_pagado', cp['pill'] == [I] and I == {'es': 'Pagado ✓', 'en': 'Paid ✓'}[lang], [cp['pill'], I])
        ok(R, 'copia_a_la_derecha', cp['tx_max'] > W * .5 and cp['tx_min'] >= -0.5, [cp['tx_min'], cp['tx_max']])
        ok(R, 'copia_gira_mas_5', 4.5 <= cp['ang_max'] <= 5.5 and cp['ang_min'] >= -0.01, [cp['ang_min'], cp['ang_max']])
        ok(R, 'copia_con_sombra', cp['sombra'])
        ok(R, 'copia_menos_de_un_segundo', cp['dura'] < 1000, cp['dura'])
        ok(R, 'copia_una_sola', cp['n_max'] == 1, cp['n_max'])
        ok(R, 'pila_nueva_ya_debajo', cp['debajo'] == ['Préstamo Dos'], cp['debajo'])
        ok(R, 'copia_cuando_la_hoja_se_cerro', all(not s['hoja'] for s in M if s['nc']), [s['t'] for s in M if s['nc'] and s['hoja']][:5])
    ok(R, 'sin_fundido_de_transition', vt == 0, vt)
    ok(R, 'sin_desborde_durante', not desborde(M), desborde(M)[:5])
    await esperar(pg, 400)
    des = await leer(pg)
    R['info_despues'] = {k: des.get(k) for k in ('nombre', 'id', 'tema', 'bordes', 'copias')}
    ok(R, 'control_arriba_la_siguiente', des['nombre'] == 'Préstamo Dos', des['nombre'])
    ok(R, 'siguiente_con_su_dibujo', des['id'] == esperado_mes('loan', 9) and des['tema'] == ('night' if tema == 'dark' else 'day'), [des['id'], des['tema']])
    ok(R, 'un_borde_menos', len(des['bordes']) == 1 and len(antes['bordes']) == 2, [len(antes['bordes']), len(des['bordes'])])
    ok(R, 'no_queda_la_copia', des['copias'] == 0 and await pg.locator('#view .pila-out').count() == 0)
    return R, ctx, pg, errs


async def c_anotar(b):
    R, ctx, pg, errs = await anotar(b)
    # 6ai.2.5: Deshacer devuelve la tarjeta arriba, sin animación, y su borde
    await ir(pg, 'progress')
    await muestrear(pg, 3000)
    # desde la v7.111 (spec 6cb.2 y 6bj.2) el botón está al final de la hoja «Historial de pagos»
    await pg.click('#view [data-action=pays]'); await esperar(pg, 600)
    await pg.click('#sheetBody [data-action=undo-pay]'); await esperar(pg, 500)
    await pg.click('#confirmYes'); await esperar(pg, 700)
    await ir(pg, 'today')
    M = (await muestras(pg, 3000))['m']
    L = await leer(pg)
    R['info_deshacer'] = {k: L.get(k) for k in ('nombre', 'id', 'bordes')}
    ok(R, 'control_deshacer_vuelve_arriba', L['nombre'] == 'Tarjeta Uno', L['nombre'])
    ok(R, 'deshacer_con_su_dibujo', L['id'] == esperado_mes('card', 9), L['id'])
    ok(R, 'deshacer_vuelve_el_borde', len(L['bordes']) == 2, len(L['bordes']))
    ok(R, 'deshacer_sin_animacion', all(s['nc'] == 0 for s in M), [s['t'] for s in M if s['nc']][:5])
    await ctx.close()
    R['errores'] = errs
    return R


async def c_anotar_en(b):
    R, ctx, pg, errs = await anotar(b, lang='en')
    await ctx.close()
    R['errores'] = errs
    return R


async def c_pagaste_todo(b):
    """6ai.2.1: también si en medio salió «¿Pagaste todo?»: la pila se mueve cuando el pago queda anotado y la hoja se cierra."""
    R = {}
    ctx, pg, errs = await abrir(b, 440, 956, est_n(3))
    await pg.emulate_media(reduced_motion='no-preference')
    await pagar_tarjeta(pg, 10000)   # la parte de «Tarjeta Uno» es ₡25,000 (mínimo + lo de más): ₡10,000 llega al mínimo y no a la parte
    await guardar_pago(pg); await esperar(pg, 800)
    es = await pg.evaluate("()=>I18N.es")
    hay = await pg.locator('[data-action=pay-all][data-v="1"]').count()
    ok(R, 'control_sale_pagaste_todo', hay > 0 and es['pa_q'].split('{')[0].strip() in (await pg.inner_text('#sheet')))
    m0 = await leer(pg)
    ok(R, 'no_se_mueve_con_la_pregunta', m0['copias'] == 0 and m0['nombre'] == 'Tarjeta Uno', [m0['copias'], m0['nombre']])
    await muestrear(pg, 2400)
    if hay:
        await pg.click('[data-action=pay-all][data-v="1"]')
    D = await muestras(pg, 2400)
    cp = resumen_copia(D['m'])
    R['info_copia'] = cp
    ok(R, 'copia_sale', cp['vista'])
    if cp['vista']:
        ok(R, 'copia_a_la_derecha_y_gira', cp['tx_max'] > 200 and 4.5 <= cp['ang_max'] <= 5.5, [cp['tx_max'], cp['ang_max']])
        ok(R, 'copia_cuando_la_hoja_se_cerro', all(not s['hoja'] for s in D['m'] if s['nc']))
    ok(R, 'sin_fundido_de_transition', D['vt'] == 0, D['vt'])
    await esperar(pg, 300)
    L = await leer(pg)
    ok(R, 'control_arriba_la_siguiente', L['nombre'] == 'Préstamo Dos', L['nombre'])
    ok(R, 'siguiente_con_su_dibujo_y_un_borde', L['id'] == esperado_mes('loan', 9) and len(L['bordes']) == 1, [L['id'], len(L['bordes'])])
    await ctx.close()
    R['errores'] = errs
    return R


async def c_reducir(b):
    """6ai.2.4: con «reducir movimiento» la siguiente aparece sin animación: ni copia, ni transform, ni transición."""
    R = {}
    ctx, pg, errs = await abrir(b, 440, 956, est_n(3))   # abrir() ya pone reduced_motion='reduce'
    rm = await pg.evaluate("matchMedia('(prefers-reduced-motion:reduce)').matches")
    ok(R, 'control_reducir_puesto', rm)
    await pagar_tarjeta(pg)
    await muestrear(pg, 2000)
    await guardar_pago(pg)
    D = await muestras(pg, 2000)
    M = D['m']
    R['info'] = {'copias': sum(s['nc'] for s in M), 'tf': [s['t'] for s in M if s['tfReal']][:5], 'anim': max(s['anim'] for s in M), 'vt': D['vt']}
    ok(R, 'control_sin_copia', all(s['nc'] == 0 for s in M))
    ok(R, 'sin_transform', not any(s['tfReal'] for s in M), [s['t'] for s in M if s['tfReal']][:5])
    ok(R, 'sin_animaciones_en_la_pila', max(s['anim'] for s in M) == 0, max(s['anim'] for s in M))
    ok(R, 'sin_view_transition', D['vt'] == 0, D['vt'])
    L = await leer(pg)
    ok(R, 'control_arriba_la_siguiente', L['nombre'] == 'Préstamo Dos', L['nombre'])
    ok(R, 'siguiente_con_su_dibujo_y_un_borde', L['id'] == esperado_mes('loan', 9) and len(L['bordes']) == 1, [L['id'], len(L['bordes'])])
    await ctx.close()
    R['errores'] = errs
    return R


async def c_otros_lados(b):
    """6ai.2.3: desde la lista del mes o desde Deudas la pila se redibuja como hoy (sin la copia que sale), aunque antes se haya tocado
    «Ya pagué» en la tarjeta y cerrado la hoja sin pagar."""
    R = {}
    ctx, pg, errs = await abrir(b, 440, 956, est_n(3))
    await pg.emulate_media(reduced_motion='no-preference')
    # 1) tocar «Ya pagué» en la tarjeta y cerrar sin pagar; después pagar desde la lista del mes
    await pagar_tarjeta(pg); await cerrar_hojas(pg); await esperar(pg, 400)
    await pg.click('#view [data-action=month]'); await esperar(pg, 700)
    await muestrear(pg, 5000)
    ok(R, 'control_lista_tiene_ya_pague', await pg.locator('#mpPay').count() == 1)
    await pg.click('#mpPay'); await esperar(pg, 700)
    await guardar_pago(pg); await esperar(pg, 1500)
    await cerrar_hojas(pg)
    M = (await muestras(pg, 5000))['m']
    ok(R, 'lista_sin_copia', all(s['nc'] == 0 for s in M), [s['t'] for s in M if s['nc']][:5])
    L = await leer(pg)
    R['info_lista'] = {k: L.get(k) for k in ('nombre', 'id', 'bordes', 'mp')}
    ok(R, 'control_lista_arriba_la_siguiente', L['nombre'] == 'Préstamo Dos', L['nombre'])
    ok(R, 'lista_siguiente_con_su_dibujo_y_un_borde', L['id'] == esperado_mes('loan', 9) and len(L['bordes']) == 1, [L['id'], len(L['bordes'])])
    # 2) desde Deudas (el «Ya pagué» de la fila; se toca con click() porque se descubre deslizando)
    await ir(pg, 'debts')
    if not await pg.locator('#dList').count():
        if await pg.locator('#view [data-action=dmode]').count():
            await pg.click('#view [data-action=dmode]'); await esperar(pg, 500)
    hay = await pg.locator('.sw-pay[data-id="b"]').count()
    ok(R, 'control_deudas_tiene_ya_pague', hay > 0)
    await muestrear(pg, 5000)
    if hay:
        await pg.evaluate("document.querySelector('.sw-pay[data-id=\"b\"]').click()"); await esperar(pg, 700)
        await guardar_pago(pg); await esperar(pg, 1200)
    await cerrar_hojas(pg)
    await ir(pg, 'today')
    M = (await muestras(pg, 5000))['m']
    ok(R, 'deudas_sin_copia', all(s['nc'] == 0 for s in M), [s['t'] for s in M if s['nc']][:5])
    L = await leer(pg)
    R['info_deudas'] = {k: L.get(k) for k in ('nombre', 'id', 'bordes', 'mp')}
    ok(R, 'control_deudas_arriba_la_siguiente', L['nombre'] == 'Mueble', L['nombre'])
    ok(R, 'deudas_siguiente_con_su_dibujo_sin_bordes', L['id'] == esperado_mes('cuotas', 9) and len(L['bordes']) == 0, [L['id'], len(L['bordes'])])
    await ctx.close()
    R['errores'] = errs
    return R


MESES = [(1, 'enero'), (2, 'febrero'), (7, 'julio'), (10, 'octubre'), (12, 'diciembre')]


async def c_rotacion(b):
    """6ai.4.1 y 2: índice = mes % n, mes de 0 a 11; todo el mes el mismo; el día 1 cambia; con la hora del teléfono; recargar no cambia."""
    R = {}
    ctx, pg, errs = await abrir(b, 440, 956, est_uno('card', 'Banco'))
    nombres = {'card': 'Banco Nacional', 'loan': 'Banco Popular', 'cuotas': 'Compra'}
    for tipo in ('card', 'loan', 'cuotas'):
        for mes, nom in MESES:
            await poner(pg, est_uno(tipo, nombres[tipo]), f'2026-{mes:02d}-15T10:00:00-06:00' if mes > 2 else f'2027-{mes:02d}-15T10:00:00-06:00')
            L = await leer(pg)
            q = esperado_mes(tipo, mes - 1)
            ok(R, f'{tipo}_{nom}', L['id'] == q, {'sale': L['id'], 'quiero': q, 'si_fuera_1_a_12': LISTA[tipo][mes % len(LISTA[tipo])]})
    # el mismo todo el mes, con la hora de Costa Rica: 1 oct 00:30, recargar, 31 oct 23:30 (ya 1 nov en UTC) → octubre; 1 nov 00:30 → noviembre
    seq = []
    for reloj in ('2026-10-01T00:30:00-06:00', None, '2026-10-31T23:30:00-06:00', '2026-11-01T00:30:00-06:00'):
        if reloj:
            await pg.clock.set_fixed_time(reloj)
        if not seq:
            await poner(pg, est_uno('card', 'Banco Nacional'))
        else:
            await pg.reload(); await pg.wait_for_function("()=>document.getElementById('view').children.length>0"); await esperar(pg, 400); await cerrar_recorrido(pg)
        seq.append((await leer(pg))['id'])
    R['info_seq'] = seq
    ok(R, 'octubre_todo_el_mes_y_al_recargar', seq[:3] == ['t3'] * 3, seq)      # v7.95 (6aq): con 9, octubre (mes 9) vuelve al primero
    ok(R, 'el_dia_1_cambia', seq[3] == esperado_mes('card', 10) == 't5', seq)
    # 6am.1 (reemplaza 6ai.4.2): dos deudas del mismo tipo, dibujos distintos: índice = (mes + puesto) % n; en octubre (mes 9) con n = 9 (6aq) la 1.ª tarjeta t3 y la 2.ª t5
    e = est(); e['debts'] = [deuda('a', 'Tarjeta BCR', 'card', 50000, 10000, 3), deuda('b', 'Tarjeta BAC', 'card', 300000, 12000, 8)]; e['budget'] = 30000
    await poner(pg, e, RELOJ)
    a = await leer(pg)
    await pagar_tarjeta(pg); await guardar_pago(pg); await esperar(pg, 900); await cerrar_hojas(pg)
    bb = await leer(pg)
    ok(R, 'control_dos_tarjetas_pasa_a_la_segunda', a['nombre'] == 'Tarjeta BCR' and bb['nombre'] == 'Tarjeta BAC', [a['nombre'], bb['nombre']])
    ok(R, 'dos_tarjetas_dibujos_distintos', a['id'] == 't3' and bb['id'] == 't5' and a['id'] != bb['id'], [a['id'], bb['id']])
    await ctx.close()
    R['errores'] = errs
    return R


async def c_nombres(b):
    """6ai.4.3 y 4: cuotas por nombre (tabla a mano, en enero), tarjeta y préstamo no miran el nombre, un nombre con HTML no se ejecuta."""
    R = {}
    ctx, pg, errs = await abrir(b, 440, 956, est_uno('cuotas', 'Compra'), reloj='2027-01-15T10:00:00-06:00')
    malos_tabla = [(n, q, cuota_por_nombre(n)) for n, q in NOMBRES if (cuota_por_nombre(n) or 'cuotas') != q]
    ok(R, 'control_tabla_y_regla_de_la_prueba_coinciden', not malos_tabla, malos_tabla)
    sale = {}
    for n, q in NOMBRES:
        await poner(pg, est_uno('cuotas', n))
        L = await leer(pg)
        sale[n] = L['id']
        ok(R, 'cuotas_' + re.sub(r'\W+', '_', unicodedata.normalize('NFD', n).encode('ascii', 'ignore').decode().lower()).strip('_'), L['id'] == q,
           {'nombre': n, 'sale': L['id'], 'quiero': q})
    R['info_sale'] = sale
    for tipo, n, mes, q in (('card', 'Tele refri compu', 1, 't3'), ('loan', 'Compu laptop', 1, 'p2'), ('card', 'Refri', 2, 't5'), ('loan', 'Tele', 2, 'p3')):
        await poner(pg, est_uno(tipo, n), f'2027-{mes:02d}-15T10:00:00-06:00')
        L = await leer(pg)
        ok(R, f'{tipo}_no_mira_el_nombre_{re.sub(r"[^a-z]+", "_", n.lower())}', L['id'] == q, {'sale': L['id'], 'quiero': q})
    # HTML en el nombre: no se ejecuta, en la tarjeta se lee tal cual, y no sale en la banda (ni texto, ni alt, ni title, ni aria-label)
    await poner(pg, est_uno('cuotas', XSS), '2027-01-15T10:00:00-06:00')
    await esperar(pg, 400)
    L = await leer(pg)
    x = await pg.evaluate("""()=>{const v=document.getElementById('view');const b=v.querySelector('.pila-band');
      return {xss:window.__xss===undefined?null:window.__xss,imgx:document.querySelectorAll('img[src="x"]').length,scripts:v.querySelectorAll('script').length,
       banda:b?b.outerHTML.replace(/data:[^"]*/g,'DATA'):null,guardado:S.debts[0].name}}""")
    R['info_xss'] = {'id': L['id'], 'nombre': L['nombre'][:80], 'banda': (x['banda'] or '')[:300]}
    ok(R, 'control_html_no_se_ejecuta', x['xss'] is None and x['imgx'] == 0 and x['scripts'] == 0, x)
    # la app puede acortar el nombre al cargarlo (lo guardado); lo que se ve es lo guardado, letra por letra
    ok(R, 'control_html_se_lee_tal_cual', L['nombre'] == x['guardado'] and x['guardado'].startswith('<img src=x onerror='), [L['nombre'][:80], x['guardado'][:80]])
    ok(R, 'html_elige_por_las_palabras', L['id'] == 'c2', L['id'])
    bh = x['banda'] or ''
    ok(R, 'html_el_nombre_no_sale_en_la_banda', bool(bh) and not re.search(r'tele|onerror|script|img src="x"', bh.replace('DATA', ''), re.I)
       and L['banda']['txt'] == '' and L['alt'] == '' and not L['banda']['title'] and not L['banda']['lab'], bh[:200])
    await ctx.close()
    R['errores'] = errs
    return R


# ---------------------------------------------------------------- el recorte, contra los dibujos originales
_ORIG = {}


def originales():
    if 'p' in _ORIG:
        return _ORIG['p']
    p = os.environ.get('PILA_ORIG')
    if p:
        _ORIG['p'] = p if os.path.isdir(os.path.join(p, 'dia')) else None
        return _ORIG['p']
    # v7.95 · spec 6aq: /tmp/claude-0/pila27/all ya trae los 27; si no, los 16 de 904d35f9 y los 11 de 59e1f731 juntos en una carpeta
    p27 = '/tmp/claude-0/pila27/all'
    if os.path.isdir(os.path.join(p27, 'dia')) and len(os.listdir(os.path.join(p27, 'dia'))) == 27:
        _ORIG['p'] = p27
        return p27
    repo = os.path.abspath(os.path.join(AQUI, '..', '..'))
    tmp = tempfile.mkdtemp(prefix='v791-orig-'); atexit.register(shutil.rmtree, tmp, True)
    try:
        for t in ('dia', 'noche'):
            os.makedirs(os.path.join(tmp, t), exist_ok=True)
        for commit, ruta in (('904d35f9', 'docs/investigacion/2026-11-01/pila-e-icono/final'), ('59e1f731', 'docs/investigacion/2026-11-03/pila-mas/final')):
            a = subprocess.run(['git', '-C', repo, 'archive', commit, ruta], capture_output=True, check=True).stdout
            sub = tempfile.mkdtemp(dir=tmp)
            subprocess.run(['tar', '-x', '-C', sub], input=a, check=True)
            for t in ('dia', 'noche'):
                d = os.path.join(sub, ruta, t)
                for fn in os.listdir(d):
                    shutil.copy(os.path.join(d, fn), os.path.join(tmp, t, fn))
        _ORIG['p'] = tmp if len(os.listdir(os.path.join(tmp, 'dia'))) == 27 else None
    except Exception:
        _ORIG['p'] = None
    return _ORIG['p']


def diferencia(shot_png, orig_path, banda, p):
    """Media de |captura − original con object-position p| en la parte de arriba de la banda (hasta 48 %: abajo se funde), sin las esquinas
    redondeadas. Escala 0–255 por canal."""
    sh = Image.open(io.BytesIO(shot_png)).convert('RGB'); w, h = sh.size
    O = Image.open(orig_path).convert('RGB'); OW, OH = O.size
    W, Hb = banda['w'], banda['h']
    Hf = W * OH / OW
    y0 = p * (Hf - Hb)
    k = OW / W
    ref = O.resize((w, h), Image.LANCZOS, box=(0, y0 * k, OW, (y0 + Hb) * k))
    y1, y2, x1, x2 = int(h * .03), int(h * .48), int(w * .1), int(w * .9)
    a = sh.crop((x1, y1, x2, y2)).tobytes(); r = ref.crop((x1, y1, x2, y2)).tobytes()
    return round(sum(abs(i - j) for i, j in zip(a, r)) / len(a), 2)


def fondo_abajo(shot_png):
    sh = Image.open(io.BytesIO(shot_png)).convert('RGB'); w, h = sh.size
    px = [sh.getpixel((x, h - 2)) for x in range(int(w * .1), int(w * .9), 3)]
    return tuple(round(sum(c[i] for c in px) / len(px)) for i in range(3))


def rgb(s):
    return tuple(int(float(x)) for x in re.findall(r'[\d.]+', s)[:3])


def como_ver(id_):
    """Cómo hacer que la tarjeta de arriba lleve ese dibujo: (tipo, nombre, mes 1–12)."""
    for tipo in ('card', 'loan'):
        if id_ in LISTA[tipo]:
            return tipo, 'Banco Nacional', LISTA[tipo].index(id_) + 1
    if id_ in SIN_APARATO:      # v7.95 (6aq): «Compra» no lo manda ningún nombre; el mes lo elige entre los 6 sin aparato
        return 'cuotas', 'Compra', SIN_APARATO.index(id_) + 1
    return 'cuotas', {'c2': 'Tele', 'c3': 'Refri', 'c4': 'Compu'}[id_], 1


async def banda_y_dif(pg, id_, tema, orig):
    L = await leer(pg)
    bnd = L['banda']
    if not bnd:
        return L, None, None
    png = await pg.screenshot(clip={'x': bnd['x'], 'y': bnd['y'], 'width': bnd['w'], 'height': bnd['h']})
    carpeta = 'noche' if tema == 'night' else 'dia'
    p = (REC_NOCHE if tema == 'night' else REC_DIA)[id_]
    otro = (REC_DIA if tema == 'night' else REC_NOCHE)[id_]
    if otro == p:
        otro = p - .2 if p >= .5 else p + .2
    f = os.path.join(orig, carpeta, id_ + '.webp')
    # el recorte que mejor calza: se prueba el del spec, ±0,10 en pasos de 0,01 (≈ 1,8 px a 440) y el del otro tema
    prueba = sorted({round(p + k / 100, 2) for k in range(-10, 11) if 0 <= p + k / 100 <= 1} | {otro})
    difs = {q: diferencia(png, f, bnd, q) for q in prueba}
    mejor = min(difs, key=difs.get)
    return L, {'dif': difs[round(p, 2)], 'mejor_recorte': mejor, 'dif_mejor': difs[mejor], 'spec': p, 'otro': otro, 'dif_otro': difs[otro]}, png


def recorte_bien(d):
    """El recorte que mejor calza con la captura es el del spec (a 0,01), y calza bien (media < 20/255; con el otro tema da más del doble).
    v7.95 · spec 6aq: el tope pasó de 15 a 20 solo por p9 (techo nuevo, mucho detalle fino: 16,4 en el recorte exacto, que sigue siendo el mejor; con el otro 63,8). Los 26 demás dan menos de 15."""
    return d is not None and abs(d['mejor_recorte'] - d['spec']) <= 0.0101 and d['dif'] < 20 and d['dif'] * 2 < d['dif_otro']


async def c_recorte(b):
    """6ai.3.3, 6ai.3.4 y 6ai.5: de día el dibujo de día, de noche el de noche (otra imagen); t3, t5 y t8 con su recorte de noche, los otros
    13 con el de día; banda de 118 px de borde a borde, fundida abajo al fondo de la tarjeta; 92 px con body.compacta y el mismo recorte."""
    R = {}
    # spec 6bq.5b 6 (M5-1, Wilmer 11 nov 06:31:55Z): la banda de la pila ya no se ve, así que el recorte (6ai.3.3, 6ai.3.4, 6ai.5) no se puede medir en la app. Lo que
    # se comprueba ahora es que no se vea, de día y de noche, normal y compacta. Lo de abajo queda para el día que la banda vuelva: no corre.
    R['errores'] = []
    for W, H, tema in ((440, 956, 'light'), (440, 956, 'dark'), (320, 568, 'light'), (390, 699, 'dark')):
        ctx, pg, errs = await abrir(b, W, H, est_n(3), tema=tema)
        L = await leer(pg)
        k = f'{W}x{H}_{"noche" if tema == "dark" else "dia"}'
        R['info_' + k] = {'banda': L['banda'], 'id': L['id'], 'compacta': L['compacta']}
        ok(R, f'control_{k}_hay_tarjeta_con_ya_pague', bool(L['hay']) and bool(L['bot']), L['bot'])
        ok(R, f'{k}_la_banda_no_se_ve', not L['banda'] or (L['banda']['h'] == 0 and L['banda']['w'] == 0), L['banda'])
        await ctx.close(); R['errores'] += errs
    return R
    orig = originales()
    ok(R, 'control_originales_de_diseno', bool(orig), 'no se encontraron los dibujos originales (PILA_ORIG o git archive 904d35f9)')
    if not orig:
        return R
    todos = [i for t in ('card', 'loan', 'cuotas') for i in LISTA[t]]
    tabla = {}
    for tema in ('day', 'night'):
        ctx, pg, errs = await abrir(b, 440, 956, est_uno('card', 'Banco'), tema='dark' if tema == 'night' else 'light')
        for id_ in todos:
            tipo, nom, mes = como_ver(id_)
            await poner(pg, est_uno(tipo, nom), f'2027-{mes:02d}-15T10:00:00-06:00')
            L, d, png = await banda_y_dif(pg, id_, tema, orig)
            tabla[f'{id_}_{tema}'] = [L['id'], L['tema'], d and d['mejor_recorte'], d and d['dif'], d and d['dif_otro']]
            ok(R, f'{id_}_{tema}_es_ese_dibujo', L['id'] == id_ and L['tema'] == tema, [L['id'], L['tema']])
            ok(R, f'{id_}_{tema}_recorte', L['id'] == id_ and recorte_bien(d), d)
            if id_ in ('t3', 'c4') and L['banda']:
                bnd, cd = L['banda'], L['card']
                ok(R, f'banda_118_{tema}', abs(bnd['h'] - 118) < .6 and not L['compacta'], bnd['h'])
                ok(R, f'banda_de_borde_a_borde_{tema}', abs(bnd['w'] - cd['cw']) < .6 and abs(bnd['x'] - (cd['x'] + cd['cl'])) < .6, [bnd['w'], cd['cw'], bnd['x'], cd['x']])
                ok(R, f'banda_aria_hidden_{tema}', bnd['ah'] == 'true' and L['alt'] == '', [bnd['ah'], L['alt']])
                fa, cb = fondo_abajo(png), rgb(cd['bg'])
                ok(R, f'banda_fundida_abajo_{tema}', max(abs(i - j) for i, j in zip(fa, cb)) <= 12, [fa, cb])
        await ctx.close()
        R.setdefault('errores', []).extend(errs)
    # la imagen de noche es otra que la de día: cada dibujo de noche se reconoce como «night» (src igual a la de noche y distinto de la de día)
    R['info_tabla'] = tabla
    ok(R, 'noche_imagen_distinta_de_dia', all(tabla.get(f'{i}_night', [None, None])[1] == 'night' for i in todos), [i for i in todos if tabla.get(f'{i}_night', [0, 0])[1] != 'night'])
    # con la densidad compacta: 92 px, el mismo recorte (320×568 y 390×699)
    for W, H in ((320, 568), (390, 699)):
        for tema in ('day', 'night'):
            ctx, pg, errs = await abrir(b, W, H, est_uno('card', 'Banco'), tema='dark' if tema == 'night' else 'light')
            for id_ in ('t3', 't8', 'p3'):
                tipo, nom, mes = como_ver(id_)
                await poner(pg, est_uno(tipo, nom), f'2027-{mes:02d}-15T10:00:00-06:00')
                L, d, _ = await banda_y_dif(pg, id_, tema, orig)
                k = f'compacta_{W}x{H}_{id_}_{tema}'
                ok(R, f'control_{k}_es_compacta', L['compacta'])
                ok(R, f'{k}_banda_92', bool(L['banda']) and abs(L['banda']['h'] - 92) < .6, L['banda'] and L['banda']['h'])
                ok(R, f'{k}_recorte', L['id'] == id_ and recorte_bien(d), {'id': L['id'], **(d or {})})
            await ctx.close()
            R['errores'].extend(errs)
    # normal a 390×844 también 118
    ctx, pg, errs = await abrir(b, 390, 844, est_n(3))
    L = await leer(pg)
    ok(R, 'banda_118_a_390x844', bool(L['banda']) and abs(L['banda']['h'] - 118) < .6 and not L['compacta'], L['banda'] and L['banda']['h'])
    await ctx.close()
    R['errores'].extend(errs)
    return R


async def c_medidas(b):
    """6ai.5.3: a 320×568 con 3 pagos «Ya pagué» entero arriba de las pestañas. Sin desborde horizontal a 320/390/440, de día y de noche,
    quieto y durante la salida a la derecha."""
    R = {}
    ctx, pg, errs = await abrir(b, 320, 568, est_n(3))
    L = await leer(pg)
    R['info_320'] = {'boton': L['bot'], 'tabs': L['tabsTop'], 'compacta': L['compacta'], 'banda': L['banda'] and L['banda']['h']}
    ok(R, 'ya_pague_entero_a_320x568', bool(L['bot']) and L['bot']['top'] >= 0 and L['bot']['bottom'] <= L['tabsTop'] and L['id'] is not None and (not L['banda'] or L['banda']['h'] == 0),
       R['info_320'])   # spec 6bq.5b 6 (M5-1, Wilmer 11 nov 06:31:55Z): antes pedía además la banda a la vista (alto > 0); ahora, que no se vea
    await ctx.close(); R['errores'] = list(errs)
    for W, H in ((320, 568), (390, 844), (440, 956)):
        for tema in ('light', 'dark'):
            k = f'{W}_{"noche" if tema == "dark" else "dia"}'
            ctx, pg, errs = await abrir(b, W, H, est_n(3), tema=tema)
            await pg.emulate_media(reduced_motion='no-preference')
            L = await leer(pg)
            await foto(pg, f'hoy_{k}')
            ok(R, f'control_{k}_quieto_sin_desborde', L['sw'] <= L['iw'], [L['sw'], L['iw']])
            ok(R, f'{k}_con_dibujo', L['id'] == esperado_mes('card', 9) and L['tema'] == ('night' if tema == 'dark' else 'day'), [L['id'], L['tema']])
            await pagar_tarjeta(pg)
            await muestrear(pg, 2200)
            await guardar_pago(pg)
            M = (await muestras(pg, 2200))['m']
            cp = resumen_copia(M)
            ok(R, f'{k}_la_copia_sale', cp['vista'])
            ok(R, f'{k}_sin_desborde_durante', not desborde(M), desborde(M)[:5])
            await esperar(pg, 300)
            L = await leer(pg)
            await foto(pg, f'hoy_{k}_despues')
            ok(R, f'control_{k}_despues_sin_desborde', L['sw'] <= L['iw'], [L['sw'], L['iw']])
            await ctx.close(); R['errores'].extend(errs)
    if SHOTS:
        for W, H in ((390, 699),):
            for tema in ('light', 'dark'):
                ctx, pg, errs = await abrir(b, W, H, est_n(3), tema=tema)
                await foto(pg, f'hoy_{W}x{H}_compacta_{"noche" if tema == "dark" else "dia"}')
                await ctx.close()
    return R


async def pago_parcial(b, k, monto, que, W=440, H=956):
    """Un pago desde la tarjeta que NO deja la fila del mes pagada (6ai.2.7, H1 de la revisión del 2 nov). `que`: 'no' = «No, me falta pagar»,
    'esc' = cerrar «¿Pagaste todo?» sin contestar, None = sin pregunta (menos del mínimo). Devuelve (info, errores)."""
    ctx, pg, errs = await abrir(b, W, H, est_n(3))
    await pg.emulate_media(reduced_motion='no-preference')
    a = await leer(pg)
    await pagar_tarjeta(pg, monto)
    await muestrear(pg, 3000)
    await guardar_pago(pg); await esperar(pg, 700)
    preg = await pg.locator('[data-action=pay-all][data-v="0"]').count()
    if que == 'no' and preg:
        await pg.click('[data-action=pay-all][data-v="0"]')
    elif que == 'esc' and preg:
        await pg.keyboard.press('Escape')
    await esperar(pg, 900)
    D = await muestras(pg, 3000)
    cp = resumen_copia(D['m'])
    d = await leer(pg)
    pagos = await pg.evaluate("()=>S.payments.map(p=>[p.debt,p.total])")
    await ctx.close()
    return {'pregunta': preg, 'antes': a, 'despues': d, 'copia': cp, 'pagos': pagos, 'vt': D['vt']}, errs


async def c_parcial(b):
    """6ai.2.7 (H1): un pago parcial desde la tarjeta (la fila del mes NO queda pagada) no saca la copia ni dice «Pagado ✓», y la misma deuda
    sigue arriba con sus 2 bordes. Tres caminos: ₡10,000 y «No, me falta pagar»; ₡10,000 y cerrar la pregunta sin contestar; ₡1,000 (menos del
    mínimo, sin pregunta). Control: el pago se anotó, la fila sigue sin pagar, y un pago completo desde la misma tarjeta SÍ saca la copia."""
    R = {'errores': []}
    for k, monto, que in (('no_me_falta', 10000, 'no'), ('cerrar_pregunta', 10000, 'esc'), ('bajo_el_minimo', 1000, None)):
        r, errs = await pago_parcial(b, k, monto, que)
        R['errores'] += errs
        a, d, cp = r['antes'], r['despues'], r['copia']
        R['info_' + k] = {'pregunta': r['pregunta'], 'pagos': r['pagos'], 'antes': [a['nombre'], a['big'], len(a['bordes'])],
                          'despues': [d['nombre'], d['big'], len(d['bordes'])], 'mp': d['mp'], 'copia': {x: cp.get(x) for x in ('vista', 'pill', 'debajo', 'tx_max')}}
        ok(R, f'control_{k}_se_anoto', r['pagos'] == [['a', monto]], r['pagos'])
        ok(R, f'control_{k}_la_fila_sigue_pendiente', ['a', False] in d['mp'] and all(not p for _, p in d['mp']), d['mp'])
        ok(R, f'control_{k}_pregunta', (r['pregunta'] > 0) == (que is not None), r['pregunta'])
        ok(R, f'control_{k}_antes_dos_bordes', a['nombre'] == 'Tarjeta Uno' and len(a['bordes']) == 2, [a['nombre'], len(a['bordes'])])
        ok(R, f'{k}_sin_copia', not cp['vista'], cp)
        ok(R, f'{k}_sin_pagado', not cp.get('pill'), cp.get('pill'))
        ok(R, f'{k}_la_misma_deuda_arriba', d['nombre'] == 'Tarjeta Uno' and len(d['bordes']) == 2, [d['nombre'], len(d['bordes'])])
    # control: el mismo camino con el pago completo SÍ anima (si no, la prueba de arriba pasaría por no animar nunca)
    ctx, pg, errs = await abrir(b, 440, 956, est_n(3))
    await pg.emulate_media(reduced_motion='no-preference')
    await pagar_tarjeta(pg)
    await muestrear(pg, 2400)
    await guardar_pago(pg)
    M = (await muestras(pg, 2400))['m']
    cp = resumen_copia(M)
    I = await pg.evaluate("()=>I18N.es.yv_row_paid")
    L = await leer(pg)
    await ctx.close(); R['errores'] += errs
    ok(R, 'control_pago_completo_si_anima', cp['vista'] and cp['pill'] == [I] and I == 'Pagado ✓', cp)
    ok(R, 'control_pago_completo_sube_la_siguiente', L['nombre'] == 'Préstamo Dos' and len(L['bordes']) == 1, [L['nombre'], len(L['bordes'])])
    return R


async def medir_compacta(pg):
    return await pg.evaluate("""()=>{const c=document.querySelector('#view .focus-card.pila-top:not(.pila-out)');if(!c)return null;
      const g=getComputedStyle(c),b=c.querySelector('.pila-band'),r=c.getBoundingClientRect(),q=b?b.getBoundingClientRect():null;
      return {compacta:document.body.classList.contains('compacta'),iw:innerWidth,ih:innerHeight,pad:[g.paddingTop,g.paddingRight,g.paddingBottom,g.paddingLeft],
        dy:q?+(q.top-r.top).toFixed(2):null,bh:q?q.height:null}}""")


async def c_compacta(b):
    """6ai.5.3 (H2): con la densidad compacta la banda también va de borde a borde: banda.top − tarjeta.top ≤ 1 px y la tarjeta
    .focus-card.pila-top con relleno 0 (en la revisión eran 17 px y 16/32 px). Control: body tiene la clase compacta (se abre con
    innerHeight < 700 o innerWidth < 375), la banda mide 92, y con la densidad normal (440×956) también se cumple y mide 118."""
    R = {'errores': []}
    for W, H, tema in ((320, 568, 'light'), (320, 568, 'dark'), (390, 699, 'light'), (375, 667, 'light')):
        k = f'{W}x{H}_{"noche" if tema == "dark" else "dia"}'
        ctx, pg, errs = await abrir(b, W, H, est_n(3), tema=tema)
        m = await medir_compacta(pg)
        await ctx.close(); R['errores'] += errs
        R['info_' + k] = m
        # spec 6bq.5b 6 (M5-1, Wilmer 11 nov 06:31:55Z): la banda no se ve. Antes: banda de 92 y pegada arriba (dy <= 1); ahora: compacta y banda de 0 de alto.
        ok(R, f'control_{k}_es_compacta', bool(m) and m['compacta'], m)
        ok(R, f'{k}_sin_banda', bool(m) and not m['bh'], m and m['bh'])
        ok(R, f'{k}_relleno_cero', bool(m) and all(x == '0px' for x in m['pad']), m and m['pad'])
    ctx, pg, errs = await abrir(b, 440, 956, est_n(3))
    m = await medir_compacta(pg)
    await ctx.close(); R['errores'] += errs
    R['info_normal_440'] = m
    ok(R, 'control_normal_no_es_compacta', bool(m) and not m['compacta'], m)   # spec 6bq.5b 6 (M5-1, Wilmer 11 nov 06:31:55Z): antes, además, banda de 118
    ok(R, 'control_normal_sin_banda_y_relleno_cero', bool(m) and not m['bh'] and all(x == '0px' for x in m['pad']), m)
    return R


async def c_nombre_largo(b):
    """6ai.5.3 (H4): a 320×568 con la densidad compacta y un nombre largo («Tarjeta Banco Nacional de Costa Rica», de dos o tres renglones
    según la letra) el botón «Ya pagué» queda entero arriba de las pestañas: botón.bottom < pestañas.top (en la revisión: −3 px).
    Control: body.compacta, el nombre largo ocupa más renglones que «Tarjeta Uno», y con «Tarjeta Uno» también cabe."""
    R = {'errores': []}
    largos = ('Tarjeta Banco Nacional de Costa Rica', 'Tarjeta de crédito del Banco Nacional de Costa Rica Visa Oro')
    renglones = {}
    for tema in ('light', 'dark'):
        for nombre in ('Tarjeta Uno',) + largos:
            e = est_n(3)
            e['debts'][0]['name'] = nombre
            ctx, pg, errs = await abrir(b, 320, 568, e, tema=tema)
            L = await leer(pg)
            n = await pg.evaluate("""()=>{const l=document.querySelector('#view .focus-card:not(.pila-out) .linea');
              return l?Math.round(l.getBoundingClientRect().height/parseFloat(getComputedStyle(l).lineHeight)):null}""")
            await ctx.close(); R['errores'] += errs
            k = f'{"noche" if tema == "dark" else "dia"}_{nombre[:14].replace(" ", "_")}_{len(nombre)}'
            sobra = round(L['tabsTop'] - L['bot']['bottom'], 1) if L.get('bot') and L.get('tabsTop') is not None else None
            renglones[(tema, nombre)] = n
            R['info_' + k] = {'renglones': n, 'boton_bottom': L['bot'] and round(L['bot']['bottom'], 1), 'tabs_top': L['tabsTop'], 'sobra': sobra,
                              'compacta': L['compacta'], 'nombre': L['nombre']}
            ok(R, f'control_{k}_compacta_y_nombre', L['compacta'] and L['nombre'].startswith(nombre[:20]), [L['compacta'], L['nombre']])
            ok(R, f'{k}_ya_pague_arriba_de_las_pestanas', sobra is not None and sobra > 0, sobra)
    for tema in ('light', 'dark'):
        corto = renglones[(tema, 'Tarjeta Uno')]
        ok(R, f'control_{tema}_el_largo_ocupa_mas_renglones', renglones[(tema, largos[1])] > corto and renglones[(tema, largos[0])] >= corto,
           [corto, renglones[(tema, largos[0])], renglones[(tema, largos[1])]])
    return R


async def c_pestanas(b):
    """6ai.1.4 (q24): la pila crea su propio apilamiento (`.pila{isolation:isolate}`) y, al hacer scroll, pasa POR DEBAJO de las pestañas: en el
    centro de cada botón de nav.tabs, document.elementFromPoint cae adentro de nav.tabs (con la v7.91 sin el arreglo, la tarjeta de arriba, z-index 3,
    pintaba encima y no se podían tocar). A 320×568 y 390×844, de día y de noche, con 3 pagos y con un nombre largo. Se agrega un bloque alto ARRIBA de
    la pila, dentro de Hoy, para poder hacer scroll hasta que la pila quede bajo las pestañas (sin él ya está arriba del todo). Controles: la tarjeta tapa de verdad la franja de las pestañas (rectángulos
    que se cruzan en el centro de cada botón), la página sí se desplazó, y un punto de la tarjeta arriba de las pestañas cae en la tarjeta."""
    R = {'errores': []}
    largo = 'Tarjeta Banco Nacional de Costa Rica'
    for W, H in ((320, 568), (390, 844)):
        for tema in ('light', 'dark'):
            for nombre in (None, largo):
                e = est_n(3)
                if nombre:
                    e['debts'][0]['name'] = nombre
                k = f'{W}x{H}_{"noche" if tema == "dark" else "dia"}_{"largo" if nombre else "corto"}'
                ctx, pg, errs = await abrir(b, W, H, e, tema=tema)
                await pg.evaluate("()=>{document.getElementById('view').insertAdjacentHTML('afterbegin','<div id=\"__sp\" style=\"height:900px\"></div>')}")
                r = await pg.evaluate("""()=>{const c=document.querySelector('#view .pila>.focus-card:not(.pila-out)'),t=document.querySelector('nav.tabs');
                  if(!c||!t)return {falta:true};const tr=t.getBoundingClientRect();const y0=c.getBoundingClientRect().top+scrollY;
                  window.scrollTo(0,Math.max(0,y0-(tr.top-60)));return {falta:false}}""")
                await esperar(pg, 300)
                m = await pg.evaluate("""()=>{const c=document.querySelector('#view .pila>.focus-card:not(.pila-out)'),t=document.querySelector('nav.tabs');
                  const cr=c.getBoundingClientRect(),tr=t.getBoundingClientRect(),z=getComputedStyle(c).zIndex,iso=getComputedStyle(c.parentElement).isolation;
                  const bs=[...t.querySelectorAll('[data-tab]')].map(x=>{const q=x.getBoundingClientRect(),cx=q.left+q.width/2,cy=q.top+q.height/2,el=document.elementFromPoint(cx,cy);
                    return {tab:x.dataset.tab,cx:Math.round(cx),cy:Math.round(cy),dentro:!!el&&!!el.closest('nav.tabs'),el:el?(el.tagName+'.'+(el.className||'')).slice(0,40):null,
                      cubre:cx>=cr.left&&cx<=cr.right&&cy>=cr.top&&cy<=cr.bottom}});
                  const arriba=document.elementFromPoint(cr.left+cr.width/2,Math.max(cr.top+4,Math.min(tr.top-8,cr.bottom-4)));
                  return {sy:scrollY,cr:[cr.top,cr.bottom],tabs:[tr.top,tr.bottom],z,iso,bs,arriba:arriba?!!arriba.closest('.pila>.focus-card'):null}}""")
                await ctx.close(); R['errores'] += errs
                R['info_' + k] = {'sy': m['sy'], 'tarjeta': m['cr'], 'pestanas': m['tabs'], 'z': m['z'], 'isolation': m['iso'],
                                  'botones': [(x['tab'], x['dentro'], x['el']) for x in m['bs']]}
                ok(R, f'control_{k}_se_desplazo', not r['falta'] and m['sy'] > 0, m['sy'])
                ok(R, f'control_{k}_la_tarjeta_tapa_las_pestanas', len(m['bs']) == 4 and all(x['cubre'] for x in m['bs']), [m['cr'], m['tabs'], [x['tab'] for x in m['bs'] if not x['cubre']]])
                ok(R, f'control_{k}_la_tarjeta_sigue_arriba_z3', m['z'] == '3' and m['arriba'] is True, [m['z'], m['arriba']])
                ok(R, f'{k}_cuatro_pestanas_tocables', len(m['bs']) == 4 and all(x['dentro'] for x in m['bs']), [(x['tab'], x['el']) for x in m['bs'] if not x['dentro']])
    return R


CASOS = [('bordes', c_bordes), ('anotar', c_anotar), ('anotar_en', c_anotar_en), ('pagaste_todo', c_pagaste_todo), ('reducir', c_reducir),
         ('otros_lados', c_otros_lados), ('rotacion', c_rotacion), ('nombres', c_nombres), ('recorte', c_recorte), ('medidas', c_medidas),
         ('parcial', c_parcial), ('compacta', c_compacta), ('nombre_largo', c_nombre_largo), ('pestanas', c_pestanas)]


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
                     'traza': [l.strip() for l in traceback.format_exc().splitlines() if 'v791' in l][-4:]}
            malos = resultado(R)
            ctl = [k for k in malos if es_control(k)]
            arr = [k for k in malos if not es_control(k)]
            R['_resultado'] = 'PASA' if not malos else 'FALLA: ' + ', '.join(malos[:30]) + (f' (y {len(malos) - 30} más)' if len(malos) > 30 else '')
            R['_controles'] = 'pasan' if not ctl else 'FALLAN: ' + ', '.join(ctl)
            R['_comprobaciones'] = sum(1 for k in R if k.startswith('ok_'))
            R['_segundos'] = round(asyncio.get_event_loop().time() - t0, 1)
            print(json.dumps({'caso': nombre, 'app': FUENTE, 'letra': LETRA, **R}, ensure_ascii=False, default=str)); sys.stdout.flush()
            resumen[nombre] = {'nuevo': 'pasa' if not arr else 'falla', 'controles': 'pasan' if not ctl else 'fallan',
                               'errores_consola': 'errores de consola' in malos, 'excepcion': 'excepcion' in R}
            if malos:
                fallan.append(nombre)
        await b.close()
    print(json.dumps({'resumen': 'v791/pila.py (spec 6ai)', 'casos': resumen, 'fallan': fallan}, ensure_ascii=False)); sys.stdout.flush()
    assert not fallan, 'v791/pila.py falla: ' + ', '.join(fallan)


if __name__ == '__main__':
    asyncio.run(correr())
