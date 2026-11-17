"""v7111test.py · prueba de aceptación de la v7.111 (spec 6cb, 6cb.1 y 6cb.2: Progreso «Y2»; con la hoja de 6bf.6 y 6bj).

Regla 12: la escribe un agente que NO construyó la v7.111, desde el texto de 6cb, 6cb.1 y 6cb.2. De la app se usa solo lo necesario para LLEGAR
(el estado en localStorage, las pestañas, los ids que el spec nombra: #jarHero, #intCard, #stkCard, y los de la tarea: #tuLista, #fundProg; los
data-action para tocar) y para LEER (el DOM y el estado S). Los números esperados salen de la referencia aparte `pruebas/v7106intereses_ref.py`
(el total del año y el ahorro), nunca del código de la app. Lo que «sigue igual que antes» (lo que falta del siguiente paso, la cuenta de entradas y
salidas, las hojas que abren, «Deshacer el último pago») se compara con la v7.110 (origin/proto/v7110) corrida al lado, con el mismo estado.

Casos (SOLO=id,id corre esos):
  orden      6cb y 6cb.2, a 320×568 y 440×956, día y noche, ES y EN: el orden de Progreso (título, #jarHero, #intCard, #tuLista, #fundProg,
             #stkCard, la fila «Historial de pagos», «¿Cómo funciona esta pantalla?»); #jarHero con «N h» y sin el dibujo del tarrito (.jar-r,
             img o svg); Y2: «N h» es el único número grande; el total de #intCard y el monto del ahorro a 1.625rem (26 px); en el ahorro, dos
             filas finas con ›, «Siguiente paso · faltan ₡X» y «Entradas y salidas · N», una debajo de la otra; nada fuera de la pantalla
  intereses  6cb, 3: #intCard con el total del año (= el número grande de la hoja = la suma de sus filas = la referencia); la fila «Con tu
             plan te ahorrás» = el ahorro de la hoja (= la referencia), solo con ahorro > 0 y sin una deuda que no termina con el mínimo;
             «Ver tus intereses ›» abre la hoja (6bf.6, título int_h). Siete estados, en la misma matriz
  ahorro     6cb.2: «faltan ₡X» es lo mismo que «faltan» de la cajita de la v7.110; «Entradas y salidas» con la misma cuenta que la v7.110 y
             que las entradas anotadas; cada fila abre la misma hoja que su cajita en la v7.110 (título y texto). Cuatro estados del ahorro
  historial  6cb, 7 y 6cb.2: la fila «Historial de pagos» con la cuenta de pagos; abre la hoja de todos los pagos, la misma de la v7.110
             (título y lista); «Deshacer el último pago» al final de esa hoja, debajo de la lista
  deshacer   6cb, «Deshacer el último pago»: desde la hoja, la misma confirmación que la v7.110 desde la tarjeta; «Cancelar» no cambia nada;
             «Deshacer» quita el último pago y el saldo vuelve exacto (céntimos, póliza y el redondeo `red` de 6bh.3 b), igual que la v7.110
             v7.114 · 6bp.1 reglas 4 y 5: deudas y pagos se comparan sin `color`; el color de cada deuda (el de su puesto en la lista) se
             comprueba aparte y no cambia al cancelar ni al deshacer
  aviso      6cb.1, a 320 y 440, día y noche, ES y EN: el aviso de logro (ach_new) con el tarrito chico a la izquierda, unos 26 × 36 px, dentro
             del alto del aviso; dura unos 4 s y otro aviso 2.6 s (performance.now, ±300 ms); con «reducir movimiento» el aviso y el tarrito no
             se mueven al aparecer (se informa si se mueven sin reducir)
  limpio     Progreso y las hojas de intereses y de pagos: sin desborde horizontal, sin «undefined», «NaN» ni comentarios de código en el texto
  consola    sin errores de consola ni de página en todo lo que se corrió (y se corrió sobre una pantalla Y2: #intCard visto)

Cada ok_* falla con la v7.110: o porque lo nuevo no está (#intCard, la fila del historial, el botón al final de la hoja, las filas del ahorro,
el tarrito en el aviso), o porque cambió (el tarrito de #jarHero, los 26 px, los 4 s). Los que solos pasarían con la v7.110 (desborde, consola,
reducir movimiento) se juntan con la presencia de lo nuevo, y se dice en su nombre.

Lo que este archivo decide donde el spec no es explícito (va en el informe):
  · «la cuenta de pagos» de la fila = los pagos anotados (S.payments), solo el número; así lo dice 6cb.2 corregido (spec 95998c79, N1 de la
    Revisión xhigh: «solo el número ("3"), como "Entradas y salidas · 0"»; antes decía «n_pays si existe; si no, sin cuenta»);
  · «fila fina» = más baja que su cajita de la v7.110, con › al final, con letra más chica que el número de la cajita, sin ese número;
  · «unos 26 × 36» = ±4 px; «4 s» y «2.6 s» = ±300 ms medidos con performance.now (el reloj fijo de la prueba solo fija Date);
  · «sin salto» = el borde de arriba del aviso y la caja del tarrito no se mueven más de 0.5 px en los primeros 700 ms;
  · «el único número grande» = ningún texto con dígitos fuera de #jarHero con letra de más de 26.5 px; y el «N h» más grande que 26.5 px;
  · comentarios de código = «/*», «*/», «<!--», «-->» o «//» en el texto visible.

Uso (desde pruebas/):  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  python v7111test.py                                (la app de ../app)
  V7111_HTML=/ruta/index.html python v7111test.py    (otra versión, por ejemplo la v7.110; o el primer argumento)
  V7111_REF=/ruta/index.html                         (la v7.110 de comparación; si no, sale de git: origin/proto/v7110)
  SOLO=aviso,deshacer python v7111test.py
  FONTCONFIG_FILE=$PWD/letra-angosta.conf python v7111test.py
Imprime un JSON por caso (ok_* tienen que ser verdaderos; info_* es lo que se vio) y un resumen; termina con assert. Reloj fijo: 6 nov 2026,
12:00 en Costa Rica. Solo Chromium. No comprobado en iPhone (letra SF Pro) ni en WebKit.
"""
import asyncio, copy, json, os, re, subprocess, sys, tempfile, atexit, shutil, traceback

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import v7106test as V  # noqa: E402  (estados, cargar, ir, leer la hoja de 6bf.6; fija el reloj)
import v7101test as T  # noqa: E402  (servir, Sesion, __V)
from v7101test import ok, norm, cifra, async_playwright  # noqa: E402
import v7106intereses_ref as REF  # noqa: E402

_h = os.environ.get('V7111_HTML') or (sys.argv[1] if len(sys.argv) > 1 else os.path.join(T.REPO, 'app', 'index.html'))
HTML = os.path.join(_h, 'index.html') if os.path.isdir(_h) else os.path.abspath(_h)
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]
HOY = V.HOY
REF_RAMA = 'origin/proto/v7110'
TAMANOS = ((320, 568), (440, 956))
D, P = V.D, V.P
q = V.q


def html_ref():
    p = os.environ.get('V7111_REF')
    if p:
        return os.path.abspath(p)
    d = tempfile.mkdtemp(prefix='v7111-ref-'); atexit.register(shutil.rmtree, d, True)
    out = os.path.join(d, 'index.html')
    with open(out, 'wb') as f:
        f.write(subprocess.run(['git', '-C', T.REPO, 'show', REF_RAMA + ':app/index.html'], capture_output=True, check=True).stdout)
    return out


# ---------------------------------------------------------------- textos del spec (6cb, 3: la tarjeta; 6cb, 7: la fila del historial)
CARD = V.CARD
TOUR_ES = '¿Cómo funciona esta pantalla?'
HIST_ES = 'Historial de pagos'
UNDO_ES = 'Deshacer el último pago'

# ---------------------------------------------------------------- estados
EJ = V.EJ


def ej(lang, tema='light', **k):
    e = V.de(EJ, lang); e['theme'] = tema
    e.update(k)
    return e


# 6cb, 3: siete estados para la tarjeta (ahorro > 0; no termina; ahorro ₡0; el plan no termina; tasa supuesta; sin saldo; solo una quitada)
INT_ESTADOS = ['ejemplo', 'never1', 'mismo', 'no_termina_plan', 'guess_ahorro', 'sin_saldo', 'solo_quitada']


def int_caso(sid):
    return EJ if sid == 'ejemplo' else V.BORDES[sid]


# 6cb.2: el ahorro de emergencia en cuatro estados (lo básico 400,000: 1, 2 y 3 meses = 400,000, 800,000, 1,200,000)
def fondo(bal, log):
    return {'balance': bal, 'monthly': 50000, 'log': log}


AHORROS = {
    'base': fondo(80000, []),
    'con_log': fondo(130000, [{'id': 'f1', 'date': '2026-09-30', 'amount': 50000}, {'id': 'f2', 'date': '2026-10-12', 'amount': -20000},
                              {'id': 'f3', 'date': '2026-10-30', 'amount': 70000}]),
    'cero': fondo(0, []),
    'dos_meses': fondo(850000, [{'id': 'f4', 'date': '2026-10-30', 'amount': 50000}]),
}

# 6cb «Deshacer el último pago»: el último pago anotado (el último de la lista), con el saldo ya bajado por lo que fue a capital
DESHACER = {
    # tarjeta con céntimos: capital = 140,000.37 − 18,600.12 = 121,400.25; antes 620,000.75
    'centimos': ({'d1': 620000.75 - 121400.25}, P('u1', 'd1', '2026-11-05', 140000.37, 18600.12)),
    # préstamo con póliza: capital = 215,000 − 88,166.67 − 18,000 = 108,833.33; antes 9,200,000
    'poliza': ({'d3': round(9200000 - 108833.33, 2)}, P('u2', 'd3', '2026-11-04', 215000, 88166.67, 18000)),
    # el último de la lista no es el de fecha más nueva
    'orden': ({'d2': 6400000 - 69000}, P('u3', 'd2', '2026-10-15', 165000, 96000)),
}
# 6bh.3 b: la última cuota con céntimos (₡5,072.38) pagada con ₡5,073: red 0.62; Deshacer vuelve a 5,072.38
CUOTAS_RED = {'debts': [D('c1', 'Celular en Gollo', 'cuotas', 0, 5072.38), D('t1', 'Tarjeta', 'card', 300000, 15000, 36)], 'budget': 30000,
              'method': 'snowball', 'payments': [P('w1', 't1', '2026-10-05', 15000, 9000), P('w2', 'c1', '2026-11-03', 5073, 0, red=0.62)]}


def antes_de(e, pago):
    """El estado que tiene que quedar después de deshacer: sin el pago y con el saldo de su deuda + lo que bajó (total − intereses − póliza − red)."""
    x = copy.deepcopy(e)
    x['payments'] = [p for p in x['payments'] if p['id'] != pago['id']]
    cap = pago['total'] - pago.get('interest', 0) - pago.get('ins', 0) - pago.get('red', 0)
    for d in x['debts']:
        if d['id'] == pago['debt']:
            d['balance'] = round(d['balance'] + cap, 2)
    return x


# ---------------------------------------------------------------- lo que se mide en la página
PROG = r"""()=>{const N=__V.N,v=document.getElementById('view');
 const vis=e=>{if(!e)return false;const r=e.getBoundingClientRect();if(r.width<0.5||r.height<0.5)return false;const cs=getComputedStyle(e);return cs.visibility!=='hidden'&&cs.display!=='none';};
 const R=e=>{const r=e.getBoundingClientRect();return {l:r.left,r:r.right,t:r.top,b:r.bottom,h:r.height,w:r.width};};
 const kids=[...v.children].filter(vis);
 const quien=e=>{if(e.tagName==='H1'||e.tagName==='H2')return 'titulo';
   if(e.matches('[data-action=tour]')||e.querySelector('[data-action=tour]'))return 'tour';if(e.matches('[data-action=pays]')||e.querySelector('[data-action=pays]'))return 'historial';
   if(e.id)return '#'+e.id;
   return e.tagName+'.'+e.className;};
 const orden=kids.map(e=>({k:quien(e),t:N(e.innerText).slice(0,60),top:R(e).t}));
 const hero=document.getElementById('jarHero');
 const fs=e=>parseFloat(getComputedStyle(e).fontSize);
 const hondoCon=(root,re)=>{let o=[];if(!root)return o;for(const e of root.querySelectorAll('*')){if(!vis(e))continue;let own='';for(const n of e.childNodes)if(n.nodeType===3)own+=n.textContent;own=N(own);if(own&&re.test(own))o.push({t:own,fs:fs(e)});}return o;};
 const heroH=hero?(()=>{const m=hondoCon(hero,/^\d[\d,]*$/).concat(hondoCon(hero,/^\d[\d,]* ?h$/));return m.length?Math.max(...m.map(x=>x.fs)):null;})():null;
 const heroHtxt=hero?/\d[\d,]*\s?h\b/.test(N(hero.innerText)):false;
 const tarro=hero?{jar:!!hero.querySelector('.jar-r'),img:hero.querySelectorAll('img').length,svg:hero.querySelectorAll('svg').length}:null;
 const fuera=[];for(const e of v.querySelectorAll('*')){if(!vis(e))continue;const r=R(e);if(r.r>innerWidth+0.5||r.l<-0.5)fuera.push(e.tagName+'.'+e.className+' '+N(e.innerText).slice(0,20)+' ['+r.l.toFixed(1)+','+r.r.toFixed(1)+']');}
 const grandes=[];for(const e of v.querySelectorAll('*')){if(!vis(e)||(hero&&hero.contains(e)))continue;let own='';for(const n of e.childNodes)if(n.nodeType===3)own+=n.textContent;own=N(own);if(/\d/.test(own)&&fs(e)>26.5)grandes.push({t:own.slice(0,30),fs:fs(e)});}
 const root=parseFloat(getComputedStyle(document.documentElement).fontSize);
 return {orden,heroH,heroHtxt,tarro,fuera:fuera.slice(0,6),grandes:grandes.slice(0,6),root,dsw:document.documentElement.scrollWidth,dcw:document.documentElement.clientWidth,text:N(v.innerText)};}"""

# el elemento más hondo de un contenedor con un texto dado, y su letra
POR_TEXTO = r"""([sel,t])=>{const N=__V.N,c=document.querySelector(sel);if(!c)return null;let h=null;
 for(const e of c.querySelectorAll('*')){const r=e.getBoundingClientRect();if(r.width<0.5||r.height<0.5)continue;if(N(e.innerText)===t)h=e;}
 if(!h)return null;const cs=getComputedStyle(h);return {fs:parseFloat(cs.fontSize),t:N(h.innerText)};}"""

# la tarjeta #intCard (6cb, 3), leída por los textos del spec
CARTA = r"""([sv,paid,see])=>{const N=__V.N,c=document.getElementById('intCard');if(!c)return null;const r=c.getBoundingClientRect();if(r.width<1||r.height<1)return null;
 const vis=e=>{const q=e.getBoundingClientRect();return q.width>0.5&&q.height>0.5&&getComputedStyle(e).visibility!=='hidden';};
 let ahorro=null;for(const e of c.querySelectorAll('*')){if(!vis(e)||e.children.length<2)continue;const k=[...e.children];if(N(k[0].innerText)===sv)ahorro=N(k[k.length-1].innerText);}
 const d=c.querySelector('[data-action=intereses]');
 return {t:N(c.innerText),paid:N(c.innerText).includes(paid),ahorro,puerta:d&&vis(d)?N(d.innerText):null,puertaSee:!!d&&N(d.innerText).startsWith(see)};}"""

# filas del ahorro (6cb.2): los botones de #fundProg cuyo texto empieza con un rótulo
FILAS_AHORRO = r"""(labs)=>{const N=__V.N,c=document.getElementById('fundProg');if(!c)return null;const out={};
 for(const l of labs){out[l]=null;for(const b of c.querySelectorAll('button,[role=button]')){const r=b.getBoundingClientRect();if(r.width<1||r.height<1)continue;const t=N(b.innerText);
   let fs=0;for(const x of [b,...b.querySelectorAll('*')]){for(const n of x.childNodes)if(n.nodeType===3&&n.textContent.trim()&&n.textContent.trim()!=='›')fs=Math.max(fs,parseFloat(getComputedStyle(x).fontSize));}
   if(t.startsWith(l)){out[l]={t,rest:N(t.slice(l.length).replace(/›\s*$/,'')),chev:/›$/.test(t),h:r.height,fs,top:r.top,bottom:r.bottom,l:r.left,r:r.right,
     acc:b.dataset.action||'',id:b.id||''};break;}}}
 return out;}"""

# la v7.110: las dos cajitas del ahorro (rótulo, número y lo de abajo)
CAJITAS_REF = r"""()=>{const N=__V.N,c=document.getElementById('fundProg');if(!c)return null;return [...c.querySelectorAll('.cajita')].map(b=>({lab:N((b.querySelector('.eyebrow')||{}).innerText),
 num:N((b.querySelector('.num')||{}).innerText),sub:N((b.querySelector('.sub')||{}).innerText),id:b.id,acc:b.dataset.action||'',h:b.getBoundingClientRect().height,
 numFs:b.querySelector('.num')?parseFloat(getComputedStyle(b.querySelector('.num')).fontSize):null}));}"""

TOCAR = r"""(sel)=>{const b=document.querySelector(sel);if(!b)return false;b.click();return true;}"""
HOJA = r"""()=>{const N=__V.N,B=document.getElementById('sheetBody'),s=document.getElementById('sheet');if(!B||!s||!s.classList.contains('open'))return null;
 const h=B.querySelector('h3');return {title:h?N(h.innerText):'',text:N(B.innerText),sw:s.scrollWidth,cw:s.clientWidth,bsw:B.scrollWidth,bcw:B.clientWidth};}"""

# la hoja de pagos: la lista (filas que llevan a la deuda) y el botón «Deshacer el último pago» (al final, debajo de la lista)
PAGOS = r"""(undo)=>{const N=__V.N,B=document.getElementById('sheetBody');if(!B)return null;
 const vis=e=>{const r=e.getBoundingClientRect();return r.width>0.5&&r.height>0.5&&getComputedStyle(e).visibility!=='hidden';};
 const filas=[...B.querySelectorAll('[data-action=dhist]')].filter(vis);
 const toc=[...B.querySelectorAll('button,[role=button],a')].filter(vis);
 const u=toc.find(b=>N(b.innerText).startsWith(undo));
 const ultima=filas.length?filas[filas.length-1].getBoundingClientRect().bottom:null;
 return {n:filas.length,filas:filas.map(f=>N(f.innerText)),undo:u?{t:N(u.innerText),top:u.getBoundingClientRect().top,ultimo:toc[toc.length-1]===u,acc:u.dataset.action||''}:null,
   ultima,text:N(B.innerText)};}"""

LIMPIO = r"""(sel)=>{const N=__V.N,e=document.querySelector(sel);if(!e)return null;const t=N(e.innerText);
 return {undef:/undefined/.test(t),nan:/\bNaN\b/.test(t),coment:/\/\*|\*\/|<!--|-->|\/\//.test(t),t:t.slice(0,80)};}"""


async def prog(pg):
    await V.ir(pg, 'progress')
    return await pg.evaluate(PROG)


async def abrir(pg, sel, espera=500):
    await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}"); await pg.wait_for_timeout(150)
    if not await pg.evaluate(TOCAR, sel):
        return None
    await pg.wait_for_timeout(espera)
    return await pg.evaluate(HOJA)


async def dic(pg, lang, k):
    return norm(await pg.evaluate("([k,l])=>I18N[l][k]||''", [k, lang]))


VIO_CARD = []   # si alguna pantalla tuvo #intCard (para que «consola» sea sobre la v7.111 y falle con la v7.110)
ORDEN = ['titulo', '#jarHero', '#intCard', '#tuLista', '#fundProg', '#stkCard', 'historial', 'tour']


# ---------------------------------------------------------------- casos
async def c_orden(S, R):
    for W, H in TAMANOS:
        for tema in ('light', 'dark'):
            for lang in ('es', 'en'):
                tg = f'{W}_{tema}_{lang}'
                pg = await S.pagina('vacio', W=W, H=H, tema=tema, lang=lang, caso='orden')
                pr = await S.pagina('vacio', W=W, H=H, tema=tema, lang=lang, ref=True, caso='orden')
                e = ej(lang, tema)
                await V.cargar(pg, e); await V.cargar(pr, e)
                p = await prog(pg); await prog(pr)
                ks = [o['k'] for o in p['orden']]
                tops = [o['top'] for o in p['orden']]
                hist = await dic(pg, lang, 'history')
                hrow = next((o for o in p['orden'] if o['k'] == 'historial'), None)
                tour = next((o for o in p['orden'] if o['k'] == 'tour'), None)
                ok(R, f'orden_{tg}', ks == ORDEN and tops == sorted(tops) and (lang == 'en' or hist == HIST_ES) and hrow and hrow['t'].startswith(hist)
                   and tour and (lang == 'en' or tour['t'].startswith(TOUR_ES)), {'visto': ks, 'filas': p['orden']})
                ok(R, f'jarhero_con_h_sin_tarrito_{tg}', p['heroHtxt'] and p['tarro'] is not None and not p['tarro']['jar'] and not p['tarro']['img'] and not p['tarro']['svg'],
                   {'h': p['heroHtxt'], 'tarro': p['tarro']})
                # 6cb.2: «"91 h" es el único número grande. Los montos de "Tus intereses" y de "Ahorro de emergencia" bajan un tamaño (1.625rem)»
                tot = REF.year_interest(e['payments'], e['debts'], HOY)['total']
                ti = await pg.evaluate(POR_TEXTO, ['#intCard', T.money(tot)])
                fa = await pg.evaluate(POR_TEXTO, ['#fundProg', T.money(e['fund']['balance'])])
                esp = 1.625 * p['root']
                ok(R, f'y2_26px_y_un_solo_grande_{tg}', ti and fa and abs(ti['fs'] - esp) <= .5 and abs(fa['fs'] - esp) <= .5 and abs(esp - 26) <= .5
                   and p['heroH'] and p['heroH'] > 26.5 and not p['grandes'], {'intCard': ti, 'ahorro': fa, 'root': p['root'], 'heroH': p['heroH'], 'grandes': p['grandes']})
                # 6cb.2: dos filas finas con ›: «Siguiente paso · faltan ₡X ›» y «Entradas y salidas · N ›» (los rótulos, de la v7.110: «sin texto nuevo»)
                caj = await pr.evaluate(CAJITAS_REF) or []
                labs = [c['lab'] for c in caj]
                fl = await pg.evaluate(FILAS_AHORRO, labs) if len(labs) == 2 else None
                a, b = (fl or {}).get(labs[0]) if labs else None, (fl or {}).get(labs[1]) if len(labs) > 1 else None
                ok(R, f'ahorro_dos_filas_finas_{tg}', len(labs) == 2 and (lang == 'en' or labs == ['Siguiente paso', 'Entradas y salidas']) and a and b
                   and a['chev'] and b['chev'] and a['h'] < caj[0]['h'] and b['h'] < caj[1]['h'] and a['fs'] < (caj[0]['numFs'] or 0) and b['fs'] < (caj[1]['numFs'] or 0)
                   and b['top'] >= a['bottom'] - 1 and abs((a['r'] - a['l']) - (b['r'] - b['l'])) <= 1
                   and not any(c['num'] and c['num'] in (a['t'] + b['t']) and '₡' in c['num'] for c in caj),
                   {'ref': caj, 'visto': fl})
                ok(R, f'progreso_y2_sin_desborde_{tg}', '#intCard' in ks and p['dsw'] <= p['dcw'] + .5 and not p['fuera'], {'dsw': p['dsw'], 'dcw': p['dcw'], 'fuera': p['fuera']})
                await S.cerrar()


async def c_intereses(S, R):
    for W, H in TAMANOS:
        for tema in ('light', 'dark'):
            for lang in ('es', 'en'):
                tg = f'{W}_{tema}_{lang}'
                pg = await S.pagina('vacio', W=W, H=H, tema=tema, lang=lang, caso='intereses')
                malos = []
                for sid in INT_ESTADOS:
                    c = int_caso(sid)
                    e = V.de(c, lang); e['theme'] = tema
                    await V.cargar(pg, e)
                    st = await V.estado_app(pg)
                    y = REF.year_interest(st['payments'], st['debts'], HOY)
                    k = REF.plan_vs_minimum(st['debts'], st['budget'], st['method']) if any(d['balance'] > .005 for d in st['debts']) else None
                    ahorro = k['ahorro'] if k and k['caso'] == 'ahorro' else None
                    await V.ir(pg, 'progress')
                    cd = await pg.evaluate(CARTA, [q(CARD[lang]['saves']), q(CARD[lang]['paid']), q(CARD[lang]['see'])])
                    if not cd:
                        malos.append({'estado': sid, 'sin_intCard': True}); continue
                    tc = await pg.evaluate(POR_TEXTO, ['#intCard', T.money(y['total'])])
                    if not tc or not cd['t'].startswith(q(CARD[lang]['eyebrow'])) or not cd['paid']:
                        malos.append({'estado': sid, 'tarjeta': cd, 'total_ref': y['total']})
                    # «solo con ahorro > 0»; con una deuda que no termina con el mínimo, k['caso'] es «minimo_no_termina» y no hay ahorro
                    if bool(ahorro and ahorro > 0) != (cd['ahorro'] is not None) or (cd['ahorro'] is not None and cifra(cd['ahorro']) != ahorro):
                        malos.append({'estado': sid, 'fila_ahorro': cd['ahorro'], 'ref': ahorro, 'caso_ref': k and k['caso']})
                    if not cd['puertaSee'] or not (cd['puerta'] or '').endswith('›'):
                        malos.append({'estado': sid, 'puerta': cd['puerta']})
                    await pg.evaluate(TOCAR, '#intCard [data-action=intereses]'); await pg.wait_for_timeout(450)
                    h = await pg.evaluate(V.LEER, V.sec_de(lang)) if await pg.evaluate("()=>__V.abierta()") else None
                    if not h or h['title'] != V.sx(lang, 'int_h'):
                        malos.append({'estado': sid, 'hoja': h and h['title']}); continue
                    top = [x for x in h['bigs'] if not x['after']]
                    fy = [cifra(r['val']) for r in h['runs'] if not r['after'] and not r['end']]
                    if not top or cifra(top[0]['t']) != y['total'] or (fy and sum(fy) != y['total']) or (not fy and y['filas']):
                        malos.append({'estado': sid, 'hoja_total': top and top[0]['t'], 'filas': fy, 'ref': y['total']})
                    sb = [x for x in h['bigs'] if x['after']]
                    hoja_ahorro = cifra(sb[0]['t']) if sb and q(sb[0]['prev']) == V.sx(lang, 'int_save') else None
                    if cd['ahorro'] is not None and cifra(cd['ahorro']) != hoja_ahorro:
                        malos.append({'estado': sid, 'tarjeta_vs_hoja': [cd['ahorro'], hoja_ahorro]})
                    if hoja_ahorro and cd['ahorro'] is None:
                        malos.append({'estado': sid, 'hoja_con_ahorro_y_tarjeta_sin_fila': hoja_ahorro})
                    R.setdefault('info_vistos', {}).setdefault(sid, {'tarjeta': cd['ahorro'], 'total': tc and tc['t'], 'ref': [y['total'], ahorro]})
                ok(R, tg, not malos, malos[:6])
                await S.cerrar()


async def c_ahorro(S, R):
    for lang in ('es', 'en'):
        for W, H in TAMANOS:
            pg = await S.pagina('vacio', W=W, H=H, lang=lang, caso='ahorro')
            pr = await S.pagina('vacio', W=W, H=H, lang=lang, ref=True, caso='ahorro')
            for aid, f in AHORROS.items():
                tg = f'{aid}_{W}_{lang}'
                e = ej(lang, fund=copy.deepcopy(f))
                await V.cargar(pg, e); await V.cargar(pr, e)
                await V.ir(pg, 'progress'); await V.ir(pr, 'progress')
                caj = await pr.evaluate(CAJITAS_REF) or []
                labs = [c['lab'] for c in caj]
                fl = await pg.evaluate(FILAS_AHORRO, labs) if labs else {}
                # la v7.110 muestra «Entradas y salidas» solo si hay algo (sin ahorro ni entradas, una sola cajita): cada fila, con su cajita
                sig = fl.get(labs[0]) if labs else None
                ent = fl.get(labs[1]) if len(labs) > 1 else None
                n_log = len(f['log'])
                # 6cb.2: cada una es una fila fina (más baja que su cajita y con letra más chica que su número), no la cajita de antes
                fina = lambda x, c: bool(x and c and x['chev'] and x['h'] < c['h'] and x['fs'] < (c['numFs'] or 0))
                fs_ok = [fina(sig, caj[0] if caj else None), fina(ent, caj[1] if len(caj) > 1 else None)]
                # «faltan ₡X»: el renglón de la cajita de la v7.110 empieza con el de la fila («faltan ₡12,308 · dic. 2026», «₡12,308 to go Dec 2026»)
                x_ref = cifra(caj[0]['sub']) if caj else None
                ok(R, f'siguiente_paso_faltan_{tg}', fs_ok[0] and sig and x_ref is not None and cifra(sig['rest']) == x_ref and '₡' in sig['rest']
                   and q(caj[0]['sub']).startswith(q(sig['rest'])) and (lang == 'en' or sig['rest'].startswith('faltan ')), {'ref': caj[:1], 'visto': sig})
                if len(caj) > 1:
                    ok(R, f'entradas_y_salidas_cuenta_{tg}', fs_ok[1] and ent and ent['rest'] == caj[1]['num'] and cifra(ent['rest']) == n_log,
                       {'ref': caj[1:], 'visto': ent, 'log': n_log})
                else:
                    # como antes: sin ahorro ni entradas no hay «Entradas y salidas»; la fila tampoco (y la de «Siguiente paso» sí está)
                    otras = await pg.evaluate(r"""()=>[...document.querySelectorAll('#fundProg [data-action=fund-log]')].filter(b=>b.getBoundingClientRect().height>0).length""")
                    ok(R, f'entradas_y_salidas_como_la_v7110_{tg}', fs_ok[0] and sig and otras == 0 and n_log == 0, {'filas_fund_log': otras, 'ref': caj})
                # cada fila abre la misma hoja que su cajita en la v7.110
                for i, (fila, nom) in enumerate(((sig, 'siguiente'), (ent, 'entradas'))):
                    if i >= len(caj):
                        continue
                    hv = await abrir(pg, '#fundProg #' + fila['id']) if fila and fila['id'] else None
                    hr = await abrir(pr, '#fundProg #' + caj[i]['id']) if caj[i]['id'] else None
                    ok(R, f'{nom}_abre_la_misma_hoja_{tg}', fs_ok[i] and hv and hr and hv['title'] == hr['title'] and hv['text'] == hr['text'],
                       {'v7111': hv and [hv['title'], hv['text'][:160]], 'v7110': hr and [hr['title'], hr['text'][:160]]})
        await S.cerrar()


async def c_historial(S, R):
    for W, H in TAMANOS:
        for tema in ('light', 'dark'):
            for lang in ('es', 'en'):
                tg = f'{W}_{tema}_{lang}'
                pg = await S.pagina('vacio', W=W, H=H, tema=tema, lang=lang, caso='historial')
                pr = await S.pagina('vacio', W=W, H=H, tema=tema, lang=lang, ref=True, caso='historial')
                e = ej(lang, tema)
                await V.cargar(pg, e); await V.cargar(pr, e)
                await V.ir(pg, 'progress'); await V.ir(pr, 'progress')
                hist = await dic(pg, lang, 'history')
                fila = await pg.evaluate(r"""(lab)=>{const N=__V.N;for(const b of document.querySelectorAll('#view [data-action=pays]')){const r=b.getBoundingClientRect();
                    if(r.width<1)continue;const t=N(b.innerText);if(t.startsWith(lab))return {t,rest:N(t.slice(lab.length).replace(/›\s*$/,'')),chev:/›$/.test(t),h:r.height,
                    enTarjeta:!!b.closest('.card'),enLogros:!!b.closest('#stkCard.card'),v41:document.documentElement.classList.contains('v8-fila41')};}return null;}""", hist)
                # v8 · spec 6v8.31 (fila 41, Wil 17 nov 04:39Z): «Historial de pagos» va dentro de la tarjeta de «Tus logros», arriba de todo.
                # Con la capa 61 prendida se pide eso; apagada, lo de la v7.111 (fila suelta, fuera de toda tarjeta)
                suelta = fila and (fila['enLogros'] if fila['v41'] else not fila['enTarjeta'])
                n = len(e['payments'])
                ok(R, f'fila_con_la_cuenta_{tg}', fila and fila['chev'] and suelta and cifra(fila['rest']) == n and fila['h'] <= 60, {'fila': fila, 'pagos': n})
                undo_ref = await pr.evaluate(r"""()=>{const b=document.querySelector('#view [data-action=undo-pay]');return b?__V.N(b.innerText).replace(/\s*›$/,''):null}""")
                hv = await abrir(pg, '#view [data-action=pays]')
                pv = await pg.evaluate(PAGOS, undo_ref or UNDO_ES) if hv else None
                hr = await abrir(pr, '#view [data-action=pays]')
                prf = await pr.evaluate(PAGOS, '\u0000') if hr else None
                ok(R, f'abre_la_hoja_de_todos_los_pagos_{tg}', suelta and hv and hr and hv['title'] == hr['title'] and pv and prf and pv['filas'] == prf['filas'] and pv['n'] == n,
                   {'v7111': hv and hv['title'], 'v7110': hr and hr['title'], 'filas': [pv and pv['n'], prf and prf['n']]})
                ok(R, f'deshacer_al_final_de_la_hoja_{tg}', undo_ref and (lang == 'en' or undo_ref == UNDO_ES) and pv and pv['undo'] and pv['undo']['t'].startswith(undo_ref)
                   and pv['undo']['ultimo'] and pv['ultima'] is not None and pv['undo']['top'] >= pv['ultima'] - .5,
                   {'undo_v7110': undo_ref, 'visto': pv and pv['undo'], 'ultima_fila': pv and pv['ultima']})
                await S.cerrar()


async def _deshacer(pg, e, desde_hoja, undo_lab):
    """Toca «Deshacer el último pago» (desde la hoja de pagos en la v7.111, desde la tarjeta en la v7.110), lee la confirmación, cancela, vuelve,
    confirma. Devuelve lo visto."""
    await V.cargar(pg, e); await V.ir(pg, 'progress')
    out = {}
    async def tocar_undo():
        if desde_hoja:
            if not await abrir(pg, '#view [data-action=pays]'):
                return False
            sel = '#sheetBody [data-action=undo-pay]'
        else:
            sel = '#view [data-action=undo-pay]'
        r = await pg.evaluate(TOCAR, sel); await pg.wait_for_timeout(450)
        return r
    out['toco'] = await tocar_undo()
    out['confirm'] = await pg.evaluate("()=>{const c=document.getElementById('confirm');return c&&c.classList.contains('open')?__V.N(c.innerText):null}")
    no = await pg.evaluate("()=>{const c=document.getElementById('confirm');if(!c)return false;const b=[...c.querySelectorAll('button')].find(x=>x.id!=='confirmYes');if(!b)return false;b.click();return true}")
    await pg.wait_for_timeout(400)
    out['tras_cancelar'] = await V.estado_app(pg) if no else None
    await V.ir(pg, 'progress')
    out['toco2'] = await tocar_undo()
    out['confirm2'] = await pg.evaluate("()=>{const c=document.getElementById('confirm');return c&&c.classList.contains('open')?__V.N(c.innerText):null}")
    if out['confirm2']:
        await pg.click('#confirmYes'); await pg.wait_for_timeout(500)
    out['toast'] = await pg.evaluate("()=>__V.N((document.getElementById('toast')||{}).innerText||'')")
    out['tras'] = await V.estado_app(pg)
    return out


async def c_deshacer(S, R):
    casos = {}
    for did, (cambios, pago) in DESHACER.items():
        c = copy.deepcopy(EJ)
        for d in c['debts']:
            if d['id'] in cambios:
                d['balance'] = round(cambios[d['id']], 2)
        c['payments'].append(pago)
        casos[did] = (c, pago)
    casos['cuotas_red'] = (CUOTAS_RED, CUOTAS_RED['payments'][-1])
    for lang in ('es', 'en'):
        pg = await S.pagina('vacio', W=440, H=956, lang=lang, caso='deshacer')
        pr = await S.pagina('vacio', W=440, H=956, lang=lang, ref=True, caso='deshacer')
        for did, (c, pago) in casos.items():
            tg = f'{did}_{lang}'
            e = V.de(c, lang)
            v = await _deshacer(pg, e, True, UNDO_ES)
            r = await _deshacer(pr, e, False, UNDO_ES)
            esp = antes_de({k: e[k] for k in ('debts', 'payments')}, pago)
            ini = {k: e[k] for k in ('debts', 'payments')}
            # v7.114 · 6bp.1 reglas 4 y 5: la app le guarda `color` a cada deuda y el estado de la prueba no lo trae. Deudas y pagos se comparan
            # como antes, campo por campo y al céntimo, SIN `color` (dp); el color va en su propia clave, antes y después de deshacer.
            dp = lambda s_: {'debts': V.sin_color(s_['debts']), 'payments': s_['payments']}
            sv, sr = dp(v['tras']), dp(r['tras'])
            tc = v['tras_cancelar'] and dp(v['tras_cancelar'])
            # (la app de comparación, la v7.110, no trae color: de ella solo se comparan deudas y pagos)
            ver = V.version_app(HTML)
            f_color = ([] if v['tras_cancelar'] is None else ['tras cancelar: ' + x for x in V.revisar_color(v['tras_cancelar']['debts'], ver)]) \
                + ['tras deshacer: ' + x for x in V.revisar_color(v['tras']['debts'], ver)]
            ok(R, f'color_de_cada_deuda_no_cambia_{tg}', v['tras_cancelar'] is not None and not f_color,
               {'version_app': ver, 'tras_cancelar': v['tras_cancelar'] and [d.get('color') for d in v['tras_cancelar']['debts']],
                'tras_deshacer': [d.get('color') for d in v['tras']['debts']], 'fallas': f_color})
            ok(R, f'misma_confirmacion_que_la_v7110_{tg}', v['confirm'] and v['confirm'] == r['confirm'] and v['confirm2'] == r['confirm2'],
               {'v7111': v['confirm'], 'v7110': r['confirm']})
            ok(R, f'cancelar_no_cambia_nada_{tg}', v['confirm'] and v['tras_cancelar'] is not None and tc == ini,
               v['tras_cancelar'] and {'pagos': len(v['tras_cancelar']['payments'])})
            bal = lambda s_: {d['id']: d['balance'] for d in s_['debts']}
            ok(R, f'quita_el_ultimo_y_el_saldo_vuelve_exacto_{tg}', v['confirm2'] and sv == esp and sv == sr,
               {'saldos_v7111': bal(sv), 'saldos_esperados': bal(esp), 'saldos_v7110': bal(sr), 'pagos': [len(sv['payments']), len(esp['payments']), len(sr['payments'])]})
            ok(R, f'mismo_aviso_que_la_v7110_{tg}', v['confirm2'] and v['toast'] and v['toast'] == r['toast'], {'v7111': v['toast'], 'v7110': r['toast']})
        await S.cerrar()


# 6cb.1: el aviso. Un observador desde antes de que arranque la app anota cuándo #toast gana y pierde «on» y, al ganar, mide 700 ms con rAF
AVISO_INIT = r"""window.__TL=[];window.__MOV=[];(()=>{let on=false;
 const mirar=()=>{const T=document.getElementById('toast');if(!T)return;const ahora=T.classList.contains('on');if(ahora===on)return;on=ahora;
   const N=s=>(s||'').replace(/\s+/g,' ').trim();__TL.push({t:performance.now(),on:ahora,ach:T.classList.contains('ach'),txt:N(T.innerText)});
   if(ahora){const t0=performance.now(),m={txt:N(T.innerText),s:[]};__MOV.push(m);const paso=()=>{const r=T.getBoundingClientRect();const j=T.querySelector('img,svg');
     const jr=j?(j.closest('span,div')||j).getBoundingClientRect():null;m.s.push([performance.now()-t0,r.top,r.left,jr?jr.top:null,jr?jr.left:null,jr?jr.height:null]);
     if(performance.now()-t0<700)requestAnimationFrame(paso);};requestAnimationFrame(paso);}};
 new MutationObserver(mirar).observe(document,{attributes:true,childList:true,subtree:true,attributeFilter:['class']});})();"""

# el tarrito dentro del aviso: la caja que tiene la imagen, a la izquierda del texto
MIDE_AVISO = r"""()=>{const N=__V.N,T=document.getElementById('toast');if(!T||!T.classList.contains('on'))return null;const tr=T.getBoundingClientRect();
 const ims=[...T.querySelectorAll('img,svg')];let caja=null;if(ims.length){let e=ims[0];while(e.parentElement&&e.parentElement!==T)e=e.parentElement;caja=e;}
 const jr=caja?caja.getBoundingClientRect():null;
 const tx=[];const w=document.createTreeWalker(T,NodeFilter.SHOW_TEXT);let n;while((n=w.nextNode())){if(!n.textContent.trim())continue;const g=document.createRange();g.selectNodeContents(n);for(const r of g.getClientRects())if(r.width>0.5)tx.push(r);}
 const txL=tx.length?Math.min(...tx.map(r=>r.left)):null;
 return {txt:N(T.innerText),ach:T.classList.contains('ach'),toast:{t:tr.top,b:tr.bottom,l:tr.left,r:tr.right,h:tr.height},
   jar:jr?{t:jr.top,b:jr.bottom,l:jr.left,r:jr.right,w:jr.width,h:jr.height}:null,n_img:ims.length,txL,vw:innerWidth};}"""


async def c_aviso(S, R):
    for W, H in TAMANOS:
        for tema in ('light', 'dark'):
            for lang in ('es', 'en'):
                for mov in ('reduce', 'no-preference'):
                    tg = f'{W}_{tema}_{lang}_{mov}'
                    o = dict(viewport={'width': W, 'height': H}, device_scale_factor=2, is_mobile=True, has_touch=True,
                             locale='en-US' if lang == 'en' else 'es-CR', timezone_id='America/Costa_Rica', service_workers='block',
                             reduced_motion=mov, color_scheme=tema)
                    ctx = await S.b.new_context(**o)
                    try:
                        await ctx.add_init_script(T.MEDIR); await ctx.add_init_script(AVISO_INIT)
                        pg = await ctx.new_page()
                        pg.on('pageerror', lambda x, tg=tg: T.ERRS.append(('aviso', tg, 'pageerror: ' + str(x)[:200])))
                        pg.on('console', lambda m, tg=tg: T.ERRS.append(('aviso', tg, 'console: ' + m.text[:200])) if m.type == 'error' and not (m.location or {}).get('url', '').endswith('/favicon.ico') else None)
                        await pg.clock.set_fixed_time(T.RELOJ)
                        # primero, el estado completo para saber qué logros tiene; después, sin el último ganado: al abrir, la app lo gana otra vez
                        e = ej(lang, tema)
                        await pg.goto(S.base + '/manifest.webmanifest')
                        await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [T.KEY, json.dumps(e, ensure_ascii=False)])
                        await pg.goto(S.base + '/index.html'); await pg.wait_for_timeout(1500)
                        earned = await pg.evaluate("()=>S.earned||[]")
                        e['earned'] = earned[:-1]
                        await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [T.KEY, json.dumps(e, ensure_ascii=False)])
                        await pg.reload()
                        try:
                            await pg.wait_for_function("()=>{const t=document.getElementById('toast');return t&&t.classList.contains('on')}", timeout=12000)
                        except Exception:
                            pass
                        await pg.wait_for_timeout(1200)
                        m = await pg.evaluate(MIDE_AVISO)
                        await pg.wait_for_timeout(4200)
                        ach_new = await dic(pg, lang, 'ach_new')
                        # otro aviso (no de logro): «Deshacer el último pago» desde la hoja de pagos (o, en la v7.110, desde la tarjeta)
                        await pg.evaluate("()=>{const t=document.querySelector('.tabs [data-tab=progress]');if(t)t.click()}"); await pg.wait_for_timeout(400)
                        await pg.evaluate("()=>{const b=document.querySelector('#view [data-action=pays]');if(b)b.click()}"); await pg.wait_for_timeout(500)
                        await pg.evaluate("()=>{const b=document.querySelector('#sheetBody [data-action=undo-pay]')||document.querySelector('#view [data-action=undo-pay]');if(b)b.click()}")
                        await pg.wait_for_timeout(450)
                        if await pg.evaluate("()=>!!document.querySelector('#confirm.open')"):
                            await pg.click('#confirmYes')
                        await pg.wait_for_timeout(3300)
                        tl = await pg.evaluate("()=>__TL"); mv = await pg.evaluate("()=>__MOV")
                    finally:
                        await ctx.close()
                    durs = []
                    for i, x in enumerate(tl):
                        if x['on']:
                            fin = next((y for y in tl[i + 1:] if not y['on']), None)
                            durs.append({'ach': x['ach'], 'txt': x['txt'][:40], 'ms': round(fin['t'] - x['t']) if fin else None})
                    da = [d for d in durs if d['ach'] and d['ms'] is not None]
                    do = [d for d in durs if not d['ach'] and d['ms'] is not None]
                    pre = q(ach_new.split('{')[0])
                    jar_ok = bool(m and m['ach'] and m['jar'] and m['txt'].startswith(pre) and abs(m['jar']['w'] - 26) <= 4 and abs(m['jar']['h'] - 36) <= 4
                                  and m['jar']['t'] >= m['toast']['t'] - .5 and m['jar']['b'] <= m['toast']['b'] + .5 and m['txL'] is not None and m['jar']['r'] <= m['txL'] + .5
                                  and m['toast']['l'] >= -.5 and m['toast']['r'] <= m['vw'] + .5)
                    ok(R, f'tarrito_a_la_izquierda_26x36_{tg}', jar_ok, m)
                    ok(R, f'logro_4s_otros_2_6s_{tg}', da and do and all(abs(d['ms'] - 4000) <= 300 for d in da) and all(abs(d['ms'] - 2600) <= 300 for d in do), durs)
                    sal = None
                    ma = next((x for x in mv if x['txt'].startswith(pre)), None)
                    if ma and ma['s']:
                        col = lambda i: [s[i] for s in ma['s'] if s[i] is not None]
                        sal = {k: (round(max(v) - min(v), 2) if v else None) for k, v in (('top', col(1)), ('left', col(2)), ('jar_top', col(3)), ('jar_left', col(4)))}
                        sal['muestras'] = len(ma['s'])
                    if mov == 'reduce':
                        ok(R, f'reducir_movimiento_sin_salto_con_tarrito_{tg}', jar_ok and sal and sal['muestras'] >= 5 and all(sal[k] is not None and sal[k] <= .5 for k in ('top', 'left', 'jar_top', 'jar_left')), sal)
                    else:
                        R[f'info_movimiento_sin_reducir_{tg}'] = sal


async def c_limpio(S, R):
    for W, H in TAMANOS:
        for tema in ('light', 'dark'):
            for lang in ('es', 'en'):
                tg = f'{W}_{tema}_{lang}'
                pg = await S.pagina('vacio', W=W, H=H, tema=tema, lang=lang, caso='limpio')
                malos = []
                hay_card = False
                for sid in ('ejemplo', 'never1', 'guess_ahorro', 'sin_saldo'):
                    e = V.de(int_caso(sid), lang); e['theme'] = tema
                    await V.cargar(pg, e); await V.ir(pg, 'progress')
                    hay_card = hay_card or await pg.evaluate("()=>!!document.getElementById('intCard')")
                    lv = await pg.evaluate(LIMPIO, '#view')
                    d = await pg.evaluate("()=>[document.documentElement.scrollWidth,document.documentElement.clientWidth]")
                    if not lv or lv['undef'] or lv['nan'] or lv['coment'] or d[0] > d[1] + .5:
                        malos.append({'estado': sid, 'progreso': lv, 'doc': d})
                    for sel in ('#intCard [data-action=intereses]', '#view [data-action=pays]'):
                        h = await abrir(pg, sel)
                        if not h:
                            malos.append({'estado': sid, 'no_abre': sel}); continue
                        lh = await pg.evaluate(LIMPIO, '#sheetBody')
                        fuera = await pg.evaluate("()=>__V.desborde()")
                        if lh['undef'] or lh['nan'] or lh['coment'] or h['sw'] > h['cw'] + .5 or h['bsw'] > h['bcw'] + .5 or fuera['out']:
                            malos.append({'estado': sid, 'hoja': sel, 'texto': lh, 'desborde': fuera})
                VIO_CARD.append(hay_card)
                ok(R, f'y2_sin_undefined_nan_comentarios_ni_desborde_{tg}', hay_card and not malos, malos[:5])
                await S.cerrar()


CASOS = [('orden', c_orden), ('intereses', c_intereses), ('ahorro', c_ahorro), ('historial', c_historial), ('deshacer', c_deshacer), ('aviso', c_aviso),
         ('limpio', c_limpio), ('consola', None)]


async def main():
    assert os.path.isfile(HTML), HTML
    base_url = T.servir_html(HTML)
    ref = html_ref()
    base_ref = T.servir_html(ref)
    resumen, fallan = {}, []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=T.CHROME) if T.CHROME else await p.chromium.launch()
        S = T.Sesion(b, base_url, base_ref)
        try:
            for nom, fn in CASOS:
                if SOLO and nom not in SOLO:
                    continue
                R = {'caso': nom}
                if fn is None:
                    errs = [x for x in T.ERRS if not x[1].startswith('v7.100 ')]     # los de la v7.110 de comparación no cuentan
                    ok(R, 'sin_errores_en_pantallas_y2', not errs and any(VIO_CARD), {'errores': errs[:8], 'vio_intCard': any(VIO_CARD)})
                else:
                    n0 = len(T.ERRS)
                    try:
                        await fn(S, R)
                    except Exception as ex:
                        R['ok_sin_excepcion'] = False; R['excepcion'] = (type(ex).__name__ + ': ' + str(ex))[:400]; R['traza'] = traceback.format_exc()[-800:]
                    await S.cerrar()
                    if len(T.ERRS) > n0:
                        R['errores_consola'] = [e[1:] for e in T.ERRS[n0:n0 + 5]]
                pasa = all(v for k, v in R.items() if k.startswith('ok_')) and any(k.startswith('ok_') for k in R)
                R['pasa'] = pasa
                print(json.dumps(R, ensure_ascii=False, default=str)); sys.stdout.flush()
                resumen[nom] = 'pasa' if pasa else 'falla'
                if not pasa:
                    fallan.append(nom)
        finally:
            await S.cerrar(); await b.close()
    print(json.dumps({'resumen': 'v7111test', 'html': HTML, 'ref': ref, 'motor': 'chromium', 'letra': T.LETRA, 'reloj': T.RELOJ,
                      'casos': resumen, 'fallan': fallan}, ensure_ascii=False))
    assert resumen and not fallan, f'fallan: {fallan}'


if __name__ == '__main__':
    asyncio.run(main())
