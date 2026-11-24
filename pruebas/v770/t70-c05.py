"""t70-c05 · la forma de las cajitas del PRO (spec 6q.4 8 y 10, 70-Q3, 70-Q4; 6m.2), al día con 6u.4 y 6u.6 (v7.80), con los datos de ejemplo de la app y el PRO prendido
desde la pantalla (Ajustes › Datos de ejemplo «base», Tu plata › «Anotá lo que gastás» › «Activar el PRO», «Cuánto va a cada grupo», el ingreso › «Cambiar» › «Por quincena»).
Sin PRO (spec 6v8.45, K134, 24 nov): ya no hay «Activar el PRO»; el PRO está prendido solo, y «Cuánto va a cada grupo» se abre por Tu plata › «Lo básico» ›
«Repartí lo básico en grupos ›» (ok_*c_repartir_por_toques, antes ok_*c_repartir_al_activar); ok_*prendido_sin_hoja mide que nada se abrió solo.
Con la v8, además (estaban tapadas por la excepción de «Activar»): (b) se mide en la hoja de la fila 35 (filas, no 2 × 3; ver FILAS_TP) y en Tu plata las cajitas van en
columna a todo ancho (el corredor, CORREDOR). Ninguna regla quitada: cada llave mide lo mismo en el lugar nuevo.
A 320, 375, 390 y 440 px, de día y de noche, en español y en inglés. Correrla con las dos letras (la del contenedor y FONTCONFIG_FILE=letra-angosta.conf).

  (a) La hoja del ingreso con la quincena: 4 filas (#ingRows .runway: «Cada mes», «Día de pago», «Del 1 al 15», «Aguinaldo», en ese orden), una debajo de otra, todas a todo el ancho del
      grupo y con los números en la misma columna a la derecha. (v7.101, spec 6ba.9 1 d: antes eran 4 cajitas en 2 × 2 sin ninguna a lo ancho, y en columna a 320.)
      Control: sin la quincena son 3 filas («Cada mes», «Día de pago», «Aguinaldo») con las mismas reglas (antes: 3 cajitas y el aguinaldo a lo ancho, como en la v7.66).
  (b) (6u.4 punto 1 y 6u.6 «Pantalla») La tarjeta de lo básico: las 5 cajitas de grupo y la sexta («Lo básico al mes») en 2 × 3 a 375, 390 y 440 —cada fila con las dos del mismo
      borde de arriba, alto y ancho, y llenando la tarjeta—; a 320 el spec dice «se mide si caben 2 columnas», así que se acepta 2 × 3 pareja o una columna, y se anota
      cuál (`info_*b_columnas`). Con un grupo pasado («te pasaste» en negrita) y la fila de «Otros». Ningún rótulo en más de 2 renglones (el spec de las cajitas no deja 3).
  (c) Tu plata con el PRO y las hojas del PRO (las de 6q y las nuevas de 6u: «Cuánto va a cada grupo», «Color de {grupo}», la hoja de un grupo y la lista de «Otros»): nada fuera
      de la pantalla ni cortado; en Tu plata, cada pareja de cajitas con el mismo borde de arriba, el mismo alto y el mismo ancho (6q.4, regla de simetría).
  A 320 las cajitas van en columna (6m.2), salvo las de la tarjeta de lo básico (b).
Cambios con 6u: sale la hoja «Por semana» (6u.3) con sus tres formas (normal, «Hasta el», «No alcanza»), y con ella la cajita; entran (b) y las hojas nuevas. Cuando no alcanza
(G > free), Tu plata sigue sin salirse (`c_tuplata_noalcanza`).
La escribió quien arregla (regla 12: lo dice _v770.py); los anchos esperados salen de la regla (2 × 2 parejo), no de la pantalla.
Falla con 0a2f2ed: (a) el aguinaldo va a lo ancho y «Del 1 al 15» sola. Falla con la v7.70.4: no hay «Cuánto va a cada grupo» ni la tarjeta (b).

v7.80, hallazgo: «ok_*_b_rotulos» (cada rótulo de la tarjeta de lo básico en 1 o 2 renglones y sin una palabra partida, 70-Q7 y 25 B) falla con la v7.80 en inglés a 375 y 390:
«Essentials a month» sale «Essential / s a / month». Es del app, no de la prueba; la llave está aparte de «ok_*_b_tarjeta» (la forma 2 × 3) para que se vea sola."""
import os as _o_pegar  # v7.100 (spec 6az.8): «Pegar lo del banco» escondido en la beta; esta prueba lo enciende con window.HC_PEGAR
for _k in ('V764_INIT', 'V780_INIT', 'V790_INIT'):
    _o_pegar.environ.setdefault(_k, _o_pegar.path.join(_o_pegar.path.dirname(_o_pegar.path.abspath(__file__)), *(['..'] if _o_pegar.path.basename(_o_pegar.path.dirname(_o_pegar.path.abspath(__file__))) != 'pruebas' else []), 'pegar_init.js'))
import datetime
from _v770 import solo_este, reloj_de, cargar_ejemplo, a_pestana, poner, est_pro

H = datetime.date(2026, 10, 20)
ANCHOS = [(320, 568), (375, 667), (390, 844), (440, 956)]

# las cajitas de una raíz, por grupo (.cajitas): caja, renglones del rótulo (por los renglones del texto, no por el alto: fitPairs le pone min-height)
CAJ = r"""(sel)=>{const root=document.querySelector(sel);if(!root)return null;
  /* renglones del texto: solo las cajas de los nodos de texto (el punto de color del grupo, 6u.4, no es un renglón) */
  const lines=e=>{if(!e)return 0;const T=[],w=document.createTreeWalker(e,NodeFilter.SHOW_TEXT);let n;while((n=w.nextNode())){if(!n.textContent.trim())continue;const r=document.createRange();r.selectNodeContents(n);
    [...r.getClientRects()].forEach(x=>{if(x.width<1)return;if(!T.some(y=>Math.abs(y-x.top)<3))T.push(x.top);});}return T.length;};
  /* palabras que quedan partidas en dos renglones (una palabra más ancha que su caja): lo que no se debe ver en un rótulo */
  const rotas=e=>{if(!e)return 0;let k=0;const w=document.createTreeWalker(e,NodeFilter.SHOW_TEXT);let n;while((n=w.nextNode())){const tx=n.textContent;const re=/\S+/g;let m;
    while((m=re.exec(tx))){const r=document.createRange();r.setStart(n,m.index);r.setEnd(n,m.index+m[0].length);const T=[];[...r.getClientRects()].forEach(x=>{if(x.width<1)return;if(!T.some(y=>Math.abs(y-x.top)<3))T.push(x.top);});if(T.length>1)k++;}}return k;};
  return [...root.querySelectorAll('.cajitas')].filter(g=>g.offsetParent!==null).map(g=>{const G=g.getBoundingClientRect();
    return {id:g.id||'',cls:g.className,l:+G.left.toFixed(1),r:+G.right.toFixed(1),w:+G.width.toFixed(1),
      c:[...g.children].filter(x=>x.classList.contains('cajita')).map(c=>{const R=c.getBoundingClientRect(),e=c.querySelector('.eyebrow');
        return {t:e?e.innerText.replace(/\s+/g,' ').trim():'',id:c.id||'',l:+R.left.toFixed(1),r:+R.right.toFixed(1),w:+R.width.toFixed(1),top:+R.top.toFixed(1),h:+R.height.toFixed(1),n:lines(e),rotas:rotas(e)};})};});}"""

# v7.101 · spec 6ba.9 1 d: las filas de la hoja del ingreso (#ingRows .runway), con el orden esperado que sale de las claves del diccionario
FILAS = r"""(sel)=>{const root=document.querySelector(sel);if(!root)return null;const g=root.querySelector('#ingRows');if(!g||g.offsetParent===null)return [];const G=g.getBoundingClientRect();
  const n=s=>String(s||'').replace(/\s+/g,' ').trim();
  return [{id:'ingRows',l:+G.left.toFixed(1),r:+G.right.toFixed(1),w:+G.width.toFixed(1),esp:[t('ing_month'),t('f_payday'),t('pp_q1'),t('ing_agui')],esp3:[t('ing_month'),t('f_payday'),t('ing_agui')],
    c:[...g.querySelectorAll('.runway')].map(c=>{const R=c.getBoundingClientRect(),sp=c.firstElementChild.cloneNode(true),st=c.querySelector('strong');sp.querySelectorAll('.mx-sub').forEach(x=>x.remove());
      return {t:n(sp.textContent),l:+R.left.toFixed(1),r:+R.right.toFixed(1),w:+R.width.toFixed(1),top:+R.top.toFixed(1),h:+R.height.toFixed(1),numR:+st.getBoundingClientRect().right.toFixed(1)};})}];}"""

# K134 (24 nov) · fila 35 (spec 6v8.1, capa 52): #bgCard ya no se ve en Tu plata; sus seis cajitas (los 5 grupos y «Lo básico al mes») salen como filas en la hoja
# «Lo básico hasta tu día de pago» (SHCUR.k 'tpbg'), que se abre tocando «Lo básico». Lo que (b) medía de la tarjeta se mide ahí: las seis, en el orden de los
# grupos (bgName) y al final t('f_ess'); una debajo de otra, a todo el ancho de .tp-rows; los montos en la misma columna; cada nombre en 1 o 2 renglones y
# sin una palabra partida (70-Q7 y 25 B).
FILAS_TP = r"""()=>{const root=document.querySelector('#sheetBody .tp-rows');if(!root||root.offsetParent===null)return null;const G=root.getBoundingClientRect();
  const lines=e=>{if(!e)return 0;const T=[],w=document.createTreeWalker(e,NodeFilter.SHOW_TEXT);let n;while((n=w.nextNode())){if(!n.textContent.trim())continue;const r=document.createRange();r.selectNodeContents(n);
    [...r.getClientRects()].forEach(x=>{if(x.width<1)return;if(!T.some(y=>Math.abs(y-x.top)<3))T.push(x.top);});}return T.length;};
  const rotas=e=>{if(!e)return 0;let k=0;const w=document.createTreeWalker(e,NodeFilter.SHOW_TEXT);let n;while((n=w.nextNode())){const tx=n.textContent;const re=/\S+/g;let m;
    while((m=re.exec(tx))){const r=document.createRange();r.setStart(n,m.index);r.setEnd(n,m.index+m[0].length);const T=[];[...r.getClientRects()].forEach(x=>{if(x.width<1)return;if(!T.some(y=>Math.abs(y-x.top)<3))T.push(x.top);});if(T.length>1)k++;}}return k;};
  const n=s=>String(s||'').replace(/\s+/g,' ').trim();
  return {l:+G.left.toFixed(1),r:+G.right.toFixed(1),w:+G.width.toFixed(1),esp:[...bgState().grp.map(g=>n(bgName(g))),n(t('f_ess'))],
    c:[...root.querySelectorAll(':scope > .tp-g, :scope > .tp-edit')].filter(x=>x.offsetParent!==null).map(c=>{const R=c.getBoundingClientRect(),e=c.querySelector('.tp-gn'),a=c.querySelector('.amt');
      return {t:n(e&&e.textContent),l:+R.left.toFixed(1),r:+R.right.toFixed(1),w:+R.width.toFixed(1),top:+R.top.toFixed(1),h:+R.height.toFixed(1),numR:+a.getBoundingClientRect().right.toFixed(1),n:lines(e),rotas:rotas(e)};})};}"""

# nada fuera de la pantalla ni cortado (como botonestest): todo lo que se ve dentro de la raíz, de lado; un elemento que recorta (overflow no
# visible) con contenido más ancho; un número, botón, rótulo o chip cuyo texto no cabe; texto de una cajita o de un botón que se sale de su caja
FUERA = r"""(sel)=>{const root=document.querySelector(sel);if(!root)return {falta:sel};const W=innerWidth,out={fuera:[],cortado:[],sale:[]};
  const vis=e=>{const s=getComputedStyle(e);if(s.display==='none'||s.visibility==='hidden')return false;const r=e.getBoundingClientRect();return r.width>0&&r.height>0;};
  const lab=e=>(e.id?'#'+e.id+' ':'')+e.tagName.toLowerCase()+'.'+[...e.classList].join('.')+' «'+(e.innerText||e.value||'').replace(/\s+/g,' ').trim().slice(0,40)+'»';
  /* v7.89 · 6ac punto 4: la fila de emojis de la hoja de color (#bgPR) se desliza de lado a propósito: sus emojis pueden quedar fuera de la pantalla
     y la fila es más ancha por dentro. Si la fila de verdad se desliza (overflow-x auto o scroll), no se miden sus emojis ni su ancho por dentro;
     se mide la fila misma (dentro de la pantalla, como todo), que no se corte de alto y que la página no se deslice de lado */
  const pr=root.querySelector('#bgPR'),prDesliza=!!pr&&/auto|scroll/.test(getComputedStyle(pr).overflowX);
  root.querySelectorAll('*').forEach(e=>{if(!vis(e)||e.closest('[hidden],.sr'))return; /* .sr: solo para el lector de pantalla (recortado a 1 px a propósito) */const r=e.getBoundingClientRect();
    if(prDesliza&&e!==pr&&pr.contains(e))return;
    if(r.right>W+0.5||r.left<-0.5)out.fuera.push([lab(e),Math.round(r.left),Math.round(r.right)]);
    const s=getComputedStyle(e);if(s.overflowX!=='visible'&&e.scrollWidth>e.clientWidth+1&&e.tagName!=='TEXTAREA'&&!(prDesliza&&e===pr))out.cortado.push(lab(e));
    if(e.matches('.num,.btn,.chip,.eyebrow,strong,.rc-edit')&&e.scrollWidth>e.clientWidth+1)out.cortado.push(lab(e)+' '+e.scrollWidth+'>'+e.clientWidth);
    const box=e.matches('.cajita,.btn,.chip,.door,.row-btn')?e:null;
    if(box){const B=box.getBoundingClientRect(),rg=document.createRange();rg.selectNodeContents(box);[...rg.getClientRects()].forEach(x=>{if(x.width<1)return;if(x.right>B.right+0.5||x.left<B.left-0.5)out.sale.push([lab(box),Math.round(x.left),Math.round(x.right),Math.round(B.left),Math.round(B.right)]);});}});
  if(pr&&vis(pr)){if(pr.scrollHeight>pr.clientHeight+1)out.cortado.push('#bgPR de alto '+pr.scrollHeight+'>'+pr.clientHeight);
    const sw=document.documentElement.scrollWidth;if(sw>W+0.5)out.fuera.push(['la página se desliza de lado',0,sw]);}
  out.fuera=out.fuera.slice(0,8);out.cortado=[...new Set(out.cortado)].slice(0,8);out.sale=out.sale.slice(0,8);return out;}"""

HOJAS = [('pro', "shPro()"), ('pegar', "shPaste()"), ('amano', "shHand()"), ('amano_noread', "shHand('pf_noread')"),
         ('gasto', "shGasto(window.__g1)"), ('gasto_sin', "shGasto(window.__g2)"), ('quincena', "shQuin()"),
         ('ingreso', "shIng(false)"), ('ingreso_cambiar', "shIng(true)"), ('lobasico', "shEss()"),
         # 6u.4 (pantallas 2, 2b, 3 y 4): la hoja de un grupo, la lista de «Otros», «Cuánto va a cada grupo» y «Color de {grupo}»
         ('grupo', "shBgGroup('casa')"), ('grupo_gustos', "shBgGroup('gustos')"), ('lista_otros', "shBgList('otros')"), ('repartir', "shBgSplit()"),
         ('color', "shBgSplit();shBgColor('casa')")]


def iguales(a, b, tol=1.0):
    return abs(a - b) <= tol


def en_columna(g):
    """A 320 (6m.2): todas las cajitas del grupo una debajo de la otra, a lo ancho del grupo."""
    c = g['c']
    return all(iguales(x['l'], g['l']) and iguales(x['w'], g['w']) for x in c) and all(c[i + 1]['top'] > c[i]['top'] + c[i]['h'] - 1 for i in range(len(c) - 1))


def fila_pareja(x, y, g):
    """Dos cajitas lado a lado: mismo borde de arriba, mismo alto, mismo ancho, y entre las dos llenan el grupo."""
    return (iguales(x['top'], y['top']) and iguales(x['h'], y['h']) and iguales(x['w'], y['w']) and iguales(x['l'], g['l']) and iguales(y['r'], g['r'])
            and y['l'] > x['r'])


def filas_ok(g, esperado):
    """Las filas del ingreso (6ba.9 1 d): las que se esperan y en ese orden, una debajo de otra, todas a todo el ancho del grupo (sin 2 × 2), con los números en la misma columna."""
    c = g['c']
    return ([x['t'] for x in c] == esperado and all(iguales(x['l'], g['l']) and iguales(x['w'], g['w']) for x in c)
            and all(c[i + 1]['top'] >= c[i]['top'] + c[i]['h'] - 1 for i in range(len(c) - 1)) and all(iguales(x['numR'], c[0]['numR']) for x in c))


def ok_ingreso(gs, W):
    g = next((g for g in gs or [] if g['id'] == 'ingRows'), None)
    return bool(g) and len(g['c']) == 4 and filas_ok(g, g['esp'])


def ok_ingreso3(gs, W):
    g = next((g for g in gs or [] if g['id'] == 'ingRows'), None)
    return bool(g) and len(g['c']) == 3 and filas_ok(g, g['esp3'])


def renglones_ok(gs):
    return all(x['n'] in (1, 2) for g in gs or [] for x in g['c'])


def rotulos_ok(gs):
    """Cada rótulo en 1 o 2 renglones y sin una palabra partida (70-Q7 y 25 B: «2 renglones si uno los necesita»)."""
    return renglones_ok(gs) and all(x.get('rotas', 0) == 0 for g in gs or [] for x in g['c'])


def ok_tarjeta(g):
    """(b) Lo básico en grupos (fila 35: la hoja 'tpbg', ya no #bgCard en 2 × 3): las 6 (5 grupos y «Lo básico al mes»), en orden, una debajo de otra, a todo el
    ancho y con los montos en la misma columna (las mismas reglas que (a) para las filas del ingreso). Antes: 2 × 3 parejo, o una columna a 320."""
    return bool(g) and len(g['c']) == 6 and filas_ok(g, g['esp'])


def ok_pares_vista(gs, W):
    """Tu plata: cada grupo de dos o más cajitas, por filas: misma arriba, mismo alto, mismo ancho (a 320, en columna)."""
    malos = []
    for g in gs or []:
        c = g['c']
        if len(c) < 2 or 'bg-caj' in (g.get('cls') or ''):      # la tarjeta de lo básico (6u.4) se mide en (b)
            continue
        if W < 360 or CORREDOR:      # K134 · el corredor de la v8 (v8/css/01-corredor.css: «filas de tabla, nunca cajas gemelas»): en columna a todo ancho
            if not en_columna(g):
                malos.append(g['id'] or [x['t'] for x in c])
            continue
        for i in range(0, len(c) - 1, 2):
            if not fila_pareja(c[i], c[i + 1], g):
                malos.append([x['t'] for x in c[i:i + 2]])
    return malos


CORREDOR = True   # v8: en Tu plata las cajitas van en columna a cualquier ancho; antes, en pares a 360 o más (6q.4)


def freeCash_ok(est):
    return est['bg']['M'] > 0 and est['bg']['X'] == est['bg']['M'] - est['bg']['Sg']      # B6: X = M − Sg


def limpio(f):
    return f is not None and not f.get('falta') and not f['fuera'] and not f['cortado'] and not f['sale']


async def hoja(pg, js, ms=700):
    await pg.evaluate("()=>{if(typeof closeSheet==='function')closeSheet(true);}")
    await pg.wait_for_timeout(250)
    await pg.evaluate("()=>{" + js + "}")
    await pg.wait_for_timeout(ms)


async def caso(nueva):
    R = {}
    errs = []
    for lang in ('es', 'en'):
        for tema in ('light', 'dark'):
            for W, Hh in ANCHOS:
                p = f'{lang}-{tema}-{W}_'
                ctx, pg, e = await nueva(W, Hh, reloj=reloj_de(H), tema=tema, locale='en-US' if lang == 'en' else 'es-CR')
                errs += e
                await poner(pg, est_pro([], on=False, lang=lang, theme=tema))   # alguien que ya entró (sin PRO); después, los datos de ejemplo
                await cargar_ejemplo(pg, 'base')
                if not await pg.evaluate("()=>typeof shPro==='function'"):
                    R['ok_hay_pro'] = False; await ctx.close(); return R
                # Sin PRO (spec 6v8.45, capa 69): el PRO ya está prendido sin tocar nada y sin abrir hojas; ya no hay «Activar el PRO» (pf-pro, pf-toggle).
                # Antes (6u.4 pantalla 5, B0) se medía «Cuánto va a cada grupo» al activar; ahora se mide la misma hoja por el camino que queda sin grupos
                # guardados: Tu plata › «Lo básico» (fila 35: la hoja 'tpbg') › «Repartí lo básico en grupos ›».
                await a_pestana(pg, 'savings')
                R[f'ok_{p}prendido_sin_hoja'] = await pg.evaluate("()=>proOn()&&pfReady()&&!bgState().ok&&!document.getElementById('sheet').classList.contains('open')&&!document.querySelector('#view [data-action=pf-pro]')")
                await pg.click('#view #payOrder [data-action=ess]'); await pg.wait_for_timeout(800)
                await pg.click('#sheetBody [data-tp-src*=bg-split]'); await pg.wait_for_timeout(900)
                f0 = await pg.evaluate(FUERA, '#sheet')
                R[f'ok_{p}c_repartir_por_toques'] = limpio(f0) and await pg.evaluate("()=>document.getElementById('sheet').classList.contains('open')&&!!document.querySelector('#sheetBody p.bg-now')")  # 6v8.68 (P204): la fila #bgSum salió; la cuenta va en la frase de arriba
                # los montos, por bgSave (6u.6) con lo básico del ejemplo repartido 35/25/15/10 % y el resto en Gustitos
                await pg.evaluate("""()=>{closeSheet(true);const e=S.essentials,a={casa:Math.floor(e*.35),comida:Math.floor(e*.25),pasajes:Math.floor(e*.15),familia:Math.floor(e*.10)};
                  a.gustos=e-a.casa-a.comida-a.pasajes-a.familia;bgSave(a);save();render();}""")
                await pg.wait_for_timeout(500)
                # la quincena, desde «Cambiar» del ingreso
                await hoja(pg, "shIng(true)")
                await pg.click('#sheetBody [data-action=pf-qm][data-v=q]'); await pg.wait_for_timeout(300)
                q1 = await pg.evaluate("()=>String(Math.round(S.salary*0.45))")
                await pg.fill('#sQ1', q1)
                await pg.click('#sheetBody [data-action=ing-save]'); await pg.wait_for_timeout(700)
                # el día de pago el 30 y gastos de hoy: uno con comercio en Gustitos, uno sin grupo («Otros») y uno en Casa que pasa de lo suyo («te pasaste», D5), que juntos no pasan
                # de lo que te queda: r > 0
                await pg.evaluate("""()=>{closeSheet(true);S.payday=30;const f=freeCash();window.__g1=proAdd(Math.round(f*0.05),'gustos','SODA LA ESQUINA','pegado').id;
                  window.__g2=proAdd(Math.round(f*0.05),'otros','','mano').id;proAdd(Math.round(S.essentials*0.5),'casa','','mano');save();render();}""")
                await pg.wait_for_timeout(700)
                est = await pg.evaluate("()=>({on:proOn(),ready:pfReady(),q:JSON.parse(JSON.stringify(S.pro.q)),bg:bgState(),sal:S.salary,demo:S.demo,lang:S.lang})")
                R[f'ok_{p}pro_prendido'] = (est['on'] and est['ready'] and est['q']['on'] is True and est['bg']['ok'] is True and est['bg']['G'] > 0 and est['lang'] == lang
                                            and any(g['r'] < 0 for g in est['bg']['grp']) and freeCash_ok(est))
                R[f'info_{p}estado'] = {'G': est['bg']['G'], 'X': est['bg']['X'], 'q': est['q'], 'demo': est['demo']}
                # (c) Tu plata con el PRO
                await pg.evaluate("()=>window.scrollTo(0,0)"); await pg.wait_for_timeout(300)
                f = await pg.evaluate(FUERA, '#view')
                R[f'ok_{p}c_tuplata'] = limpio(f)
                if not limpio(f):
                    R[f'info_{p}c_tuplata'] = f
                gv = await pg.evaluate(CAJ, '#view')
                mv = ok_pares_vista(gv, W)
                R[f'ok_{p}c_tuplata_pares'] = mv == [] and any(len(g['c']) == 1 and g['c'][0]['id'] == 'pfQNow' and 0 <= g['c'][0]['l'] and g['c'][0]['r'] <= W for g in gv)   # v7.95 · spec 6an: la quincena es una sola cajita (#pfQNow), no un par (#pfQ1, #pfQ2)
                if mv:
                    R[f'info_{p}c_tuplata_pares'] = mv
                # (b) lo básico en grupos: con la fila 35 (K134) en la hoja «Lo básico hasta tu día de pago», abierta tocando «Lo básico» en «Tu mes»
                await pg.click('#view #payOrder [data-action=ess]'); await pg.wait_for_timeout(800)
                gt = await pg.evaluate(FILAS_TP)
                R[f'ok_{p}b_tarjeta'] = ok_tarjeta(gt) and await pg.evaluate("()=>SHCUR&&SHCUR.k==='tpbg'")
                R[f'info_{p}b_columnas'] = 1
                R[f'ok_{p}b_rotulos'] = bool(gt) and len(gt['c']) == 6 and all(x['n'] in (1, 2) and x['rotas'] == 0 for x in gt['c'])
                R[f'info_{p}b_tarjeta'] = gt and [(x['t'], x['l'], x['w'], x['top'], x['h'], x['numR'], x['n'], x['rotas']) for x in gt['c']]
                R[f'ok_{p}b_pasado_en_negrita'] = await pg.evaluate("()=>!![...document.querySelectorAll('#sheetBody .tp-g b,#sheetBody .tp-g strong')].some(x=>x.textContent.trim()===t('bg_over'))")
                f1 = await pg.evaluate(FUERA, '#sheet')
                R[f'ok_{p}b_tarjeta_dentro'] = limpio(f1)
                if not limpio(f1):
                    R[f'info_{p}b_tarjeta_dentro'] = f1
                # (c) las hojas del PRO
                for nom, js in HOJAS:
                    await hoja(pg, js)
                    f = await pg.evaluate(FUERA, '#sheet')
                    R[f'ok_{p}c_{nom}'] = limpio(f) and await pg.evaluate("()=>document.getElementById('sheet').classList.contains('open')")
                    if not limpio(f):
                        R[f'info_{p}c_{nom}'] = f
                    if nom == 'ingreso':
                        g = await pg.evaluate(FILAS, '#sheetBody')
                        R[f'ok_{p}a_ingreso'] = ok_ingreso(g, W)
                        R[f'info_{p}a_ingreso'] = [[(x['t'], x['l'], x['w'], x['top'], x['numR']) for x in gg['c']] for gg in g]
                # control de (a): sin la quincena, 3 cajitas y el aguinaldo a lo ancho (la v7.66)
                await pg.evaluate("()=>{closeSheet(true);S.pro.q.on=false;save();render();}"); await pg.wait_for_timeout(400)
                await hoja(pg, "shIng(false)")
                g = await pg.evaluate(FILAS, '#sheetBody')
                R[f'ok_control_{p}a_ingreso_3'] = ok_ingreso3(g, W)
                await pg.evaluate("()=>{closeSheet(true);S.pro.q.on=true;save();render();}"); await pg.wait_for_timeout(300)
                # cuando no alcanza (G > free): «Lo que te queda» en rojo / «No alcanza por», sin «Por día» (B7, C5); la pantalla sigue dentro
                await pg.evaluate("()=>{proAdd(Math.round(freeCash()+150000),'otros','TIENDA','mano');render();}")
                await pg.wait_for_timeout(500)
                R[f'ok_{p}no_alcanza'] = await pg.evaluate("()=>{const b=bgState();return b.ok&&b.G>freeCash()&&dayAmount()===0&&!document.getElementById('mnDay');}")
                await hoja(pg, "shBgList('otros')")
                f = await pg.evaluate(FUERA, '#sheet')
                R[f'ok_{p}c_lista_otros_noalcanza'] = limpio(f)
                await pg.evaluate("()=>window.scrollTo(0,0)")
                f = await pg.evaluate(FUERA, '#view')
                R[f'ok_{p}c_tuplata_noalcanza'] = limpio(f)
                if not limpio(f):
                    R[f'info_{p}c_tuplata_noalcanza'] = f
                await ctx.close()
    R['errores'] = errs
    return R


if __name__ == '__main__':
    solo_este('t70-c05', caso)
