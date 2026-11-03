"""v794/am.py · prueba independiente de la v7.94 (spec «## 6am, v7.94», 6am.1 y 6am.2; el contexto es «## 6ai»: la pila de Hoy y su dibujo por tipo).

Regla 12: la escribió un agente que NO construyó la v7.94, solo desde el texto de 6am (y de 6ai.3, 6ai.4.1 y 6ai.4.3), sin leer el código nuevo.
De la app se usa lo que ya existía en la v7.93 para LLEGAR y LEER: el estado en localStorage, sample() (datos de ejemplo cargados como datos
propios: S.demo en false), S.debts, WEBP (para saber QUÉ dibujo salió: el `src` de `.pila-band img` se busca entre los WEBP['pila_*'] de día y de
noche, y no se imprime nunca), los botones data-action pay / pay-confirm, y pilaKey(d) (la nombra el spec 6ai) solo en un control aparte.
La regla de 6am está escrita aquí de nuevo (esperado_id): puesto = lugar entre las deudas de su tipo en el orden de S.debts, con o sin saldo;
dibujo = lista[(mes + puesto) % n]; cuotas que el nombre manda (tele, refri, compu) con su dibujo; las demás cuotas cuentan su puesto solo entre
las cuotas sin nombre que mande y rotan sobre la lista sin los dibujos de las que sí tienen nombre.

Casos (SOLO=ejemplo,tarjetas_ui,meses_tarjeta,meses_otros,mezcla,cuotas elige):
  ejemplo        6am.2 a: datos de ejemplo en noviembre, «Préstamo Popular» y «Carro» dan dibujos distintos (k2 y l2, tabla a mano); se anota el pago
                 de la de arriba con la interfaz y la otra conserva su dibujo (el mismo que en un estado de referencia donde ya estaba arriba); 320 y 440, día y noche.
  tarjetas_ui    6am.2 b con la interfaz: 6 tarjetas pendientes en noviembre, se paga la de arriba una por una; cada una sale con su dibujo, sin repetir,
                 y la que sube conserva el suyo; 7 tarjetas: la 7.ª repite la del puesto 0. 320 y 440, día y noche.
  meses_tarjeta  6am.2 b en cada mes del año: las 6 tarjetas dan los 6 dibujos sin repetir y la 7.ª es igual a la del puesto 0. Para ver la del puesto k
                 se ponen k tarjetas antes con saldo 0 (6am.1.1: el puesto cuenta «con o sin saldo») y la que se mira es la única con pago pendiente.
  meses_otros    lo mismo con 6 préstamos y con 4 cuotas sin nombre que mande (la 5.ª repite la del puesto 0), en cada mes.
  mezcla         el puesto cuenta solo entre las deudas de SU tipo (tarjeta, préstamo y cuotas mezclados).
  cuotas         6am.2 c: «Tele Samsung», «Cocina», «Lavadora» en cada mes: la tele da c2; las otras dos, dibujos distintos entre sí y distintos de c2.
                 Más: otro orden, nombres que mandan los tres dibujos, y que las cuotas con nombre no gastan puesto.
Todo caso también exige cero errores de consola.

ok_control_* pasan con la v7.93 y con la v7.94 (el montaje es el correcto: la deuda que se mira está arriba, los datos llegaron enteros, el dibujo se
reconoce); los demás ok_* son lo nuevo y fallan con la v7.93.
Uso:  cd pruebas && CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python v794/am.py [carpeta de la app]   (por defecto ../app; o APP=carpeta)
"""
import asyncio, copy, json, os, re, sys, traceback, unicodedata

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v790'))
from _v790 import (abrir, est, esperar, cerrar_recorrido, deuda, ok, resultado, es_control, async_playwright,  # noqa: E402
                   CHROME, SOLO, FUENTE, LETRA, BASE, KEY_POR_DEFECTO)

# ---------------------------------------------------------------- lo que dice el spec, escrito a mano (6ai.3.2 y 6ai.4)
LISTA = {'card': ['t3', 't5', 't6', 't7', 't8', 't9b'],
         'loan': ['p2', 'p3', 'p4', 'j', 'k2', 'l2'],
         'cuotas': ['cuotas', 'c2', 'c3', 'c4']}
RELOJ_NOV = '2026-11-15T10:00:00-06:00'


def reloj_mes(mes):
    """Mediados de cada mes, hora de Costa Rica (como v791/pila.py: enero y febrero en 2027)."""
    return f'2026-{mes:02d}-15T10:00:00-06:00' if mes > 2 else f'2027-{mes:02d}-15T10:00:00-06:00'


def cuota_por_nombre(nombre):
    """6ai.4.3, escrita desde el texto: minúsculas, sin tildes, palabras de letras y números, de izquierda a derecha, gana la primera que calce."""
    s = unicodedata.normalize('NFD', (nombre or '').lower())
    s = ''.join(c for c in s if not unicodedata.combining(c))
    for w in re.findall(r'[a-z0-9]+', s):
        if w == 'tele' or w == 'tv' or w.startswith('televis'):
            return 'c2'
        if w == 'refri' or w.startswith('refrigerad'):
            return 'c3'
        if w == 'compu' or w == 'laptop' or w.startswith('computador'):
            return 'c4'
    return None


def esperado_id(debts, d, mes0):
    """6am.1 completo: qué dibujo le toca a la deuda `d` (de la lista `debts`, en el orden de S.debts) en el mes `mes0` (0 a 11)."""
    ty = d['type']
    if ty == 'cuotas':
        por_nombre = cuota_por_nombre(d['name'])
        if por_nombre:
            return por_nombre
        mandados = {cuota_por_nombre(x['name']) for x in debts if x['type'] == 'cuotas'} - {None}
        L = [k for k in LISTA['cuotas'] if k not in mandados] or LISTA['cuotas']
        sin_nombre = [x for x in debts if x['type'] == 'cuotas' and not cuota_por_nombre(x['name'])]
        puesto = [x['id'] for x in sin_nombre].index(d['id'])
        return L[(mes0 + puesto) % len(L)]
    L = LISTA[ty]
    del_tipo = [x['id'] for x in debts if x['type'] == ty]
    return L[(mes0 + del_tipo.index(d['id'])) % len(L)]


# ---------------------------------------------------------------- estados
def est_lista(tipo, nombres, pendiente, **k):
    """Una deuda por nombre, en ese orden; solo la de índice `pendiente` con saldo y pago de este mes; las demás con saldo 0 (siguen en S.debts)."""
    e = est(**k)
    e['debts'] = [deuda(f'x{i}', n, tipo, 200000 if i == pendiente else 0, 10000, 3 + 2 * i) for i, n in enumerate(nombres)]
    e['budget'] = 25000
    return e


def est_pend(tipo, nombres, **k):
    """Todas con saldo y pago pendiente (para pagarlas una por una con la interfaz)."""
    e = est(**k)
    e['debts'] = [deuda(f'x{i}', n, tipo, 200000, 10000, 3 + 2 * i) for i, n in enumerate(nombres)]
    e['budget'] = 10000 * len(nombres) + 15000
    return e


async def poner(pg, e, reloj=None):
    """Otro estado (y otro reloj) en la misma página. El tema y el idioma siguen los de la página."""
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
    await esperar(pg, 350)
    await cerrar_recorrido(pg)


_MUESTRA = {}
MUESTRA_JS = """()=>{const s=sample();s.onboarded=true;s.toured=true;s.tips={today:1,debts:1,savings:1,progress:1,money:1};
  s.name='';s.nameAsked=true;s.demo=false;return JSON.stringify(s)}"""


async def muestra(b):
    """sample() de la app como datos propios (S.demo false), una sola vez, en noviembre."""
    if 'e' not in _MUESTRA:
        ctx = await b.new_context(viewport={'width': 390, 'height': 844}, locale='es-CR', timezone_id='America/Costa_Rica', service_workers='block')
        pg = await ctx.new_page(); await pg.clock.set_fixed_time(RELOJ_NOV)
        await pg.goto(BASE + '/index.html')
        await pg.wait_for_function("()=>typeof sample==='function'")
        _MUESTRA['e'] = json.loads(await pg.evaluate(MUESTRA_JS))
        await ctx.close()
    return copy.deepcopy(_MUESTRA['e'])


# ---------------------------------------------------------------- leer la tarjeta de arriba y su dibujo
LEER = """()=>{const v=document.getElementById('view');const esCopia=c=>c.classList.contains('pila-out')||c.getAttribute('aria-hidden')==='true'||c.inert;
 const c=[...v.querySelectorAll('.focus-card')].find(x=>!esCopia(x));if(!c)return {hay:false,nd:(typeof S!=='undefined'&&S.debts?S.debts.length:0)};
 const band=c.querySelector('.pila-band'),im=band?band.querySelector('img'):null,src=im?(im.currentSrc||im.src):'';
 let id=null,tema=null;if(typeof WEBP!=='undefined')for(const k in WEBP){if(k.indexOf('pila_')!==0)continue;const w=WEBP[k];
   if(w&&w.day===src){id=k.slice(5);tema='day'}else if(w&&w.night===src){id=k.slice(5);tema='night'}}
 let h=0;for(let i=0;i<src.length;i++)h=(h*31+src.charCodeAt(i))|0;
 const l=c.querySelector('.linea'),ttl=c.querySelector('.focus-title'),btn=c.querySelector('[data-action=pay]');
 return {hay:true,banda:!!band,img:!!im,id,tema,h:src?h:null,largo:src.length,
  nombre:l?l.innerText.split('\\n')[0].trim():'',titulo:ttl?ttl.innerText.trim():'',pagar:!!btn,
  nd:(typeof S!=='undefined'&&S.debts?S.debts.length:0),sw:Math.max(document.documentElement.scrollWidth,document.body.scrollWidth),iw:innerWidth}}"""


async def leer(pg):
    return await pg.evaluate(LEER)


async def pagar_tarjeta(pg):
    """«Ya pagué» de la tarjeta de arriba de Hoy y la hoja del pago. Devuelve si la hoja abrió."""
    await pg.click('#view .focus-card [data-action=pay]'); await esperar(pg, 650)
    return await pg.locator('[data-action=pay-confirm]').count() > 0


async def cerrar_hojas(pg):
    for _ in range(5):
        if not await pg.evaluate("document.getElementById('sheet').classList.contains('open')"):
            return
        await pg.keyboard.press('Escape'); await esperar(pg, 500)


async def recorrer(pg, tope=9):
    """Anota con la interfaz el pago de la tarjeta de arriba, una y otra vez, y devuelve lo que se vio arriba antes de cada pago.
    Para si ya no hay botón de pagar, si la hoja no abre o si no cambió la de arriba."""
    vistas = []
    for _ in range(tope):
        L = await leer(pg)
        if not L['hay'] or not L['pagar']:
            break
        if vistas and vistas[-1]['nombre'] == L['nombre']:
            L['atascada'] = True; vistas.append(L); break
        vistas.append(L)
        if not await pagar_tarjeta(pg):
            L['sin_hoja'] = True; break
        await pg.click('[data-action=pay-confirm]'); await esperar(pg, 900); await cerrar_hojas(pg)
    return vistas


def resumir(vistas):
    return [(x['nombre'], x['id'], x['tema']) for x in vistas]


# ================================================================ 6am.2 a · datos de ejemplo
async def c_ejemplo(b):
    R = {'errores': []}
    base = await muestra(b)
    R['info_sample'] = [(d['name'], d['type']) for d in base['debts']]
    tipos = {d['name']: d['type'] for d in base['debts']}
    ok(R, 'control_sample_tiene_popular_y_carro_prestamos', tipos.get('Préstamo Popular') == 'loan' and tipos.get('Carro') == 'loan', tipos)
    # tabla a mano (6am.1.2 con noviembre = mes 10, n = 6): puesto 0 → (10+0)%6 = 4 = k2; puesto 1 → (10+1)%6 = 5 = l2. En el orden de S.debts: Popular antes que Carro.
    orden = [d['name'] for d in base['debts'] if d['type'] == 'loan']
    a_mano = {nombre: LISTA['loan'][(10 + i) % 6] for i, nombre in enumerate(orden)}
    R['info_a_mano'] = a_mano
    ok(R, 'control_tabla_a_mano_popular_k2_carro_l2', a_mano == {'Préstamo Popular': 'k2', 'Carro': 'l2'}, a_mano)
    for W, H in ((440, 956), (320, 568)):
        for tema in ('light', 'dark'):
            k = f'{W}_{"noche" if tema == "dark" else "dia"}'
            ctx, pg, errs = await abrir(b, W, H, base, tema=tema, reloj=RELOJ_NOV)
            debts = await pg.evaluate("()=>JSON.parse(JSON.stringify(S.debts))")
            llaves = await pg.evaluate("()=>Object.fromEntries(S.debts.map(d=>[d.name,pilaKey(d)]))")
            vistas = await recorrer(pg)
            R['info_' + k] = resumir(vistas)
            por_nombre = {x['nombre']: x for x in vistas}
            tema_ok = 'night' if tema == 'dark' else 'day'
            ok(R, f'control_{k}_se_vieron_las_dos_arriba', 'Préstamo Popular' in por_nombre and 'Carro' in por_nombre, [x['nombre'] for x in vistas])
            ok(R, f'control_{k}_todas_con_banda_y_dibujo_reconocido', bool(vistas) and all(x['banda'] and x['img'] and x['id'] for x in vistas),
               [(x['nombre'], x['banda'], x['img'], x['id']) for x in vistas])
            ok(R, f'control_{k}_tema_del_dibujo', all(x['tema'] == tema_ok for x in vistas if x['id']), [(x['nombre'], x['tema']) for x in vistas])
            if 'Préstamo Popular' in por_nombre and 'Carro' in por_nombre:
                p, c = por_nombre['Préstamo Popular'], por_nombre['Carro']
                ok(R, f'{k}_popular_y_carro_dibujos_distintos', p['id'] and c['id'] and p['id'] != c['id'] and p['h'] != c['h'], [p['id'], c['id']])
                ok(R, f'{k}_popular_k2_y_carro_l2_tabla_a_mano', (p['id'], c['id']) == ('k2', 'l2'), [p['id'], c['id']])
            quiero = [esperado_id(debts, next(d for d in debts if d['name'] == x['nombre']), 10) for x in vistas]
            ok(R, f'{k}_cada_tarjeta_el_dibujo_de_6am_1', [x['id'] for x in vistas] == quiero, [(x['nombre'], x['id'], q) for x, q in zip(vistas, quiero)])
            # la que sube al anotar el pago de la de arriba conserva el dibujo que le toca (el que daba pilaKey antes de pagar)
            ok(R, f'control_{k}_pilaKey_antes_igual_al_dibujo_de_despues', all(x['id'] == llaves.get(x['nombre']) for x in vistas),
               [(x['nombre'], x['id'], llaves.get(x['nombre'])) for x in vistas])
            ok(R, f'{k}_sin_desborde', all(x['sw'] <= x['iw'] + 0.5 for x in vistas), [x['sw'] for x in vistas])
            R['errores'] += errs
            await ctx.close()
    # «la otra conserva su mismo dibujo de antes»: estado de referencia donde la de arriba ya no está pendiente (saldo 0, pero sigue en S.debts y cuenta para el puesto)
    ctx, pg, errs = await abrir(b, 440, 956, base, reloj=RELOJ_NOV)
    ref = copy.deepcopy(base)
    for d in ref['debts']:
        if d['name'] in ('Tarjeta BAC', 'Préstamo Popular'):
            d['balance'] = 0
    await poner(pg, ref)
    L = await leer(pg)
    R['info_referencia'] = {k: L.get(k) for k in ('nombre', 'id', 'nd')}
    ok(R, 'control_referencia_arriba_Carro_y_las_3_deudas_siguen', L['nombre'] == 'Carro' and L['nd'] == 3, [L['nombre'], L['nd']])
    ok(R, 'referencia_Carro_l2_el_mismo_de_despues_de_pagar', L['id'] == 'l2', L['id'])
    R['errores'] += errs
    await ctx.close()
    return R


# ================================================================ 6am.2 b · seis tarjetas, con la interfaz
async def c_tarjetas_ui(b):
    R = {'errores': []}
    nombres6 = ['Tarjeta Uno', 'Tarjeta Dos', 'Tarjeta Tres', 'Tarjeta Cuatro', 'Tarjeta Cinco', 'Tarjeta Seis']
    for W, H in ((440, 956), (320, 568)):
        for tema in ('light', 'dark'):
            k = f'{W}_{"noche" if tema == "dark" else "dia"}'
            ctx, pg, errs = await abrir(b, W, H, est_pend('card', nombres6), tema=tema, reloj=RELOJ_NOV)
            vistas = await recorrer(pg, tope=7)
            ids = [x['id'] for x in vistas]
            quiero = [LISTA['card'][(10 + i) % 6] for i in range(6)]
            R['info_' + k] = resumir(vistas)
            ok(R, f'control_{k}_pasaron_las_6_en_orden', [x['nombre'] for x in vistas] == nombres6, [x['nombre'] for x in vistas])
            ok(R, f'control_{k}_dibujo_reconocido_y_tema', all(x['id'] and x['tema'] == ('night' if tema == 'dark' else 'day') for x in vistas), resumir(vistas))
            ok(R, f'{k}_6_dibujos_sin_repetir', len(set(ids)) == 6 and len(set(x['h'] for x in vistas)) == 6, ids)
            ok(R, f'{k}_cada_una_el_de_su_puesto_noviembre', ids == quiero, [ids, quiero])
            ok(R, f'{k}_sin_desborde', all(x['sw'] <= x['iw'] + 0.5 for x in vistas), [x['sw'] for x in vistas])
            R['errores'] += errs
            await ctx.close()
    # la 7.ª repite la del puesto 0
    nombres7 = nombres6 + ['Tarjeta Siete']
    ctx, pg, errs = await abrir(b, 440, 956, est_pend('card', nombres7), reloj=RELOJ_NOV)
    vistas = await recorrer(pg, tope=8)
    ids = [x['id'] for x in vistas]
    R['info_siete'] = resumir(vistas)
    ok(R, 'control_siete_pasaron_las_7_en_orden', [x['nombre'] for x in vistas] == nombres7, [x['nombre'] for x in vistas])
    ok(R, 'siete_la_septima_repite_la_del_puesto_0', len(ids) == 7 and ids[6] == ids[0] and ids[0] is not None and len(set(ids[:6])) == 6, ids)
    ok(R, 'siete_la_septima_con_la_misma_imagen_que_la_primera', len(vistas) == 7 and vistas[6]['h'] == vistas[0]['h'] and vistas[0]['h'] is not None, [x['h'] for x in vistas])
    R['errores'] += errs
    await ctx.close()
    return R


# ================================================================ 6am.2 b · los 12 meses (se mira cada puesto con las de antes en saldo 0)
async def meses_de(b, tipo, nombres, W, H, tema, R, etiqueta, n_lista):
    ctx, pg, errs = await abrir(b, W, H, est_lista(tipo, nombres, 0), tema=tema, reloj=reloj_mes(1))
    tabla = {}
    for mes in range(1, 13):
        ids = []
        for k in range(len(nombres)):
            await poner(pg, est_lista(tipo, nombres, k), reloj_mes(mes))
            L = await leer(pg)
            ok(R, f'control_{etiqueta}_m{mes:02d}_p{k}_arriba_la_pendiente_y_las_demas_siguen',
               L['hay'] and L['nombre'] == nombres[k] and L['nd'] == len(nombres), [L.get('nombre'), L.get('nd')])
            ids.append((L.get('id'), L.get('h'), L.get('tema')))
        tabla[mes] = [x[0] for x in ids]
        quiero = [LISTA[tipo][(mes - 1 + k) % len(LISTA[tipo])] for k in range(len(nombres))]
        primeros = ids[:n_lista]
        ok(R, f'{etiqueta}_mes{mes:02d}_cada_puesto_su_dibujo', [x[0] for x in ids] == quiero, [[x[0] for x in ids], quiero])
        ok(R, f'{etiqueta}_mes{mes:02d}_{n_lista}_distintos_sin_repetir',
           None not in [x[0] for x in primeros] and len(set(x[0] for x in primeros)) == n_lista and len(set(x[1] for x in primeros)) == n_lista, [x[0] for x in primeros])
        if len(nombres) > n_lista:
            ok(R, f'{etiqueta}_mes{mes:02d}_la_siguiente_repite_la_del_puesto_0',
               ids[0][0] is not None and ids[n_lista][0] == ids[0][0] and ids[n_lista][1] == ids[0][1], [ids[n_lista][0], ids[0][0]])
        ok(R, f'control_{etiqueta}_mes{mes:02d}_tema', all(x[2] == ('night' if tema == 'dark' else 'day') for x in ids), [x[2] for x in ids])
    R['info_' + etiqueta] = tabla
    R['errores'] += errs
    await ctx.close()


async def c_meses_tarjeta(b):
    R = {'errores': []}
    n7 = [f'Tarjeta {i + 1}' for i in range(7)]
    await meses_de(b, 'card', n7, 440, 956, 'light', R, 'card_440_dia', 6)
    await meses_de(b, 'card', n7, 320, 568, 'dark', R, 'card_320_noche', 6)
    return R


async def c_meses_otros(b):
    R = {'errores': []}
    await meses_de(b, 'loan', [f'Préstamo {i + 1}' for i in range(7)], 440, 956, 'light', R, 'loan_440_dia', 6)
    # cuatro cuotas sin nombre que mande: rotan sobre la lista entera de 4; la 5.ª repite la del puesto 0
    await meses_de(b, 'cuotas', ['Cocina', 'Lavadora', 'Sillas', 'Cama', 'Mesa'], 440, 956, 'light', R, 'cuotas_440_dia', 4)
    await meses_de(b, 'loan', [f'Préstamo {i + 1}' for i in range(7)], 320, 568, 'dark', R, 'loan_320_noche', 6)
    return R


# ================================================================ el puesto cuenta solo entre las de su tipo
async def c_mezcla(b):
    R = {'errores': []}
    orden = [('card', 'Banco Uno'), ('loan', 'Moto'), ('card', 'Banco Dos'), ('cuotas', 'Cocina'), ('loan', 'Carro'), ('card', 'Banco Tres'),
             ('loan', 'Casa'), ('cuotas', 'Lavadora'), ('card', 'Banco Cuatro')]
    for W, H, tema in ((440, 956, 'light'), (320, 568, 'dark')):
        ctx, pg, errs = await abrir(b, W, H, est(), tema=tema, reloj=RELOJ_NOV)
        for mes in (1, 4, 7, 11):
            vistas = []
            for i, (ty, nom) in enumerate(orden):
                e = est()
                e['debts'] = [deuda(f'x{j}', n, t, 200000 if j == i else 0, 10000, 3 + j) for j, (t, n) in enumerate(orden)]
                e['budget'] = 25000
                await poner(pg, e, reloj_mes(mes))
                L = await leer(pg)
                quiero = esperado_id(e['debts'], e['debts'][i], mes - 1)
                vistas.append((nom, L.get('id'), quiero))
                ok(R, f'control_{W}_m{mes:02d}_{i}_arriba_{re.sub(r"[^a-z]", "", nom.lower())}', L['hay'] and L['nombre'] == nom and L['nd'] == len(orden), [L.get('nombre'), L.get('nd')])
            R[f'info_{W}_m{mes:02d}'] = vistas
            ok(R, f'{W}_{tema}_mes{mes:02d}_puesto_por_tipo', all(v[1] == v[2] for v in vistas), [v for v in vistas if v[1] != v[2]])
        R['errores'] += errs
        await ctx.close()
    return R


# ================================================================ 6am.2 c · cuotas por nombre
async def c_cuotas(b):
    R = {'errores': []}
    ctx, pg, errs = await abrir(b, 440, 956, est(), reloj=reloj_mes(1))
    nombres = ['Tele Samsung', 'Cocina', 'Lavadora']
    sin_c2 = ['cuotas', 'c3', 'c4']
    for mes in range(1, 13):
        mes0 = mes - 1
        sale = []
        for k in range(3):
            await poner(pg, est_lista('cuotas', nombres, k), reloj_mes(mes))
            L = await leer(pg)
            ok(R, f'control_m{mes:02d}_{k}_arriba_{re.sub(r"[^a-z]", "", nombres[k].lower())}', L['hay'] and L['nombre'] == nombres[k] and L['nd'] == 3, [L.get('nombre'), L.get('nd')])
            sale.append((L.get('id'), L.get('h')))
        tele, coc, lav = sale
        ok(R, f'mes{mes:02d}_tele_samsung_da_c2', tele[0] == 'c2', tele[0])
        ok(R, f'mes{mes:02d}_cocina_y_lavadora_distintas_entre_si', coc[0] is not None and lav[0] is not None and coc[0] != lav[0] and coc[1] != lav[1], [coc[0], lav[0]])
        ok(R, f'mes{mes:02d}_ninguna_de_las_dos_es_c2', coc[0] != 'c2' and lav[0] != 'c2' and coc[1] != tele[1] and lav[1] != tele[1], [coc[0], lav[0]])
        # la tabla a mano: la lista sin c2 es [cuotas, c3, c4]; Cocina puesto 0, Lavadora puesto 1
        ok(R, f'mes{mes:02d}_cocina_y_lavadora_con_la_lista_sin_c2', (coc[0], lav[0]) == (sin_c2[mes0 % 3], sin_c2[(mes0 + 1) % 3]),
           [coc[0], lav[0], sin_c2[mes0 % 3], sin_c2[(mes0 + 1) % 3]])
    # otro orden: la tele no gasta puesto (Cocina y Lavadora siguen siendo el 0 y el 1 de las cuotas sin nombre)
    for mes in (1, 6, 11):
        mes0 = mes - 1
        otro = ['Cocina', 'Tele Samsung', 'Lavadora']
        sale = {}
        for k in range(3):
            await poner(pg, est_lista('cuotas', otro, k), reloj_mes(mes))
            L = await leer(pg); sale[otro[k]] = L.get('id')
        ok(R, f'orden2_mes{mes:02d}', sale == {'Cocina': sin_c2[mes0 % 3], 'Tele Samsung': 'c2', 'Lavadora': sin_c2[(mes0 + 1) % 3]}, sale)
    # con los tres nombres que mandan (tele, refri, compu) a las demás les queda solo «cuotas»: se repite y se acepta (6am.1.4)
    for mes in (1, 5):
        tres = ['Tele', 'Refri', 'Compu', 'Cocina', 'Lavadora']
        sale = {}
        for k in range(5):
            await poner(pg, est_lista('cuotas', tres, k), reloj_mes(mes))
            L = await leer(pg); sale[tres[k]] = L.get('id')
        ok(R, f'tres_nombres_mes{mes:02d}', sale == {'Tele': 'c2', 'Refri': 'c3', 'Compu': 'c4', 'Cocina': 'cuotas', 'Lavadora': 'cuotas'}, sale)
    # una cuota con nombre que manda (refri) antes de «Cocina»: no gasta puesto; la lista de las demás es [cuotas, c2, c4]; en febrero (mes 1) Cocina puesto 0 → c2
    await poner(pg, est_lista('cuotas', ['Refrigeradora', 'Cocina'], 1), reloj_mes(2))
    L = await leer(pg)
    ok(R, 'refri_antes_de_cocina_cocina_es_puesto_0', L['nombre'] == 'Cocina' and L['id'] == ['cuotas', 'c2', 'c4'][1 % 3], [L['nombre'], L['id']])
    R['errores'] += errs
    await ctx.close()
    return R


CASOS = [('ejemplo', c_ejemplo), ('tarjetas_ui', c_tarjetas_ui), ('meses_tarjeta', c_meses_tarjeta), ('meses_otros', c_meses_otros),
         ('mezcla', c_mezcla), ('cuotas', c_cuotas)]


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
                     'traza': [l.strip() for l in traceback.format_exc().splitlines() if 'am.py' in l][-4:]}
            malos = resultado(R)
            ctl = [k for k in malos if es_control(k)]
            arr = [k for k in malos if not es_control(k)]
            R['_resultado'] = 'PASA' if not malos else 'FALLA: ' + ', '.join(malos[:12]) + (f' (y {len(malos) - 12} más)' if len(malos) > 12 else '')
            R['_controles'] = 'pasan' if not ctl else 'FALLAN: ' + ', '.join(ctl[:12])
            R['_comprobaciones'] = sum(1 for k in R if k.startswith('ok_'))
            R['_segundos'] = round(asyncio.get_event_loop().time() - t0, 1)
            # son cientos de ok_*: se imprimen solo los que fallan (y sus info_*); los que pasan van contados en _comprobaciones
            R = {k: v for k, v in R.items() if not (k.startswith('ok_') and v)}
            cab = {k: R.pop(k) for k in ('_resultado', '_controles', '_comprobaciones', '_segundos')}
            print(json.dumps({'caso': nombre, **cab, 'app': FUENTE, 'letra': LETRA, **R}, ensure_ascii=False, default=str)[:7000]); sys.stdout.flush()
            resumen[nombre] = {'nuevo': 'pasa' if not arr else 'falla', 'controles': 'pasan' if not ctl else 'fallan',
                               'errores_consola': 'errores de consola' in malos, 'excepcion': 'excepcion' in R}
            if malos:
                fallan.append(nombre)
        await b.close()
    print(json.dumps({'resumen': 'v794/am.py (spec 6am)', 'casos': resumen, 'fallan': fallan}, ensure_ascii=False)); sys.stdout.flush()
    assert not fallan, 'v794/am.py falla: ' + ', '.join(fallan)


if __name__ == '__main__':
    asyncio.run(correr())
