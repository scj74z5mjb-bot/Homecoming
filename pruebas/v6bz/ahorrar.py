"""v6bz/ahorrar.py · spec «## 6bz»: la fila y la hoja «¿Querés ahorrar? Acá te ayudo» en la tarjeta del ahorro de Progreso.

Regla 12: la escribió alguien que NO construye el cambio, desde el texto de 6bz (6bz.1 a 6bz.4), sin leer el código nuevo de app/index.html.
De la app se usa solo lo que ya existía en la v7.105 (origin/proto/v7105) para LLEGAR y para LEER:
  · llegar: el estado en localStorage, S, save(), loadDemo('base') y loadDemo('tight'), las pestañas (.tabs [data-tab]), Ajustes
    (header [data-action=settings], la fila del dato [data-action=set-f][data-k=fund] y su campo #sFund), «Agregué a mi ahorro»
    (#fAmt y [data-action=fund-save]), cerrar tocando afuera (#shade, _pant781.toca_afuera);
  · leer: #fundProg, #sheet / #sheetBody (su primer h3), el recorrido (#tour, #tourT, #tourHole, de _v7100), S.fund.monthly, S.cur.
La fila nueva y las filas de la hoja se buscan por su TEXTO (6bz.3), no por clases ni ids nuevos: 6bz no les pone nombre.
Los textos nuevos se copian aquí de la tabla 6bz.3. Los que «ya existen» (sh_fund_add_sub, sav_add, sh_fund_add, f_fundm) se copian de la
v7.105, que es de donde vienen. Nunca del I18N de la app nueva.

Qué se prueba (6bz.4), con los datos de ejemplo (loadDemo('base'): ahorro al mes ₡60,000) y con loadDemo('tight') (ahorro al mes 0),
a 320 × 568, 390 × 844 y 440 × 956, de día y de noche, en español y en inglés:
  · ok_*_tour_sale          el recorrido de Progreso sale solo (marca de Progreso sin ver), como en la v7.100
  · ok_*_tour_p3_sin_fila   en el paso «Tu ahorro de emergencia» (paso 3, 6az.3) el marco (#tourHole) no toca la fila nueva (y la fila existe)
  · ok_control_*_tour_p3    ese paso sigue iluminando del rótulo a «Agregué» y «Usé» sin pasar de la tarjeta (6bz.1: «el recorrido no cambia»)
  · ok_*_fila_en_ahorro     hay una sola fila «¿Querés ahorrar? Acá te ayudo ›» en Progreso y está dentro de #fundProg
  · ok_*_fila_al_final      la fila queda debajo de las cajitas («Siguiente paso», «Entradas y salidas») y de «Agregué»/«Usé»: es lo último de la tarjeta
  · ok_*_fila_no_en_hoy / ok_*_fila_no_en_tu_plata   ni en Hoy ni en Tu plata aparece ese texto
  · ok_*_hoja_abre          tocar la fila abre #sheet
  · ok_*_hoja_titulo        el primer título de la hoja es cah_h
  · ok_*_hoja_sub           «Cualquier monto cuenta.» (sh_fund_add_sub) debajo del título
  · ok_*_hoja_filas         las cinco filas, cada una con su rótulo y su línea chica exactos (fila 1: cah_1s con ahorro; cah_1z sin ahorro)
  · ok_*_hoja_orden         título < bajada < fila 1 < … < fila 5 < «Agregué», de arriba abajo
  · ok_*_hoja_boton         hay un botón «Agregué» (sav_add) en la hoja
  · base:  ok_*_f1_numero       la fila 1 trae un solo monto y es money(S.fund.monthly)
           ok_*_f1_igual_ajustes  ese monto = Ajustes › «Ahorro al mes» (el valor de la fila) = el campo #sFund (con money())
  · tight: ok_*_f1_sin_numero   la fila 1 no tiene ningún monto (y su texto, sin «›», es cah_1 + cah_1z: ningún número)
           ok_*_f1_puerta       la fila 1 se puede tocar (botón o data-action) y trae «›»
           ok_*_f1_abre_ajustes tocarla abre una hoja con el campo del ahorro al mes (#sFund visible en #sheet) y el título f_fundm
  · ok_*_agregue_abre       «Agregué» abre «Agregué a mi ahorro» (título sh_fund_add, bajada sh_fund_add_sub, campo #fAmt)
  · ok_*_agregue_vuelve_al_cerrar  cerrarla (tocar afuera) vuelve a la hoja cah_h (6bz.2, 6e8)
  · base: ok_*_agregue_vuelve_al_guardar  guardar ₡1,000 vuelve a la hoja cah_h (6bz.2, 6e8)
  · ok_*_sin_desborde_*     ningún elemento de #fundProg ni de #sheet (con cada hoja abierta) sale de 0..innerWidth
  · ok_*_sin_errores        ni errores de consola ni pageerror en la página
Solo se anota (info_*), sin exigir: el chanchito arriba a la derecha, la raya arriba de la fila, cajitas en la hoja, el ancho del botón,
el color de la puerta de la fila 1, data-action/data-f de esa puerta, a dónde va el foco. 6bz.4 no los pide.

Uso:  python v6bz/ahorrar.py [carpeta-app]     (sin nada: ../../app desde este archivo; CHROME=… si Chromium no está en /opt/pw-browsers)
      V6BZ_COMBOS=390_light_es,320_dark_en corre solo esas; SOLO=base o SOLO=tight corre un solo caso.
Imprime un JSON por caso (ok_* verdadero/falso, info_* cuando algo falla) y termina con assert: sale distinto de 0 si algo falla.
"""
import json, os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
if not os.environ.get('CHROME') and os.path.exists('/opt/pw-browsers/chromium'):
    os.environ['CHROME'] = '/opt/pw-browsers/chromium'
sys.path.insert(0, os.path.join(AQUI, '..', 'v7100'))
sys.path.insert(0, os.path.join(AQUI, '..'))
from _v7100 import (abrir, recargar, ir, sale, recorrer, ilumina, region, resumen, norm, ok, correr, combos, base_vacia,  # noqa: E402
                    TX as TX_TOUR, TEMAS)
from _comun import esperar  # noqa: E402

# K344 (2 dic): en la v8 el paso «Tu ahorro de emergencia» dice qué parte suya no se puede cortar (keep: la barrita, sus marcas y «Agregué» y «Usé») y
# cuál es su monto (.big). Si no cabe, el marco se corta por ARRIBA y deja esa parte y el monto adentro (capa 58 (6) y regla 10 de la capa 59, arreglo
# del 17 nov; Wil 17 nov 20:33:57Z: el monto no queda fuera del marco). El control de antes solo aceptaba el corte por abajo de 6l G.
PARTES = r"""()=>{const add=document.querySelector('#view [data-action=fund][data-k=add]');const fc=add?(add.closest('section')||add.closest('.card')):null;if(!fc)return null;
  const R=e=>{const r=e.getBoundingClientRect();return {l:r.left,t:r.top,r:r.right,b:r.bottom}};const vis=[...fc.querySelectorAll('.fundbar,.fundmarks,[data-action=fund]')].filter(e=>e.checkVisibility());
  if(!vis.length)return null;const k=vis.map(R);const keep={l:Math.min(...k.map(x=>x.l)),t:Math.min(...k.map(x=>x.t)),r:Math.max(...k.map(x=>x.r)),b:Math.max(...k.map(x=>x.b))};
  const m=fc.querySelector('.big');return {keep,monto:m&&m.checkVisibility()?R(m):null}}"""


def corte_arriba(p, X, partes):
    """El corte por arriba de la regla 10: no cabe entero; el marco va de lado a lado de X, empieza dentro de X y termina en su borde de abajo
    (±1, sin pasar 24 px), y deja adentro la parte que no se corta y el monto."""
    M, C = p.get('hole'), p.get('card')
    if not (M and X and partes and partes.get('keep')):
        return False, 'el marco no calza con lo que tiene que iluminar (sin la parte que no se corta)'
    hueco = p['tabs'] - 10 - (max(0, p['hdr']) + 8)
    if X['h'] + 18 + 10 + (C['h'] if C else 0) <= hueco:
        return False, 'el marco no calza con lo que tiene que iluminar (y cabe entero)'
    K, mo = partes['keep'], partes.get('monto')
    dentro = lambda a: a['l'] >= M['l'] - 1 and a['r'] <= M['r'] + 1 and a['t'] >= M['t'] - 1 and a['b'] <= M['b'] + 1
    bien = (M['l'] <= X['l'] + 1 and M['r'] >= X['r'] - 1 and M['t'] > X['t'] + 1 and M['b'] >= X['b'] - 1 and M['b'] <= X['b'] + TOL_CORTE
            and dentro(K) and (mo is None or dentro(mo)))
    return bien, ('cortado por arriba (regla 10)' if bien else 'el corte por arriba deja fuera la parte que no se corta o el monto')


TOL_CORTE = 24


def corte_abajo_deja_parte(p, partes):
    """Regla 10: el corte por abajo de siempre vale solo si la parte que no se corta queda adentro o no cabe ni así."""
    M, C = p.get('hole'), p.get('card')
    if not (M and partes and partes.get('keep')):
        return False, 'cortado (no cabe), sin la parte que no se corta'
    K = partes['keep']
    if K['t'] >= M['t'] - 1 and K['b'] <= M['b'] + 1:
        return True, 'cortado (no cabe) con la parte adentro'
    hueco = p['tabs'] - 10 - (max(0, p['hdr']) + 8)
    if (K['b'] - K['t']) + 18 + 10 + (C['h'] if C else 0) > hueco:
        return True, 'cortado (no cabe): la parte que no se corta tampoco cabe'
    return False, 'cortado por abajo y deja fuera la parte que no se corta (regla 10)'
from _pant781 import toca_afuera  # noqa: E402

# ---------------------------------------------------------------- los textos: 6bz.3 (nuevos) y v7.105 (los que ya existen)
TX = {
    'es': {
        'cah_h': '¿Querés ahorrar? Acá te ayudo',
        'cah_1': '1. Apartalo el día de pago',   # v7.109 · spec 6bh.7 (antes «1. Apartalo cuando te pagan»)
        'cah_1s': 'Después de lo básico y tus deudas, antes de gastar en lo demás.',
        'cah_1z': 'Elegí cuánto, aunque sea poco.',
        'cah_2': '2. Guardalo aparte',
        'cah_2s': 'En otra cuenta que podás sacar el mismo día.',
        'cah_3': '3. Anotalo acá',
        'cah_3s': 'Tocá «Agregué» y la barra sube.',
        'cah_4': '4. Una meta a la vez',
        'cah_4s': 'Primero una semana de lo básico. Después 1, 2 y 3 meses.',
        'cah_5': '5. Usarlo no es fallar',
        'cah_5s': 'Para eso está: cuando algo se rompe o alguien se enferma.',
        # ya existen (v7.105)
        'sh_fund_add_sub': 'Cualquier monto cuenta.',
        'sav_add': 'Agregué',
        'sh_fund_add': 'Agregué a mi ahorro',
        'f_fundm': 'Ahorro al mes',
    },
    'en': {
        'cah_h': 'Want to save? I can help',
        'cah_1': '1. Set it aside on payday',   # v7.109 · spec 6bh.7 (antes «1. Set it aside when you get paid»)
        'cah_1s': 'After your essentials and debts, before spending on anything else.',
        'cah_1z': 'Choose how much, even a little.',
        'cah_2': '2. Keep it separate',
        'cah_2s': 'In another account you can withdraw from the same day.',
        'cah_3': '3. Record it here',
        'cah_3s': 'Tap “I added” and the bar goes up.',
        'cah_4': '4. One goal at a time',
        'cah_4s': 'First one week of your essentials. Then 1, 2 and 3 months.',
        'cah_5': '5. Using it isn’t a failure',
        'cah_5s': "That's what it's for: when something breaks or someone gets\u00a0sick.",  # 6v8.101 (B029 en la hoja de ahorrar, con espacio duro)
        'sh_fund_add_sub': 'Any amount counts.',
        'sav_add': 'I added',
        'sh_fund_add': 'I added to my savings',
        'f_fundm': 'Savings a month',
    },
}

DEMOS = {'base': 'base', 'tight': 'tight'}
# Progreso sin ver (su recorrido sale solo); las demás pestañas vistas, para que Hoy y Tu plata no abran el suyo encima.
TIPS = {'today': True, 'debts': True, 'money': True}
MONTO = re.compile(r'(?:MX\$|[₡$€£])\s?\d[\d,.]*')


def din(n, cur='₡'):
    """money() de la v7.105: la moneda + Math.round(n) con comas (en-US)."""
    import math
    v = math.floor(float(n) + 0.5) if n is not None else 0
    return (cur or '₡') + (f'{v:,}' if v >= 0 else '-' + f'{-v:,}')


def cifra(v):
    if v is None:
        return None
    s = str(v).replace(',', '').replace(' ', '').replace(' ', '').replace(' ', '')
    if s == '':
        return 0.0
    try:
        return float(s)
    except ValueError:
        return None


# ---------------------------------------------------------------- JS
N_JS = r"""const N=s=>(s||'').replace(/[   ]/g,' ').replace(/’/g,"'").replace(/\s+/g,' ').trim();
  const R=e=>{if(!e)return null;const r=e.getBoundingClientRect();return {l:r.left,t:r.top,r:r.right,b:r.bottom,w:r.width,h:r.height}};
  const vis=e=>{if(!e)return false;const r=e.getBoundingClientRect();if(r.width<1||r.height<1)return false;const s=getComputedStyle(e);return s.visibility!=='hidden'&&s.display!=='none'};"""

# Las apariciones del texto cah_h (los elementos más chicos que lo contienen) en `raiz`; y la fila de #fundProg (lo tocable que lo envuelve).
FILA_JS = "(X)=>{" + N_JS + r"""
  const raiz=document.querySelector(X.raiz);if(!raiz)return {raiz:false,n:0,fila:null};const h=N(X.h);
  const has=e=>N(e.textContent).includes(h);
  const min=[...raiz.querySelectorAll('*')].filter(e=>has(e)&&![...e.children].some(has)&&!e.closest('#tour,#tourLayer,#sheet'));
  const fp=document.getElementById('fundProg');
  const enFp=fp?min.filter(e=>fp.contains(e)):[];
  let fila=null,info=null;
  if(enFp.length){const e0=enFp[0],cl=e0.closest('button,a,[data-action]');fila=cl&&fp.contains(cl)?cl:e0;
    if(X.marcar)fila.setAttribute('data-t6bz','fila');
    const ex=N(fila.textContent).replace(/›/g,'').trim();
    // lo último de la tarjeta: nada de #fundProg (fuera de la fila) más abajo que la fila
    const otros=[...fp.querySelectorAll('*')].filter(e=>e!==fila&&!fila.contains(e)&&!e.contains(fila)&&vis(e));
    const bajo=otros.map(e=>R(e)).reduce((a,r)=>Math.max(a,r.b),-1e9);
    const caj=[...fp.querySelectorAll('.cajita')].filter(vis).map(R),btn=[...fp.querySelectorAll('[data-action=fund]')].filter(vis).map(R);
    const bs=x=>x.reduce((a,r)=>Math.max(a,r.b),-1e9);
    // la raya: el borde de arriba de la fila o de quien la envuelve dentro de la tarjeta
    let raya=0;for(let e=fila;e&&e!==fp;e=e.parentElement){const w=parseFloat(getComputedStyle(e).borderTopWidth)||0;if(w>raya)raya=w;}
    const ult=(()=>{let e=fila;while(e.parentElement&&e.parentElement!==fp)e=e.parentElement;let n=e.nextElementSibling;while(n&&!vis(n))n=n.nextElementSibling;return !n})();
    info={texto:ex,rect:R(fila),bajo_otros:bajo,cajitas_b:bs(caj),cajitas:caj.length,botones_b:bs(btn),botones:btn.length,raya,
      ultimo_hijo:ult,tocable:!!fila.closest('button,a,[data-action]'),accion:fila.getAttribute('data-action'),chev:fila.textContent.includes('›')};}
  return {raiz:true,n:min.length,en_fp:enFp.length,fila:info}}"""

# La hoja abierta: título, bajada, cinco filas, «Agregué». X trae los textos esperados.
HOJA_JS = "(X)=>{" + N_JS + r"""
  const sh=document.getElementById('sheet'),sb=document.getElementById('sheetBody');if(!sh||!sb)return {abierta:false};
  const abierta=sh.classList.contains('open');const all=[...sb.querySelectorAll('*')];
  const h=sb.querySelector('h3,h2');
  const deep=s=>{const t=N(s);return all.filter(e=>N(e.textContent)===t&&![...e.children].some(c=>N(c.textContent)===t))};
  const subs=deep(X.sub);const sub=subs[0]||null;
  const btns=[...sb.querySelectorAll('button,[role=button]')].filter(e=>N(e.textContent)===N(X.add)&&vis(e));const add=btns[btns.length-1]||null;
  const labs=X.rows.map(r=>N(r[0]));
  const filas=X.rows.map(([a,b],i)=>{const A=N(a),B=N(b);
    const c=all.filter(e=>{const s=N(e.textContent);return s.includes(A)&&s.includes(B)});
    let e=c.find(x=>![...x.children].some(y=>{const s=N(y.textContent);return s.includes(A)&&s.includes(B)}));if(!e)return null;
    // sube mientras el de arriba tenga solo esta fila (ni otro rótulo, ni el título, ni «Agregué»)
    while(e.parentElement&&e.parentElement!==sb){const p=e.parentElement,s=N(p.textContent);
      if(labs.filter(l=>s.includes(l)).length!==1||(h&&p.contains(h))||(add&&p.contains(add))||(sub&&p.contains(sub)))break;e=p;}
    if(X.marcar)e.setAttribute('data-t6bz','f'+(i+1));
    const w=document.createTreeWalker(e,NodeFilter.SHOW_TEXT);const tk=[];let n;while((n=w.nextNode())){const s=N(n.textContent);if(s)tk.push(s);}
    const texto=N(tk.join(' '));const cl=e.matches('button,a,[data-action]')?e:(e.querySelector('button,a,[data-action]')||e.closest('button,a,[data-action]'));
    const lab=deep(a)[0]||null;
    return {i:i+1,texto,montos:(texto.match(/(?:MX\$|[₡$€£])\s?\d[\d,.]*/g)||[]),rect:R(e),tocable:!!cl&&sb.contains(cl),chev:texto.includes('›'),
      accion:cl?cl.getAttribute('data-action'):null,f:cl?cl.getAttribute('data-f'):null,color:cl?getComputedStyle(cl).color:(lab?getComputedStyle(lab).color:null)}});
  const acc=(()=>{const d=document.createElement('span');d.style.color='var(--accent)';document.body.appendChild(d);const c=getComputedStyle(d).color;d.remove();return c})();
  const fp=document.getElementById('fundProg'),pig=fp&&fp.querySelector('.card-art img'),imgs=[...sb.querySelectorAll('img')];
  const pimg=pig?imgs.find(i=>i.getAttribute('src')===pig.getAttribute('src')):null;
  return {abierta,titulo:h?N(h.textContent):'',titulo_r:R(h),sub:!!sub,sub_r:R(sub),add:!!add,add_r:R(add),body_r:R(sb),filas,acento:acc,
    cajitas:sb.querySelectorAll('.cajita').length,chanchito:pimg?R(pimg):null,W:innerWidth,campo_fondo:!!sb.querySelector('#sFund'),
    fAmt:!!sb.querySelector('#fAmt'),foco:document.activeElement?(document.activeElement.id||document.activeElement.tagName):null,
    sub_bajo_titulo:!!(sub&&h&&R(sub).t>=R(h).t)}}"""

DESBORDE_JS = r"""(sels)=>{const W=innerWidth,out=[];for(const s of sels){const r0=document.querySelector(s);if(!r0)continue;
  for(const e of [r0,...r0.querySelectorAll('*')]){const r=e.getBoundingClientRect();if(r.width<1||r.height<1)continue;
    const cs=getComputedStyle(e);if(cs.visibility==='hidden'||cs.display==='none')continue;
    if(r.left<-0.5||r.right>W+0.5)out.push({en:s,tag:e.tagName,id:e.id,cls:String(e.className).slice(0,40),l:Math.round(r.left),r:Math.round(r.right),
      txt:(e.textContent||'').replace(/\s+/g,' ').trim().slice(0,40)});}}return {W,fuera:out.slice(0,8),n:out.length}}"""


def esperados(lang, con_ahorro):
    T = TX[lang]
    return [(T['cah_1'], T['cah_1s'] if con_ahorro else T['cah_1z']), (T['cah_2'], T['cah_2s']), (T['cah_3'], T['cah_3s']),
            (T['cah_4'], T['cah_4s']), (T['cah_5'], T['cah_5s'])]


async def fila(pg, raiz='#view', marcar=False):
    return await pg.evaluate(FILA_JS, {'raiz': raiz, 'h': TX_LANG[0]['cah_h'], 'marcar': marcar})


TX_LANG = [None]   # el idioma de la página en curso (para FILA_JS)


async def hoja(pg, lang, con_ahorro, marcar=False):
    T = TX[lang]
    return await pg.evaluate(HOJA_JS, {'sub': T['sh_fund_add_sub'], 'add': T['sav_add'], 'rows': esperados(lang, con_ahorro), 'marcar': marcar})


async def desborde(pg, sels=('#fundProg', '#sheet')):
    return await pg.evaluate(DESBORDE_JS, list(sels))


async def hoja_abierta(pg):
    return await pg.evaluate("()=>{const s=document.getElementById('sheet');return !!s&&s.classList.contains('open')}")


async def titulo(pg):
    return norm(await pg.evaluate("()=>{const b=document.getElementById('sheetBody'),h=b&&b.querySelector('h3,h2');return h?h.textContent:''}"))


async def cerrar_todo(pg):
    for _ in range(6):
        if not await hoja_abierta(pg):
            break
        await toca_afuera(pg, position={'x': 100, 'y': 8}); await esperar(pg, 450)
    if await pg.evaluate("typeof setScr!=='undefined'&&!!setScr"):
        await pg.click('[data-action=set-close]'); await esperar(pg, 450)


async def tocar(pg, sel):
    """Lleva lo marcado al centro (las pestañas fijas no lo tapan) y lo toca."""
    await pg.evaluate("(s)=>{const e=document.querySelector(s);if(e)e.scrollIntoView({block:'center'})}", sel)
    await esperar(pg, 300)
    await pg.click(sel); await esperar(pg, 700)


async def abrir_hoja(pg):
    """Progreso › la fila cah_h. Devuelve True si quedó una hoja abierta."""
    if await pg.evaluate("()=>tab") != 'progress':
        await ir(pg, 'progress')
    f = await fila(pg, marcar=True)
    if not f.get('fila'):
        return False
    await tocar(pg, '[data-t6bz=fila]')
    return await hoja_abierta(pg)


def solapan(a, b):
    return not (a['b'] <= b['t'] + 0.5 or a['t'] >= b['b'] - 0.5 or a['r'] <= b['l'] + 0.5 or a['l'] >= b['r'] - 0.5)


# ---------------------------------------------------------------- el caso
def hacer_caso(demo):
    async def caso(b):
        R = {'errores': []}
        for W, H, tema, lang in combos(var='V6BZ_COMBOS', temas=TEMAS):
            k = f'{demo}_{W}_{tema}_{lang}'
            T = TX[lang]; TX_LANG[0] = T
            ctx, pg, errs = await abrir(b, W, H, base_vacia(lang), tema, lang)
            try:
                # los datos de ejemplo, con el recorrido de Progreso sin ver (como prog-ejemplo.py, con loadDemo(demo))
                await pg.evaluate("([d,t])=>{loadDemo(d);S.toured=true;S.tips=JSON.parse(t);delete S.tourStep;save(true)}", [DEMOS[demo], json.dumps(TIPS)])
                await recargar(pg)
                c = await pg.evaluate("()=>({m:S.fund.monthly,bal:S.fund.balance,cur:S.cur||'₡',ess:S.essentials,deudas:S.debts.length})")
                con = (c['m'] or 0) > 0
                ok(R, f'control_{k}_datos', con == (demo == 'base'), c)

                # ---- el recorrido de Progreso: paso «Tu ahorro de emergencia» (6az.3, paso 3)
                await ir(pg, 'progress')

                partes = {}

                async def en_paso(pg_, i, p):
                    f = await fila(pg_)
                    partes[i] = await pg_.evaluate(PARTES)   # K344: la parte que no se corta y el monto (capa 58 (6), regla 10 de la capa 59)
                    return f['fila']['rect'] if f.get('fila') else None
                p0 = await sale(pg)
                ok(R, f'{k}_tour_sale', p0 is not None)
                pasos = await recorrer(pg, p0, en_paso) if p0 else []
                fd = [p for p in pasos if norm(p['t']) == norm(TX_TOUR[lang]['ct_prog_fd_t'])]
                p3 = fd[0] if fd else None
                if p3 is None:
                    ok(R, f'{k}_tour_p3_sin_fila', False, {'pasos': resumen(pasos)})
                    ok(R, f'control_{k}_tour_p3', False, 'no hay paso del ahorro')
                else:
                    fr, M = p3.get('extra'), p3.get('hole')
                    ok(R, f'{k}_tour_p3_sin_fila', bool(fr) and bool(M) and not solapan(M, fr),
                       {'n': p3['n'], 'marco': M, 'fila': fr or 'no hay fila'})
                    X3 = region(p3['obj']['fund'], p3['obj']['fundBtns'])
                    bien, modo = ilumina(p3, X3, p3['obj']['fund'])
                    if not bien:
                        bien, modo = corte_arriba(p3, X3, partes.get(pasos.index(p3)))
                    elif modo == 'cortado (no cabe)':
                        bien, modo = corte_abajo_deja_parte(p3, partes.get(pasos.index(p3)))
                    ok(R, f'control_{k}_tour_p3', bien, {'modo': modo, 'marco': M, 'X': X3, 'partes': partes.get(pasos.index(p3))})
                    R[f'info_{k}_tour_p3_n'] = p3['n']
                    R[f'info_{k}_tour_p3_modo'] = {'modo': modo, 'marco': M, 'X': X3, 'partes': partes.get(pasos.index(p3))}
                await esperar(pg, 300)

                # ---- la fila en Progreso
                f = await fila(pg)
                fi = f.get('fila')
                ok(R, f'{k}_fila_en_ahorro', f['n'] == 1 and f.get('en_fp') == 1 and bool(fi) and norm(fi['texto']) == norm(T['cah_h']),
                   {'apariciones': f['n'], 'en_fundProg': f.get('en_fp'), 'texto': fi and fi['texto']})
                if fi:
                    abajo = max(fi['cajitas_b'], fi['botones_b'])
                    ok(R, f'{k}_fila_al_final', fi['botones'] >= 2 and fi['rect']['t'] >= abajo - 0.5 and fi['rect']['b'] >= fi['bajo_otros'] - 0.5,
                       fi)
                    R[f'info_{k}_fila'] = {'raya_px': fi['raya'], 'cajitas': fi['cajitas'], 'tocable': fi['tocable'], 'chev': fi['chev'],
                                           'ultimo_hijo': fi['ultimo_hijo']}
                else:
                    ok(R, f'{k}_fila_al_final', False, 'no hay fila')
                d = await desborde(pg, ['#fundProg'])
                ok(R, f'{k}_sin_desborde_tarjeta', d['n'] == 0, d)

                # ---- ni en Hoy ni en Tu plata
                await ir(pg, 'today')
                ok(R, f'{k}_fila_no_en_hoy', (await fila(pg))['n'] == 0)
                await ir(pg, 'savings')
                ok(R, f'{k}_fila_no_en_tu_plata', (await fila(pg))['n'] == 0)

                # ---- la hoja
                ab = await abrir_hoja(pg)
                ok(R, f'{k}_hoja_abre', ab)
                x = await hoja(pg, lang, con, marcar=True) if ab else {'abierta': False, 'filas': [None] * 5, 'titulo': ''}
                ok(R, f'{k}_hoja_titulo', ab and x['titulo'] == norm(T['cah_h']), x.get('titulo'))
                ok(R, f'{k}_hoja_sub', ab and x.get('sub') and x.get('sub_bajo_titulo'), {'sub': x.get('sub')})
                F = x.get('filas') or [None] * 5
                malas = []
                for i, (a, s) in enumerate(esperados(lang, con)):
                    r = F[i]
                    if r is None:
                        malas.append({'fila': i + 1, 'falta': [a, s]}); continue
                    tx = r['texto']
                    if i == 0:
                        tx = MONTO.sub('', tx) if con else tx.replace('›', '')
                    if norm(tx) != norm(a + ' ' + s):
                        malas.append({'fila': i + 1, 'visto': r['texto'], 'esperado': a + ' ' + s})
                ok(R, f'{k}_hoja_filas', ab and not malas, malas)
                tops = [x.get('titulo_r'), x.get('sub_r')] + [r and r['rect'] for r in F] + [x.get('add_r')]
                ok(R, f'{k}_hoja_orden', ab and all(tops) and all(tops[j]['t'] < tops[j + 1]['t'] for j in range(len(tops) - 1)),
                   [t and round(t['t']) for t in tops])
                ok(R, f'{k}_hoja_boton', ab and x.get('add'))
                d = await desborde(pg)
                ok(R, f'{k}_sin_desborde_hoja', ab and d['n'] == 0, d)
                R[f'info_{k}_hoja'] = {'chanchito': x.get('chanchito') and [round(x['chanchito'][q]) for q in 'lr'], 'W': x.get('W'),
                                       'cajitas': x.get('cajitas'), 'boton_ancho': x.get('add_r') and round(x['add_r']['w']),
                                       'cuerpo_ancho': x.get('body_r') and round(x['body_r']['w']),
                                       'f1': F[0] and {k2: F[0][k2] for k2 in ('accion', 'f', 'tocable', 'chev', 'color')}, 'acento': x.get('acento')}

                r1 = F[0]
                esperado = din(c['m'], c['cur'])
                if con:
                    ok(R, f'{k}_f1_numero', bool(r1) and r1['montos'] == [esperado], {'montos': r1 and r1['montos'], 'esperado': esperado})
                else:
                    ok(R, f'{k}_f1_sin_numero', bool(r1) and not r1['montos'] and not re.search(r'\d', norm(r1['texto']).replace(norm(T['cah_1']), '', 1)),
                       r1 and r1['texto'])
                    ok(R, f'{k}_f1_puerta', bool(r1) and r1['tocable'] and r1['chev'], r1)
                    if r1 and r1['tocable']:
                        await tocar(pg, '#sheetBody [data-t6bz=f1]')
                        y = await pg.evaluate("""()=>{const s=document.getElementById('sheet'),f=document.getElementById('sFund');
                          const r=f&&f.getBoundingClientRect();return {abierta:s.classList.contains('open'),en_hoja:!!f&&s.contains(f),
                          visible:!!r&&r.width>0&&r.height>0&&getComputedStyle(f).visibility!=='hidden',valor:f?f.value:null,
                          foco:document.activeElement?(document.activeElement.id||document.activeElement.tagName):null}}""")
                        y['titulo'] = await titulo(pg)
                        ok(R, f'{k}_f1_abre_ajustes', y['abierta'] and y['en_hoja'] and y['visible'] and y['titulo'] == norm(T['f_fundm'])
                           and cifra(y['valor']) == 0, y)
                        R[f'info_{k}_f1_foco'] = y['foco']
                        d = await desborde(pg, ['#sheet'])
                        ok(R, f'{k}_sin_desborde_ajustes', d['n'] == 0, d)
                    else:
                        ok(R, f'{k}_f1_abre_ajustes', False, 'la fila 1 no se puede tocar')
                    await cerrar_todo(pg)
                    ab = await abrir_hoja(pg)

                # ---- «Agregué» abre «Agregué a mi ahorro» encima, y se vuelve a la hoja
                hay_add = ab and await pg.evaluate("(t)=>{const b=[...document.querySelectorAll('#sheetBody button')].filter(e=>e.textContent.replace(/\\s+/g,' ').trim()===t);if(!b.length)return false;b[b.length-1].setAttribute('data-t6bz','add');return true}", T['sav_add'])
                if hay_add:
                    await tocar(pg, '#sheetBody [data-t6bz=add]')
                    g = await hoja(pg, lang, con)
                    ok(R, f'{k}_agregue_abre', g['abierta'] and g['titulo'] == norm(T['sh_fund_add']) and g['sub'] and g['fAmt'], {'titulo': g['titulo']})
                    d = await desborde(pg, ['#sheet'])
                    ok(R, f'{k}_sin_desborde_agregue', d['n'] == 0, d)
                    await toca_afuera(pg, position={'x': 100, 'y': 8}); await esperar(pg, 600)
                    t1 = await titulo(pg)
                    ok(R, f'{k}_agregue_vuelve_al_cerrar', await hoja_abierta(pg) and t1 == norm(T['cah_h']), t1)
                    if con:
                        if await pg.evaluate("(t)=>{const b=[...document.querySelectorAll('#sheetBody button')].filter(e=>e.textContent.replace(/\\s+/g,' ').trim()===t);if(!b.length)return false;b[b.length-1].setAttribute('data-t6bz','add');return true}", T['sav_add']):
                            await tocar(pg, '#sheetBody [data-t6bz=add]')
                            await pg.fill('#fAmt', '1000'); await esperar(pg, 150)
                            await pg.click('#sheet [data-action=fund-save]'); await esperar(pg, 900)
                            t2 = await titulo(pg)
                            ok(R, f'{k}_agregue_vuelve_al_guardar', await hoja_abierta(pg) and t2 == norm(T['cah_h']), t2)
                        else:
                            ok(R, f'{k}_agregue_vuelve_al_guardar', False, 'al cerrar no quedó la hoja con «Agregué»')
                else:
                    ok(R, f'{k}_agregue_abre', False, 'no hay hoja o no hay «Agregué»')
                    ok(R, f'{k}_agregue_vuelve_al_cerrar', False)
                    if con:
                        ok(R, f'{k}_agregue_vuelve_al_guardar', False)

                # ---- base: el número de la fila 1 = Ajustes › «Ahorro al mes» (la fila y el campo)
                if con:
                    await cerrar_todo(pg)
                    await pg.click('header [data-action=settings]'); await esperar(pg, 600)
                    v = norm(await pg.evaluate("()=>{const e=document.querySelector('#view [data-action=set-f][data-k=fund] .val');return e?e.textContent:''}"))
                    await pg.click('#view [data-action=set-f][data-k=fund]'); await esperar(pg, 600)
                    cv = await pg.evaluate("()=>{const f=document.getElementById('sFund');return f?f.value:null}")
                    cm = din(cifra(cv), c['cur']) if cifra(cv) is not None else None
                    m1 = r1['montos'] if r1 else []
                    ok(R, f'{k}_f1_igual_ajustes', len(m1) == 1 and m1[0] == v == cm == esperado,
                       {'fila1': m1, 'ajustes_fila': v, 'ajustes_campo': cv, 'money(S.fund.monthly)': esperado})
                    await cerrar_todo(pg)
            except Exception as ex:
                ok(R, f'{k}_sin_excepcion', False, (type(ex).__name__ + ': ' + (str(ex).splitlines() or [''])[0])[:300])
            finally:
                ok(R, f'{k}_sin_errores', not errs, errs[:3])
                R['errores'] += errs[:3]
                await ctx.close()
        return R
    return caso


if __name__ == '__main__':
    import asyncio
    asyncio.run(correr([('base', hacer_caso('base')), ('tight', hacer_caso('tight'))], 'v6bz/ahorrar'))
