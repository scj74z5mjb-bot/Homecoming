"""pro_respaldo.py · prueba independiente de spec «6bk» (v7.112): el PRO viaja con el respaldo entre teléfonos (6be.4; P116).

Regla 12: la escribe un agente que no construye el arreglo, desde el texto de 6bk.1 y 6bk.2 (y de 6be.4 y 6q.2 R14), sin ver el código nuevo.
Se levanta servidor/local.mjs con node (se mata por su PID) y cada «teléfono» es un contexto aparte con window.HC_RESPALDO=true y window.HC_API.
De la app se usa solo lo que ya existía en la v7.111:
  · para LLEGAR: el estado en localStorage, Ajustes → respaldo (shSettings, shSync), [data-action=sync-on|sync-saved|sync-confirm|sync-pair|
    sync-join|sync-join-go|sync-rot], #syncKey, #syConf, #syncCode, #syIn, #confirmYes, la fila del PRO ([data-action=pf-pro]) y su botón
    ([data-action=pf-toggle]), las cajitas de los grupos (#bgCard [data-g]) con #bgAmt y [data-action=bg-log], las pestañas, syncNow()
    (para no esperar los 2 s del temporizador), y para armar paquetes a mano: syncKeys, syncReq, seal, unseal (como seguridadtest.py).
  · para LEER: lo que ve la persona (Tu plata: #bgCard, sus cajitas, «Lo que anotaste» #bgAll y su hoja; la hoja del PRO; el recorrido
    #tour/#tourT/#tourN; Deudas) y, de apoyo, S.pro, S.proTour, S.salary, SY.
Los esperados salen del spec y de los datos de aquí (grupos de la maqueta A de 6u.6: ₡800,000 = lo básico), nunca de la app.

«Un teléfono con una versión vieja» es la v7.111 DE VERDAD: `git show 2a312312:app/index.html`, servida aparte (o VIEJA=carpeta|index.html).
Esa versión no tiene `pro` en lo compartido; al juntar, sube el plan sin `pro`. El caso «viejo» comprueba en el servidor que de verdad subió
sin `pro` (ok_control_servidor_sin_pro) antes de mirar a los otros.

Casos (SOLO=conectar,cambios,…; un SOLO que no nombra ningún caso falla):
  conectar  A con el PRO prendido, grupos y 2 gastos activa el respaldo; B (PRO apagado) conecta con el código: en B el PRO queda prendido,
            con los mismos grupos y gastos (Tu plata, «Lo que anotaste», la hoja del PRO dice «Apagar el PRO»), y el recorrido del PRO
            («Tus grupos», 1 de N) sale en Tu plata (6bk.1 4; 6be.4).
  cambios   un gasto nuevo en A llega a B; un gasto anotado a la vez en A y otro en B quedan los dos en los dos; apagar el PRO en A lo apaga
            en B (sin cajitas, la hoja dice «Activar el PRO», los gastos se quedan); prenderlo otra vez en A lo prende en B y su recorrido
            sale en Tu plata de B (6bk.1 4, por syncNow).
  viejo     con A y B juntos, la v7.111 conecta y sube lo compartido sin `pro`: A y B conservan el PRO, los grupos y los gastos; después un
            gasto nuevo de A sigue llegando a B; y la v7.111 sube otra vez sin `pro` y A rota la clave: A conserva su PRO (6bk.1 3, al rotar).
  propio    B con su propio PRO y gastos conecta a A sin PRO (A nunca lo tuvo): el plan de A reemplaza el de B (Deudas), pero B conserva su
            PRO, grupos y gastos, también después de otra vuelta del respaldo.
  roto      a lo que llega se le pone un `pro` con gastos rotos (`__proto__`, fecha rota, montos que no valen, grupo o `src` raros), uno bueno
            y uno con HTML en el comercio, y un grupo con HTML en el nombre: entran solo los buenos y nada se ejecuta; un `pro` con `__proto__`
            propio, un `pro` texto y un `pro` lista no se aplican (B conserva su PRO) y el resto del plan sí entra; al conectar («Conectar») un
            teléfono nuevo con `pro` con gastos rotos entran solo los buenos, y con `pro` con `__proto__` conecta sin PRO y sin contaminar nada.

Controles (ok_control_*): pasan también con la v7.111. Son lo que la v7.111 ya hacía (un `pro` roto no se aplica, nada se ejecuta, el plan
del otro entra, B con PRO propio lo conserva: en la v7.111 el PRO nunca viaja) o preparación. Los demás ok_* son el arreglo: fallan con la v7.111.
Todo el caso «propio» es control con la v7.111 (ahí nada borra el PRO de B); se prueba porque el arreglo, al meter `pro` en lo compartido,
lo podría borrar.

Supuesto 1, decidido después en el spec (022d7427, 6bk.1 3): si lo que estaba en el respaldo no traía `pro`, A lo vuelve a subir en esa
misma vuelta sin cambiar nada suyo (ok_servidor_vuelve_a_traer_pro) y un teléfono C que conecta entonces recibe el PRO (ok_c_recibe_pro,
ok_c_tu_plata); la bóveda nueva al rotar también lo trae (6bk.1 1). Supuestos donde el spec no decide: (2) Un `pro` que llega roto entero
(texto, lista, null, `__proto__` propio) cuenta como «sin `pro`»: este teléfono conserva el suyo (6bk.1 3 con R14). (3) Un grupo con HTML en
el nombre queda con el nombre de fábrica (bgGrpClean, como un archivo). (4) Lo «a la vez» es: los dos anotan antes de que ninguno suba.
Prueba de la prueba (7 nov): pasa entera con una maqueta del arreglo hecha aparte (no se sube) y cada mutante de esa maqueta (sin cleanPro en
syncNow o en «Conectar», sin conservar el PRO al llegar sin `pro` en syncNow o al rotar, applyShared que borra el PRO, sin S.proTour) hace
fallar al menos un ok_*.

Uso (desde pruebas/):  CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python v7112/pro_respaldo.py
  APP=carpeta_o_index.html python v7112/pro_respaldo.py   (otra versión de la app; p. ej. la v7.111 para verla fallar)
Reloj fijo (28 oct 2026, 10:00 en Costa Rica). A 390 × 844, de día, en español. Letra normal (no mide nada). No comprobado en iPhone ni WebKit.
Imprime un JSON por caso y termina con assert.
"""
import asyncio, json, os, shutil, socket, subprocess, sys, tempfile, atexit

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..'))
V7111 = '2a312312'


def _carpeta_de(ruta, pref):
    """Un index.html suelto se sirve desde una copia de app/ con ese index.html."""
    d = tempfile.mkdtemp(prefix=pref); atexit.register(shutil.rmtree, d, True)
    shutil.copytree(os.path.join(RAIZ, 'app'), d, dirs_exist_ok=True)
    shutil.copyfile(ruta, os.path.join(d, 'index.html'))
    return d


_app = os.environ.get('APP')
if _app and os.path.isfile(_app):
    os.environ['APP'] = _carpeta_de(_app, 'v7112-app-')
sys.argv = sys.argv[:1]
sys.path.insert(0, os.path.join(AQUI, '..', 'v7100'))
import _v7100  # noqa: E402
from _v7100 import esperar, norm, TX, leer, sale, no_sale, recorrer, quieto  # noqa: E402
from _comun import BASE, KEY_POR_DEFECTO, vigilar, servir, deuda  # noqa: E402
from _v780 import est_base, grp_de, gasto, MAQUETA_A, RELOJ  # noqa: E402
from _v790 import ok, resultado, CHROME, async_playwright  # noqa: E402

SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]


def _vieja():
    v = os.environ.get('VIEJA')
    if v:
        return v if os.path.isdir(v) else _carpeta_de(v, 'v7112-vieja-')
    f = tempfile.NamedTemporaryFile('wb', suffix='.html', delete=False); atexit.register(os.unlink, f.name)
    f.write(subprocess.run(['git', '-C', RAIZ, 'show', V7111 + ':app/index.html'], capture_output=True, check=True).stdout); f.close()
    return _carpeta_de(f.name, 'v7112-vieja-')


_SRV_VIEJA = servir(_vieja())
BASE_VIEJA = f'http://127.0.0.1:{_SRV_VIEJA.server_address[1]}'


def _libre():
    with socket.socket() as s:
        s.bind(('127.0.0.1', 0)); return s.getsockname()[1]


PORT = _libre()
API = f'http://127.0.0.1:{PORT}'

# ---------------------------------------------------------------- textos (spec 6az.4 vía _v7100.TX; los de la hoja del PRO y «Conectar», de la v7.111: «se quedan», 6bk.1 5)
PRO_T1 = norm(TX['es']['pro_t1_t'])                 # «Tus grupos»
PRO_TIT = {norm(TX['es'][k]) for k in ('pro_t1_t', 'pro_t2_t', 'pro_t3_t', 'pro_t4_t')}
PF_ON, PF_OFF = 'Activar el PRO', 'Apagar el PRO'
NOMBRE = {'casa': 'Casa', 'comida': 'Comida', 'pasajes': 'Pasajes o gasolina', 'familia': 'Familia y salud', 'gustos': 'Gustitos'}

# ---------------------------------------------------------------- datos
# Reloj 28 oct; día de pago 24 → el período del PRO va del 24 oct a hoy. Los dos gastos son del período.
G1 = gasto(1, '2026-10-26', 12500, 'comida', 'Súper Palí')
G2 = gasto(2, '2026-10-27', 8000, 'gustos', 'Soda Tere')
TIPS = {'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True}


def fmt(n):
    return f'{n:,}'


def est_A(pro=True):
    """A: salario ₡1,150,000, lo básico ₡800,000 (= los grupos de la maqueta A), una deuda; con el PRO prendido, grupos y 2 gastos."""
    e = est_base(grp=grp_de(MAQUETA_A), gastos=[dict(G1), dict(G2)], on=True)
    e['debts'] = [deuda('dA', 'Tarjeta Ana', 'card', 200000, 10000, 15)]
    e['tips'] = dict(TIPS); e['toured'] = True
    if not pro:
        del e['pro']
    return e


def est_B(pro_on=False, propio=False):
    """B: otro plan (salario y lo básico distintos, una deuda propia); PRO apagado sin grupos, o (propio) su PRO prendido con los grupos y
    los 2 gastos de la maqueta."""
    e = est_base(on=pro_on, salary=1000000, essentials=800000 if propio else 700000, name='Beto')
    e['debts'] = [deuda('dB', 'Préstamo Beto', 'loan', 500000, 25000, 10, apr=18)]
    e['tips'] = dict(TIPS); e['toured'] = True
    if propio:
        e['pro'] = {'on': True, 'g': [dict(G1), dict(G2)], 'q': {'on': False, 'a': 0}, 'grp': grp_de(MAQUETA_A)}
    return e


# ---------------------------------------------------------------- teléfonos
INIT = f"window.HC_RESPALDO=true;window.HC_API='{API}';window.__hits=[];window.__h=function(n){{window.__hits.push(n)}};"


async def tel(b, est_=None, base=None):
    base = base or BASE
    ctx = await b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2, is_mobile=True, has_touch=True,
                              locale='es-CR', timezone_id='America/Costa_Rica', service_workers='block', reduced_motion='reduce',
                              color_scheme='light')
    ctx.set_default_timeout(15000); ctx.set_default_navigation_timeout(60000)
    await ctx.add_init_script(INIT)
    pg = await ctx.new_page(); errs = []; vigilar(pg, errs)
    await pg.clock.set_fixed_time(RELOJ)
    if est_ is not None:
        e = dict(est_); e['theme'] = 'light'; e['lang'] = 'es'
        await pg.goto(base + '/manifest.webmanifest')
        await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY_POR_DEFECTO, json.dumps(e, ensure_ascii=False)])
    await pg.goto(base + '/index.html')
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await esperar(pg, 500)
    return ctx, pg, errs


ESTADO = r"""()=>{const P=S.pro&&typeof S.pro==='object'&&!Array.isArray(S.pro)?S.pro:null;
  return {on:!!P&&P.on===true,hay:!!P,g:P&&Array.isArray(P.g)?P.g.map(x=>x&&typeof x==='object'?String(x.id):typeof x).sort():null,
    grp:P&&Array.isArray(P.grp)?P.grp.map(x=>x&&x.id+':'+x.a+':'+(x.n||'')).join(','):null,
    proTour:S.proTour===undefined?null:S.proTour,tab,sy:!!SY,salary:S.salary,ess:S.essentials,debts:(S.debts||[]).map(d=>d.name),
    sucio:({}).polluted!==undefined||Object.getPrototypeOf(S)!==Object.prototype||(!!P&&Object.getPrototypeOf(P)!==Object.prototype),
    hits:(window.__hits||[]).slice()}}"""


async def S_(pg):
    return await pg.evaluate(ESTADO)


async def sin_recorrido(pg):
    """Si hay un recorrido abierto (no el que se está probando), se cierra con «Saltar» para poder tocar lo de abajo."""
    sk = pg.locator('#tourSkip')
    if await leer(pg) is not None and await sk.count() and await sk.first.is_visible():
        await sk.first.click(); await esperar(pg, 500)


async def ir(pg, tb):
    await sin_recorrido(pg)
    if await pg.evaluate("()=>tab") != tb:
        await pg.click(f'.tabs [data-tab={tb}]'); await esperar(pg, 500)


async def sync(pg):
    """Una vuelta del respaldo ya (sin esperar los 2 s del temporizador). Devuelve syncMsg ('' si salió bien)."""
    return await pg.evaluate("async()=>{clearTimeout(syncT);await syncIdle();await syncNow();await syncIdle();clearTimeout(syncT);return syncMsg}")


async def activar(pg):
    """Ajustes → Tu respaldo → «Activar», «Ya la guardé», las 4 últimas, «Confirmar». Devuelve la clave."""
    await pg.evaluate("()=>{closeSheet(true);shSettings();shSync()}"); await esperar(pg, 400)
    await pg.click('[data-action=sync-on]'); await esperar(pg, 300)
    key = (await pg.inner_text('#syncKey')).strip()
    await pg.click('[data-action=sync-saved]'); await esperar(pg, 300)
    await pg.fill('#syConf', key[-4:]); await pg.click('[data-action=sync-confirm]')
    await pg.wait_for_function("()=>!!SY&&SY.ver>=1&&!syncBusy", timeout=20000); await esperar(pg, 300)
    await pg.evaluate("()=>{closeSheet(true);clearTimeout(syncT)}"); await esperar(pg, 300)
    return key


async def codigo(pg):
    """«Conectar otro teléfono» en A: el código de 10 caracteres."""
    await pg.evaluate("()=>{closeSheet(true);shSettings();shSync()}"); await esperar(pg, 400)
    await pg.click('[data-action=sync-pair]')
    await pg.wait_for_selector('#syncCode', timeout=20000)
    c = (await pg.inner_text('#syncCode')).strip()
    await pg.evaluate("()=>closeSheet(true)"); await esperar(pg, 300)
    return c


async def conectar(pg, code, desde_bienvenida=False):
    """«Ya uso Homecoming en otro teléfono» (bienvenida) o Ajustes → Tu respaldo → «Conectar»; si pregunta si reemplaza, «Sí»."""
    if desde_bienvenida:
        await pg.click('.linkbtn[data-action=sync-join]')
    else:
        await pg.evaluate("()=>{closeSheet(true);shSettings();shSync()}"); await esperar(pg, 400)
        await pg.click('[data-action=sync-join]')
    await esperar(pg, 400)
    await pg.fill('#syIn', code); await pg.click('[data-action=sync-join-go]')
    t0 = asyncio.get_event_loop().time()
    while asyncio.get_event_loop().time() - t0 < 25:
        await esperar(pg, 250)
        if await pg.evaluate("()=>askOpen()"):
            await pg.click('#confirmYes'); continue
        if await pg.evaluate("()=>!!SY&&!sheetOpen()&&!askOpen()"):
            break
        err = await pg.evaluate("()=>{const e=document.getElementById('syErr');return e?e.textContent:''}")
        if err:
            return err
    await esperar(pg, 600)
    await pg.evaluate("()=>clearTimeout(syncT)")
    return ''


PANT = r"""()=>{const T=e=>e?e.innerText.replace(/[\s  ]+/g,' ').trim():'';const c=document.getElementById('bgCard');
  if(!c)return {card:false,g:{}};const g={};c.querySelectorAll('[data-g]').forEach(e=>{g[e.dataset.g]=T(e)});
  return {card:true,big:T(c.querySelector('.big')),g,all:T(document.getElementById('bgAll'))}}"""


async def tu_plata(pg):
    await ir(pg, 'savings')
    return await pg.evaluate(PANT)


async def lista(pg):
    """«Lo que anotaste ›»: el texto de la hoja (lo que la persona ve de cada gasto)."""
    await ir(pg, 'savings')
    if not await pg.query_selector('#bgAll'):
        return ''
    await pg.click('#bgAll'); await esperar(pg, 600)
    t = await pg.evaluate("()=>{const s=document.getElementById('sheet');return s?s.innerText.replace(/[\\s\\u00a0\\u202f]+/g,' '):''}")
    await pg.evaluate("()=>closeSheet(true)"); await esperar(pg, 400)
    return t


async def hoja_pro(pg):
    """La hoja del PRO: el texto de su botón («Activar el PRO» o «Apagar el PRO»)."""
    await ir(pg, 'savings')
    await pg.click('#view [data-action=pf-pro]'); await esperar(pg, 600)
    t = norm(await pg.evaluate("()=>{const e=document.querySelector('#sheetBody [data-action=pf-toggle]');return e?e.innerText:''}"))
    await pg.evaluate("()=>closeSheet(true)"); await esperar(pg, 400)
    return t


async def toggle_pro(pg):
    """El camino normal: Tu plata, la fila del PRO, el botón de la hoja."""
    await ir(pg, 'savings')
    await pg.click('#view [data-action=pf-pro]'); await esperar(pg, 600)
    await pg.click('#sheetBody [data-action=pf-toggle]'); await esperar(pg, 900)


async def anotar(pg, g, monto):
    """Tocar la cajita del grupo, escribir el monto, «Anotar». False si la cajita no está (sin el PRO prendido y con grupos no hay)."""
    await ir(pg, 'savings')
    if not await pg.query_selector(f'#bgCard [data-g={g}]'):
        return False
    await pg.click(f'#bgCard [data-g={g}]'); await esperar(pg, 500)
    await pg.fill('#bgAmt', str(monto)); await pg.click('[data-action=bg-log]')
    await pg.evaluate("()=>clearTimeout(syncT)")   # «a la vez»: que no suba solo antes de que el otro también anote
    await esperar(pg, 500)
    await pg.evaluate("()=>{closeSheet(true);clearTimeout(syncT)}"); await esperar(pg, 300)
    return True


async def pendiente_fuera(pg):
    """Si el recorrido del PRO quedó pendiente al conectar (lo prueba «conectar»), se ve aquí y se salta, para que no tape lo que sigue."""
    await ir(pg, 'today'); await pg.click('.tabs [data-tab=savings]')
    if await sale(pg, 4000):
        await sin_recorrido(pg)
    await ir(pg, 'today')


def caj(P, g, queda, de):
    """La cajita del grupo dice lo que queda y «de ₡X» (6u.4)."""
    s = (P.get('g') or {}).get(g, '')
    return fmt(queda) in s and ('de ₡' + fmt(de)) in s


def grupos_ok(P, spent, nombres=None):
    """Las 5 cajitas con lo que queda = monto del grupo − lo gastado en el período, y el nombre de cada grupo."""
    nombres = nombres or NOMBRE
    return P.get('card') and all(caj(P, g, MAQUETA_A[g] - spent.get(g, 0), MAQUETA_A[g]) and nombres[g] in P['g'].get(g, '') for g in MAQUETA_A)


async def recorrido_pro(pg):
    """Ir a Tu plata (desde Hoy) y ver si sale el recorrido del PRO; si sale, terminarlo. Devuelve (primer paso, títulos)."""
    await ir(pg, 'today'); await esperar(pg, 300)
    await pg.click('.tabs [data-tab=savings]')
    p = await sale(pg, 7000)
    pasos = await recorrer(pg, p) if p else []
    await esperar(pg, 600)
    return p, [norm(x['t']) for x in pasos]


async def servidor_trae_pro(pg):
    """Lo que hay ahora en la bóveda (se abre con la clave de este teléfono): ¿trae `pro`?"""
    return await pg.evaluate("""async()=>{const K=await syncKeys(SY.r),g=await syncReq('GET','/v/'+K.vid,null,K.tok);if(g.s!==200)return 'http '+g.s;
      const o=await unseal(K.key,g.d,K.vid);return Object.prototype.hasOwnProperty.call(o,'pro')}""")


INYECTAR = """async ([proJSON, extra])=>{const K=await syncKeys(SY.r),g=await syncReq('GET','/v/'+K.vid,null,K.tok);if(g.s!==200)return g.s;
  const o=await unseal(K.key,g.d,K.vid);if(proJSON===null)delete o.pro;else o.pro=JSON.parse(proJSON);Object.assign(o,JSON.parse(extra||'{}'));
  const p=await syncReq('PUT','/v/'+K.vid,Object.assign({base:g.d.ver},await seal(K.key,o,K.vid)),K.tok);return p.s}"""


async def inyectar(pg, pro_json, extra=None):
    """Sube a la bóveda, sellado con la clave de este teléfono, lo compartido de ahora con `pro` cambiado por pro_json (texto JSON, para poder
    llevar un `__proto__` propio) y `extra` (otros campos). Como un teléfono dañado o un atacante con la clave (seguridadtest.py)."""
    return await pg.evaluate(INYECTAR, [pro_json, json.dumps(extra or {})])


async def par(b, R, est_b):
    """A (PRO prendido, grupos, 2 gastos) activa el respaldo; B conecta con el código desde Ajustes. Devuelve (ctxs, A, B)."""
    ca, A, ea = await tel(b, est_A())
    await activar(A)
    ok(R, 'control_a_activado', await A.evaluate("()=>!!SY&&SY.ver>=1"))
    code = await codigo(A)
    cb, B, eb = await tel(b, est_b)
    err = await conectar(B, code)
    sb = await S_(B)
    ok(R, 'control_b_conectado', not err and sb['sy'] and 'Tarjeta Ana' in sb['debts'], {'err': err, 'S': sb})
    return [(ca, ea), (cb, eb)], A, B


async def cerrar(R, ctxs):
    for c, e in ctxs:
        R['errores'] += [x for x in e if 'Failed to load resource' not in x][:3]
        await c.close()


# ---------------------------------------------------------------- casos
async def c_conectar(b):
    R = {'errores': []}
    ctxs = []
    try:
        ctxs, A, B = await par(b, R, est_B(pro_on=False))
        s = await S_(B)
        R['info_b_estado'] = s
        ok(R, 'b_pro_prendido', s['on'], s)
        ok(R, 'b_mismos_gastos', s['g'] == ['x1', 'x2'], s['g'])
        ok(R, 'b_mismos_grupos', s['grp'] == ','.join(f'{g}:{a}:' for g, a in MAQUETA_A.items()), s['grp'])
        ok(R, 'b_recorrido_pendiente', s['proTour'] == 1, s['proTour'])
        p, tit = await recorrido_pro(B)
        ok(R, 'b_recorrido_pro_sale_en_tu_plata', bool(p) and norm(p['t']) == PRO_T1 and p['n'].startswith('1 de'), p and (p['t'], p['n']))
        P = await tu_plata(B)
        R['info_b_tu_plata'] = P
        ok(R, 'b_tu_plata_cajitas', grupos_ok(P, {'comida': 12500, 'gustos': 8000}), P)
        ok(R, 'b_tu_plata_total', fmt(800000 - 20500) in P.get('big', ''), P.get('big'))
        L = await lista(B)
        ok(R, 'b_lo_que_anotaste', 'Súper Palí' in L and 'Soda Tere' in L and fmt(12500) in L and fmt(8000) in L, L[:300])
        h = await hoja_pro(B)
        ok(R, 'b_hoja_pro_dice_apagar', h == PF_OFF, h)
        sa = await S_(A)
        ok(R, 'control_a_conserva', sa['on'] and sa['g'] == ['x1', 'x2'], sa)
        ok(R, 'control_nada_se_ejecuta', not (await S_(B))['hits'] and not (await S_(B))['sucio'])
    finally:
        await cerrar(R, ctxs)
    return R


async def c_cambios(b):
    R = {'errores': []}
    ctxs = []
    try:
        ctxs, A, B = await par(b, R, est_B(pro_on=False))
        s = await S_(B)
        ok(R, 'b_recibe_pro', s['on'] and s['g'] == ['x1', 'x2'], s)
        await pendiente_fuera(B)   # el del PRO pendiente ya lo prueba «conectar»
        # 1) un gasto nuevo en A llega a B
        ok(R, 'control_a_pudo_anotar', await anotar(A, 'comida', 5000))
        ga = (await S_(A))['g']
        ok(R, 'control_a_anoto', ga is not None and len(ga) == 3, ga)
        m1, m2 = await sync(A), await sync(B)
        s = await S_(B)
        ok(R, 'b_recibe_gasto_nuevo', s['g'] == ga, {'A': ga, 'B': s['g']})
        P = await tu_plata(B)
        ok(R, 'b_tu_plata_gasto_nuevo', caj(P, 'comida', 250000 - 12500 - 5000, 250000), P.get('g', {}).get('comida'))
        # 2) a la vez: uno en A, otro en B, antes de que ninguno suba
        await ir(B, 'today')
        ok(R, 'control_a_pudo_anotar_2', await anotar(A, 'familia', 2000))
        ok(R, 'b_pudo_anotar', await anotar(B, 'pasajes', 3000))
        for pg in (A, B, A, B):
            R.setdefault('info_sync', []).append(await sync(pg))
        sa, sb = await S_(A), await S_(B)
        ok(R, 'a_la_vez_quedan_los_dos', sa['g'] == sb['g'] and sa['g'] is not None and len(sa['g']) == 5, {'A': sa['g'], 'B': sb['g']})
        gast = {'comida': 17500, 'gustos': 8000, 'familia': 2000, 'pasajes': 3000}
        PA, PB = await tu_plata(A), await tu_plata(B)
        ok(R, 'a_la_vez_tu_plata_A', grupos_ok(PA, gast), PA)
        ok(R, 'a_la_vez_tu_plata_B', grupos_ok(PB, gast), PB)
        ok(R, 'a_la_vez_lo_que_anotaste', fmt(30500) in PA.get('all', '') and fmt(30500) in PB.get('all', ''), {'A': PA.get('all'), 'B': PB.get('all')})
        # 3) apagar el PRO en A lo apaga en B; los gastos se quedan guardados (R14)
        await ir(B, 'today')
        await toggle_pro(A); await sin_recorrido(A)
        ok(R, 'control_a_apagado', not (await S_(A))['on'])
        await sync(A); await sync(B)
        sb = await S_(B)
        ok(R, 'apagar_en_A_apaga_en_B', sb['hay'] and not sb['on'], sb)
        ok(R, 'apagado_gastos_se_quedan', sb['g'] == sa['g'], {'antes': sa['g'], 'despues': sb['g']})
        PB = await tu_plata(B)
        ok(R, 'apagado_B_sin_cajitas', PB.get('card') and not PB.get('g') and fmt(30500) in PB.get('all', ''), PB)
        h = await hoja_pro(B)
        ok(R, 'apagado_B_hoja_dice_activar', h == PF_ON, h)
        vio = set()
        await ir(B, 'today'); await B.click('.tabs [data-tab=savings]')
        t0 = asyncio.get_event_loop().time()
        while asyncio.get_event_loop().time() - t0 < 3.5:
            x = await leer(B)
            if x:
                vio.add(norm(x['t']))
            await esperar(B, 200)
        ok(R, 'control_apagado_sin_recorrido_pro', not (vio & PRO_TIT), sorted(vio))
        # 4) prenderlo otra vez en A: en B queda prendido y su recorrido sale en Tu plata (6bk.1 4, por syncNow)
        await ir(B, 'today')
        await toggle_pro(A); await esperar(A, 1500); await sin_recorrido(A)
        ok(R, 'control_a_prendido', (await S_(A))['on'])
        await sync(A); await sync(B)
        sb = await S_(B)
        ok(R, 'prender_en_A_prende_en_B', sb['on'] and sb['proTour'] == 1, sb)
        p, tit = await recorrido_pro(B)
        ok(R, 'prender_en_A_recorrido_en_B', bool(p) and norm(p['t']) == PRO_T1, p and (p['t'], p['n']))
        PB = await tu_plata(B)
        ok(R, 'prender_en_A_cajitas_en_B', grupos_ok(PB, gast), PB)
        ok(R, 'control_nada_se_ejecuta', not sb['hits'] and not sb['sucio'])
    finally:
        await cerrar(R, ctxs)
    return R


async def c_viejo(b):
    R = {'errores': []}
    ctxs = []
    try:
        ctxs, A, B = await par(b, R, est_B(pro_on=False))
        s = await S_(B)
        ok(R, 'b_recibe_pro', s['on'] and s['g'] == ['x1', 'x2'], s)
        await pendiente_fuera(B)
        # la v7.111 de verdad conecta desde la bienvenida y sube lo compartido (con un cambio suyo: el salario)
        code = await codigo(A)
        cv, V, ev = await tel(b, None, BASE_VIEJA)
        ctxs.append((cv, ev))
        err = await conectar(V, code, desde_bienvenida=True)
        ok(R, 'control_vieja_conectada', not err and await V.evaluate("()=>!!SY&&!onb()"), err)
        R['info_vieja_tiene_pro_en_lo_compartido'] = await V.evaluate("()=>typeof SH_KEYS!=='undefined'&&SH_KEYS.includes('pro')")
        await V.evaluate("()=>{S.salary=1200000;save(true)}")
        R['info_sync_vieja'] = await sync(V)
        ok(R, 'control_servidor_sin_pro', await servidor_trae_pro(A) is False, 'la v7.111 tenía que subir sin pro')
        # 6bk.1 3 (spec 022d7427): si lo del respaldo no traía `pro`, A lo vuelve a subir en esa misma vuelta, sin cambiar nada suyo,
        # y un teléfono C que conecta en ese momento recibe el PRO
        R['info_sync_a_tras_vieja'] = await sync(A)
        ok(R, 'servidor_vuelve_a_traer_pro', await servidor_trae_pro(A) is True, 'una vuelta de A sin cambios suyos')
        code = await codigo(A)
        cc, C, ec = await tel(b); ctxs.append((cc, ec))
        err = await conectar(C, code, desde_bienvenida=True)
        sc = await S_(C)
        ok(R, 'control_c_conectado', not err and sc['sy'] and 'Tarjeta Ana' in sc['debts'], {'err': err, 'S': sc})
        ok(R, 'c_recibe_pro', sc['on'] and sc['g'] == ['x1', 'x2'] and sc['grp'] == ','.join(f'{g}:{a}:' for g, a in MAQUETA_A.items()), sc)
        # C acaba de conectar desde la bienvenida: su recorrido de Hoy está pendiente y taparía las pestañas; se dibuja Tu plata sin tocarlas
        await C.evaluate("()=>{tab='savings';render(true)}"); await esperar(C, 500)
        PC = await C.evaluate(PANT)
        ok(R, 'c_tu_plata', grupos_ok(PC, {'comida': 12500, 'gustos': 8000}), PC)
        for pg in (A, B, A, B):
            await sync(pg)
        sa, sb = await S_(A), await S_(B)
        ok(R, 'control_llega_lo_de_la_vieja', sa['salary'] == 1200000 and sb['salary'] == 1200000, {'A': sa['salary'], 'B': sb['salary']})
        ok(R, 'control_a_conserva_pro', sa['on'] and sa['g'] == ['x1', 'x2'] and sa['grp'] is not None, sa)
        ok(R, 'b_conserva_pro', sb['on'] and sb['g'] == ['x1', 'x2'] and sb['grp'] == sa['grp'], sb)
        PA, PB = await tu_plata(A), await tu_plata(B)
        ok(R, 'control_a_tu_plata', grupos_ok(PA, {'comida': 12500, 'gustos': 8000}), PA)
        ok(R, 'b_tu_plata', grupos_ok(PB, {'comida': 12500, 'gustos': 8000}), PB)
        ok(R, 'servidor_sigue_con_pro', await servidor_trae_pro(A) is True)
        # después de la vieja, un gasto nuevo de A sigue llegando a B
        ok(R, 'control_a_pudo_anotar', await anotar(A, 'comida', 5000))
        await sync(A); await sync(B)
        sa, sb = await S_(A), await S_(B)
        ok(R, 'despues_gasto_nuevo_llega', sb['g'] == sa['g'] and len(sa['g'] or []) == 3, {'A': sa['g'], 'B': sb['g']})
        PB = await tu_plata(B)
        ok(R, 'despues_tu_plata_B', caj(PB, 'comida', 250000 - 17500, 250000), PB.get('g', {}).get('comida'))
        # la vieja sube otra vez sin pro y A rota la clave (syncConfirm junta lo último de la bóveda vieja)
        # la v7.111 solo saca `pro` cuando su copia común ya lo traía y no cambió: primero una vuelta que lo ve, después una con un cambio
        await sync(V)
        await V.evaluate("()=>{S.salary=1250000;save(true)}")
        await sync(V)
        ok(R, 'control_servidor_sin_pro_otra_vez', await servidor_trae_pro(A) is False)
        g_antes = sa['g']
        await A.evaluate("()=>{closeSheet(true);shSettings();shSync()}"); await esperar(A, 400)
        await A.click('[data-action=sync-rot]'); await esperar(A, 400); await A.click('#confirmYes'); await esperar(A, 400)
        key2 = (await A.inner_text('#syncKey')).strip()
        await A.click('[data-action=sync-saved]'); await esperar(A, 300)
        await A.fill('#syConf', key2[-4:]); await A.click('[data-action=sync-confirm]')
        await A.wait_for_function("()=>!!SY&&SY.ver>=1&&!syncBusy", timeout=20000); await esperar(A, 800)
        await A.evaluate("()=>{closeSheet(true);clearTimeout(syncT)}")
        sa = await S_(A)
        ok(R, 'control_rotar_trae_lo_ultimo', sa['salary'] == 1250000, sa['salary'])
        ok(R, 'control_rotar_a_conserva_pro', sa['on'] and sa['g'] == g_antes and sa['grp'] is not None, {'antes': g_antes, 'S': sa})
        PA = await tu_plata(A)
        ok(R, 'control_rotar_a_tu_plata', grupos_ok(PA, {'comida': 17500, 'gustos': 8000}), PA)
        ok(R, 'rotar_clave_nueva_trae_pro', await servidor_trae_pro(A) is True)
        ok(R, 'control_nada_se_ejecuta', not sa['hits'] and not sb['hits'] and not sa['sucio'] and not sb['sucio'])
    finally:
        await cerrar(R, ctxs)
    return R


async def c_propio(b):
    R = {'errores': []}
    ctxs = []
    try:
        ca, A, ea = await tel(b, est_A(pro=False)); ctxs.append((ca, ea))
        ok(R, 'control_a_sin_pro', not (await S_(A))['hay'])
        await activar(A)
        ok(R, 'control_servidor_sin_pro', await servidor_trae_pro(A) is False)
        code = await codigo(A)
        cb, B, eb = await tel(b, est_B(propio=True)); ctxs.append((cb, eb))
        s0 = await S_(B)
        ok(R, 'control_b_antes', s0['on'] and s0['g'] == ['x1', 'x2'], s0)
        err = await conectar(B, code)
        s = await S_(B)
        ok(R, 'control_b_conectado', not err and s['sy'], err)
        ok(R, 'control_plan_de_A_reemplaza', s['debts'] == ['Tarjeta Ana'] and s['salary'] == 1150000, s)
        ok(R, 'control_b_conserva_pro', s['on'] and s['g'] == ['x1', 'x2'] and s['grp'] == s0['grp'], s)
        await ir(B, 'debts')
        dtx = await B.evaluate("()=>document.getElementById('view').innerText")
        ok(R, 'control_deudas_de_A', 'Tarjeta Ana' in dtx and 'Préstamo Beto' not in dtx, dtx[:200])
        P = await tu_plata(B)
        ok(R, 'control_b_tu_plata', grupos_ok(P, {'comida': 12500, 'gustos': 8000}), P)
        h = await hoja_pro(B)
        ok(R, 'control_b_hoja_pro', h == PF_OFF, h)
        for pg in (B, A, B, A):
            await sync(pg)
        s = await S_(B)
        ok(R, 'control_otra_vuelta_b_conserva', s['on'] and s['g'] == ['x1', 'x2'] and s['grp'] == s0['grp'], s)
        R['info_a_despues'] = await S_(A)
        ok(R, 'control_nada_se_ejecuta', not s['hits'] and not s['sucio'])
    finally:
        await cerrar(R, ctxs)
    return R


def _pro(g, on=True, grp=None):
    return {'on': on, 'g': g, 'q': {'on': False, 'a': 0}, 'grp': grp if grp is not None else grp_de(MAQUETA_A)}


ROTOS = [
    '{"__proto__":{"polluted":1},"id":"m1","d":"2026-10-27","a":1000,"k":"comida","m":"","src":"mano"}',
    json.dumps({'id': 'm2', 'd': '2026-02-30', 'a': 1000, 'k': 'comida', 'm': '', 'src': 'mano'}),
    json.dumps({'id': 'm3', 'd': '2026-10-27', 'a': -5, 'k': 'comida', 'm': '', 'src': 'mano'}),
    json.dumps({'id': 'm4', 'd': '2026-10-27', 'a': 1.5, 'k': 'comida', 'm': '', 'src': 'mano'}),
    json.dumps({'id': 'm5', 'd': '2026-10-27', 'a': 1000, 'k': 'xx', 'm': '', 'src': 'mano'}),
    json.dumps({'id': 'm6', 'd': '2026-10-27', 'a': 1000, 'k': 'comida', 'm': '', 'src': 'raro'}),
    json.dumps({'id': 'm7', 'd': '2026-10-27', 'a': 1e12, 'k': 'comida', 'm': '', 'src': 'mano'}),
    json.dumps({'id': 'm8', 'd': '2026-10-27T00:00', 'a': 1000, 'k': 'comida', 'm': '', 'src': 'mano'}),
    '"hola"', 'null', '[1,2]',
]
X8 = {'id': 'x8', 'd': '2026-10-27', 'a': 4000, 'k': 'comida', 'm': 'Feria', 'src': 'mano'}
X9M = "<img src=x onerror=__h('m')>"
X9 = {'id': 'x9', 'd': '2026-10-27', 'a': 1000, 'k': 'gustos', 'm': X9M, 'src': 'pegado'}


def pro_json(pro, extra_g=()):
    """El texto JSON de un pro, con gastos rotos (texto) agregados a la lista."""
    t = json.dumps(pro, ensure_ascii=False)
    if extra_g:
        t = t.replace('"g": [', '"g": [' + ','.join(extra_g) + (',' if pro['g'] else ''), 1)
    json.loads(t)   # tiene que seguir siendo JSON
    return t


async def c_roto(b):
    R = {'errores': []}
    ctxs = []
    try:
        # B con su propio PRO igual al de A: así lo de antes es lo mismo en la v7.111 (donde no viaja) y en la nueva
        ctxs, A, B = await par(b, R, est_B(propio=True))
        s0 = await S_(B)
        ok(R, 'control_b_antes', s0['on'] and s0['g'] == ['x1', 'x2'], s0)
        await pendiente_fuera(B)
        # 1) gastos rotos, uno bueno, uno con HTML en el comercio; un grupo renombrado y otro con HTML en el nombre
        grp = grp_de(MAQUETA_A, nombres={'casa': 'Alquiler', 'comida': "<img src=x onerror=__h('grp')>"})
        st = await inyectar(A, pro_json(_pro([dict(G1), dict(G2), X8, X9], grp=grp), ROTOS))
        ok(R, 'control_inyectado_1', st == 200, st)
        R['info_sync_1'] = await sync(B)
        s = await S_(B)
        ok(R, 'roto_entran_los_buenos', s['g'] == ['x1', 'x2', 'x8', 'x9'], s['g'])
        ok(R, 'control_roto_no_entran_los_rotos', s['g'] is not None and not any(x.startswith('m') or x in ('string', 'object', 'number') for x in s['g']), s['g'])
        ok(R, 'control_roto_pro_sigue_prendido', s['on'], s)
        P = await tu_plata(B)
        nom = dict(NOMBRE, casa='Alquiler')
        ok(R, 'roto_tu_plata_buenos', grupos_ok(P, {'comida': 16500, 'gustos': 9000}, nom), P)
        ok(R, 'control_roto_nombre_html_no_se_ve', '<img' not in (P.get('g') or {}).get('comida', ''), P.get('g', {}).get('comida'))
        L = await lista(B)
        ok(R, 'roto_lista_buenos', 'Feria' in L and X9M in L, L[:400])
        s = await S_(B)
        ok(R, 'control_roto_nada_se_ejecuta', not s['hits'] and not s['sucio'], s)
        g1 = s['g']
        # 2) pro con __proto__ propio (y apagado): no se aplica; el resto (salario) sí entra
        for i, (k, pj, sal) in enumerate((('proto', '{"__proto__":{"polluted":1},"on":false,"g":[],"q":{"on":false,"a":0}}', 1210000),
                                          ('texto', '"x"', 1220000), ('lista', '[{"on":false}]', 1230000), ('null', 'null', 1240000)), 2):
            st = await inyectar(A, pj, {'salary': sal})
            ok(R, f'control_inyectado_{k}', st == 200, st)
            R[f'info_sync_{k}'] = await sync(B)
            s = await S_(B)
            ok(R, f'control_{k}_no_se_aplica', s['on'] and s['g'] == g1, s)
            ok(R, f'control_{k}_el_resto_entra', s['salary'] == sal, s['salary'])
            ok(R, f'control_{k}_nada_se_ejecuta', not s['hits'] and not s['sucio'], s)
        h = await hoja_pro(B)
        ok(R, 'control_roto_hoja_pro_sigue', h == PF_OFF, h)
        # 3) «Conectar» un teléfono nuevo con un pro con gastos rotos: entran solo los buenos
        st = await inyectar(A, pro_json(_pro([dict(G1), dict(G2)]), ROTOS))
        ok(R, 'control_inyectado_conectar', st == 200, st)
        code = await codigo(A)
        cc, C, ec = await tel(b); ctxs.append((cc, ec))
        err = await conectar(C, code, desde_bienvenida=True)
        s = await S_(C)
        ok(R, 'control_conectar_c', not err and s['sy'] and 'Tarjeta Ana' in s['debts'], {'err': err, 'S': s})
        ok(R, 'conectar_entran_los_buenos', s['on'] and s['g'] == ['x1', 'x2'], s)
        ok(R, 'control_conectar_nada_se_ejecuta', not s['hits'] and not s['sucio'], s)
        # 4) «Conectar» con un pro con __proto__ propio: conecta, sin PRO y sin contaminar
        st = await inyectar(A, '{"__proto__":{"polluted":1},"on":true,"g":[' + json.dumps(G1) + ']}')
        ok(R, 'control_inyectado_conectar_proto', st == 200, st)
        code = await codigo(A)
        cd, D, ed = await tel(b); ctxs.append((cd, ed))
        err = await conectar(D, code, desde_bienvenida=True)
        s = await S_(D)
        ok(R, 'control_conectar_proto_conecta', not err and s['sy'] and 'Tarjeta Ana' in s['debts'], {'err': err, 'S': s})
        ok(R, 'control_conectar_proto_sin_pro', not s['on'] and not s['g'], s)
        ok(R, 'control_conectar_proto_nada_se_ejecuta', not s['hits'] and not s['sucio'], s)
    finally:
        await cerrar(R, ctxs)
    return R


CASOS = [('conectar', c_conectar), ('cambios', c_cambios), ('viejo', c_viejo), ('propio', c_propio), ('roto', c_roto)]


async def main():
    nombres = [n for n, _ in CASOS]
    raros = [x for x in SOLO if x not in nombres]
    assert not raros, f'SOLO nombra casos que no existen: {raros} (hay: {nombres})'
    fallan, arreglo = [], {}
    srv = subprocess.Popen(['node', os.path.join(RAIZ, 'servidor', 'local.mjs'), str(PORT)], stdout=subprocess.PIPE, text=True)
    try:
        assert 'listo' in srv.stdout.readline()
        async with async_playwright() as p:
            b = await p.chromium.launch(executable_path=CHROME)
            for nombre, fn in CASOS:
                if SOLO and nombre not in SOLO:
                    continue
                try:
                    R = await fn(b)
                except Exception as e:  # noqa: BLE001
                    R = {'excepcion': repr(e)[:600], 'errores': []}
                malos = resultado(R)
                arreglo[nombre] = [k for k in malos if not k.startswith('ok_control')]
                print(json.dumps({'caso': nombre, 'app': os.environ.get('APP') or 'app', **R, 'fallan': malos}, ensure_ascii=False)); sys.stdout.flush()
                if malos:
                    fallan.append((nombre, malos))
            await b.close()
    finally:
        srv.kill(); srv.wait()   # por su PID (Popen), nunca pkill
    print(json.dumps({'resumen': {n: ('ok' if not v else v) for n, v in arreglo.items()}}, ensure_ascii=False))
    assert not fallan, fallan


if __name__ == '__main__':
    asyncio.run(main())
