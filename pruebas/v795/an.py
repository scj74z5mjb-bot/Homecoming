"""v795/an.py · prueba independiente de la v7.95 (spec «## 6an, v7.95», 6an.1 a 6an.3; el texto de 6an.3 dice cómo se prueba).

Regla 12: la escribió un agente que NO construyó la v7.95, solo desde el texto de 6an.1 a 6an.3, sin leer el código nuevo. De la app se usa solo lo que
ya existía en la v7.94 para LLEGAR y LEER: el estado en localStorage (est_base de pruebas/v780/_v780.py, con la quincena encendida), la pestaña Tu plata
(`.tabs [data-tab=savings]`), la hoja de la quincena de antes (cajas `#pfQB1` y `#pfQB2`, que el spec dice que no cambia), closeSheet() y el diccionario
I18N (para armar las frases «Pasá…» y «Esta quincena no alcanza…» y los rótulos viejos, que el spec nombra). Los textos nuevos (pf_qn1, pf_qn2,
pf_q_falta, pf_q_queda) van escritos aquí, copiados de la tabla de 6an.2 (y el inglés de pf_qn1 y pf_qn2, de 6an.4.2). La cajita nueva se ubica por su rótulo
(«Esta quincena · …» / «This paycheck · …»; también «This half · …», el inglés de antes de 6an.4, para encontrarla y que falle en el rótulo),
porque el spec no le da id.

Casos (SOLO=hoy,fuera,sin,medidas elige):
  hoy      6an.1 y 6an.3: el 10 y el 20 (más 1, 15, 16 y 31) hay UNA sola cajita con el rótulo de 6an.2 que toca; su número es el «Queda» de la caja de la hoja
           de la quincena de hoy («Del 1 al 15» o «Del 16 al fin de mes»), con signo (−₡100,000), salvo del 16 en adelante con la primera en negativo, donde es
           el «Queda» de la segunda más el de la primera (6an.4.1, «Arrastra lo que faltó»); «te falta» si es menor que 0, «te queda» con 0 o más;
           spec 6bl.1, v7.113: del 16 en adelante el número es «Lo que te queda» del mes, del modelo de esta prueba (salario − lo básico − ahorro −
           lo gastado desde el día de pago; = la suma de los dos «Queda» de la hoja), en ES y EN, y «te falta»/«te queda» siguen su signo;
           en ES y EN. Escenarios con la quincena de hoy en positivo, justo en 0, en negativo con «Pasá», en negativo con «no alcanza», en negativo sin
           frase, y positiva con la otra negativa.
  fuera    6an.1 y 6an.3: tocarla abre la hoja (#sheet.open) con las dos cajas (#pfQB1, #pfQB2) con Entra, Sale y Queda, y con la frase si la hay (la tabla de
           qué escenario lleva «Pasá», «no alcanza» o nada es la de la v7.94, que no cambia); fuera de la hoja no hay frase, ni el rótulo «Por quincena» encima,
           ni las cajitas «Primera» y «Segunda», ni los ids viejos (#pfQ1, #pfQ2, #pfQPh).
  sin      6an.1 punto 4 y 6an.3: sin quincena encendida, sin salario o sin lo básico no hay cajita (ni los rótulos de antes).
  medidas  6an.3: a 320 y 440 px, día y noche, ES y EN: la cajita y la hoja sin desborde (sin scroll horizontal, nada fuera de pantalla ni cortado).
Todo caso también exige cero errores de consola.

ok_control_* pasan con la v7.94 y con la v7.95 (prueban que el montaje es el correcto: la pestaña, la hoja, la quincena de hoy, el número); los demás ok_*
son lo nuevo y fallan con la v7.94.
Uso:  cd pruebas && CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome APP=<carpeta de la app> python v795/an.py   (o el primer argumento)
      Las medidas se corren también con FONTCONFIG_FILE=$PWD/letra-angosta.conf.
"""
import asyncio, json, os, re, sys, traceback

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v790'))
sys.path.insert(0, os.path.join(AQUI, '..', 'v780'))
from _v790 import (esperar, ok, resultado, es_control, async_playwright, CHROME, SOLO, FUENTE, LETRA)  # noqa: E402
from _v780 import hacer_nueva, est_base, gasto  # noqa: E402

TEMAS = ['light', 'dark']
LANGS = ['es', 'en']

# ---------------------------------------------------------------- lo que dice el spec (6an.2), escrito a mano
QN = {'es': {1: 'Esta quincena · del 1 al 15', 2: 'Esta quincena · del 16 al fin de mes'},
      'en': {1: 'This paycheck · 1st to 15th', 2: 'This paycheck · 16th to end of month'}}   # 6an.4.2 (Wilmer, 3 nov 14:29Z): «This paycheck»; antes «This half»
FALTA = {'es': 'te falta', 'en': 'short'}
QUEDA = {'es': 'te queda', 'en': 'left'}
RE_ROTULO = r'^(Esta quincena|This paycheck|This half)'   # 6an.4.2: con «This half» también, para que el rótulo viejo se encuentre (y falle) y no vuelva

# ---------------------------------------------------------------- escenarios (salario ₡1,150,000, lo básico ₡800,000, ahorro ₡100,000; día de pago 30)
# (nombre, hoy, lo que entra la primera quincena, gasto (monto, fecha) o None, h esperada, signo, frase en la hoja, número esperado en ES)
# La columna «frase» es la de la v7.94 (6ad: N9 «Pasá», N10 «no alcanza»): sale de abrir esta misma hoja con la v7.94 y no cambia con la v7.95.
ESC = [
    ('d10_pos',        '2026-10-10', 500000, (50000, '2026-10-08'),  1, '+', None,    '₡50,000'),
    ('d10_cero',       '2026-10-10', 500000, (100000, '2026-10-08'), 1, '0', None,    None),
    ('d10_neg_pasa',   '2026-10-10', 300000, None,                   1, '-', 'move',  '−₡100,000'),
    ('d10_neg_alcanza', '2026-10-10', 500000, (400000, '2026-10-08'), 1, '-', 'short', '−₡300,000'),
    ('d10_neg_nada',   '2026-10-10', 300000, (400000, '2026-10-08'), 1, '-', None,    '−₡500,000'),
    # spec 6an.5: q1' = ₡500,000 y q2' = −₡250,000 → la cajita da ₡250,000 (antes ₡500,000)
    ('d10_pos_otra_neg', '2026-10-10', 900000, None,                 1, '+', 'move',  '₡250,000'),
    ('d20_pos',        '2026-10-20', 500000, None,                   2, '+', None,    '₡150,000'),
    ('d20_cero',       '2026-10-20', 500000, (150000, '2026-10-18'), 2, '0', None,    None),
    ('d20_neg_pasa',   '2026-10-20', 500000, (200000, '2026-10-18'), 2, '-', 'move',  '−₡50,000'),
    ('d20_neg_nada',   '2026-10-20', 500000, (400000, '2026-10-18'), 2, '-', None,    '−₡250,000'),
    # 6an.4.1 (Wilmer, 3 nov 14:29:15Z, «A · Arrastra lo que faltó»): aquí q1' = −₡100,000 y q2' = ₡350,000 → la cajita da ₡250,000 (antes ₡350,000)
    ('d20_pos_otra_neg', '2026-10-20', 300000, None,                 2, '+', 'move',  '₡250,000'),
]
# bordes del reloj: el rótulo cambia entre el 15 y el 16 (Costa Rica), y el 1 y el 31 son los extremos
BORDES = [('d01', '2026-10-01', 1), ('d15', '2026-10-15', 1), ('d16', '2026-10-16', 2), ('d31', '2026-10-31', 2)]
# Spec 6bl.1, v7.113: del 16 en adelante la cajita es «Lo que te queda» del mes. En la tabla de arriba, las columnas «signo» y «número» de las filas
# del 20 son las de la caja de la segunda quincena de la hoja (con la regla vieja, 6an.4); la cajita del 16 en adelante se espera con este modelo:
# lo que entra (₡1,150,000) − lo básico (₡800,000) − el ahorro (₡100,000) − lo de «Otros» desde el día de pago (30 del mes anterior) hasta hoy.
# d20_pos ₡250,000; d20_cero ₡100,000; d20_neg_pasa ₡50,000; d20_neg_nada −₡150,000; d20_pos_otra_neg ₡250,000; d16 y d31 ₡250,000.
INC, BASICO, AHORRO = 1150000, 800000, 100000


def queda_modelo(hoy, gasto_=None):
    """«Lo que te queda» del mes (spec 6bl.1), sin pasar por la app ni por las quincenas."""
    g = gasto_[0] if gasto_ and gasto_[1] <= hoy else 0
    return INC - BASICO - AHORRO - g


def plata(n):
    return ('−' if n < 0 else '') + '₡' + f'{abs(n):,}'


def estado(lang, q_a=500000, gasto_=None, q_on=True, **k):
    gs = [gasto(2, gasto_[1], gasto_[0], 'otros')] if gasto_ else []
    e = est_base(on=False, gastos=gs, q={'on': q_on, 'a': q_a})
    e['payday'] = 30
    e['lang'] = lang
    e.update(k)
    return e


async def abrir(nueva, e, hoy, W, H, tema, lang):
    ctx, pg, errs = await nueva(est=e, reloj=hoy + 'T10:00:00-06:00', W=W, H=H, tema=tema, lang=lang)
    await pg.click('.tabs [data-tab=savings]'); await esperar(pg, 600)
    return ctx, pg, errs


def fin(R, errs, nombre):
    if errs:
        R.setdefault('errores_' + nombre, []).extend(errs[:3])


async def cerrar_hoja(pg):
    await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}"); await esperar(pg, 500)


# ---------------------------------------------------------------- lectura de la página
LEE_JS = r"""(re)=>{const N=s=>(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
  const vis=x=>{const r=x.getBoundingClientRect(),c=getComputedStyle(x);return r.width>0&&r.height>0&&c.visibility!=='hidden'&&c.display!=='none'};
  const v=document.getElementById('view');
  const R=new RegExp(re);
  const cs=[...(v||document).querySelectorAll('.cajita')].filter(x=>{const e=x.querySelector('.eyebrow');return e&&R.test(N(e.textContent))});
  cs.forEach((x,i)=>x.setAttribute('data-an',String(i)));
  const c=cs[0]||null;
  const q=(s)=>{const e=c&&c.querySelector(s);return e?N(e.textContent):null};
  let quin=null;try{quin=proQuin()!==null}catch(e){}
  const lang=(typeof S!=='undefined'&&S.lang)||'es';
  const D=I18N[lang]||I18N.es;
  const eb=[...(v||document).querySelectorAll('.eyebrow')].filter(vis).map(e=>N(e.textContent));
  const caj=[...(v||document).querySelectorAll('.cajita')].filter(vis).map(x=>N(x.textContent));
  return {quin,n:cs.length,visible:cs.map(vis),eb:q('.eyebrow'),num:q('.num'),sub:q('.sub'),todo:c?N(c.textContent):null,
    ids:['pfQ1','pfQ2','pfQPh'].filter(i=>document.getElementById(i)),
    ebPorQuincena:eb.filter(t=>t===N(D.pp_q_eb)).length,
    viejas:caj.filter(t=>t.startsWith(N(D.pp_q1s)+' ')||t.startsWith(N(D.pp_q2s)+' ')).length,
    pagina:N((v||document.body).innerText),cuerpo:N(document.body.innerText),
    dic:{move:D.pp_move,short:D.pf_q_short,in:D.pp_in,out:D.pp_out,rest:D.pp_rest,q1:D.pp_q1,q2:D.pp_q2}}}"""

HOJA_JS = r"""()=>{const N=s=>(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
  const s=document.getElementById('sheet');
  const caja=k=>{const x=document.getElementById('pfQB'+k);if(!x)return null;const f=[...x.querySelectorAll('.runway')].map(r=>({a:N(r.children[0]&&r.children[0].textContent),b:N(r.children[1]&&r.children[1].textContent)}));
    const r=x.getBoundingClientRect();return {texto:N(x.innerText),filas:f,queda:f.length?f[f.length-1]:null,l:r.left,r:r.right,w:r.width,corta:x.scrollWidth>x.clientWidth+1}};
  const de=document.documentElement;
  return {abierta:!!s&&s.classList.contains('open'),texto:N(s?s.innerText:''),c1:caja(1),c2:caja(2),sw:de.scrollWidth,cw:de.clientWidth}}"""


def _cifra(s):
    m = re.search(r'(\d[\d,]*)', s or '')
    if not m:
        return None
    v = int(m.group(1).replace(',', ''))
    return -v if (s or '').strip().startswith(('−', '-')) else v


def esperado_cajita(h, c1, c2):
    """6an.4.1: del 16 en adelante, el «Queda» de la segunda caja más mín(0, el de la primera). Spec 6an.5: del 1 al 15, el de la primera más mín(0, el de la
    segunda). Leído de la hoja, escrito como pfSigned («−₡100,000»). Con la otra caja en 0 o más, es el texto de la caja de hoy tal cual (lo de 6an.1)."""
    q1 = c1['queda']['b'] if c1 and c1.get('queda') else None
    q2 = c2['queda']['b'] if c2 and c2.get('queda') else None
    n1, n2 = _cifra(q1), _cifra(q2)
    if h == 1:
        # spec 6an.5: q1' + mín(0, q2')
        if n1 is None or n2 is None or n2 >= 0:
            return q1
        v = n1 + n2
        return ('−' if v < 0 else '') + '₡' + f'{abs(v):,}'
    if n1 is None or n2 is None:
        return None
    # spec 6bl.1, v7.113: del 16 en adelante, «Lo que te queda» = la suma de los dos «Queda» (antes, 6an.4: q2 si la primera no faltó; si faltó, q2 + q1)
    v = n2 + n1
    return ('−' if v < 0 else '') + '₡' + f'{abs(v):,}'


def re_frase(plantilla):
    """La frase del diccionario con {amount} → cualquier monto, como expresión regular."""
    return re.escape(plantilla).replace(re.escape('{amount}'), r'\S+')


def frases(dic):
    return {'move': re.compile(re_frase(dic['move'])), 'short': re.compile(re_frase(dic['short']))}


def hay_frase(texto, dic, cual=None):
    f = frases(dic)
    return {k: bool(r.search(texto)) for k, r in f.items() if cual in (None, k)}


async def lee(pg, lang):
    return await pg.evaluate(LEE_JS, RE_ROTULO)


async def lee_hoja(pg):
    return await pg.evaluate(HOJA_JS)


# ================================================================ hoy · el rótulo, el número y «te falta» / «te queda»
async def revisar_hoy(R, pre, pg, lang, h_esperada, signo, num_es=None):
    """Lee la cajita; abre la hoja, lee la caja de hoy y compara. Cierra la hoja."""
    d = await lee(pg, lang)
    ok(R, f'control_{pre}_hay_quincena', d['quin'] is True, d['quin'])
    ok(R, f'{pre}_una_sola_cajita', d['n'] == 1 and d['visible'] == [True], [d['n'], d['visible']])
    ok(R, f'{pre}_rotulo', d['eb'] == QN[lang][h_esperada], [d['eb'], QN[lang][h_esperada]])
    ok(R, f'{pre}_numero_con_moneda', bool(d['num']) and bool(re.search(r'₡\s?\d', d['num'] or '')), d['num'])
    if signo == '-':
        ok(R, f'{pre}_te_falta', d['sub'] == FALTA[lang], d['sub'])
        ok(R, f'{pre}_numero_negativo', (d['num'] or '').startswith(('−', '-')), d['num'])
    else:
        ok(R, f'{pre}_te_queda', d['sub'] == QUEDA[lang], d['sub'])
        ok(R, f'{pre}_numero_no_negativo', not (d['num'] or '').startswith(('−', '-')), d['num'])
    if num_es and (lang == 'es' or h_esperada == 2):   # del 16 en adelante, el del modelo (spec 6bl.1), en ES y EN
        ok(R, f'{pre}_numero_esperado', d['num'] == num_es, [d['num'], num_es])
    # la hoja de la quincena: se abre por el motor de antes para tener la caja de hoy (control), y después, tocando la cajita
    await pg.evaluate("()=>shQuin()"); await esperar(pg, 700)
    hj = await lee_hoja(pg)
    ok(R, f'control_{pre}_hoja_de_antes_tiene_las_dos_cajas', hj['abierta'] and bool(hj['c1']) and bool(hj['c2']), [hj['abierta'], bool(hj['c1']), bool(hj['c2'])])
    caja = hj['c1'] if h_esperada == 1 else hj['c2']
    q = caja['queda']['b'] if caja and caja['queda'] else None
    ok(R, f'control_{pre}_caja_de_hoy_dice_Queda', bool(caja and caja['queda'] and caja['queda']['a'] == d['dic']['rest']), caja and caja['queda'])
    # 6an.4.1: del 16 en adelante con la primera en negativo, la cajita no es el «Queda» de la caja de hoy sino ese más el de la primera.
    # Spec 6bl.1, v7.113: del 16 en adelante, la suma de los dos «Queda», también con la primera en positivo
    qe = esperado_cajita(h_esperada, hj['c1'], hj['c2'])
    ok(R, f'{pre}_numero_igual_al_Queda_de_la_caja_de_hoy', d['num'] is not None and d['num'] == qe, [d['num'], qe, q])
    otra = hj['c2'] if h_esperada == 1 else hj['c1']
    if signo == '-' and otra and otra['queda'] and otra['queda']['b'] != q:
        ok(R, f'{pre}_no_es_el_de_la_otra_quincena', d['num'] != otra['queda']['b'], [d['num'], otra['queda']['b']])
    await cerrar_hoja(pg)
    return d, hj


async def c_hoy(b):
    R = {}
    nueva = hacer_nueva(b)
    for lang in LANGS:
        for nombre, hoy, qa, g, h, signo, frase, num_es in ESC:
            if h == 2:
                # spec 6bl.1, v7.113: del 16 en adelante, «Lo que te queda» del modelo; el signo de «te falta»/«te queda» sale de ese número
                q = queda_modelo(hoy, g)
                signo, num_es = ('-' if q < 0 else '+'), plata(q)
            e = estado(lang, qa, g)
            ctx, pg, errs = await abrir(nueva, e, hoy, 440, 956, 'light', lang)
            await revisar_hoy(R, f'hoy_{lang}_{nombre}', pg, lang, h, signo, num_es)
            fin(R, errs, f'hoy_{lang}_{nombre}')
            await ctx.close()
        for nombre, hoy, h in BORDES:
            e = estado(lang, 500000)
            ctx, pg, errs = await abrir(nueva, e, hoy, 440, 956, 'light', lang)
            # spec 6bl.1, v7.113: el 16 y el 31, «Lo que te queda» del modelo (₡250,000; con la v7.112, ₡150,000)
            await revisar_hoy(R, f'hoy_{lang}_{nombre}', pg, lang, h, '+', plata(queda_modelo(hoy)) if h == 2 else None)
            fin(R, errs, f'hoy_{lang}_{nombre}')
            await ctx.close()
    return R


# ================================================================ fuera · tocarla abre la hoja; fuera de la hoja no hay frase
async def c_fuera(b):
    R = {}
    nueva = hacer_nueva(b)
    vistas = {'move': 0, 'short': 0, 'ninguna': 0}
    for lang in LANGS:
        for nombre, hoy, qa, g, h, signo, frase, num_es in ESC:
            pre = f'fuera_{lang}_{nombre}'
            e = estado(lang, qa, g)
            ctx, pg, errs = await abrir(nueva, e, hoy, 440, 956, 'light', lang)
            d = await lee(pg, lang)
            ok(R, f'control_{pre}_hay_quincena', d['quin'] is True, d['quin'])
            ok(R, f'{pre}_hay_una_cajita', d['n'] == 1, d['n'])
            # --- fuera de la hoja
            for donde in ('pagina', 'cuerpo'):
                hf = hay_frase(d[donde], d['dic'])
                ok(R, f'{pre}_sin_frase_Pasa_en_{donde}', not hf['move'], d[donde][-300:])
                ok(R, f'{pre}_sin_frase_no_alcanza_en_{donde}', not hf['short'], d[donde][-300:])
            ok(R, f'{pre}_sin_el_rotulo_Por_quincena_encima', d['ebPorQuincena'] == 0, d['ebPorQuincena'])
            ok(R, f'{pre}_sin_las_cajitas_Primera_y_Segunda', d['viejas'] == 0, d['viejas'])
            ok(R, f'{pre}_sin_los_ids_viejos', d['ids'] == [], d['ids'])
            # --- tocarla
            if d['n'] == 1:
                await pg.locator('[data-an="0"]').scroll_into_view_if_needed()
                await pg.click('[data-an="0"]'); await esperar(pg, 800)
            hj = await lee_hoja(pg)
            ok(R, f'{pre}_tocarla_abre_la_hoja', hj['abierta'], hj['abierta'])
            ok(R, f'{pre}_hoja_con_las_dos_cajas', bool(hj['c1']) and bool(hj['c2']), [bool(hj['c1']), bool(hj['c2'])])
            for k, c in ((1, hj['c1']), (2, hj['c2'])):
                if not c:
                    continue
                et = [f['a'] for f in c['filas']]
                ok(R, f'{pre}_caja{k}_Entra_Sale_Queda', d['dic']['in'] in et and d['dic']['out'] in et and et[-1] == d['dic']['rest'] and len(et) >= 3, c['filas'])
            ok(R, f'{pre}_caja1_titulo', bool(hj['c1']) and hj['c1']['texto'].startswith(d['dic']['q1']), hj['c1'] and hj['c1']['texto'][:40])
            ok(R, f'{pre}_caja2_titulo', bool(hj['c2']) and hj['c2']['texto'].startswith(d['dic']['q2']), hj['c2'] and hj['c2']['texto'][:40])
            # el número de la cajita es el «Queda» de la caja de hoy
            caja = hj['c1'] if h == 1 else hj['c2']
            # 6an.4.1: del 16 en adelante con la primera en negativo, el «Queda» de la segunda más el de la primera
            ok(R, f'{pre}_numero_de_la_cajita_igual_al_Queda_de_la_hoja', bool(caja and caja['queda']) and d['num'] == esperado_cajita(h, hj['c1'], hj['c2']), [d['num'], caja and caja['queda'], esperado_cajita(h, hj['c1'], hj['c2'])])
            if h == 2:
                # spec 6bl.1, v7.113: del 16 en adelante, «Lo que te queda» del modelo de esta prueba
                ok(R, f'{pre}_numero_de_la_cajita_es_lo_que_te_queda', d['num'] == plata(queda_modelo(hoy, g)), [d['num'], plata(queda_modelo(hoy, g))])
            # la frase de la hoja abierta tocando la cajita: la que corresponde a este escenario, y solo esa
            hf = hay_frase(hj['texto'], d['dic'])
            ok(R, f'{pre}_tocarla_muestra_la_frase_{frase or "ninguna"}', hf['move'] == (frase == 'move') and hf['short'] == (frase == 'short'), [frase, hf, hj['texto'][-200:]])
            await cerrar_hoja(pg)
            # control: la hoja abierta por shQuin() (la de antes, que no cambia) trae la frase de la tabla; así la tabla es la de esta página
            await pg.evaluate("()=>shQuin()"); await esperar(pg, 700)
            hj0 = await lee_hoja(pg)
            hf0 = hay_frase(hj0['texto'], d['dic'])
            ok(R, f'control_{pre}_shQuin_frase_{frase or "ninguna"}', hj0['abierta'] and hf0['move'] == (frase == 'move') and hf0['short'] == (frase == 'short'), [frase, hf0])
            vistas[frase or 'ninguna'] += 1
            await cerrar_hoja(pg)
            # --- cerrada la hoja, la frase vuelve a no estar en ninguna parte
            d2 = await lee(pg, lang)
            hf2 = hay_frase(d2['cuerpo'], d2['dic'])
            ok(R, f'{pre}_cerrada_la_hoja_sin_frase', not hf2['move'] and not hf2['short'], hf2)
            fin(R, errs, pre)
            await ctx.close()
    ok(R, 'control_fuera_hubo_Pasa_no_alcanza_y_sin_frase', all(v > 0 for v in vistas.values()), vistas)
    return R


# ================================================================ sin · sin quincena encendida no hay cajita
async def c_sin(b):
    R = {}
    nueva = hacer_nueva(b)
    casos = [('apagada', dict(q_on=False), 'q'), ('sin_salario', dict(salary=0), 's'), ('sin_basico', dict(essentials=0), 'b')]
    for lang in LANGS:
        # control: el mismo montaje con la quincena encendida SÍ tiene cajita (y en el primer caso la hoja de antes abre)
        ctx, pg, errs = await abrir(nueva, estado(lang), '2026-10-10', 440, 956, 'light', lang)
        d = await lee(pg, lang)
        ok(R, f'control_sin_{lang}_encendida_hay_quincena', d['quin'] is True, d['quin'])
        ok(R, f'sin_{lang}_encendida_hay_cajita', d['n'] == 1, d['n'])
        fin(R, errs, f'sin_{lang}_control'); await ctx.close()
        for nombre, k, _ in casos:
            pre = f'sin_{lang}_{nombre}'
            ctx, pg, errs = await abrir(nueva, estado(lang, **k), '2026-10-10', 440, 956, 'light', lang)
            d = await lee(pg, lang)
            hay_tab = await pg.evaluate("()=>{const v=document.getElementById('view');return !!v&&v.children.length>0}")
            ok(R, f'control_{pre}_la_pestana_dibuja', hay_tab, hay_tab)
            ok(R, f'control_{pre}_proQuin_es_null', d['quin'] is False, d['quin'])
            ok(R, f'{pre}_no_hay_cajita', d['n'] == 0, [d['n'], d['eb'], d['num']])
            ok(R, f'{pre}_ni_el_rotulo_en_la_pagina', not re.search(RE_ROTULO, d['pagina']), d['pagina'][:200])
            ok(R, f'{pre}_ni_rotulo_viejo_ni_cajitas_viejas', d['ebPorQuincena'] == 0 and d['viejas'] == 0 and d['ids'] == [], [d['ebPorQuincena'], d['viejas'], d['ids']])
            fin(R, errs, pre)
            await ctx.close()
    return R


# ================================================================ medidas · 320 y 440, día y noche, ES y EN, sin desborde
MIDE_JS = r"""()=>{const W=document.documentElement.clientWidth,de=document.documentElement;
  const c=document.querySelector('[data-an="0"]');if(!c)return {hay:false,sw:de.scrollWidth,cw:W};
  const r=c.getBoundingClientRect();
  const hijos=[...c.querySelectorAll('*')].filter(x=>{const q=x.getBoundingClientRect();return q.width>0&&q.height>0}).map(x=>{const q=x.getBoundingClientRect();
    return {t:(x.className||x.tagName).toString().slice(0,20),l:q.left,r:q.right,corta:x.scrollWidth>x.clientWidth+1}});
  return {hay:true,l:r.left,r:r.right,w:r.width,h:r.height,W,sw:de.scrollWidth,cw:W,hijos,
    hmal:hijos.filter(x=>x.l<r.left-1||x.r>r.right+1||x.corta).slice(0,3)}}"""


async def c_medidas(b):
    R = {}
    nueva = hacer_nueva(b)
    escenarios = [e for e in ESC if e[0] in ('d10_neg_pasa', 'd10_pos', 'd20_neg_pasa', 'd20_neg_nada')]
    for lang in LANGS:
        for tema in TEMAS:
            for W, H in ((320, 568), (440, 956)):
                for nombre, hoy, qa, g, h, signo, frase, num_es in escenarios:
                    pre = f'medidas_{lang}_{tema}_{W}_{nombre}'
                    e = estado(lang, qa, g)
                    ctx, pg, errs = await abrir(nueva, e, hoy, W, H, tema, lang)
                    d = await lee(pg, lang)
                    ok(R, f'control_{pre}_hay_quincena', d['quin'] is True, d['quin'])
                    ok(R, f'{pre}_hay_una_cajita', d['n'] == 1, d['n'])
                    m = await pg.evaluate(MIDE_JS)
                    if m.get('hay'):
                        ok(R, f'{pre}_cajita_dentro_de_la_pantalla', m['l'] >= -0.5 and m['r'] <= W + 0.5 and m['w'] > 0 and m['h'] > 0, [m['l'], m['r'], W])
                        ok(R, f'{pre}_nada_cortado_dentro_de_la_cajita', not m['hmal'], m['hmal'])
                    ok(R, f'{pre}_sin_scroll_horizontal', m['sw'] <= m['cw'], [m['sw'], m['cw']])
                    # la hoja que abre
                    if d['n'] == 1:
                        await pg.click('[data-an="0"]'); await esperar(pg, 800)
                    hj = await lee_hoja(pg)
                    ok(R, f'{pre}_tocarla_abre_la_hoja', hj['abierta'], hj['abierta'])
                    if not hj['abierta']:   # sin la cajita (v7.94) se mide la misma hoja abierta por shQuin()
                        await pg.evaluate("()=>shQuin()"); await esperar(pg, 800)
                        hj = await lee_hoja(pg)
                    ok(R, f'control_{pre}_hoja_abierta', hj['abierta'] and bool(hj['c1']) and bool(hj['c2']), hj['abierta'])
                    cajas = [c for c in (hj['c1'], hj['c2']) if c]
                    ok(R, f'{pre}_hoja_cajas_dentro_de_la_pantalla', bool(cajas) and all(c['l'] >= -0.5 and c['r'] <= W + 0.5 and not c['corta'] for c in cajas),
                       [(c['l'], c['r'], c['corta']) for c in cajas])
                    ok(R, f'{pre}_hoja_sin_scroll_horizontal', hj['sw'] <= hj['cw'], [hj['sw'], hj['cw']])
                    fin(R, errs, pre)
                    await ctx.close()
    return R


# ================================================================ correr
CASOS = [('hoy', c_hoy), ('fuera', c_fuera), ('sin', c_sin), ('medidas', c_medidas)]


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
            R['_controles'] = 'pasan' if not ctl else 'FALLAN: ' + ', '.join(ctl[:20])
            R['_comprobaciones'] = sum(1 for k in R if k.startswith('ok_'))
            R['_nuevas_que_fallan'] = len(arr)
            R['_segundos'] = round(asyncio.get_event_loop().time() - t0, 1)
            salida = {k: v for k, v in R.items() if not (k.startswith('ok_') and v is True) and not (k.startswith('errores') and not v)}
            infos = [k for k in salida if k.startswith('info_')]
            for k in infos[12:]:
                del salida[k]
            for k in infos[:12]:
                salida[k] = json.dumps(salida[k], ensure_ascii=False, default=str)[:300]
            for k in [k for k in salida if k.startswith('ok_') and not salida[k]][40:]:
                del salida[k]
            print(json.dumps({'caso': nombre, 'app': FUENTE, 'letra': LETRA, **salida}, ensure_ascii=False, default=str)); sys.stdout.flush()
            resumen[nombre] = {'nuevo': 'pasa' if not arr else 'falla', 'controles': 'pasan' if not ctl else 'fallan',
                               'errores_consola': 'errores de consola' in malos, 'excepcion': 'excepcion' in R}
            if malos:
                fallan.append(nombre)
        await b.close()
    print(json.dumps({'resumen': 'v795/an.py (spec 6an.1 a 6an.3)', 'casos': resumen, 'fallan': fallan}, ensure_ascii=False)); sys.stdout.flush()
    assert not fallan, 'v795/an.py falla: ' + ', '.join(fallan)


if __name__ == '__main__':
    asyncio.run(correr())
