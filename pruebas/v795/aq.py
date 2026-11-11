"""v795/aq.py · prueba independiente de la v7.95 (spec «## 6aq, v7.95»: la pila de Hoy con 27 dibujos, 9 por tipo; contexto: «## 6ai», «## 6am»).

Regla 12: la escribió un agente que NO construyó la v7.95, solo desde el texto de 6aq (y de 6am.1, 6ai.3, 6ai.4.3 y 6ai.5), sin leer el código nuevo.
De la app se usa solo lo que ya existía en la v7.94 para LLEGAR y LEER: el estado en localStorage, S.debts (campo `type`: 'card', 'loan', 'cuotas'),
WEBP (para saber QUÉ dibujo salió: el `src` de `.pila-band img` se busca entre los WEBP['pila_*'] de día y de noche; los `src` son data: URLs y NO se
imprimen nunca: se comparan con un hash), los botones data-action pay / pay-confirm, y las variables CSS `--p` y `--a` de la imagen de la banda.
La regla está escrita aquí de nuevo (esperado_id): puesto = lugar entre las deudas de su tipo en el orden de S.debts, con o sin saldo; dibujo =
lista[(mes + puesto) % 9]; las cuotas que el nombre manda (tele, refri, compu) con su dibujo y sin gastar puesto; las demás cuotas cuentan su puesto
solo entre las cuotas sin nombre que mande y rotan SIEMPRE sobre [cuotas, c5, c6, c7, c8, c9] (6aq: «sin aparato»).

Independencia del nombre interno: además de buscar el src entre los WEBP, cada captura de la banda se compara PIXEL POR PIXEL con los 27 dibujos originales
de Diseño (1200×896; /tmp/claude-0/pila27/all o PILA27=carpeta; si no están, se sacan con git archive de 904d35f9 y 59e1f731), puestos con el recorte de
recortes.json: el que menos difiere tiene que ser el esperado. `--p` es la posición vertical /100 del recorte (tiene que ser el de recortes.json de ese tema).
`--a` no sale en recortes.json: 6aq dice que cada dibujo entra solo con las filas que la banda puede mostrar, así que `--a` es dónde empieza el recorte
guardado (fracción de la altura del dibujo entero). No se lee su valor de ningún lado: se exige que sea un número entre 0 y `--p`, y que lo que se ve calce con el
original (si estuviera mal, la banda se vería corrida y la comparación de píxeles fallaría a 320 y a 440).

v7.114 · spec 6bq.5b 6 (M5-1): la banda de la pila ya no se ve en Hoy. El caso «dibujos» pide que no se vea (0 × 0) y sigue leyendo de la página qué dibujo y qué
recorte le toca a cada deuda; la comparación píxel por píxel no corre mientras no haya banda.
Casos (SOLO=dibujos,tarjetas_ui,meses_tarjeta,meses_prestamo,cuotas_sin_nombre,cuotas_mezcla elige):
  dibujos           los 27 dibujos salen en la banda, cada uno en un mes y un puesto (con k deudas del tipo antes, en saldo 0), de día y de noche, a 440 y a 320:
                    su src es el WEBP de ese dibujo y tema, es otra imagen que la del otro tema, calza con el original, `--p` y `--a` según arriba.
                    27 imágenes de día distintas, 27 de noche distintas.
  tarjetas_ui       con la interfaz (se paga la de arriba una por una) en noviembre: 9 tarjetas sin repetir, la 10.ª repite la del puesto 0; lo mismo con 10
                    préstamos y con 7 cuotas sin nombre que mande (6 sin repetir, la 7.ª repite).
  meses_tarjeta     los 12 meses: cada puesto 0 a 9 da lista[(mes + puesto) % 9]; los 9 primeros sin repetir; el 10.º repite el del puesto 0.
  meses_prestamo    lo mismo con préstamos.
  cuotas_sin_nombre 13 cuotas sin nombre que mande («Lavadora», «Cocina», «Mueble»…, y «Teléfono», «Telecable», «Refrigerio», «Cómputo», que no calzan) en los 12
                    meses: nunca c2, c3 ni c4 (ni por el nombre del dibujo ni por la imagen); cada puesto da [cuotas, c5…c9][(mes + puesto) % 6]; la 7.ª repite la 1.ª.
  cuotas_mezcla     con nombres que mandan entre medio («Tele», «Refri», «Compu»): siguen con c2, c3 y c4 en todos los meses y no gastan puesto de las demás.
Todo caso también exige cero errores de consola.

ok_control_* pasan con la v7.94 y con la v7.95 (el montaje es el correcto: la deuda que se mira está arriba, los datos llegaron enteros, el dibujo se reconoce);
los demás ok_* son lo nuevo y fallan con la v7.94.
Uso:  cd pruebas && CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python v795/aq.py [carpeta de la app]   (por defecto ../app; o APP=carpeta)
"""
import asyncio, hashlib, io, json, os, re, shutil, subprocess, sys, tempfile, traceback, unicodedata, atexit

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v790'))
from _v790 import (abrir, est, esperar, cerrar_recorrido, deuda, ok, resultado, es_control, async_playwright,  # noqa: E402
                   CHROME, SOLO, FUENTE, LETRA, BASE, KEY_POR_DEFECTO)
from PIL import Image  # noqa: E402

# ---------------------------------------------------------------- lo que dice 6aq, escrito a mano
LISTA = {'card': ['t3', 't5', 't6', 't7', 't8', 't9b', 't10', 't11', 't12'],
         'loan': ['p2', 'p3', 'p4', 'j', 'k2', 'l2', 'p7', 'p8', 'p9'],
         'cuotas': ['cuotas', 'c2', 'c3', 'c4', 'c5', 'c6', 'c7', 'c8', 'c9']}
SIN_APARATO = ['cuotas', 'c5', 'c6', 'c7', 'c8', 'c9']
TODOS = LISTA['card'] + LISTA['loan'] + LISTA['cuotas']
RELOJ_NOV = '2026-11-15T10:00:00-06:00'
CONCURRENCIA = 4


def reloj_mes(mes):
    """Mediados de cada mes, hora de Costa Rica (enero y febrero en 2027, como v794/am.py)."""
    return f'2026-{mes:02d}-15T10:00:00-06:00' if mes > 2 else f'2027-{mes:02d}-15T10:00:00-06:00'


def cuota_por_nombre(nombre):
    """6ai.4.3: minúsculas, sin tildes, palabras de letras y números, de izquierda a derecha, gana la primera que calce."""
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
    """6aq + 6am.1: qué dibujo le toca a la deuda `d` (de `debts`, en el orden de S.debts) en el mes `mes0` (0 a 11)."""
    ty = d['type']
    if ty == 'cuotas':
        por_nombre = cuota_por_nombre(d['name'])
        if por_nombre:
            return por_nombre
        sin_nombre = [x['id'] for x in debts if x['type'] == 'cuotas' and not cuota_por_nombre(x['name'])]
        return SIN_APARATO[(mes0 + sin_nombre.index(d['id'])) % len(SIN_APARATO)]
    del_tipo = [x['id'] for x in debts if x['type'] == ty]
    return LISTA[ty][(mes0 + del_tipo.index(d['id'])) % len(LISTA[ty])]


# ---------------------------------------------------------------- los 27 dibujos originales y su recorte
_FUENTE27 = {}


def fuente27():
    """(carpeta con dia/ y noche/ de los 27, recortes). PILA27=carpeta, o /tmp/claude-0/pila27/all, o git archive de las dos ramas de Diseño."""
    if 'v' in _FUENTE27:
        return _FUENTE27['v']
    for p in (os.environ.get('PILA27'), '/tmp/claude-0/pila27/all'):
        if p and os.path.isdir(os.path.join(p, 'dia')) and os.path.isfile(os.path.join(p, 'recortes.json')):
            rec = json.load(open(os.path.join(p, 'recortes.json'), encoding='utf-8'))['recorte_object_position']
            if len(rec['dia']) == 27:
                _FUENTE27['v'] = (p, rec)
                return _FUENTE27['v']
    repo = os.path.abspath(os.path.join(AQUI, '..', '..'))
    tmp = tempfile.mkdtemp(prefix='aq-orig-'); atexit.register(shutil.rmtree, tmp, True)
    rec = {'dia': {}, 'noche': {}}
    for commit, ruta in (('904d35f9', 'docs/investigacion/2026-11-01/pila-e-icono/final'), ('59e1f731', 'docs/investigacion/2026-11-03/pila-mas/final')):
        a = subprocess.run(['git', '-C', repo, 'archive', commit, ruta], capture_output=True, check=True).stdout
        sub = tempfile.mkdtemp(dir=tmp)
        subprocess.run(['tar', '-x', '-C', sub], input=a, check=True)
        for t in ('dia', 'noche'):
            os.makedirs(os.path.join(tmp, t), exist_ok=True)
            d = os.path.join(sub, ruta, t)
            for f in os.listdir(d):
                shutil.copy(os.path.join(d, f), os.path.join(tmp, t, f))
        r = json.load(open(os.path.join(sub, ruta, 'recortes.json'), encoding='utf-8'))['recorte_object_position']
        for t in ('dia', 'noche'):
            rec[t].update(r[t])
    _FUENTE27['v'] = (tmp, rec)
    return _FUENTE27['v']


def pos_vertical(tema, id_):
    """recorte_object_position de ese tema ('day'/'night'): «50% 78%» → 0.78."""
    rec = fuente27()[1]['noche' if tema == 'night' else 'dia'][id_]
    return float(rec.split()[1].rstrip('%')) / 100


_IMG = {}


def original(tema, id_):
    k = (tema, id_)
    if k not in _IMG:
        _IMG[k] = Image.open(os.path.join(fuente27()[0], 'noche' if tema == 'night' else 'dia', id_ + '.webp')).convert('RGB')
    return _IMG[k]


def diferencia(shot, id_, tema, banda, p):
    """Media de |captura − original con object-position p| en la parte de arriba de la banda (hasta 48 %: abajo se funde), sin las esquinas
    redondeadas. Escala 0–255 por canal."""
    O = original(tema, id_); OW, OH = O.size
    w, h = shot.size
    W, Hb = banda['w'], banda['h']
    Hf = W * OH / OW
    y0 = p * (Hf - Hb)
    k = OW / W
    ref = O.resize((w, h), Image.LANCZOS, box=(0, y0 * k, OW, (y0 + Hb) * k))
    y1, y2, x1, x2 = int(h * .03), int(h * .48), int(w * .1), int(w * .9)
    a = shot.crop((x1, y1, x2, y2)).tobytes(); r = ref.crop((x1, y1, x2, y2)).tobytes()
    return round(sum(abs(i - j) for i, j in zip(a, r)) / len(a), 2)


def el_que_se_ve(png, tema, banda, p):
    """Con qué original calza más la captura (todos puestos con el mismo recorte p). Devuelve (id, diferencia de ese, diferencia del segundo)."""
    shot = Image.open(io.BytesIO(png)).convert('RGB')
    difs = sorted((diferencia(shot, c, tema, banda, p), c) for c in TODOS)
    return difs[0][1], difs[0][0], difs[1][0]


def mejor_recorte(png, id_, tema, banda, p):
    """El recorte (object-position vertical) que mejor calza con la captura, probando el de recortes.json ±0,10 en pasos de 0,01 (≈ 1,8 px a 440).
    Si --p o --a estuvieran mal, la banda se vería corrida y el mejor sería otro."""
    shot = Image.open(io.BytesIO(png)).convert('RGB')
    difs = {q: diferencia(shot, id_, tema, banda, q) for q in sorted({round(p + k / 100, 2) for k in range(-10, 11) if 0 <= p + k / 100 <= 1})}
    q = min(difs, key=difs.get)
    return q, difs[q]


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
    await esperar(pg, 300)
    await cerrar_recorrido(pg)


# ---------------------------------------------------------------- leer la tarjeta de arriba y su dibujo
LEER = """()=>{const v=document.getElementById('view');const esCopia=c=>c.classList.contains('pila-out')||c.getAttribute('aria-hidden')==='true'||c.inert;
 const c=[...v.querySelectorAll('.focus-card')].find(x=>!esCopia(x));if(!c)return {hay:false,nd:(typeof S!=='undefined'&&S.debts?S.debts.length:0)};
 const band=c.querySelector('.pila-band'),im=band?band.querySelector('img'):null,src=im?(im.currentSrc||im.src):'';
 let id=null,tema=null;if(typeof WEBP!=='undefined')for(const k in WEBP){if(k.indexOf('pila_')!==0)continue;const w=WEBP[k];
   if(w&&w.day===src){id=k.slice(5);tema='day'}else if(w&&w.night===src){id=k.slice(5);tema='night'}}
 const r=band?band.getBoundingClientRect():null,cs=im?getComputedStyle(im):null;
 const l=c.querySelector('.linea'),btn=c.querySelector('[data-action=pay]');
 return {hay:true,banda:!!band,img:!!im,id,tema,src,
  rect:r?{x:r.x+scrollX,y:r.y+scrollY,w:r.width,h:r.height}:null,
  p:cs?cs.getPropertyValue('--p').trim():null,a:cs?cs.getPropertyValue('--a').trim():null,
  nombre:l?l.innerText.split('\\n')[0].trim():'',pagar:!!btn,
  nd:(typeof S!=='undefined'&&S.debts?S.debts.length:0),sw:Math.max(document.documentElement.scrollWidth,document.body.scrollWidth),iw:innerWidth}}"""


def hash_de(src):
    return hashlib.sha1(src.encode('utf-8')).hexdigest()[:12] if src else None


async def leer(pg, con_pixeles=False):
    """Lo de arriba de Hoy. El src (una data: URL) se vuelve un hash y se tira: nunca sale en un informe."""
    L = await pg.evaluate(LEER)
    src = L.pop('src', '') if L.get('hay') else ''
    L['h'] = hash_de(src)
    L['largo'] = len(src)
    if con_pixeles and L.get('hay') and L.get('rect') and L['rect']['w'] > 0 and L['rect']['h'] > 0:   # v7.114 · spec 6bq.5b 6: sin banda a la vista no hay captura
        r = L['rect']
        L['png'] = await pg.screenshot(clip={'x': r['x'], 'y': r['y'], 'width': r['w'], 'height': r['h']}, full_page=True)
    return L


def numero(s):
    try:
        return float(s)
    except Exception:
        return None


async def pagar_tarjeta(pg):
    await pg.click('#view .focus-card [data-action=pay]'); await esperar(pg, 650)
    return await pg.locator('[data-action=pay-confirm]').count() > 0


async def cerrar_hojas(pg):
    for _ in range(5):
        if not await pg.evaluate("document.getElementById('sheet').classList.contains('open')"):
            return
        await pg.keyboard.press('Escape'); await esperar(pg, 500)


async def recorrer(pg, tope=11):
    """Anota con la interfaz el pago de la tarjeta de arriba, una y otra vez, y devuelve lo que se vio arriba antes de cada pago."""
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
    return [(x['nombre'], x['id'], x['h'] and x['h'][:6]) for x in vistas]


async def en_paralelo(tareas, n=CONCURRENCIA):
    sem = asyncio.Semaphore(n)

    async def una(t):
        async with sem:
            return await t
    return await asyncio.gather(*[una(t) for t in tareas])


def nombre_ok(nombre):
    return re.sub(r'[^a-z]', '', unicodedata.normalize('NFD', nombre.lower()).encode('ascii', 'ignore').decode())


# ================================================================ los 27 dibujos, en la banda, de día y de noche
def nombres_de(tipo, id_, k):
    """Las deudas que arman el estado para ver `id_` con k deudas del tipo antes (en saldo 0). Devuelve (nombres, nombre de la pendiente)."""
    if tipo == 'cuotas' and id_ in ('c2', 'c3', 'c4'):
        nom = {'c2': 'Tele Samsung', 'c3': 'Refri', 'c4': 'Compu'}[id_]
    elif tipo == 'cuotas':
        nom = 'Cuota ' + id_
    else:
        nom = ('Tarjeta ' if tipo == 'card' else 'Préstamo ') + id_
    antes = [('Cocina', 'Lavadora', 'Mueble', 'Sillas')[i % 4] + f' {i}' for i in range(k)] if tipo == 'cuotas' else [f'Antes {i}' for i in range(k)]
    return antes + [nom], nom


def donde_ver(tipo, id_, variante):
    """(k, mes 1–12) para ver ese dibujo: un puesto de 0 a 3 y un mes distinto según la variante (el nombre manda en c2, c3 y c4)."""
    if tipo == 'cuotas' and id_ in ('c2', 'c3', 'c4'):
        return (variante, 1 + 3 * variante + {'c2': 0, 'c3': 1, 'c4': 2}[id_])
    L = LISTA[tipo] if tipo != 'cuotas' else SIN_APARATO
    n = len(L); i = L.index(id_)
    k = (i + variante) % 3
    mes0 = (i - k) % n
    if variante and mes0 + n < 12:
        mes0 += n
    return k, mes0 + 1


async def ver_dibujos(b, W, H, tema, variante, R, hashes):
    ctx, pg, errs = await abrir(b, W, H, est(), tema='dark' if tema == 'night' else 'light', reloj=RELOJ_NOV)
    T = {}
    for tipo in ('card', 'loan', 'cuotas'):
        for id_ in LISTA[tipo]:
            k, mes = donde_ver(tipo, id_, variante)
            nombres, nom = nombres_de(tipo, id_, k)
            e = est_lista(tipo, nombres, k)
            await poner(pg, e, reloj_mes(mes))
            L = await leer(pg, True)
            quiero = esperado_id(e['debts'], e['debts'][k], mes - 1)
            T[id_] = (tipo, k, mes, nom, quiero, L)
    await ctx.close()
    et = f'{W}_{"noche" if tema == "night" else "dia"}'
    hashes[et] = {}
    for id_, (tipo, k, mes, nom, quiero, L) in T.items():
        c = f'{et}_{id_}_p{k}_m{mes:02d}'
        ok(R, f'control_{c}_la_tabla_da_ese_dibujo', quiero == id_, [quiero, id_])
        ok(R, f'control_{c}_arriba_la_pendiente', L['hay'] and L['nombre'] == nom and L['banda'] and L['img'], [L.get('nombre'), nom])
        hashes[et][id_] = L.get('h')
        ok(R, f'{c}_sale_en_la_banda', L.get('id') == id_ and L.get('tema') == tema, [L.get('id'), L.get('tema')])
        p = pos_vertical(tema, id_)
        pv, av = numero(L['p']), numero(L['a'])
        # v7.114 · spec 6bq.5b 6 (M5-1, Wilmer 11 nov 06:31:55Z «definitivo m5 SIN imagenes»): la banda de la pila ya no se ve en Hoy. Antes aquí se pedía verla y
        # se comparaba píxel por píxel; ahora se pide que no ocupe lugar (0 × 0). El dibujo que le toca a cada deuda (sale_en_la_banda, arriba) y su recorte
        # (--p y --a) se siguen leyendo de la página. La comparación de píxeles de abajo queda para el día que la banda vuelva: sin captura no corre.
        ok(R, f'{c}_la_banda_no_se_ve_6bq5b', bool(L.get('rect')) and L['rect']['w'] == 0 and L['rect']['h'] == 0, L.get('rect'))
        if not L.get('png'):
            ok(R, f'{c}_p_es_el_recorte', pv is not None and abs(pv - p) < 1e-4, [L['p'], p])
            ok(R, f'{c}_a_entre_0_y_p', av is not None and -1e-9 <= av <= (pv if pv is not None else 0) + 1e-9, [L['a'], L['p']])
            continue
        vis, dif, dif2 = el_que_se_ve(L['png'], tema, L['rect'], p)
        ok(R, f'{c}_se_ve_ese_dibujo_y_no_otro', vis == id_ and dif < 25 and dif * 2 < dif2, [vis, dif, dif2])
        mejor, dmejor = mejor_recorte(L['png'], id_, tema, L['rect'], p)
        ok(R, f'{c}_el_recorte_que_mejor_calza_es_el_de_recortes_json', abs(mejor - p) <= 0.0101, [mejor, p, dmejor, dif])
        ok(R, f'{c}_p_es_el_recorte', pv is not None and abs(pv - p) < 1e-4, [L['p'], p])
        ok(R, f'{c}_a_entre_0_y_p', av is not None and -1e-9 <= av <= (pv if pv is not None else 0) + 1e-9, [L['a'], L['p']])
    R['errores'].extend(errs)
    R['info_' + et] = {i: (t[1], t[2], t[5].get('id')) for i, t in T.items() if t[5].get('id') != i}


async def c_dibujos(b):
    R = {'errores': []}
    ok(R, 'control_hay_27_originales_y_27_recortes', all(i in fuente27()[1]['dia'] and i in fuente27()[1]['noche'] for i in TODOS) and len(set(TODOS)) == 27,
       sorted(fuente27()[1]['dia']))
    hashes = {}
    await en_paralelo([ver_dibujos(b, 440, 956, 'day', 0, R, hashes), ver_dibujos(b, 440, 956, 'night', 1, R, hashes),
                       ver_dibujos(b, 320, 568, 'day', 1, R, hashes), ver_dibujos(b, 320, 568, 'night', 0, R, hashes)])
    for W in (440, 320):
        d, n = hashes.get(f'{W}_dia', {}), hashes.get(f'{W}_noche', {})
        ok(R, f'{W}_27_imagenes_de_dia_distintas', len([h for h in d.values() if h]) == 27 and len(set(d.values())) == 27, len(set(d.values())))
        ok(R, f'{W}_27_imagenes_de_noche_distintas', len([h for h in n.values() if h]) == 27 and len(set(n.values())) == 27, len(set(n.values())))
        ok(R, f'{W}_ninguna_de_dia_es_de_noche', not (set(d.values()) & set(n.values())), None)
    return R


# ================================================================ con la interfaz
async def recorrido(b, R, tipo, nombres, W, H, tema, n_lista, etiqueta, mes0=10):
    ctx, pg, errs = await abrir(b, W, H, est_pend(tipo, nombres), tema=tema, reloj=RELOJ_NOV)
    debts = await pg.evaluate("()=>JSON.parse(JSON.stringify(S.debts))")
    vistas = await recorrer(pg, tope=len(nombres) + 1)
    ids = [x['id'] for x in vistas]
    quiero = [esperado_id(debts, d, mes0) for d in debts]
    R['info_' + etiqueta] = resumir(vistas)
    ok(R, f'control_{etiqueta}_pasaron_todas_en_orden', [x['nombre'] for x in vistas] == nombres, [x['nombre'] for x in vistas])
    ok(R, f'control_{etiqueta}_dibujo_reconocido_y_tema', all(x['id'] and x['tema'] == ('night' if tema == 'dark' else 'day') for x in vistas), resumir(vistas))
    ok(R, f'{etiqueta}_cada_una_el_de_su_puesto', ids == quiero, [ids, quiero])
    ok(R, f'{etiqueta}_las_{n_lista}_primeras_sin_repetir',
       len(ids) >= n_lista and None not in ids[:n_lista] and len(set(ids[:n_lista])) == n_lista and len(set(x['h'] for x in vistas[:n_lista])) == n_lista, ids[:n_lista])
    if len(nombres) > n_lista:
        ok(R, f'{etiqueta}_la_siguiente_repite_la_del_puesto_0',
           len(vistas) > n_lista and ids[n_lista] is not None and ids[n_lista] == ids[0] and vistas[n_lista]['h'] == vistas[0]['h'], [ids[n_lista:], ids[0]])
    ok(R, f'{etiqueta}_sin_desborde', all(x['sw'] <= x['iw'] + 0.5 for x in vistas), [x['sw'] for x in vistas])
    R['errores'].extend(errs)
    await ctx.close()


async def c_tarjetas_ui(b):
    R = {'errores': []}
    num = ('Uno', 'Dos', 'Tres', 'Cuatro', 'Cinco', 'Seis', 'Siete', 'Ocho', 'Nueve', 'Diez')
    t10 = [f'Tarjeta {n}' for n in num]
    p10 = [f'Préstamo {n}' for n in num]
    c7 = ['Cocina', 'Lavadora', 'Mueble', 'Sillas', 'Cama', 'Mesa', 'Sala']
    await en_paralelo([recorrido(b, R, 'card', t10, 440, 956, 'light', 9, 'tarjetas_440_dia'),
                       recorrido(b, R, 'card', t10, 320, 568, 'dark', 9, 'tarjetas_320_noche'),
                       recorrido(b, R, 'loan', p10, 440, 956, 'dark', 9, 'prestamos_440_noche'),
                       recorrido(b, R, 'loan', p10, 320, 568, 'light', 9, 'prestamos_320_dia'),
                       recorrido(b, R, 'cuotas', c7, 440, 956, 'light', 6, 'cuotas_440_dia'),
                       recorrido(b, R, 'cuotas', c7, 320, 568, 'dark', 6, 'cuotas_320_noche')])
    return R


# ================================================================ los 12 meses
async def un_mes(b, tipo, nombres, W, H, tema, mes):
    ctx, pg, errs = await abrir(b, W, H, est_lista(tipo, nombres, 0), tema=tema, reloj=reloj_mes(mes))
    filas = []
    for k in range(len(nombres)):
        e = est_lista(tipo, nombres, k)
        await poner(pg, e, reloj_mes(mes))
        L = await leer(pg)
        filas.append((k, L, esperado_id(e['debts'], e['debts'][k], mes - 1)))
    await ctx.close()
    return mes, filas, errs


async def matriz(b, tipo, nombres, W, H, tema, R, etiqueta, n_lista):
    """Cada mes y cada puesto: el dibujo esperado; los n_lista primeros distintos entre sí; el siguiente repite el del puesto 0."""
    res = await en_paralelo([un_mes(b, tipo, nombres, W, H, tema, m) for m in range(1, 13)])
    tabla = {}
    for mes, filas, errs in res:
        R['errores'].extend(errs)
        ids = [L.get('id') for _, L, _ in filas]
        tabla[mes] = ids
        for k, L, _ in filas:
            ok(R, f'control_{etiqueta}_m{mes:02d}_p{k}_arriba_la_pendiente_y_las_demas_siguen',
               L['hay'] and L['nombre'] == nombres[k] and L['nd'] == len(nombres), [L.get('nombre'), L.get('nd')])
        ok(R, f'control_{etiqueta}_m{mes:02d}_tema', all(L.get('tema') == ('night' if tema == 'dark' else 'day') for _, L, _ in filas), [L.get('tema') for _, L, _ in filas])
        quiero = [q for _, _, q in filas]
        ok(R, f'{etiqueta}_mes{mes:02d}_cada_puesto_su_dibujo', ids == quiero, [ids, quiero])
        primeros = filas[:n_lista]
        ok(R, f'{etiqueta}_mes{mes:02d}_{n_lista}_distintos_sin_repetir',
           None not in [L.get('id') for _, L, _ in primeros] and len(set(L.get('id') for _, L, _ in primeros)) == n_lista
           and len(set(L.get('h') for _, L, _ in primeros)) == n_lista, [L.get('id') for _, L, _ in primeros])
        if len(nombres) > n_lista:
            ok(R, f'{etiqueta}_mes{mes:02d}_la_siguiente_repite_la_del_puesto_0',
               filas[0][1].get('id') is not None and filas[n_lista][1].get('id') == filas[0][1].get('id') and filas[n_lista][1].get('h') == filas[0][1].get('h'),
               [filas[n_lista][1].get('id'), filas[0][1].get('id')])
    R['info_' + etiqueta] = tabla
    return tabla


async def c_meses_tarjeta(b):
    R = {'errores': []}
    n10 = [f'Tarjeta {i + 1}' for i in range(10)]
    await matriz(b, 'card', n10, 440, 956, 'light', R, 'card_440_dia', 9)
    await matriz(b, 'card', n10, 320, 568, 'dark', R, 'card_320_noche', 9)
    return R


async def c_meses_prestamo(b):
    R = {'errores': []}
    n10 = [f'Préstamo {i + 1}' for i in range(10)]
    await matriz(b, 'loan', n10, 440, 956, 'dark', R, 'loan_440_noche', 9)
    await matriz(b, 'loan', n10, 320, 568, 'light', R, 'loan_320_dia', 9)
    return R


SIN_NOMBRE_13 = ['Lavadora', 'Cocina', 'Mueble', 'Sillas', 'Cama', 'Mesa', 'Sala', 'Teléfono', 'Telecable', 'Refrigerio', 'Cómputo', 'Colchón', 'Moto']


async def c_cuotas_sin_nombre(b):
    R = {'errores': []}
    ok(R, 'control_ninguna_calza_con_un_nombre_que_manda', all(cuota_por_nombre(n) is None for n in SIN_NOMBRE_13), [n for n in SIN_NOMBRE_13 if cuota_por_nombre(n)])
    # las imágenes de c2, c3 y c4 (de «Tele», «Refri» y «Compu»), por tema, para reconocerlas aunque cambien de nombre interno
    aparatos = {}
    for tema in ('light', 'dark'):
        ctx, pg, errs = await abrir(b, 440, 956, est_lista('cuotas', ['Tele'], 0), tema=tema, reloj=reloj_mes(3))
        for nom, q in (('Tele', 'c2'), ('Refri', 'c3'), ('Compu', 'c4')):
            await poner(pg, est_lista('cuotas', [nom], 0), reloj_mes(3))
            L = await leer(pg)
            aparatos[(tema, q)] = L.get('h')
            ok(R, f'control_{tema}_{nom}_da_{q}', L.get('id') == q and L.get('h'), [L.get('id')])
        R['errores'].extend(errs); await ctx.close()
    ok(R, 'control_tres_aparatos_tres_imagenes_por_tema', all(len({aparatos[(t, q)] for q in ('c2', 'c3', 'c4')}) == 3 for t in ('light', 'dark')), None)
    prohibidas = {t: {aparatos[(t, q)] for q in ('c2', 'c3', 'c4')} for t in ('light', 'dark')}
    for W, H, tema, et in ((440, 956, 'light', 'cuotas_440_dia'), (320, 568, 'dark', 'cuotas_320_noche')):
        res = await en_paralelo([un_mes(b, 'cuotas', SIN_NOMBRE_13, W, H, tema, m) for m in range(1, 13)])
        vistos = set()
        for mes, filas, errs in res:
            R['errores'].extend(errs)
            ids = [L.get('id') for _, L, _ in filas]
            vistos |= set(ids)
            for k, L, _ in filas:
                ok(R, f'control_{et}_m{mes:02d}_p{k}_arriba_{nombre_ok(SIN_NOMBRE_13[k])}',
                   L['hay'] and L['nombre'] == SIN_NOMBRE_13[k] and L['nd'] == len(SIN_NOMBRE_13), [L.get('nombre'), L.get('nd')])
            quiero = [SIN_APARATO[(mes - 1 + k) % 6] for k in range(len(SIN_NOMBRE_13))]
            ok(R, f'{et}_mes{mes:02d}_nunca_c2_c3_c4', all(L.get('id') and L.get('id') not in ('c2', 'c3', 'c4') for _, L, _ in filas), ids)
            ok(R, f'{et}_mes{mes:02d}_ninguna_con_la_imagen_de_un_aparato', all(L.get('h') and L.get('h') not in prohibidas[tema] for _, L, _ in filas), None)
            ok(R, f'{et}_mes{mes:02d}_cada_puesto_la_lista_sin_aparato', ids == quiero, [ids, quiero])
            ok(R, f'{et}_mes{mes:02d}_6_sin_repetir', len(set(ids[:6])) == 6 and len(set(L.get('h') for _, L, _ in filas[:6])) == 6, ids[:6])
            ok(R, f'{et}_mes{mes:02d}_la_7_repite_la_1', ids[6] is not None and ids[6] == ids[0] and filas[6][1].get('h') == filas[0][1].get('h'), [ids[6], ids[0]])
        ok(R, f'{et}_en_el_ano_salen_exactamente_los_6_sin_aparato', vistos == set(SIN_APARATO), sorted(vistos, key=str))
    return R


MEZCLA = ['Cocina', 'Tele', 'Lavadora', 'Refri', 'Mueble', 'Compu', 'Sillas', 'Cama', 'Mesa', 'Sala']


async def c_cuotas_mezcla(b):
    R = {'errores': []}
    for W, H, tema, et in ((440, 956, 'light', 'mezcla_440_dia'), (320, 568, 'dark', 'mezcla_320_noche')):
        res = await en_paralelo([un_mes(b, 'cuotas', MEZCLA, W, H, tema, m) for m in range(1, 13)])
        for mes, filas, errs in res:
            R['errores'].extend(errs)
            sale = {MEZCLA[k]: L.get('id') for k, L, _ in filas}
            for k, L, _ in filas:
                ok(R, f'control_{et}_m{mes:02d}_p{k}_arriba_{nombre_ok(MEZCLA[k])}', L['hay'] and L['nombre'] == MEZCLA[k] and L['nd'] == len(MEZCLA), [L.get('nombre'), L.get('nd')])
            sin = ['Cocina', 'Lavadora', 'Mueble', 'Sillas', 'Cama', 'Mesa', 'Sala']
            quiero = {n: SIN_APARATO[(mes - 1 + i) % 6] for i, n in enumerate(sin)}
            quiero.update({'Tele': 'c2', 'Refri': 'c3', 'Compu': 'c4'})
            ok(R, f'{et}_mes{mes:02d}_con_nombre_c2_c3_c4', (sale['Tele'], sale['Refri'], sale['Compu']) == ('c2', 'c3', 'c4'), sale)
            ok(R, f'{et}_mes{mes:02d}_sin_nombre_ni_c2_ni_c3_ni_c4_y_sin_gastar_puesto', sale == quiero, [sale, quiero])
    return R


CASOS = [('dibujos', c_dibujos), ('tarjetas_ui', c_tarjetas_ui), ('meses_tarjeta', c_meses_tarjeta), ('meses_prestamo', c_meses_prestamo),
         ('cuotas_sin_nombre', c_cuotas_sin_nombre), ('cuotas_mezcla', c_cuotas_mezcla)]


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
                     'traza': [l.strip() for l in traceback.format_exc().splitlines() if 'aq.py' in l][-4:]}
            malos = resultado(R)
            ctl = [k for k in malos if es_control(k)]
            arr = [k for k in malos if not es_control(k)]
            R['_resultado'] = 'PASA' if not malos else 'FALLA: ' + ', '.join(malos[:10]) + (f' (y {len(malos) - 10} más)' if len(malos) > 10 else '')
            R['_controles'] = 'pasan' if not ctl else 'FALLAN: ' + ', '.join(ctl[:10])
            R['_comprobaciones'] = sum(1 for k in R if k.startswith('ok_'))
            R['_segundos'] = round(asyncio.get_event_loop().time() - t0, 1)
            # son cientos de ok_*: se imprimen solo los que fallan (y sus info_*); los que pasan van contados en _comprobaciones
            R = {k: v for k, v in R.items() if not (k.startswith('ok_') and v)}
            cab = {k: R.pop(k) for k in ('_resultado', '_controles', '_comprobaciones', '_segundos')}
            print(json.dumps({'caso': nombre, **cab, 'app': FUENTE, 'letra': LETRA, **R}, ensure_ascii=False, default=str)[:5000]); sys.stdout.flush()
            resumen[nombre] = {'nuevo': 'pasa' if not arr else 'falla', 'controles': 'pasan' if not ctl else 'fallan',
                               'errores_consola': 'errores de consola' in malos, 'excepcion': 'excepcion' in R}
            if malos:
                fallan.append(nombre)
        await b.close()
    print(json.dumps({'resumen': 'v795/aq.py (spec 6aq)', 'casos': resumen, 'fallan': fallan}, ensure_ascii=False)); sys.stdout.flush()
    assert not fallan, 'v795/aq.py falla: ' + ', '.join(fallan)


if __name__ == '__main__':
    asyncio.run(correr())
