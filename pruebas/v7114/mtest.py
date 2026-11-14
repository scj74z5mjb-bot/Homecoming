"""mtest · v7.114 · spec 6bq.5b («M: lo que Wilmer aprobó al ver las maquetas», 11 nov), puntos 1 a 5.

Regla 12: la escribió quien no construyó los cambios, desde el spec 6bq.5b. Los textos esperados están escritos aquí (copiados del spec y del
diccionario de la versión anterior, 17bbb3cf); los colores, de los tokens --ring-1 a --ring-6 leídos en la página (6bp: no cambian); las cifras, de
las cuentas de EST (v764/_v764.py). La pantalla se lee ya dibujada: qué se ve, dónde y de qué color (estilo calculado y pixeles de una captura).

Casos (SOLO=nombre,nombre corre esos):
  m1_lista    · 1  Deudas › «Tus deudas» solo en lista: cada deuda una fila con el punto de SU color (colores puestos a mano y desordenados), a la
                   izquierda del nombre; sin carrusel, sin «Ver todas en lista» / «Ver de a una» ni «% pagado»; igual al ir a otra pestaña y volver, al
                   recargar y con una sola deuda; la fila sigue abriendo la hoja de la deuda. ES y EN, 320 y 440, día y noche.
  m2_cajitas  · 2  Hoy con 2 cajitas («Tu deuda, en horas de trabajo» y «Hasta tu día de pago»), lado a lado a 440 y una bajo la otra a 320, con las cifras de antes; sin
                   «Ahorro de emergencia», «Se va primero» ni «Cuánto del camino llevás» (el estado «no alcanza» es el que antes mostraba esta
                   última); el ahorro y la que se va primero siguen en Progreso. ES y EN, 320 y 440.
  m3_tema     · 3  El botón del tema no se ve en las 4 pestañas ni en Ajustes; se ve (y cambia el tema) en la bienvenida y en Armá tu plan, donde
                   no hay engranaje; con las pestañas el tema se cambia en Ajustes › Tema. ES y EN, 320 y 440.
  m4_consejo  · 4  El consejo del día de Hoy sin caja: sin fondo, sin borde, sin sombra y sin relleno a los lados (estilo calculado y pixeles: el
                   borde de arriba y el relleno son del color de la página); el mismo rótulo y el mismo texto que la versión anterior. El consejo
                   de después de pagar (con la taza) sigue con su caja punteada. ES y EN, 320 y 440, día y noche.
  m5_dibujos  · 5  Tu plata y Progreso sin dibujos (ninguna imagen grande visible; «Lo que te queda» sin hueco arriba). También con lo básico y
                   los gastos del año vacíos (se informa, ver «info_vacio»). 320 y 440, día y noche.
  m51_hoy_deudas · 6  Hoy y Deudas sin dibujo (M5-1, Wilmer 11 nov 06:31:55Z): la tarjeta «Tu próximo pago» (con un pago pendiente: la banda de la
                   pila; con todo pagado: la franja) y «Debés en total», sin ninguna imagen visible, con el rótulo a 22 px del borde de adentro y sin
                   desborde, a 440 y a 320 (compacta), día y noche, ES y EN. Siguen el dibujo de «Armá tu plan» (sin plan) y la taza del consejo de
                   después de pagar. Falla con ba6589df~1 y pasa con ba6589df.
Los casos 1 a 5 fallan con la app de 17bbb3cf (proto/v7114-color) y pasan con la de 3a1951a6. Usa assert; imprime un JSON por caso; reloj fijo.
App: primer argumento o APP=. Correr también con FONTCONFIG_FILE=$PWD/letra-angosta.conf. No comprobado en iPhone.
"""
import asyncio, io, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v766'))
from _v766 import estado, deuda, pago, poner, a_pestana, cerrar_hoja, reloj_de, fecha, esperar  # noqa: E402,F401
from _v764 import (async_playwright, CHROME, hacer_nueva, correr_casos, EST, js, abrir_ajustes, tocar_texto, titulo_hoja, abierta,  # noqa: E402,F401
                   estado_app, APP)
from _v763 import rgb  # noqa: E402
from PIL import Image  # noqa: E402

RELOJ = reloj_de(fecha('2026-10-02'))
PANT = [(320, 568, 'light'), (440, 956, 'dark')]          # día en la angosta y noche en la ancha…
PANT2 = [(320, 568, 'dark'), (440, 956, 'light')]         # …y al revés, donde el color importa
PESTANAS = ['today', 'debts', 'savings', 'progress']

# Textos tal cual (spec 6bq.5b y diccionario de 17bbb3cf). La prueba no los toma de la app.
TX = {
    'es': {'debts_h': 'Tus deudas', 'f2_list': 'Ver todas en lista', 'f2_one': 'Ver de a una', 'pct': '% pagado',
           'eb_hours': 'Tu deuda, en horas de trabajo', 'eb_until': 'Hasta tu día de pago', 'eb_fund': 'Ahorro de emergencia',
           'hoy_first': 'Se va primero', 'eb_way': 'Cuánto del camino llevás', 'primero_mes': 'ene. 2027',
           'tema': 'Tema', 'oscuro': 'Oscuro', 'claro': 'Claro',
           'tip_eb': 'Esto es para vos', 'tip_txt': 'Si hoy te pesa, es normal. Estás cargando mucho y aun así seguís.'},
    'en': {'debts_h': 'Your debts', 'f2_list': 'See all as a list', 'f2_one': 'See one at a time', 'pct': '% paid',
           'eb_hours': 'Your debt, in hours of work', 'eb_until': 'Until payday', 'eb_fund': 'Emergency savings',
           'hoy_first': 'Goes first', 'eb_way': 'How far you have come', 'primero_mes': 'Jan 2027',
           'tema': 'Theme', 'oscuro': 'Dark', 'claro': 'Light',
           'tip_eb': 'This one is for you', 'tip_txt': 'If today feels heavy, that is normal. You are carrying a lot, and you keep going.'},
}

TOKEN_JS = """(v)=>{const e=document.createElement('i');e.style.cssText='position:absolute;left:0;top:0;width:1px;height:1px;background:var('+v+')';document.body.appendChild(e);const c=getComputedStyle(e).backgroundColor;e.remove();return c;}"""
DESBORDA_JS = "()=>document.documentElement.scrollWidth>innerWidth+0.5||document.body.scrollWidth>innerWidth+0.5"


def cerca(a, b, tol=3):
    return a is not None and b is not None and all(abs(x - y) <= tol for x, y in zip(a[:3], b[:3]))


async def foto(pg):
    """La pantalla como imagen (pixeles de CSS: device_scale_factor 1)."""
    return Image.open(io.BytesIO(await pg.screenshot())).convert('RGB')


# ================================================================ M1 · Deudas en lista
# Lo que se ve en «Tus deudas»: el bloque es el <section> (o el antepasado) del título «Tus deudas»; las filas, sus botones con el nombre de una deuda.
M1_JS = js(r"""
const T=arg.tx,nombres=arg.nombres;
const h=[...view().querySelectorAll('h1,h2,h3')].find(e=>vis(e)&&n(e.textContent)===T.debts_h);
// spec 6v8.1 fila 31 («El camino a casa»): el bloque «Tus deudas» y su título salen; cada deuda es una parada del camino (#planCard .rc-ruta, con #dList)
const rc=h?null:view().querySelector('#planCard .rc-ruta');const camino=!!rc&&vis(rc);
const blk=h?h.closest('section')||h.parentElement:(camino?rc:null);
const filas=nombres.map(nm=>{const b=blk?[...blk.querySelectorAll('button,[role=button]')].find(x=>vis(x)&&[...x.querySelectorAll('*')].some(y=>n((y.firstChild&&y.firstChild.nodeType===3?y.firstChild.textContent:''))===nm)):null;
  if(!b)return {nm,fila:null};
  const nmEl=[...b.querySelectorAll('*')].find(y=>y.firstChild&&y.firstChild.nodeType===3&&n(y.firstChild.textContent)===nm);
  const rng=document.createRange();rng.selectNode(nmEl.firstChild);const rn=rng.getBoundingClientRect();
  const dot=b.querySelector('.ring-dot');const rd=dot&&vis(dot)?dot.getBoundingClientRect():null;const cs=dot?getComputedStyle(dot):null;
  return {nm,fila:R(b),va:b.classList.contains('rc-va'),ancho_fila:b.getBoundingClientRect().width,nombre:[rn.left,rn.top,rn.right,rn.bottom].map(x=>Math.round(x*10)/10),en_lista:!!b.closest('#dList'),
    punto:rd?{caja:R(dot),w:rd.width,h:rd.height,color:cs.backgroundColor,redondo:parseFloat(cs.borderTopLeftRadius)>=Math.min(rd.width,rd.height)/2-0.5||cs.borderTopLeftRadius==='50%',
      oculto_al_lector:dot.getAttribute('aria-hidden')==='true',antes_del_nombre:rd.right<=rn.left+0.5,dentro:rd.left>=b.getBoundingClientRect().left-0.5}:null};});
// spec 6v8.1 fila 31: las paradas van en el orden de «Tu lista» (la que termina antes, primero), no en el de los datos: se pide una debajo de la otra
// (20 px o más entre cada una) en el orden que salgan; ese orden lo mide pruebas/v8/camino.cjs. Sin camino, en el orden de `nombres`, como antes
const tops=filas.filter(f=>f.fila).map(f=>f.fila[1]);if(camino)tops.sort((a,b)=>a-b);
const verTexto=s=>busca(view(),s,'contiene').map(e=>n(e.textContent).slice(0,60));
return {hay_titulo:!!h,camino,filas,una_bajo_otra:tops.every((t,i)=>i===0||t>tops[i-1]+20),
  lista:(e=>!!e&&vis(e))(document.getElementById('dList')),carrusel:(e=>!!e&&vis(e))(document.getElementById('dcar')),
  carrusel_en_dom:!!document.getElementById('dcar'),boton_modo:!!document.getElementById('dmTog'),
  dice_lista:verTexto(T.f2_list),dice_una:verTexto(T.f2_one),dice_pct:blk?busca(view(),T.pct,'contiene').filter(e=>blk.contains(e)).map(e=>n(e.textContent).slice(0,60)):[],
  desborda:desbordaPagina(),fuera:filas.filter(f=>f.fila&&(f.fila[0]<-0.5||f.fila[2]>innerWidth+0.5)).map(f=>f.nm)};
""")


def m1_ok(R, pre, v, esperado):
    """esperado = {nombre: color rgb del token}. Deja las claves ok_* del estado «pre»."""
    R['info_' + pre] = {'filas': [(f['nm'], f.get('punto') and f['punto']['color'], f.get('punto') and [f['punto']['w'], f['punto']['h']]) for f in v['filas']],
                        'lista': v['lista'], 'carrusel': v['carrusel'], 'boton_modo': v['boton_modo'], 'dice': v['dice_lista'] + v['dice_una'] + v['dice_pct']}
    R[f'ok_{pre}_esta_el_titulo'] = v['hay_titulo'] or v.get('camino')   # spec 6v8.1 fila 31: con el camino el título «Tus deudas» sale; la lista es el camino
    R[f'ok_{pre}_hay_lista'] = v['lista']
    R[f'ok_{pre}_sin_carrusel'] = not v['carrusel'] and not v['carrusel_en_dom']
    R[f'ok_{pre}_sin_boton_de_modo'] = not v['boton_modo'] and not v['dice_lista'] and not v['dice_una']
    R[f'ok_{pre}_sin_pct_pagado'] = not v['dice_pct']
    R[f'ok_{pre}_cada_deuda_tiene_fila_en_la_lista'] = all(f['fila'] and f.get('en_lista') for f in v['filas'])
    R[f'ok_{pre}_filas_una_bajo_otra'] = v['una_bajo_otra'] or len(v['filas']) == 1
    R[f'ok_{pre}_cada_fila_con_punto'] = all(f.get('punto') for f in v['filas'])
    pts = [(f['nm'], f.get('punto')) for f in v['filas']]
    # spec 6v8.1 fila 31: la parada que recibe lo de más (.rc-va) lleva «el punto más grande con aro de su color»: 16 px; las demás, 12
    tam = {f['nm']: (16 if f.get('va') else 12) for f in v['filas']}
    R[f'ok_{pre}_punto_del_color_de_su_deuda'] = all(p and cerca(rgb(p['color']), rgb(esperado[nm]), 1) for nm, p in pts)
    R[f'ok_{pre}_punto_redondo_de_12'] = all(p and abs(p['w'] - tam[nm]) <= 0.5 and abs(p['h'] - tam[nm]) <= 0.5 and p['redondo'] for nm, p in pts)
    R[f'ok_{pre}_punto_antes_del_nombre_y_dentro'] = all(p and p['antes_del_nombre'] and p['dentro'] for _, p in pts)
    R[f'ok_{pre}_punto_no_se_lee'] = all(p and p['oculto_al_lector'] for _, p in pts)
    R[f'ok_{pre}_nada_fuera_de_pantalla'] = not v['desborda'] and not v['fuera']


def hacer_m1(L, W, H, tema):
    async def caso(nueva):
        R = {}
        T = TX[L]
        # colores a mano y desordenados: si el punto saliera del orden de la lista o del saldo, no calzaría
        col = {'Tarjeta BAC': 4, 'Préstamo': 1, 'Visa': 5}
        e = EST(lang=L, theme=tema)
        for d in e['debts']:
            d['color'] = col[d['name']]
        ctx, pg, errs = await nueva(W, H, reloj=RELOJ, tema=tema)
        await poner(pg, e)
        tok = [await pg.evaluate(TOKEN_JS, f'--ring-{k}') for k in range(1, 7)]
        R['info_tokens'] = tok
        R['ok_control_los_6_colores_son_distintos'] = len(set(tok)) == 6
        esperado = {nm: tok[c] for nm, c in col.items()}
        arg = {'tx': T, 'nombres': list(col)}
        await a_pestana(pg, 'debts')
        m1_ok(R, 'al_entrar', await pg.evaluate(M1_JS, arg), esperado)
        # ir a otra pestaña y volver (Hoy y Progreso), con clics
        await a_pestana(pg, 'today'); await a_pestana(pg, 'debts')
        m1_ok(R, 'al_volver_de_hoy', await pg.evaluate(M1_JS, arg), esperado)
        await a_pestana(pg, 'progress'); await a_pestana(pg, 'savings'); await a_pestana(pg, 'debts')
        m1_ok(R, 'al_volver_de_progreso', await pg.evaluate(M1_JS, arg), esperado)
        # la fila sigue abriendo la hoja de la deuda
        await tocar_texto(pg, 'Visa', 'empieza', 'view')
        R['info_hoja'] = await titulo_hoja(pg)
        R['ok_la_fila_abre_la_hoja_de_la_deuda'] = await abierta(pg) and 'Visa' in (R['info_hoja'] or '')
        await cerrar_hoja(pg)
        # recargar
        await pg.reload(); await esperar(pg, 800); await a_pestana(pg, 'debts')
        m1_ok(R, 'al_recargar', await pg.evaluate(M1_JS, arg), esperado)
        # una sola deuda
        e1 = EST(lang=L, theme=tema, debts=[deuda('c', 'Visa', 'card', 150000, 8000, 25, apr=40, color=3)], payments=[])
        await poner(pg, e1); await a_pestana(pg, 'debts')
        m1_ok(R, 'una_sola', await pg.evaluate(M1_JS, {'tx': T, 'nombres': ['Visa']}), {'Visa': tok[3]})
        await a_pestana(pg, 'today'); await a_pestana(pg, 'debts')
        m1_ok(R, 'una_sola_al_volver', await pg.evaluate(M1_JS, {'tx': T, 'nombres': ['Visa']}), {'Visa': tok[3]})
        R['errores'] = errs; await ctx.close()
        return R
    return caso


# ================================================================ M2 · Hoy con 2 cajitas
M2_JS = js(r"""
const T=arg;const c=document.getElementById('hoyCajitas');
const hijos=c?[...c.children].filter(vis):[];
const caj=hijos.map(e=>({id:e.id,rotulo:n((e.querySelector('.eyebrow')||e).textContent),texto:n(e.innerText.replace(/›/g,'')),caja:R(e),w:e.getBoundingClientRect().width}));
const exacto=s=>[...view().querySelectorAll('*')].filter(e=>vis(e)&&!e.children.length&&lo(e.textContent)===lo(s)).length;
return {caj,quitadas:['fundMini','firstMini','wayMini'].filter(i=>document.getElementById(i)),
  rotulos_quitados:{fund:exacto(T.eb_fund),first:exacto(T.hoy_first),way:exacto(T.eb_way)},
  ancho_vista:view().getBoundingClientRect().width,desborda:desbordaPagina()};
""")
PROG_JS = js("return n(view().innerText)")


def hacer_m2(L, W, H, cual):
    async def caso(nueva):
        R = {}
        T = TX[L]
        # «normal»: antes salían «Ahorro de emergencia» y «Se va primero». «no_alcanza» (pago al mes de ₡1,000): antes salía «Cuánto del camino llevás».
        e = EST(lang=L) if cual == 'normal' else EST(lang=L, budget=1000)
        ctx, pg, errs = await nueva(W, H, reloj=RELOJ)
        await poner(pg, e); await a_pestana(pg, 'today')
        v = await pg.evaluate(M2_JS, T)
        R['info_cajitas'] = [(c['id'], c['texto']) for c in v['caj']]
        R['info_quitadas_en_dom'] = v['quitadas']; R['info_rotulos_quitados_a_la_vista'] = v['rotulos_quitados']
        R['ok_son_2_cajitas'] = len(v['caj']) == 2
        R['ok_son_horas_y_dia_de_pago'] = [c['id'] for c in v['caj']] == ['hoursCard', 'untilCard']
        R['ok_rotulos_de_las_2'] = [c['rotulo'] for c in v['caj']] == [T['eb_hours'], T['eb_until']]
        R['ok_sin_fundMini_firstMini_wayMini'] = not v['quitadas']
        R['ok_sin_los_rotulos_quitados'] = not any(v['rotulos_quitados'].values())
        # las cifras de antes (EST: 1,360,000 ÷ (900,000 ÷ 173) = 261 h; lo que te queda 900,000 − 400,000 − pago al mes − 20,000 − 17,500)
        queda = 900000 - 400000 - (100000 if cual == 'normal' else 63000) - 20000 - 17500
        R['info_esperado'] = ['261 h', f'₡{queda:,}']
        R['ok_las_horas_son_las_de_antes'] = len(v['caj']) > 0 and '261 h' in v['caj'][0]['texto']
        R['ok_lo_que_queda_es_lo_de_antes'] = len(v['caj']) > 1 and f'₡{queda:,}' in v['caj'][1]['texto']
        if len(v['caj']) >= 2:
            a, b = v['caj'][0], v['caj'][1]
            R['info_cajas'] = [a['caja'], b['caja']]
            lado = abs(a['caja'][1] - b['caja'][1]) <= 1 and a['caja'][2] <= b['caja'][0] + 0.5      # una al lado de la otra
            pila = a['caja'][3] <= b['caja'][1] + 0.5 and abs(a['caja'][0] - b['caja'][0]) <= 0.5       # una bajo la otra (a 320 ya era así con 4)
            R['info_como_van'] = 'lado a lado' if lado else 'una bajo la otra' if pila else 'ni lado a lado ni una bajo la otra'
            R['ok_las_2_sin_pisarse'] = lado or pila
            if W >= 375:
                R['ok_las_2_en_un_renglon'] = lado
            R['ok_las_2_parejas_y_de_borde_a_borde'] = abs(a['w'] - b['w']) <= 1.5 and (a['w'] + b['w'] if lado else a['w']) >= 0.8 * v['ancho_vista']
            R['ok_nada_fuera_de_pantalla'] = not v['desborda'] and a['caja'][0] >= -0.5 and b['caja'][2] <= W + 0.5
        # «Las cifras quitadas siguen en Progreso»
        await a_pestana(pg, 'progress')
        prog = await pg.evaluate(PROG_JS)
        R['ok_progreso_tiene_el_ahorro'] = T['eb_fund'] in prog and '₡150,000' in prog
        if cual == 'normal':
            R['ok_progreso_tiene_la_que_se_va_primero'] = 'Visa' in prog and T['primero_mes'] in prog
        R['errores'] = errs; await ctx.close()
        return R
    return caso


# ================================================================ M3 · el botón del tema
M3_JS = js(r"""
const tema=document.querySelector('header [data-action=theme]'),eng=document.querySelector('header [data-action=settings]'),tabs=document.querySelector('.tabs');
const enPantalla=e=>{if(!e||!vis(e))return false;const r=e.getBoundingClientRect();return r.right>0&&r.left<innerWidth&&r.bottom>0&&r.top<innerHeight};
return {tema:enPantalla(tema),engranaje:enPantalla(eng),pestanas:enPantalla(tabs),tema_en_dom:!!tema,caja_tema:tema&&vis(tema)?R(tema):null,
  fondo:getComputedStyle(document.body).backgroundColor,desborda:desbordaPagina()};
""")


def hacer_m3(L, W, H):
    async def caso(nueva):
        R = {}
        T = TX[L]
        # ---- con las pestañas y en Ajustes: no se ve
        ctx, pg, errs = await nueva(W, H, reloj=RELOJ, tema='light')
        await poner(pg, EST(lang=L, theme='light'))
        for tb in PESTANAS:
            await a_pestana(pg, tb)
            v = await pg.evaluate(M3_JS)
            R['info_' + tb] = {k: v[k] for k in ('tema', 'engranaje', 'pestanas')}
            R[f'ok_{tb}_control_hay_pestanas_y_engranaje'] = v['pestanas'] and v['engranaje']
            R[f'ok_{tb}_sin_boton_del_tema'] = not v['tema']
        await abrir_ajustes(pg)
        v = await pg.evaluate(M3_JS)
        R['info_ajustes'] = {k: v[k] for k in ('tema', 'engranaje', 'pestanas')}
        R['ok_ajustes_sin_boton_del_tema'] = not v['tema']
        # ---- «con las pestañas, el tema se cambia en Ajustes › Tema»: con clics, y la pantalla cambia de color
        f0 = v['fondo']
        R['ok_ajustes_tiene_la_fila_tema'] = bool(await tocar_texto(pg, T['tema'], 'empieza'))
        R['ok_ajustes_tema_ofrece_oscuro'] = bool(await tocar_texto(pg, T['oscuro'], 'igual'))
        v = await pg.evaluate(M3_JS)
        R['info_fondo_antes_y_despues'] = [f0, v['fondo']]
        R['ok_ajustes_tema_cambia_el_tema'] = v['fondo'] != f0 and ((await estado_app(pg)) or {}).get('theme') == 'dark'
        R['ok_ajustes_sigue_sin_boton_del_tema'] = not v['tema']
        await ctx.close()
        # ---- la bienvenida (teléfono nuevo): se ve, no hay engranaje, y cambia el tema
        ctx, pg, errs2 = await nueva(W, H, reloj=RELOJ, tema='light', locale='en-US' if L == 'en' else 'es-CR')
        v = await pg.evaluate(M3_JS)
        R['info_bienvenida'] = {k: v[k] for k in ('tema', 'engranaje', 'pestanas', 'caja_tema')}
        R['ok_bienvenida_control_sin_pestanas_ni_engranaje'] = not v['pestanas'] and not v['engranaje']
        R['ok_bienvenida_con_boton_del_tema'] = v['tema'] and v['caja_tema'][0] >= -0.5 and v['caja_tema'][2] <= W + 0.5 and not v['desborda']
        f0 = v['fondo']
        if v['tema']:
            await pg.click('header [data-action=theme]'); await esperar(pg, 500)
        v2 = await pg.evaluate(M3_JS)
        R['ok_bienvenida_el_boton_cambia_el_tema'] = v2['fondo'] != f0 and v2['tema'] and not v2['pestanas']
        await ctx.close()
        # ---- Armá tu plan: se ve, no hay engranaje
        ctx, pg, errs3 = await nueva(W, H, reloj=RELOJ, tema='light')
        await poner(pg, EST(lang=L, theme='light', planDone=False))
        await a_pestana(pg, 'debts')
        v = await pg.evaluate(M3_JS)
        R['ok_deudas_sin_plan_sin_boton_del_tema'] = not v['tema'] and v['engranaje']
        await pg.click('#view [data-action=wiz-open]'); await esperar(pg, 700)
        v = await pg.evaluate(M3_JS)
        R['info_arma_tu_plan'] = {k: v[k] for k in ('tema', 'engranaje', 'pestanas', 'caja_tema')}
        R['ok_plan_control_sin_pestanas_ni_engranaje'] = not v['pestanas'] and not v['engranaje']
        R['ok_plan_con_boton_del_tema'] = v['tema'] and v['caja_tema'][0] >= -0.5 and v['caja_tema'][2] <= W + 0.5 and not v['desborda']
        f0 = v['fondo']
        if v['tema']:
            await pg.click('header [data-action=theme]'); await esperar(pg, 500)
        v2 = await pg.evaluate(M3_JS)
        R['ok_plan_el_boton_cambia_el_tema_y_no_saca_del_plan'] = v2['fondo'] != f0 and v2['tema'] and not v2['pestanas']
        R['errores'] = errs + errs2 + errs3; await ctx.close()
        return R
    return caso


# ================================================================ M4 · el consejo sin caja
# El consejo del día: el bloque visible de Hoy que tiene el texto del consejo (se busca por el texto, no por id).
M4_JS = js(r"""
const p=busca(view(),arg.txt,'igual')[0];if(!p)return {hay:false};
let caja=p.closest('section')||p.parentElement;const cs=getComputedStyle(caja);
const eb=[...caja.querySelectorAll('*')].find(e=>vis(e)&&!e.children.length&&n(e.textContent)===arg.eb);
const hermana=[...view().querySelectorAll('.card,.focus-card')].find(e=>vis(e)&&e!==caja&&!caja.contains(e)&&!e.contains(caja));
return {hay:true,id:caja.id,texto:n(caja.innerText),rotulo:!!eb,caja:R(caja),fondo:cs.backgroundColor,sombra:cs.boxShadow,
  bordes:['Top','Right','Bottom','Left'].map(s=>cs['border'+s+'Style']==='none'?0:parseFloat(cs['border'+s+'Width'])),estilo_borde:cs.borderTopStyle,
  pad:[cs.paddingTop,cs.paddingRight,cs.paddingBottom,cs.paddingLeft].map(parseFloat),
  texto_izq:Math.round((p.getBoundingClientRect().left-caja.getBoundingClientRect().left)*10)/10,
  rotulo_izq:eb?Math.round((eb.getBoundingClientRect().left-caja.getBoundingClientRect().left)*10)/10:null,
  alineado_con_tarjetas:hermana?Math.abs(hermana.getBoundingClientRect().left-caja.getBoundingClientRect().left)<=0.5:null,
  dibujo:(a=>!!a&&vis(a)&&(i=>!!i&&(i.tagName!=='IMG'||i.naturalWidth>0))(a.querySelector('img,svg')))(caja.querySelector('.card-art')),
  fondo_pagina:getComputedStyle(document.body).backgroundColor,desborda:desbordaPagina()};
""")


async def pixeles_caja(pg, caja):
    """Lleva la caja al centro y mira pixeles: el renglón del borde de arriba, uno dentro del relleno de arriba y uno justo afuera.
    Devuelve (afuera, borde, relleno): cada uno, los colores distintos de ese renglón."""
    await pg.evaluate("(y)=>window.scrollTo(0,Math.max(0,window.scrollY+y-200))", caja[1]); await esperar(pg, 250)
    r = await pg.evaluate(js("const p=busca(view(),arg,'igual')[0];const c=p.closest('section')||p.parentElement;return R(c)"), pixeles_caja.txt)
    im = await foto(pg)
    x0, x1 = int(r[0]) + 14, int(r[2]) - 14
    fila = lambda y: sorted({im.getpixel((x, int(y))) for x in range(x0, x1, 3)})
    borde = sorted({c for y in range(round(r[1]) - 1, round(r[1]) + 3) for c in fila(y)})   # la raya de 1 px cae en uno de estos renglones aunque la caja empiece en medio pixel
    return fila(r[1] - 5), borde, fila(r[1] + 7)


def hacer_m4(L, W, H, tema):
    async def caso(nueva):
        R = {}
        T = TX[L]
        ctx, pg, errs = await nueva(W, H, reloj=RELOJ, tema=tema)
        await poner(pg, EST(lang=L, theme=tema)); await a_pestana(pg, 'today')
        arg = {'txt': T['tip_txt'], 'eb': T['tip_eb']}
        v = await pg.evaluate(M4_JS, arg)
        R['info_consejo'] = v
        R['ok_esta_el_consejo_con_el_mismo_texto'] = v['hay']
        if v['hay']:
            R['ok_mismo_rotulo'] = v['rotulo']
            R['ok_solo_rotulo_y_texto'] = v['texto'] == T['tip_eb'] + ' ' + T['tip_txt']
            R['ok_sin_fondo'] = v['fondo'] in ('rgba(0, 0, 0, 0)', 'transparent')
            R['ok_sin_borde'] = v['bordes'] == [0, 0, 0, 0]
            R['ok_sin_sombra'] = v['sombra'] == 'none'
            R['ok_sin_relleno_a_los_lados'] = v['pad'][1] == 0 and v['pad'][3] == 0 and v['texto_izq'] <= 0.5 and (v['rotulo_izq'] or 0) <= 0.5
            R['ok_el_texto_empieza_donde_las_tarjetas'] = v['alineado_con_tarjetas'] is True
            R['ok_nada_fuera_de_pantalla'] = not v['desborda'] and v['caja'][0] >= -0.5 and v['caja'][2] <= W + 0.5
            pixeles_caja.txt = T['tip_txt']
            afuera, borde, relleno = await pixeles_caja(pg, v['caja'])
            R['info_pixeles'] = {'afuera': afuera[:4], 'borde': borde[:4], 'relleno': relleno[:4]}
            R['ok_control_afuera_es_un_solo_color'] = len(afuera) == 1
            R['ok_pixeles_sin_raya_arriba'] = len(afuera) == 1 and all(cerca(c, afuera[0], 2) for c in borde)
            R['ok_pixeles_sin_fondo_de_tarjeta'] = len(afuera) == 1 and all(cerca(c, afuera[0], 2) for c in relleno)
        # ---- el consejo de después de pagar no cambia: caja punteada con la taza (se paga con clics)
        tok_card = await pg.evaluate(TOKEN_JS, '--card')
        await pg.evaluate("()=>window.scrollTo(0,0)")
        await pg.click('.focus-card [data-action=pay]'); await esperar(pg, 700)
        await pg.click('#sheet [data-action=pay-confirm]'); await esperar(pg, 1500)
        tp = await pg.evaluate(js(r"""const c=document.getElementById('tipCard');if(!c||!vis(c))return null;const cs=getComputedStyle(c);
          const a=c.querySelector('.card-art'),i=a&&a.querySelector('img,svg');
          return {fondo:cs.backgroundColor,borde:[cs.borderTopWidth,cs.borderTopStyle,cs.borderLeftWidth,cs.borderLeftStyle],pad:[cs.paddingLeft,cs.paddingRight].map(parseFloat),
            radio:parseFloat(cs.borderTopLeftRadius),taza:!!i&&vis(i)&&i.getBoundingClientRect().width>=40&&(i.tagName!=='IMG'||i.naturalWidth>0),
            consejo_del_dia:!!document.getElementById('dayTip'),texto:n(c.innerText).slice(0,80)}"""))
        R['info_despues_de_pagar'] = tp
        R['ok_despues_de_pagar_sale_el_consejo_con_caja'] = bool(tp)
        if tp:
            R['ok_despues_de_pagar_fondo_de_tarjeta'] = cerca(rgb(tp['fondo']), rgb(tok_card), 1)
            R['ok_despues_de_pagar_borde_punteado'] = tp['borde'] == ['1px', 'dashed', '1px', 'dashed']
            R['ok_despues_de_pagar_relleno_22'] = tp['pad'] == [22, 22] and tp['radio'] == 20
            R['ok_despues_de_pagar_con_la_taza'] = tp['taza']
        R['errores'] = errs; await ctx.close()
        return R
    return caso


# ================================================================ M5-2 · Tu plata y Progreso sin dibujos
# Un «dibujo»: una imagen (img, svg, canvas o fondo con url) visible de 48×40 px o más dentro de #view, que no sea el tarrito (.jar-hero: es el
# medidor de las horas, no está en la maqueta M5-2 y se informa aparte) ni un sticker de logro.
M5_JS = js(r"""
const grande=e=>{if(!vis(e))return false;const r=e.getBoundingClientRect();return r.width>=48&&r.height>=40};
const ruta=e=>{const p=[];for(let x=e;x&&x.id!=='view'&&p.length<4;x=x.parentElement)p.push(x.id||(x.className&&x.className.baseVal!==undefined?x.className.baseVal:x.className)||x.tagName);return p.join(' < ')};
const todo=[...view().querySelectorAll('img,svg,canvas')].filter(grande);
const fondos=[...view().querySelectorAll('*')].filter(e=>{const b=getComputedStyle(e).backgroundImage;return b!=='none'&&b.slice(0,4)==='url('&&grande(e)});
const dib=[...todo,...fondos];
const cargado=e=>e.tagName!=='IMG'||(e.complete&&e.naturalWidth>0);
const de=sel=>{const a=document.querySelector(sel);if(!a)return {en_dom:false,se_ve:false};const i=a.querySelector('img,svg');return {en_dom:true,se_ve:vis(a)&&!!i&&grande(i)&&cargado(i),caja:vis(a)?R(a):null}};
const hueco=id=>{const c=document.getElementById(id);if(!c||!vis(c))return null;const t=[...c.querySelectorAll('*')].find(e=>vis(e)&&!e.children.length&&n(e.textContent));
  return t?Math.round((t.getBoundingClientRect().top-c.getBoundingClientRect().top)*10)/10:null};
return {dibujos:dib.filter(e=>!e.closest('.jar-hero')).map(ruta),tarrito:dib.filter(e=>e.closest('.jar-hero')).length,
  money:de('#moneyCard>.fr-art'),yearly:de('#yearlyCard>.card-art'),fund:de('#fundTop>.card-art'),
  pila:de('#view .pila-band'),total:de('#totalCard>.fr-art'),
  tarjetas:['moneyCard','yearlyCard','fundTop','totalCard'].filter(i=>(e=>!!e&&vis(e))(document.getElementById(i))),
  hueco_money:hueco('moneyCard'),hueco_yearly:hueco('yearlyCard'),hueco_fund:hueco('fundTop'),desborda:desbordaPagina()};
""")


def hacer_m5(L, W, H, tema):
    async def caso(nueva):
        R = {}
        ctx, pg, errs = await nueva(W, H, reloj=RELOJ, tema=tema)
        await poner(pg, EST(lang=L, theme=tema))
        V = {}
        for tb in PESTANAS:
            await a_pestana(pg, tb); await esperar(pg, 300)
            V[tb] = await pg.evaluate(M5_JS)
            R['info_' + tb] = {'dibujos': V[tb]['dibujos'], 'tarrito': V[tb]['tarrito'], 'tarjetas': V[tb]['tarjetas']}
        s, p, h, d = V['savings'], V['progress'], V['today'], V['debts']
        # Tu plata
        R['ok_tu_plata_control_estan_las_tarjetas'] = 'moneyCard' in s['tarjetas'] and 'yearlyCard' in s['tarjetas']
        R['ok_tu_plata_lo_que_te_queda_sin_dibujo'] = not s['money']['se_ve']
        R['ok_tu_plata_gastos_del_anio_sin_dibujo'] = not s['yearly']['se_ve']
        R['ok_tu_plata_ningun_dibujo'] = not s['dibujos']
        R['info_hueco_arriba'] = {'lo_que_te_queda': s['hueco_money'], 'gastos_del_anio': s['hueco_yearly'], 'ahorro': p['hueco_fund']}
        R['ok_tu_plata_lo_que_te_queda_sin_hueco_arriba'] = s['hueco_money'] is not None and 12 <= s['hueco_money'] <= 30   # el rótulo, a un relleno de tarjeta del borde (donde iba el dibujo no queda hueco)
        R['ok_tu_plata_nada_fuera'] = not s['desborda']
        # Progreso
        R['ok_progreso_control_esta_el_ahorro'] = 'fundTop' in p['tarjetas']
        R['ok_progreso_ahorro_sin_dibujo'] = not p['fund']['se_ve']
        R['ok_progreso_ningun_dibujo'] = not p['dibujos']
        R['info_progreso_tarrito_sigue'] = p['tarrito']
        R['ok_progreso_nada_fuera'] = not p['desborda']
        # Hoy y Deudas: hasta 3a1951a6 este caso pedía que siguieran con dibujo (M5-1 esperaba). Wilmer decidió sin dibujos (spec 6bq.5b 6, 11 nov
        # 06:31:55Z): eso lo mide el caso m51_hoy_deudas; aquí solo se informa.
        R['info_hoy_y_deudas_con_dibujo'] = {'hoy': h['pila']['se_ve'], 'deudas': d['total']['se_ve']}
        # Lo vacío (sin lo básico, sin gastos del año, sin ahorro): el spec dice «siguen… en lo vacío»; lo construido también lo quita aquí. Se
        # comprueba lo construido (sin dibujo) y se informa para que Wilmer lo vea.
        await poner(pg, EST(lang=L, theme=tema, essentials=0, yearly=[], fund={'balance': 0, 'monthly': 0}))
        await a_pestana(pg, 'savings'); await esperar(pg, 300)
        sv = await pg.evaluate(M5_JS)
        await a_pestana(pg, 'progress'); await esperar(pg, 300)
        pv = await pg.evaluate(M5_JS)
        R['info_vacio'] = {'tu_plata': sv['dibujos'], 'progreso': pv['dibujos'],
                           'nota': 'con lo básico, los gastos del año y el ahorro vacíos tampoco hay dibujo en estas tarjetas; el spec dice que los dibujos «siguen en lo vacío»: decide Wilmer'}
        R['ok_vacio_tu_plata_y_progreso_sin_dibujo'] = not sv['money']['se_ve'] and not sv['yearly']['se_ve'] and not pv['fund']['se_ve']
        R['errores'] = errs; await ctx.close()
        return R
    return caso


# ================================================================ M5-1 · Hoy y Deudas sin dibujo (spec 6bq.5b 6)
TX['es'].update({'eb_next': 'Tu próximo pago', 'eb_total': 'Debés en total', 'st_plan_t': 'Armá tu plan'})
TX['en'].update({'eb_next': 'Your next payment', 'eb_total': 'You owe in total', 'st_plan_t': 'Build your plan'})
# La tarjeta se busca por su rótulo (el texto que se ve), no por su clase. Un «dibujo»: imagen (img, svg, canvas) o fondo con url, visible, de 48×40 o más.
M51_JS = js(r"""
const grande=e=>{if(!vis(e))return false;const r=e.getBoundingClientRect();return r.width>=48&&r.height>=40};
const cargado=e=>e.tagName!=='IMG'||(e.complete&&e.naturalWidth>0);
const eb=[...view().querySelectorAll('*')].find(e=>vis(e)&&!e.children.length&&n(e.textContent)===arg);
if(!eb)return {hay:false};
const c=eb.closest('.focus-card,.card,section');const cs=getComputedStyle(c),rc=c.getBoundingClientRect();
const dib=[...c.querySelectorAll('img,svg,canvas')].filter(e=>grande(e)&&cargado(e)).concat([...c.querySelectorAll('*')].filter(e=>{const b=getComputedStyle(e).backgroundImage;return b!=='none'&&b.slice(0,4)==='url('&&grande(e)}));
const txt=[...c.querySelectorAll('*')].find(e=>vis(e)&&!e.children.length&&n(e.textContent));
return {hay:true,caja:R(c),dibujos:dib.map(e=>(e.parentElement.className||e.parentElement.tagName)+' '+Math.round(e.getBoundingClientRect().width)+'x'+Math.round(e.getBoundingClientRect().height)),
  primer_texto:n(txt.textContent).slice(0,40),primer_texto_es_el_rotulo:txt===eb,
  del_borde_de_adentro:Math.round((eb.getBoundingClientRect().top-rc.top-parseFloat(cs.borderTopWidth))*10)/10,
  compacta:document.body.classList.contains('compacta'),desborda:desbordaPagina(),fuera:rc.left<-0.5||rc.right>innerWidth+0.5,
  alto:Math.round(rc.height)};
""")


def hacer_m51(L, W, H, tema):
    async def caso(nueva):
        R = {}
        T = TX[L]
        todo = EST(lang=L, theme=tema)    # los tres pagos de octubre hechos (15,000 + 40,000 + 45,000 = el pago al mes): «Tu próximo pago» en franja
        todo['payments'] = todo['payments'] + [pago('q1', 'a', '2026-10-01', 15000, 9000), pago('q2', 'b', '2026-10-01', 40000, 15000), pago('q3', 'c', '2026-10-01', 45000, 5000)]
        ctx, pg, errs = await nueva(W, H, reloj=RELOJ, tema=tema)

        def mirar(pre, v):
            R['info_' + pre] = v
            R[f'ok_{pre}_control_esta_la_tarjeta'] = v['hay']
            if not v['hay']:
                return
            R[f'ok_{pre}_ningun_dibujo'] = not v['dibujos']
            R[f'ok_{pre}_rotulo_a_22_del_borde'] = v['primer_texto_es_el_rotulo'] and abs(v['del_borde_de_adentro'] - 22) <= 1
            R[f'ok_{pre}_nada_fuera_de_pantalla'] = not v['desborda'] and not v['fuera']
            R[f'ok_{pre}_control_densidad'] = v['compacta'] == (W < 375 or H < 700)   # 6m.3: a 320 × 568 la app va compacta; a 440 × 956, no

        for nombre, e in (('pendiente', EST(lang=L, theme=tema)), ('todo_pagado', todo)):
            await poner(pg, e); await a_pestana(pg, 'today')
            if nombre == 'todo_pagado':
                R['ok_todo_pagado_control_sin_ya_pague'] = await pg.evaluate("()=>!document.querySelector('#view .pila [data-action=pay]')")
            else:
                R['ok_pendiente_control_con_ya_pague'] = await pg.evaluate("()=>!!document.querySelector('#view .pila [data-action=pay]')")
            mirar(f'hoy_{nombre}', await pg.evaluate(M51_JS, T['eb_next']))
            await a_pestana(pg, 'debts')
            mirar(f'deudas_{nombre}', await pg.evaluate(M51_JS, T['eb_total']))
        # ---- siguen: el dibujo de «Armá tu plan» (sin plan) y la taza del consejo de después de pagar
        await poner(pg, EST(lang=L, theme=tema, planDone=False)); await a_pestana(pg, 'debts')
        v = await pg.evaluate(M51_JS, T['st_plan_t'])
        R['info_arma_tu_plan'] = v
        R['ok_arma_tu_plan_sigue_con_dibujo'] = v['hay'] and len(v['dibujos']) == 1
        mirar('deudas_sin_plan', await pg.evaluate(M51_JS, T['eb_total']))
        await poner(pg, EST(lang=L, theme=tema)); await a_pestana(pg, 'today')
        await pg.click('.focus-card [data-action=pay]'); await esperar(pg, 700)
        await pg.click('#sheet [data-action=pay-confirm]'); await esperar(pg, 1500)
        taza = await pg.evaluate(js(r"""const c=document.getElementById('tipCard');if(!c||!vis(c))return null;const i=c.querySelector('.card-art img,.card-art svg');
          return !!i&&vis(i)&&i.getBoundingClientRect().width>=40&&(i.tagName!=='IMG'||i.naturalWidth>0)"""))
        R['ok_despues_de_pagar_sigue_la_taza'] = taza is True
        mirar('hoy_despues_de_pagar', await pg.evaluate(M51_JS, T['eb_next']))
        R['errores'] = errs; await ctx.close()
        return R
    return caso


# ================================================================ lista de casos
def varios(nombre, partes):
    """Un caso que corre varias combinaciones (idioma, ancho, tema) y junta las claves con su prefijo."""
    async def caso(nueva):
        R = {}
        for pre, fn in partes:
            r = await fn(nueva)
            for k, v in r.items():
                if k.startswith('errores'):
                    R.setdefault('errores', []).extend(v or [])
                else:
                    a, _, b = k.partition('_')
                    R[f'{a}_{pre}_{b}'] = v
        return R
    return (nombre, caso)


def combos(pant=PANT + PANT2, idiomas=('es', 'en')):
    return [(L, W, H, tm) for L in idiomas for (W, H, tm) in pant]


CASOS = [
    varios('m1_lista', [(f'{L}{W}{tm[0]}', hacer_m1(L, W, H, tm)) for L, W, H, tm in combos()]),
    varios('m2_cajitas', [(f'{L}{W}_{c}', hacer_m2(L, W, H, c)) for L, W, H, _ in combos(PANT) for c in ('normal', 'no_alcanza')]),
    varios('m3_tema', [(f'{L}{W}', hacer_m3(L, W, H)) for L, W, H, _ in combos(PANT)]),
    varios('m4_consejo', [(f'{L}{W}{tm[0]}', hacer_m4(L, W, H, tm)) for L, W, H, tm in combos()]),
    varios('m51_hoy_deudas', [(f'{L}{W}{tm[0]}', hacer_m51(L, W, H, tm)) for L, W, H, tm in combos(idiomas=('es',))] + [('en320l', hacer_m51('en', 320, 568, 'light')), ('en440d', hacer_m51('en', 440, 956, 'dark'))]),
    varios('m5_dibujos', [(f'{L}{W}{tm[0]}', hacer_m5(L, W, H, tm)) for L, W, H, tm in combos(idiomas=('es',))] + [('en440l', hacer_m5('en', 440, 956, 'light'))]),
]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 'mtest v7.114 (spec 6bq.5b)'))
