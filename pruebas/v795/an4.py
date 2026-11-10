"""v795/an4.py · prueba independiente de la v7.95, spec 6an.4 (la cajita de la quincena del 16 en adelante arrastra lo que faltó en la primera; «This paycheck»).

Regla 12: la escribió un agente que NO construyó el cambio, desde el texto de 6an.4 (y de 6an.1, y de 6ad.2 nota E y 6q.3 N6 para el modelo de q1' y q2').
De la app se usa solo lo que ya existía antes del cambio para LLEGAR y LEER: el estado en localStorage (est_base de pruebas/v780/_v780.py con la quincena
encendida, PRO apagado, gastos en «Otros»), la pestaña Tu plata, proQuin() (solo para saber que la quincena sale: control), shQuin() y las cajas de su hoja
(#pfQB1, #pfQB2, que 6an.4 dice que no cambian), closeSheet() y el sheet. La cajita se ubica por su rótulo (con el viejo «This half» también, para que la
v7.95 de antes falle en el rótulo y no en encontrarla). Los textos esperados van escritos aquí, copiados de 6an.2 y 6an.4.2.

El número esperado se calcula de DOS maneras, ninguna con la función que usa la cajita:
  · modelo propio (6q.3 N6 sin deudas ni gastos del año; 6ad.2 nota E): inc ₡1,150,000; lo básico ₡800,000 (e1 = e2 = ₡400,000); ahorro ₡100,000, entero
    en la segunda; a1 = lo que entra del 1 al 15. q1 = a1 − 400,000; q2 = (inc − a1) − 400,000 − 100,000. G = lo de «Otros» desde el día de pago (30 del
    mes anterior) hasta hoy; del 1 al 15, G1 = G y G2 = 0; desde el 16, G1 = lo de antes del 16 y G2 = lo del 16 en adelante. q1' = q1 − G1, q2' = q2 − G2.
    La cajita (6an.4.1): h = 1 → q1'; h = 2 → q2' + mín(0, q1').
    Desde la v7.113 (spec 6bl.1, v7.113): del 16 al fin de mes la cajita es «Lo que te queda» del mes. El modelo lo calcula aparte, sin pasar por las
    quincenas: queda = inc − lo básico − ahorro − G (todo lo de «Otros» desde el día de pago); 6bl.1 dice que es lo mismo que q1' + q2', y el modelo lo
    comprueba. Del 1 al 15 no cambia (6an.5: q1' + mín(0, q2')).
  · la hoja: q1' y q2' leídos del «Te queda» de cada caja de shQuin(), y la misma regla aplicada a esos dos números (del 16, desde la v7.113, q1' + q2').
  Control: la hoja dice lo mismo que el modelo (prueba que el estado se montó como se quería; pasa antes y después del cambio, porque la hoja no cambia).

Casos (SOLO=numero,hoja,medidas elige):
  numero   6an.4.3: el 20 con q1' < 0 da q2' + q1' (suma ≥ 0 → «te queda»; suma < 0 → «te falta»; suma = 0 → «te queda»; con las dos cortas también; el
           ejemplo de la tarjeta: q1' −₡310,000 y q2' ₡280,000 → −₡30,000); con q1' ≥ 0 da q2' sin sumar lo que sobró (también q1' = 0 y la segunda corta);
           el 10 da q1' + mín(0, q2') (spec 6an.5; antes q1'); bordes: el 15 da q1', el 16 da q2' + q1', un gasto del 15 cuenta en la primera y uno del 16 en la
           segunda. ES y EN: rótulo de 6an.2 (ES sin cambio) y de 6an.4.2 (EN «This paycheck · …»), número, «te falta» / «te queda».
           Spec 6bl.1, v7.113: del 16 en adelante el número es «Lo que te queda» (el del modelo, y además igual a la fila «Lo que te queda» que se ve);
           «lo que sobró no se suma» del 16 ya no aplica y se quitó. Los casos con q1' > 0 del 16 en adelante fallan con la v7.112.
  hoja     6an.4.1: tocar la cajita abre la hoja con las dos cajas y cada una con su propio «Te queda» (q1' y q2' del modelo); del 16 en adelante con la
           primera corta, la cajita y la caja «Del 16 al fin de mes» difieren justo en la caja de la primera (desde la v7.113, spec 6bl.1: del 16 en
           adelante la cajita es la suma de las dos cajas, haya faltado o sobrado en la primera). Y la hoja (todo su texto) es igual a la de la
           v7.95 de antes del cambio (git 1d63529f; ANTES=<carpeta> para otra).
  medidas  a 320 y 440 px, día y noche, ES y EN: la cajita (con el rótulo inglés más largo) y la hoja sin desborde, nada cortado, sin scroll horizontal.
Todo caso exige cero errores de consola.

ok_control_* pasan con la v7.95 de antes y la de ahora; los ok_* de número, «te falta»/«te queda» del 16 en adelante con q1' < 0 y rótulo EN fallan con la de antes.
Uso:  cd pruebas && CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python v795/an4.py [carpeta de la app]   (por defecto ../app; o APP=carpeta)
      También con FONTCONFIG_FILE=$PWD/letra-angosta.conf.
"""
import asyncio, atexit, json, os, re, shutil, subprocess, sys, tempfile, traceback

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v790'))
sys.path.insert(0, os.path.join(AQUI, '..', 'v780'))
from _v790 import (esperar, ok, resultado, es_control, async_playwright, CHROME, SOLO, FUENTE, LETRA, abrir as abrir790)  # noqa: E402
from _v780 import hacer_nueva, est_base, gasto  # noqa: E402

# ---------------------------------------------------------------- lo que dice el spec, escrito a mano
QN = {'es': {1: 'Esta quincena · del 1 al 15', 2: 'Esta quincena · del 16 al fin de mes'},     # 6an.2, el español no cambia (6an.4.2)
      'en': {1: 'This paycheck · 1st to 15th', 2: 'This paycheck · 16th to end of month'}}      # 6an.4.2
FALTA = {'es': 'te falta', 'en': 'short'}
QUEDA = {'es': 'te queda', 'en': 'left'}
FILA_QUEDA = {'es': 'Lo que te queda', 'en': 'What you have left'}   # rótulo de la fila de arriba de Tu plata (mn_left_eb); si no, «te falta» del mes
RE_ROTULO = r'^(Esta quincena|This half|This paycheck)'   # la de antes decía «This half»: se encuentra igual y falla en el rótulo

INC, E1, E2, FONDO = 1150000, 400000, 400000, 100000
ANTES_COMMIT = '1d63529f'   # la v7.95 justo antes de 6an.4 (spec 6an.4 escrito, app sin el cambio)


def modelo(hoy, a1, gastos):
    """q1', q2' y la cajita esperada, desde 6q.3 N6 y 6ad.2 nota E (sin deudas, sin gastos del año, PRO apagado, todo en «Otros», día de pago 30)."""
    dia = int(hoy[8:10])
    h = 1 if dia <= 15 else 2
    q1 = a1 - E1
    q2 = (INC - a1) - E2 - FONDO
    en_periodo = [(m, d) for m, d in gastos if d <= hoy]          # todos los gastos de estos casos son del mes de hoy (después del 30 anterior)
    if h == 1:
        g1, g2 = sum(m for m, _ in en_periodo), 0
    else:
        g1 = sum(m for m, d in en_periodo if int(d[8:10]) < 16)
        g2 = sum(m for m, d in en_periodo if int(d[8:10]) >= 16)
    q1p, q2p = q1 - g1, q2 - g2
    # «Lo que te queda» del mes, sin pasar por las quincenas: lo que entra, menos lo básico, menos el ahorro, menos lo gastado desde el día de pago
    queda = INC - (E1 + E2) - FONDO - sum(m for m, _ in en_periodo)
    assert queda == q1p + q2p, (queda, q1p, q2p)                  # spec 6bl.1: es lo mismo que q1' + q2' (6ad)
    # spec 6an.5: del 1 al 15 también resta lo que falta en la otra quincena.
    # spec 6bl.1, v7.113: del 16 al fin de mes, «Lo que te queda» (antes, 6an.4: q2' + mín(0, q1'))
    caj = q1p + min(0, q2p) if h == 1 else queda
    return {'h': h, 'q1': q1, 'q2': q2, 'q1p': q1p, 'q2p': q2p, 'queda': queda, 'caj': caj}


def cajita_de(h, q1p, q2p):
    # spec 6an.5: del 1 al 15, q1' + mín(0, q2'); del 16, desde la v7.113 (spec 6bl.1), lo que te queda = q1' + q2' (antes q2' + mín(0, q1'))
    return q1p + min(0, q2p) if h == 1 else q1p + q2p


def plata(n):
    """Como lo escribe 6an.1: «−₡100,000» (U+2212) o «₡150,000»."""
    return ('−' if n < 0 else '') + '₡' + f'{abs(n):,}'


def cifra(s):
    """«−₡150,000» → −150000; «₡0» → 0; None si no hay número."""
    if not s:
        return None
    m = re.search(r'(\d[\d,]*)(\.\d+)?', s)
    if not m:
        return None
    v = int(m.group(1).replace(',', ''))
    if m.group(2) and float(m.group(2)) != 0:
        return None
    return -v if re.search(r'[−-]\s*₡?\s*\d', s) or s.strip().startswith(('−', '-')) else v


# (nombre, hoy, a1, [(monto «Otros», fecha)], qué prueba)
ESC = [
    ('d20_arrastra_queda',   '2026-10-20', 500000, [(150000, '2026-10-08')], "q1' −50,000 y q2' 150,000 → 100,000 «te queda»"),
    ('d20_arrastra_falta',   '2026-10-20', 500000, [(400000, '2026-10-08')], "q1' −300,000 y q2' 150,000 → −150,000 «te falta»"),
    ('d20_tarjeta',          '2026-10-20', 370000, [(280000, '2026-10-10')], "el ejemplo de la tarjeta: q1' −310,000 y q2' 280,000 → −30,000"),
    ('d20_arrastra_cero',    '2026-10-20', 500000, [(250000, '2026-10-08')], "q1' −150,000 y q2' 150,000 → 0 «te queda»"),
    ('d20_las_dos_cortas',   '2026-10-20', 500000, [(200000, '2026-10-08'), (200000, '2026-10-18')], "q1' −100,000 y q2' −50,000 → −150,000"),
    ('d20_primera_sobra',    '2026-10-20', 500000, [(50000, '2026-10-08')],  "q1' 50,000: no se suma, da q2' 150,000"),
    ('d20_primera_cero',     '2026-10-20', 500000, [(100000, '2026-10-08')], "q1' 0: da q2' 150,000"),
    ('d20_sobra_y_corta',    '2026-10-20', 900000, [],                       "q1' 500,000 y q2' −250,000: da −250,000, sin sumar lo que sobró"),
    ('d10_segunda_corta',    '2026-10-10', 900000, [],                       "el 10 (spec 6an.5): q1' 500,000 y q2 −250,000 → 250,000"),
    ('d10_las_dos_cortas',   '2026-10-10', 900000, [(600000, '2026-10-05')], "el 10 (spec 6an.5): q1' −100,000 y q2 −250,000 → −350,000"),
    ('d15_primera_corta',    '2026-10-15', 500000, [(150000, '2026-10-08')], "el 15 (borde): q1' −50,000"),
    ('d15_gasto_del_15',     '2026-10-15', 500000, [(150000, '2026-10-15')], "el 15 con el gasto del 15: q1' −50,000"),
    ('d16_primera_corta',    '2026-10-16', 500000, [(150000, '2026-10-08')], "el 16 (borde): 150,000 − 50,000 = 100,000"),
    ('d16_gasto_del_15',     '2026-10-16', 500000, [(150000, '2026-10-15')], "el 16, gasto del 15 en la primera: 100,000"),
    ('d16_gasto_del_16',     '2026-10-16', 500000, [(150000, '2026-10-16')], "el 16, gasto del 16 en la segunda: q1' 100,000, q2' 0 → 0"),
    ('d16_tarjeta',          '2026-10-16', 370000, [(280000, '2026-10-10')], "el 16 con el ejemplo de la tarjeta: −30,000"),
]
# los que cambian con 6an.4 (del 16 en adelante con q1' < 0): la v7.95 de antes da otro número en estos
CAMBIAN = {n for n, hoy, a, g, _ in ESC if modelo(hoy, a, g)['h'] == 2 and modelo(hoy, a, g)['q1p'] < 0}


def estado(lang, a1, gastos):
    gs = [gasto(i + 1, d, m, 'otros') for i, (m, d) in enumerate(gastos)]
    e = est_base(on=False, gastos=gs, q={'on': True, 'a': a1})
    e['payday'] = 30
    e['lang'] = lang
    return e


def fin(R, errs, nombre):
    if errs:
        R.setdefault('errores_' + nombre, []).extend(errs[:3])


async def abrir(nueva, e, hoy, W, H, tema, lang):
    ctx, pg, errs = await nueva(est=e, reloj=hoy + 'T10:00:00-06:00', W=W, H=H, tema=tema, lang=lang)
    await pg.click('.tabs [data-tab=savings]'); await esperar(pg, 600)
    return ctx, pg, errs


async def cerrar_hoja(pg):
    await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}"); await esperar(pg, 500)


LEE_JS = r"""(re)=>{const N=s=>(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
  const vis=x=>{const r=x.getBoundingClientRect(),c=getComputedStyle(x);return r.width>0&&r.height>0&&c.visibility!=='hidden'&&c.display!=='none'};
  const v=document.getElementById('view')||document;const R=new RegExp(re);
  const cs=[...v.querySelectorAll('.cajita')].filter(x=>{const e=x.querySelector('.eyebrow');return e&&R.test(N(e.textContent))});
  cs.forEach((x,i)=>x.setAttribute('data-an4',String(i)));
  const c=cs[0]||null;const q=s=>{const e=c&&c.querySelector(s);return e?N(e.textContent):null};
  let quin=null;try{quin=proQuin()!==null}catch(e){}
  const mc=document.getElementById('moneyCard');const fe=mc&&mc.querySelector('.eyebrow'),fb=mc&&mc.querySelector('.big');
  return {quin,n:cs.length,visible:cs.map(vis),eb:q('.eyebrow'),num:q('.num'),sub:q('.sub'),lang:(typeof S!=='undefined'&&S.lang)||null,
    fila_eb:fe?N(fe.textContent):null,fila_num:fb?N(fb.textContent):null}}"""

HOJA_JS = r"""()=>{const N=s=>(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
  const s=document.getElementById('sheet');
  const caja=k=>{const x=document.getElementById('pfQB'+k);if(!x)return null;const f=[...x.querySelectorAll('.runway')].map(r=>({a:N(r.children[0]&&r.children[0].textContent),b:N(r.children[1]&&r.children[1].textContent)}));
    const r=x.getBoundingClientRect();return {texto:N(x.innerText),filas:f,queda:f.length?f[f.length-1]:null,l:r.left,r:r.right,corta:x.scrollWidth>x.clientWidth+1,
      malos:[...x.querySelectorAll('*')].filter(y=>{const q=y.getBoundingClientRect();return q.width>0&&(q.left<r.left-1||q.right>r.right+1||y.scrollWidth>y.clientWidth+1)}).length}};
  const de=document.documentElement;const b=document.getElementById('sheetBody');
  return {abierta:!!s&&s.classList.contains('open'),texto:N(b?b.innerText:(s?s.innerText:'')),c1:caja(1),c2:caja(2),sw:de.scrollWidth,cw:de.clientWidth}}"""

MIDE_JS = r"""()=>{const de=document.documentElement,W=de.clientWidth;const c=document.querySelector('[data-an4="0"]');
  if(!c)return {hay:false,sw:de.scrollWidth,cw:W};const r=c.getBoundingClientRect();
  const mal=[...c.querySelectorAll('*')].filter(x=>{const q=x.getBoundingClientRect();return q.width>0&&q.height>0&&(q.left<r.left-1||q.right>r.right+1||x.scrollWidth>x.clientWidth+1)})
    .map(x=>(x.className||x.tagName).toString().slice(0,20));
  const eb=c.querySelector('.eyebrow');const ebr=eb?eb.getBoundingClientRect():null;
  return {hay:true,l:r.left,r:r.right,w:r.width,h:r.height,W,sw:de.scrollWidth,cw:W,mal,
    eb:eb?{l:ebr.left,r:ebr.right,sw:eb.scrollWidth,cw:eb.clientWidth,elip:getComputedStyle(eb).textOverflow}:null}}"""


async def lee(pg):
    return await pg.evaluate(LEE_JS, RE_ROTULO)


async def lee_hoja(pg):
    return await pg.evaluate(HOJA_JS)


def queda_de(c):
    return cifra(c['queda']['b']) if c and c.get('queda') else None


# ================================================================ numero · la cajita, contra el modelo y contra la hoja
async def c_numero(b):
    R = {}
    nueva = hacer_nueva(b)
    for lang in ('es', 'en'):
        for nombre, hoy, a1, gs, _ in ESC:
            pre = f'{lang}_{nombre}'
            M = modelo(hoy, a1, gs)
            ctx, pg, errs = await abrir(nueva, estado(lang, a1, gs), hoy, 440, 956, 'light', lang)
            d = await lee(pg)
            ok(R, f'control_{pre}_hay_quincena', d['quin'] is True, d['quin'])
            ok(R, f'control_{pre}_idioma', d['lang'] == lang, d['lang'])
            ok(R, f'control_{pre}_hay_una_cajita', d['n'] == 1 and d['visible'] == [True], [d['n'], d['visible']])
            # la hoja de la quincena, abierta con shQuin() (no cambia con 6an.4): da q1' y q2'
            await pg.evaluate("()=>shQuin()"); await esperar(pg, 700)
            hj = await lee_hoja(pg)
            h1, h2 = queda_de(hj['c1']), queda_de(hj['c2'])
            ok(R, f'control_{pre}_hoja_abierta_con_dos_cajas', hj['abierta'] and bool(hj['c1']) and bool(hj['c2']), [hj['abierta'], bool(hj['c1']), bool(hj['c2'])])
            ok(R, f'control_{pre}_hoja_q1p_igual_al_modelo', h1 == M['q1p'], [h1, M['q1p']])
            ok(R, f'control_{pre}_hoja_q2p_igual_al_modelo', h2 == M['q2p'], [h2, M['q2p']])
            if nombre == 'd20_tarjeta':
                ok(R, f'control_{pre}_es_el_ejemplo_de_la_tarjeta', (M['q1p'], M['q2p'], M['caj']) == (-310000, 280000, -30000), M)
            await cerrar_hoja(pg)
            esperado = M['caj']
            desde_hoja = cajita_de(M['h'], h1, h2) if h1 is not None and h2 is not None else None
            n = cifra(d['num'])
            ok(R, f'{pre}_rotulo', d['eb'] == QN[lang][M['h']], [d['eb'], QN[lang][M['h']]])
            ok(R, f'{pre}_numero_igual_al_modelo', n == esperado, [d['num'], esperado, M])
            ok(R, f'{pre}_numero_igual_a_la_regla_con_la_hoja', n is not None and n == desde_hoja, [d['num'], desde_hoja, h1, h2])
            ok(R, f'{pre}_numero_escrito', d['num'] == plata(esperado), [d['num'], plata(esperado)])
            ok(R, f'{pre}_te_falta_o_te_queda', d['sub'] == (FALTA if esperado < 0 else QUEDA)[lang], [d['sub'], esperado])
            # (Quitada: «{pre}_lo_que_sobro_no_se_suma», del 16 con q1' ≥ 0 la cajita era q2'. Spec 6bl.1, v7.113: del 16 al fin de mes la cajita es
            #  «Lo que te queda», y lo que sobró en la primera sí cuenta. La reemplaza la comprobación de abajo.)
            if M['h'] == 2:
                # spec 6bl.1, v7.113: del 16 al fin de mes, «Lo que te queda» del modelo (inc − lo básico − ahorro − lo gastado), = q1' + q2'
                ok(R, f'{pre}_del_16_es_lo_que_te_queda', n == M['queda'] and n == M['q1p'] + M['q2p'], [n, M['queda'], M['q1p'], M['q2p']])
                # y es el mismo número que la fila «Lo que te queda» de arriba (el texto que se ve, al colón; el signo por su rótulo)
                fv = cifra(d['fila_num'])
                fila = None if fv is None else (abs(fv) if d['fila_eb'] == FILA_QUEDA[lang] else -abs(fv))
                ok(R, f'{pre}_del_16_igual_a_la_fila_lo_que_te_queda', fila is not None and n == fila and fila == M['queda'], [d['fila_eb'], d['fila_num'], n, M['queda']])
            if M['h'] == 1:
                # spec 6an.5 (invierte «el 10 no mira la segunda»): del 1 al 15 el número es q1' + mín(0, q2'); con q2' ≥ 0 sigue siendo q1'
                ok(R, f'{pre}_el_10_resta_lo_que_falta_en_la_segunda', n == M['q1p'] + min(0, M['q2p']) and (M['q2p'] < 0 or n == M['q1p']), [n, M['q1p'], M['q2p']])
            fin(R, errs, pre)
            await ctx.close()
    ok(R, 'control_hay_casos_que_cambian_y_que_no', len(CAMBIAN) >= 5 and len(CAMBIAN) < len(ESC), sorted(CAMBIAN))
    return R


# ================================================================ hoja · tocar la cajita; la hoja no cambia
_ANTES = {}


def carpeta_antes():
    if 'p' in _ANTES:
        return _ANTES['p']
    p = os.environ.get('ANTES')
    if p:
        _ANTES['p'] = os.path.abspath(p) if os.path.isfile(os.path.join(p, 'index.html')) else None
        return _ANTES['p']
    repo = os.path.abspath(os.path.join(AQUI, '..', '..'))
    tmp = tempfile.mkdtemp(prefix='an4-antes-')
    try:
        a = subprocess.run(['git', '-C', repo, 'archive', ANTES_COMMIT, 'app'], capture_output=True, check=True).stdout
        subprocess.run(['tar', '-x', '-C', tmp], input=a, check=True)
        _ANTES['p'] = os.path.join(tmp, 'app') if os.path.isfile(os.path.join(tmp, 'app', 'index.html')) else None
    except Exception:
        _ANTES['p'] = None
    if _ANTES['p'] is None:
        shutil.rmtree(tmp, True)
    else:
        atexit.register(shutil.rmtree, tmp, True)
    return _ANTES['p']


HOJA_ESC = ['d20_arrastra_queda', 'd20_arrastra_falta', 'd20_tarjeta', 'd20_las_dos_cortas', 'd20_sobra_y_corta', 'd10_segunda_corta', 'd16_primera_corta']


async def c_hoja(b):
    R = {}
    nueva = hacer_nueva(b)
    antes = carpeta_antes()
    ok(R, 'control_hay_la_app_de_antes', antes is not None, antes)
    for lang in ('es', 'en'):
        for nombre, hoy, a1, gs, _ in [e for e in ESC if e[0] in HOJA_ESC]:
            pre = f'hoja_{lang}_{nombre}'
            M = modelo(hoy, a1, gs)
            ctx, pg, errs = await abrir(nueva, estado(lang, a1, gs), hoy, 440, 956, 'light', lang)
            d = await lee(pg)
            ok(R, f'control_{pre}_hay_una_cajita', d['n'] == 1, d['n'])
            if d['n'] == 1:
                await pg.locator('[data-an4="0"]').scroll_into_view_if_needed()
                await pg.click('[data-an4="0"]'); await esperar(pg, 800)
            hj = await lee_hoja(pg)
            h1, h2 = queda_de(hj['c1']), queda_de(hj['c2'])
            ok(R, f'{pre}_tocarla_abre_la_hoja_con_las_dos_cajas', hj['abierta'] and bool(hj['c1']) and bool(hj['c2']), [hj['abierta'], bool(hj['c1']), bool(hj['c2'])])
            ok(R, f'{pre}_caja1_su_propio_Te_queda', h1 == M['q1p'], [h1, M['q1p']])
            ok(R, f'{pre}_caja2_su_propio_Te_queda', h2 == M['q2p'], [h2, M['q2p']])
            n = cifra(d['num'])
            if M['h'] == 2:
                # 6an.4.1: la cajita y la caja «Del 16 al fin de mes» difieren; la diferencia es la caja de la primera.
                # Spec 6bl.1, v7.113: del 16 en adelante la cajita es «Lo que te queda» = la suma de las dos cajas, también cuando la primera sobró
                # (antes, con q1' ≥ 0, era igual a la caja 2 y caía en el «else» de abajo). Con q1' = 0 las dos dan lo mismo.
                if M['q1p'] != 0:
                    ok(R, f'{pre}_cajita_distinta_de_la_caja2', n is not None and h2 is not None and n != h2, [n, h2])
                ok(R, f'{pre}_la_diferencia_es_la_caja1', n is not None and h2 is not None and h1 is not None and n - h2 == h1, [n, h2, h1])
            elif M['h'] == 1 and M['q2p'] < 0:
                # spec 6an.5: del 1 al 15 con la segunda corta, la cajita y la caja «Del 1 al 15» difieren; la diferencia es la caja de la segunda
                ok(R, f'{pre}_cajita_distinta_de_la_caja1', n is not None and h1 is not None and n != h1, [n, h1])
                ok(R, f'{pre}_la_diferencia_es_la_caja2', n is not None and h1 is not None and h2 is not None and n - h1 == h2, [n, h1, h2])
            else:
                ok(R, f'{pre}_cajita_igual_a_la_caja_de_hoy', n is not None and n == (h1 if M['h'] == 1 else h2), [n, h1, h2])
            texto_nuevo = hj['texto']
            await cerrar_hoja(pg)
            fin(R, errs, pre)
            await ctx.close()
            # la misma hoja en la v7.95 de antes del cambio: el texto entero es igual (la hoja no cambia con 6an.4)
            if antes:
                e = estado(lang, a1, gs)
                ctx, pg, errs = await abrir790(b, 440, 956, est_=e, tema='light', lang=lang, carpeta=antes, reloj=hoy + 'T10:00:00-06:00')
                await pg.click('.tabs [data-tab=savings]'); await esperar(pg, 600)
                await pg.evaluate("()=>shQuin()"); await esperar(pg, 700)
                h0 = await lee_hoja(pg)
                ok(R, f'control_{pre}_antes_hoja_abierta', h0['abierta'] and bool(h0['c1']) and bool(h0['c2']), h0['abierta'])
                ok(R, f'{pre}_hoja_igual_a_la_de_antes', texto_nuevo == h0['texto'], [texto_nuevo[:300], h0['texto'][:300]])
                fin(R, errs, pre + '_antes')
                await ctx.close()
    return R


# ================================================================ medidas · 320 y 440, día y noche, ES y EN
MED_ESC = ['d20_arrastra_falta', 'd20_tarjeta', 'd10_segunda_corta', 'd16_gasto_del_16']


async def c_medidas(b):
    R = {}
    nueva = hacer_nueva(b)
    for lang in ('es', 'en'):
        for tema in ('light', 'dark'):
            for W, H in ((320, 568), (440, 956)):
                for nombre, hoy, a1, gs, _ in [e for e in ESC if e[0] in MED_ESC]:
                    pre = f'medidas_{lang}_{tema}_{W}_{nombre}'
                    M = modelo(hoy, a1, gs)
                    ctx, pg, errs = await abrir(nueva, estado(lang, a1, gs), hoy, W, H, tema, lang)
                    d = await lee(pg)
                    ok(R, f'control_{pre}_hay_una_cajita', d['n'] == 1, d['n'])
                    ok(R, f'{pre}_rotulo', d['eb'] == QN[lang][M['h']], d['eb'])
                    ok(R, f'{pre}_numero', cifra(d['num']) == M['caj'], [d['num'], M['caj']])
                    if d['n'] == 1:
                        await pg.locator('[data-an4="0"]').scroll_into_view_if_needed(); await esperar(pg, 200)
                    m = await pg.evaluate(MIDE_JS)
                    if m.get('hay'):
                        ok(R, f'{pre}_cajita_dentro_de_la_pantalla', m['l'] >= -0.5 and m['r'] <= W + 0.5 and m['w'] > 0 and m['h'] > 0, [m['l'], m['r'], W])
                        ok(R, f'{pre}_nada_cortado_en_la_cajita', not m['mal'], m['mal'])
                        ok(R, f'{pre}_rotulo_entero', bool(m['eb']) and m['eb']['sw'] <= m['eb']['cw'] + 1, m['eb'])
                    ok(R, f'{pre}_sin_scroll_horizontal', m['sw'] <= m['cw'], [m['sw'], m['cw']])
                    if d['n'] == 1:
                        await pg.click('[data-an4="0"]'); await esperar(pg, 800)
                    hj = await lee_hoja(pg)
                    ok(R, f'{pre}_tocarla_abre_la_hoja', hj['abierta'] and bool(hj['c1']) and bool(hj['c2']), hj['abierta'])
                    cajas = [c for c in (hj['c1'], hj['c2']) if c]
                    ok(R, f'{pre}_hoja_cajas_dentro_y_enteras', len(cajas) == 2 and all(c['l'] >= -0.5 and c['r'] <= W + 0.5 and not c['corta'] and c['malos'] == 0 for c in cajas),
                       [(c['l'], c['r'], c['corta'], c['malos']) for c in cajas])
                    ok(R, f'{pre}_hoja_sin_scroll_horizontal', hj['sw'] <= hj['cw'], [hj['sw'], hj['cw']])
                    fin(R, errs, pre)
                    await ctx.close()
    return R


# ================================================================ correr
CASOS = [('numero', c_numero), ('hoja', c_hoja), ('medidas', c_medidas)]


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
            R['_resultado'] = 'PASA' if not malos else 'FALLA: ' + ', '.join(malos[:60]) + (f' (y {len(malos) - 60} más)' if len(malos) > 60 else '')
            R['_controles'] = 'pasan' if not ctl else 'FALLAN: ' + ', '.join(ctl[:20])
            R['_comprobaciones'] = sum(1 for k in R if k.startswith('ok_'))
            R['_nuevas_que_fallan'] = len(arr)
            R['_segundos'] = round(asyncio.get_event_loop().time() - t0, 1)
            salida = {k: v for k, v in R.items() if not (k.startswith('ok_') and v is True) and not (k.startswith('errores') and not v)}
            infos = [k for k in salida if k.startswith('info_')]
            for k in infos[40:]:
                del salida[k]
            for k in infos[:40]:
                salida[k] = json.dumps(salida[k], ensure_ascii=False, default=str)[:300]
            for k in [k for k in salida if k.startswith('ok_') and not salida[k]][60:]:
                del salida[k]
            print(json.dumps({'caso': nombre, 'app': FUENTE, 'letra': LETRA, **salida}, ensure_ascii=False, default=str)); sys.stdout.flush()
            resumen[nombre] = {'nuevo': 'pasa' if not arr else 'falla', 'controles': 'pasan' if not ctl else 'fallan',
                               'errores_consola': 'errores de consola' in malos, 'excepcion': 'excepcion' in R}
            if malos:
                fallan.append(nombre)
        await b.close()
    print(json.dumps({'resumen': 'v795/an4.py (spec 6an.4)', 'casos': resumen, 'fallan': fallan}, ensure_ascii=False)); sys.stdout.flush()
    assert not fallan, 'v795/an4.py falla: ' + ', '.join(fallan)


if __name__ == '__main__':
    asyncio.run(correr())
