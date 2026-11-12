"""v795/ar.py · prueba independiente de la v7.95 (spec «## 6ar, v7.95»: los pasos para instalar en iPhone, con ≡ y «Ver más»).

Regla 12: la escribió un agente que NO construyó la v7.95, desde el texto de 6ar. De la app se usa solo lo que ya existía en la v7.94 para LLEGAR y LEER:
el estado en localStorage (forma de lista6l/_comun.estado, con una deuda), el agente de iPhone/Safari sin instalar (la tarjeta «Ponela en tu inicio» de
U3, v7.62), su botón «Cómo» (se busca por el texto de inst_how dentro de la tarjeta de Hoy), #sheet y #sheetBody, isDark() e I18N. Los textos nuevos
(inst_s1 e inst_s2) van escritos aquí, copiados de la tabla de 6ar, y la prueba exige que esa misma tabla del spec los tenga tal cual (que no se separen).
Lo que no cambia (inst_h, inst_b, inst_s3 y sheet_ok) se lee del diccionario de la v7.94 (proto/v794: `git show`; V794=<carpeta> para usar otra).

PUESTA AL DÍA · v7.114 (12 nov 2026) · spec 6bo.9 regla 3: «Mientras sale ["¿Ya pagaste?"], las tarjetas de instalar y de copia esperan». Con el
estado de esta prueba (una tarjeta con mínimo, día de pago 30, reloj 3 nov) la v7.114 muestra «¿Ya pagaste?» y la de instalar espera, así que no
había botón «Cómo». El estado lleva ahora la marca de que ya se contestó, la misma que guarda la app (6bo.2 regla 6: «Al contestar se guarda
`S.nudge.yp = localISO(paydays().next)`» → '2026-11-30'). Nada más cambia en textos ni medidas. Caso nuevo `espera`: sin la marca sale «¿Ya
pagaste?» y la de instalar NO; con la marca (y se comprueba que es la fecha que calcula la app), al revés. `espera` falla con las versiones de
antes de la v7.114, que no tienen «¿Ya pagaste?». Mutantes (copia de app/): nudgeCard sin `||ypState()` (la de instalar sale junto a «¿Ya
pagaste?») → falla `espera`; ypState sin mirar la marca (`if(!yp||yp<next)` → `if(true)`) → fallan `espera`, `textos` y `medidas`.

Casos (SOLO=spec,textos,medidas,espera elige):
  spec     la fila de la tabla de 6ar de inst_s1 e inst_s2 dice, en ES y en EN, exactamente lo que esta prueba espera.
  textos   ES y EN, 390×844 de día: la hoja de «Cómo» muestra, en este orden, inst_h (título), inst_b, inst_s1, inst_s2, inst_s3 y el botón sheet_ok;
           inst_s1 e inst_s2 son los de 6ar (texto dibujado y diccionario); inst_h, inst_b, inst_s3 y sheet_ok son los de la v7.94; los pasos viejos no salen.
  medidas  320×568, 375×667 y 440×956, día y noche, ES y EN: sin scroll horizontal (página ni hoja); cada párrafo de la hoja (y el título) entero dentro de
           la hoja a lo ancho y sin cortarse; cada paso, llevado a la vista dentro de la hoja, se ve entero; «Entendido» se alcanza (a la vista, nada lo
           tapa) y al tocarlo la hoja se cierra. Los textos se vuelven a comparar en cada tamaño.
  espera   v7.114 · 6bo.9 regla 3: ES, 390×844 de día. Sin la marca: sale #ypCard y ninguna tarjeta con «Cómo». Con la marca: no sale #ypCard y sí la de instalar.
Todo caso también exige cero errores de consola. ok_control_* pasan con la v7.94 y con la v7.95 (la tarjeta sale, la hoja se abre con 4 párrafos, el tema
es el pedido, el diccionario de la v7.94 se leyó); los demás ok_* son lo nuevo y fallan con la v7.94 (los textos) o miden.
Uso:  cd pruebas && CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python v795/ar.py [carpeta de la app]   (por defecto ../app; o APP=carpeta)
      Las medidas se corren también con FONTCONFIG_FILE=$PWD/letra-angosta.conf.
No comprobado: la letra de Apple (SF Pro) y Safari de verdad; que el ≡ se dibuje con su forma (solo se mide que ocupa lugar).
"""
import asyncio, json, os, re, shutil, subprocess, sys, tempfile, traceback, atexit

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v790'))
from _v790 import (esperar, cerrar_recorrido, ok, resultado, es_control, async_playwright, vigilar, servir,  # noqa: E402
                   CHROME, SOLO, FUENTE, LETRA, BASE, KEY_POR_DEFECTO, deuda)
sys.path.insert(0, os.path.join(AQUI, '..', 'lista6l'))
from _comun import estado  # noqa: E402

RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..'))
SPEC = os.path.join(RAIZ, 'docs', 'HOMECOMING-v7-SPEC.md')
RELOJ = '2026-11-03T10:00:00-06:00'
LANGS = ['es', 'en']
TEMAS = ['light', 'dark']
ANCHOS = [(320, 568), (375, 667), (440, 956)]
IPHONE_SAFARI = ('Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) '
                 'Version/17.5 Mobile/15E148 Safari/604.1')

# ---------------------------------------------------------------- lo que dice el spec (6ar), escrito a mano
NUEVO = {
    'es': {'inst_s1': '1. Tocá Compartir. Si no lo ves, tocá ≡ o «···» y después Compartir.',
           'inst_s2': '2. Si no ves «Agregar a inicio», tocá «Ver más». Después tocá «Agregar a inicio».'},
    'en': {'inst_s1': '1. Tap Share. If you don\'t see it, tap ≡ or “···”, then Share.',
           'inst_s2': '2. If you don\'t see “Add to Home Screen”, tap “View More”. Then tap “Add to Home Screen”.'},
}
IGUALES = ['inst_h', 'inst_b', 'inst_s3', 'sheet_ok']   # 6ar: «inst_s3 no cambia»; el título, el texto de arriba y el botón tampoco se tocan
COMO = {'es': 'Cómo', 'en': 'How'}                     # inst_how (U3, v7.62): para ubicar el botón de la tarjeta


def N(s):
    return re.sub(r'\s+', ' ', (s or '').replace(' ', ' ').replace(' ', ' ')).strip()


# ---------------------------------------------------------------- el diccionario de la v7.94
_V794 = {}


def carpeta_v794():
    """app/ de proto/v794 en una carpeta temporal (git archive), o V794=<carpeta>, o /tmp/claude-0/w794/app."""
    if 'p' in _V794:
        return _V794['p']
    p = os.environ.get('V794')
    if p and os.path.isfile(os.path.join(p, 'index.html')):
        _V794['p'] = os.path.abspath(p); return _V794['p']
    tmp = tempfile.mkdtemp(prefix='v795ar-v794-')
    try:
        ref = 'proto/v794'
        if subprocess.run(['git', '-C', RAIZ, 'rev-parse', '--verify', '-q', ref], capture_output=True).returncode != 0:
            ref = 'origin/proto/v794'
        a = subprocess.run(['git', '-C', RAIZ, 'archive', ref, 'app/index.html'], capture_output=True, check=True).stdout
        subprocess.run(['tar', '-x', '-C', tmp], input=a, check=True)
        _V794['p'] = os.path.join(tmp, 'app')
        atexit.register(shutil.rmtree, tmp, True)
    except Exception:
        shutil.rmtree(tmp, True)
        alt = '/tmp/claude-0/w794/app'
        _V794['p'] = alt if os.path.isfile(os.path.join(alt, 'index.html')) else None
    return _V794['p']


async def dic_v794(b):
    if 'd' in _V794:
        return _V794['d']
    c = carpeta_v794()
    if not c:
        _V794['d'] = None; return None
    srv = servir(c)
    try:
        ctx = await b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block')
        pg = await ctx.new_page()
        await pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/index.html')
        await pg.wait_for_function("()=>typeof I18N==='object'")
        _V794['d'] = await pg.evaluate("(ks)=>{const o={};for(const L of ['es','en'])o[L]=Object.fromEntries(ks.map(k=>[k,I18N[L][k]]));return o}",
                                       IGUALES + ['inst_s1', 'inst_s2', 'inst_how'])
        await ctx.close()
    finally:
        srv.shutdown()
    return _V794['d']


# ---------------------------------------------------------------- abrir la app y la hoja de «Cómo»
YP_MARCA = '2026-11-30'   # v7.114 · spec 6bo.2 regla 6: `S.nudge.yp = localISO(paydays().next)`; con RELOJ (3 nov) y día de pago 30 (lista6l/_comun.estado)


def est_(lang, tema, marca=True):
    e = estado([deuda('a', 'Tarjeta', 'card', 300000, 15000, 20, apr=30)], lang=lang, theme=tema)
    e['tips'] = {'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True}
    if marca:   # v7.114 · spec 6bo.9 regla 3 · «¿Ya pagaste?» ya contestada: si no, la tarjeta de instalar espera y esta prueba no tiene qué medir
        e['nudge'] = {'yp': YP_MARCA}
    return e


async def abrir(b, W, H, lang, tema, marca=True):
    o = dict(viewport={'width': W, 'height': H}, device_scale_factor=2, is_mobile=True, has_touch=True, user_agent=IPHONE_SAFARI,
             locale='en-US' if lang == 'en' else 'es-CR', timezone_id='America/Costa_Rica', service_workers='block',
             reduced_motion='reduce', color_scheme=tema)
    ctx = await b.new_context(**o)
    ctx.set_default_timeout(10000); ctx.set_default_navigation_timeout(60000)
    pg = await ctx.new_page(); errs = []; vigilar(pg, errs)
    await pg.clock.set_fixed_time(RELOJ)
    await pg.goto(BASE + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY_POR_DEFECTO, json.dumps(est_(lang, tema, marca), ensure_ascii=False)])
    await pg.goto(BASE + '/index.html')
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await esperar(pg, 600)
    await cerrar_recorrido(pg)
    return ctx, pg, errs


# La tarjeta de instalar de Hoy: un .nudge en #view; su botón «Cómo» por el texto. Se marca para tocarlo con un clic de verdad.
TARJETA_JS = r"""(como)=>{const n=s=>(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
  const cs=[...document.querySelectorAll('#view .nudge')].filter(x=>x.getBoundingClientRect().height>0);
  const c=cs[0]||null;const b=c?[...c.querySelectorAll('button')].find(x=>n(x.textContent)===como):null;if(b)b.setAttribute('data-v795ar','1');
  return {n:cs.length,texto:c?n(c.innerText):null,boton:!!b,dark:(()=>{try{return isDark()}catch(e){return null}})(),
    tema:(()=>{try{return S.theme}catch(e){return null}})(),inst_card:(()=>{try{return I18N[S.lang].inst_card}catch(e){return null}})()}}"""

HOJA_JS = r"""()=>{const n=s=>(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
  const s=document.getElementById('sheet'),b=document.getElementById('sheetBody');const abierta=!!s&&s.classList.contains('open');
  const h=b&&b.querySelector('h3');const ps=b?[...b.querySelectorAll('p')]:[];const bt=b?[...b.querySelectorAll('button')].filter(x=>x.getBoundingClientRect().width>0):[];
  return {abierta,titulo:h?n(h.innerText):null,ps:ps.map(p=>n(p.innerText)),botones:bt.map(x=>n(x.textContent)),texto:b?n(b.innerText):''}}"""

# Medidas: página y hoja sin scroll horizontal; título, párrafos y botón dentro de la hoja a lo ancho y sin cortarse; el ≡ ocupa lugar.
MIDE_JS = r"""()=>{const s=document.getElementById('sheet'),b=document.getElementById('sheetBody'),de=document.documentElement;
  const sr=s.getBoundingClientRect();const out=[];const W=innerWidth;
  const piezas=[...b.querySelectorAll('h3,p,button')].filter(x=>x.getBoundingClientRect().width>0);
  for(const e of piezas){const r=e.getBoundingClientRect(),nm=e.tagName+' «'+(e.textContent||'').trim().slice(0,28)+'»';
    if(r.left<sr.left-0.5||r.right>sr.right+0.5)out.push(nm+' fuera de la hoja a lo ancho: '+Math.round(r.left)+'–'+Math.round(r.right)+' en '+Math.round(sr.left)+'–'+Math.round(sr.right));
    if(r.left<-0.5||r.right>W+0.5)out.push(nm+' fuera de la pantalla: '+Math.round(r.left)+'–'+Math.round(r.right));
    if(e.scrollWidth>e.clientWidth+1)out.push(nm+' cortado a lo ancho: '+e.scrollWidth+' > '+e.clientWidth);
    if(e.tagName==='BUTTON'&&e.scrollHeight>e.clientHeight+2)out.push(nm+' texto que no cabe en el botón');}
  let tri=null;const w=document.createTreeWalker(b,NodeFilter.SHOW_TEXT);let x;while((x=w.nextNode())){const i=x.data.indexOf('≡');if(i>=0){const R=document.createRange();R.setStart(x,i);R.setEnd(x,i+1);const q=R.getBoundingClientRect();tri={w:q.width,h:q.height};break;}}
  return {problemas:out.slice(0,12),swPag:de.scrollWidth,cwPag:de.clientWidth,swHoja:s.scrollWidth,cwHoja:s.clientWidth,swCuerpo:b.scrollWidth,cwCuerpo:b.clientWidth,
    hoja:[Math.round(sr.left),Math.round(sr.top),Math.round(sr.right),Math.round(sr.bottom)],alto:innerHeight,piezas:piezas.length,tri}}"""

# Un elemento de la hoja (párrafo i o el botón) llevado a la vista dentro de la hoja: entero dentro de la hoja y de la pantalla, y nada lo tapa en su centro.
VISTA_JS = r"""(q)=>{const s=document.getElementById('sheet'),b=document.getElementById('sheetBody');
  const e=q==='btn'?[...b.querySelectorAll('button')].find(x=>x.getBoundingClientRect().width>0):[...b.querySelectorAll('p')][q];if(!e)return {hay:false};
  e.scrollIntoView({block:'nearest',inline:'nearest'});const r=e.getBoundingClientRect(),sr=s.getBoundingClientRect();
  const dentro=r.top>=Math.max(sr.top,0)-0.5&&r.bottom<=Math.min(sr.bottom,innerHeight)+0.5&&r.left>=sr.left-0.5&&r.right<=sr.right+0.5;
  const ef=document.elementFromPoint((r.left+r.right)/2,(r.top+r.bottom)/2);
  return {hay:true,dentro,encima:!!ef&&(ef===e||e.contains(ef)),r:[Math.round(r.left),Math.round(r.top),Math.round(r.right),Math.round(r.bottom)],
    hoja:[Math.round(sr.left),Math.round(sr.top),Math.round(sr.right),Math.round(sr.bottom)],alto:innerHeight}}"""


async def abrir_como(R, pre, pg, lang, tema=None):
    """Toca «Cómo» en la tarjeta de instalar; devuelve lo que muestra la hoja (o None si no se pudo)."""
    c = await pg.evaluate(TARJETA_JS, COMO[lang])
    ok(R, f'control_{pre}_tarjeta_de_instalar_sale', c['n'] == 1 and c['inst_card'] is not None and c['texto'] is not None and N(c['inst_card']) in c['texto'], c)
    ok(R, f'control_{pre}_boton_como', c['boton'], c)
    if tema is not None:
        ok(R, f'control_{pre}_tema_{tema}', c['tema'] == tema and c['dark'] is (tema == 'dark'), [c['tema'], c['dark']])
    if not c['boton']:
        return None
    await pg.click('[data-v795ar="1"]'); await esperar(pg, 700)
    h = await pg.evaluate(HOJA_JS)
    ok(R, f'control_{pre}_hoja_abierta_con_titulo_4_parrafos_y_boton', h['abierta'] and bool(h['titulo']) and len(h['ps']) == 4 and len(h['botones']) == 1,
       {k: h[k] for k in ('abierta', 'titulo', 'ps', 'botones')})
    return h


def revisar_textos(R, pre, h, lang, v794, dic):
    """Lo dibujado: título inst_h, párrafos [inst_b, inst_s1, inst_s2, inst_s3], botón sheet_ok. inst_s1/s2 los de 6ar; lo demás, el de la v7.94."""
    ps = (h or {}).get('ps') or []
    viejo = v794[lang]
    ok(R, f'{pre}_inst_s1_dibujado_como_6ar', len(ps) > 1 and ps[1] == N(NUEVO[lang]['inst_s1']), [ps[1] if len(ps) > 1 else None, NUEVO[lang]['inst_s1']])
    ok(R, f'{pre}_inst_s2_dibujado_como_6ar', len(ps) > 2 and ps[2] == N(NUEVO[lang]['inst_s2']), [ps[2] if len(ps) > 2 else None, NUEVO[lang]['inst_s2']])
    ok(R, f'{pre}_sin_los_pasos_de_la_v794', N(viejo['inst_s1']) not in (h or {}).get('texto', '') and N(viejo['inst_s2']) not in (h or {}).get('texto', ''),
       [viejo['inst_s1'], viejo['inst_s2']])
    ok(R, f'control_{pre}_inst_h_como_v794', (h or {}).get('titulo') == N(viejo['inst_h']), [(h or {}).get('titulo'), viejo['inst_h']])
    ok(R, f'control_{pre}_inst_b_como_v794', len(ps) > 0 and ps[0] == N(viejo['inst_b']), [ps[0] if ps else None, viejo['inst_b']])
    ok(R, f'control_{pre}_inst_s3_como_v794', len(ps) > 3 and ps[3] == N(viejo['inst_s3']), [ps[3] if len(ps) > 3 else None, viejo['inst_s3']])
    ok(R, f'control_{pre}_boton_sheet_ok_como_v794', ((h or {}).get('botones') or [None])[0] == N(viejo['sheet_ok']), [(h or {}).get('botones'), viejo['sheet_ok']])
    if dic is not None:
        for k in ('inst_s1', 'inst_s2'):
            ok(R, f'{pre}_diccionario_{k}_igual_a_6ar', dic[lang][k] == NUEVO[lang][k], [dic[lang][k], NUEVO[lang][k]])
        for k in IGUALES:
            ok(R, f'control_{pre}_diccionario_{k}_igual_a_v794', dic[lang][k] == viejo[k], [dic[lang][k], viejo[k]])


def fin(R, errs, nombre):
    if errs:
        R.setdefault('errores_' + nombre, []).extend(errs[:3])


# ================================================================ spec · la tabla de 6ar dice lo mismo que esta prueba
async def c_spec(b):
    R = {}
    txt = open(SPEC, encoding='utf-8').read()
    i = txt.find('## 6ar, v7.95')
    ok(R, 'control_spec_tiene_6ar', i >= 0, SPEC)
    sec = txt[i:] if i >= 0 else ''
    j = sec.find('\n## ', 4)
    sec = sec[:j] if j > 0 else sec
    filas = {}
    for linea in sec.splitlines():
        m = re.match(r'^\s*\|\s*`(inst_s\d)`\s*\|(.*)\|\s*$', linea)
        if m:
            celdas = [c.strip() for c in m.group(2).split('|')]
            filas[m.group(1)] = celdas
    R['info_filas_de_6ar'] = sorted(filas)
    for k in ('inst_s1', 'inst_s2'):
        f = filas.get(k)
        ok(R, f'spec_6ar_fila_{k}_dos_columnas', f is not None and len(f) == 2, f)
        for n_, lang in enumerate(LANGS):
            ok(R, f'spec_6ar_{k}_{lang}_igual_a_la_prueba', bool(f) and len(f) == 2 and f[n_] == NUEVO[lang][k], [f[n_] if f and len(f) == 2 else f, NUEVO[lang][k]])
            ok(R, f'spec_6ar_{k}_{lang}_aparece_en_la_seccion', NUEVO[lang][k] in sec)
    ok(R, 'spec_6ar_dice_que_inst_s3_no_cambia', '`inst_s3` no cambia' in sec)
    return R


# ================================================================ textos · ES y EN a 390, de día
async def c_textos(b):
    R = {}
    v794 = await dic_v794(b)
    ok(R, 'control_diccionario_v794_leido', bool(v794) and all(v794[L].get(k) for L in LANGS for k in IGUALES + ['inst_s1', 'inst_s2']), v794)
    if not v794:
        return R
    for lang in LANGS:
        ok(R, f'control_v794_{lang}_inst_how_es_{COMO[lang]}', v794[lang]['inst_how'] == COMO[lang], v794[lang]['inst_how'])
        ok(R, f'control_v794_{lang}_pasos_viejos_distintos_de_6ar', all(v794[lang][k] != NUEVO[lang][k] for k in ('inst_s1', 'inst_s2')), v794[lang])
        pre = f'textos_{lang}'
        ctx, pg, errs = await abrir(b, 390, 844, lang, 'light')
        dic = await pg.evaluate("(ks)=>{const o={};for(const L of ['es','en'])o[L]=Object.fromEntries(ks.map(k=>[k,I18N[L][k]]));return o}", IGUALES + ['inst_s1', 'inst_s2'])
        h = await abrir_como(R, pre, pg, lang, 'light')
        R[f'info_{pre}_hoja'] = h
        revisar_textos(R, pre, h, lang, v794, dic)
        fin(R, errs, pre)
        await ctx.close()
    return R


# ================================================================ medidas · 320, 375 y 440; día y noche; ES y EN
async def c_medidas(b):
    R = {}
    v794 = await dic_v794(b)
    ok(R, 'control_diccionario_v794_leido', bool(v794), v794)
    if not v794:
        return R
    for W, H in ANCHOS:
        for tema in TEMAS:
            for lang in LANGS:
                pre = f'medidas_{W}_{tema}_{lang}'
                ctx, pg, errs = await abrir(b, W, H, lang, tema)
                h = await abrir_como(R, pre, pg, lang, tema)
                if h is not None and h['abierta']:
                    revisar_textos(R, pre, h, lang, v794, None)
                    m = await pg.evaluate(MIDE_JS)
                    ok(R, f'{pre}_sin_scroll_horizontal_pagina', m['swPag'] <= m['cwPag'], m)
                    ok(R, f'{pre}_sin_scroll_horizontal_hoja', m['swHoja'] <= m['cwHoja'] + 1 and m['swCuerpo'] <= m['cwCuerpo'] + 1, m)
                    ok(R, f'{pre}_todo_dentro_de_la_hoja_sin_cortarse', m['problemas'] == [] and m['piezas'] >= 6, m)
                    ok(R, f'{pre}_el_simbolo_ocupa_lugar', bool(m['tri']) and m['tri']['w'] > 0 and m['tri']['h'] > 0, m['tri'])
                    for i in range(4):
                        v = await pg.evaluate(VISTA_JS, i)
                        ok(R, f'{pre}_parrafo_{i + 1}_entero_a_la_vista', v.get('hay') and v['dentro'], v)
                    v = await pg.evaluate(VISTA_JS, 'btn')
                    ok(R, f'{pre}_entendido_a_la_vista_sin_tapar', v.get('hay') and v['dentro'] and v['encima'], v)
                    cerro = False
                    if v.get('hay') and v['dentro'] and v['encima']:   # solo se toca si se alcanza; si no, la falla es la de arriba (no una excepción)
                        await pg.locator('#sheetBody button').filter(has_text=v794[lang]['sheet_ok']).first.click(); await esperar(pg, 700)
                        cerro = await pg.evaluate("()=>!document.getElementById('sheet').classList.contains('open')")
                    ok(R, f'{pre}_entendido_cierra_la_hoja', cerro)
                fin(R, errs, pre)
                await ctx.close()
    return R


# ================================================================ espera · v7.114, spec 6bo.9 regla 3
ESPERA_JS = r"""(como)=>{const n=s=>(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
  const vis=x=>x.getBoundingClientRect().height>0;const cs=[...document.querySelectorAll('#view .nudge')].filter(vis);
  const yp=document.querySelector('#view #ypCard');const g=f=>{try{return f()}catch(e){return null}};
  return {tab:g(()=>tab),nudges:cs.map(x=>x.id||'(sin id)'),ypCard:!!yp&&vis(yp),
    como:[...document.querySelectorAll('#view button')].filter(vis).some(x=>n(x.textContent)===como),
    instCard:cs.some(x=>n(x.innerText).includes(n(g(()=>I18N[S.lang].inst_card)||'\u0000'))),
    marca:g(()=>S.nudge&&S.nudge.yp)||null,proximo:g(()=>localISO(paydays().next))}}"""


async def c_espera(b):
    """6bo.9 regla 3: «Mientras sale, las tarjetas de instalar y de copia esperan». Y 6bo.2 regla 10: «Recargar después de contestar: no sale»."""
    R = {}
    ctx, pg, errs = await abrir(b, 390, 844, 'es', 'light', marca=False)
    a = await pg.evaluate(ESPERA_JS, COMO['es']); R['info_espera_sin_marca'] = a
    ok(R, 'espera_sin_marca_sale_ya_pagaste_y_la_de_instalar_espera', a['tab'] == 'today' and a['marca'] is None and a['ypCard'] and a['nudges'] == ['ypCard'] and
       not a['como'] and not a['instCard'], a)
    fin(R, errs, 'espera_sin_marca'); await ctx.close()
    ctx, pg, errs = await abrir(b, 390, 844, 'es', 'light')
    c = await pg.evaluate(ESPERA_JS, COMO['es']); R['info_espera_con_marca'] = c
    ok(R, 'espera_la_marca_es_la_que_guarda_la_app', c['marca'] == YP_MARCA and c['proximo'] == YP_MARCA, [c['marca'], c['proximo'], YP_MARCA])
    ok(R, 'espera_con_marca_no_sale_ya_pagaste_y_sale_la_de_instalar', c['tab'] == 'today' and not c['ypCard'] and len(c['nudges']) == 1 and c['como'] and c['instCard'], c)
    fin(R, errs, 'espera_con_marca'); await ctx.close()
    return R


# ================================================================ correr
CASOS = [('spec', c_spec), ('textos', c_textos), ('medidas', c_medidas), ('espera', c_espera)]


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
            infos = [k for k in salida if k.startswith('info_')]
            for k in infos[12:]:
                del salida[k]
            for k in infos[:12]:
                salida[k] = json.dumps(salida[k], ensure_ascii=False, default=str)[:400]
            print(json.dumps({'caso': nombre, 'app': FUENTE, 'letra': LETRA, **salida}, ensure_ascii=False, default=str)); sys.stdout.flush()
            resumen[nombre] = {'nuevo': 'pasa' if not arr else 'falla', 'controles': 'pasan' if not ctl else 'fallan',
                               'errores_consola': 'errores de consola' in malos, 'excepcion': 'excepcion' in R}
            if malos:
                fallan.append(nombre)
        await b.close()
    print(json.dumps({'resumen': 'v795/ar.py (spec 6ar)', 'casos': resumen, 'fallan': fallan}, ensure_ascii=False)); sys.stdout.flush()
    assert not fallan, 'v795/ar.py falla: ' + ', '.join(fallan)


if __name__ == '__main__':
    asyncio.run(correr())
