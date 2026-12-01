"""v783test.py · prueba independiente de la v7.83: spec 6z, «El ahorro de emergencia vive solo en Progreso» (P060).
Escrita desde el texto de «## 6z» del spec (6z.1 y sobre todo 6z.2), SIN ver el código nuevo (lo construye otro en paralelo).
De la app solo se usa lo que ya expone la v7.82.1 y lo que 6z nombra:
  S, save(), render(), applyTheme(), isDark(), tab, loadDemo(), t(), money(), monthsText(), savNext(), fundMoves(), art('piggy'), I18N,
  las claves que 6z nombra (eb_fund, mn_o_fund, mn_o_fund_done, mn_o_fund_to, sav_need_ess, until_add_ess, sav_lead) y las de rótulos que ya existen
  (sav_add, sav_use, sh_fund_add, sh_fund_use, save, one_month, n_months, sav_next_eb, goal_done, fl_open, sav_months, mn_month, tl_t, ach_row).
  La tarjeta se busca por su rótulo («Ahorro de emergencia» / «Emergency savings»), no por clases; el id `fundProg` se pide aparte porque 6z.1 lo nombra.

Cada comprobación es una llave `ok_*` de un caso; `ok_control_*` demuestran que el estado del caso es el que dice y que el lector ve lo que mide.
Lo que no empieza con `ok_` es información (se imprime, no falla). Al final: {"resumen": "v783test", "fallan": [...]} y `assert`.

v7.114 · spec 6bq.5b 5 (M5-2, Wilmer 11 nov 04:47:55Z): «Sin dibujos en Tu plata y Progreso. Se quitan los dibujos de esas dos pestañas [...]. Siguen en la
bienvenida, en lo vacío, en las hojas y en los logros.» Y 6bq.5b 7: «Las pruebas viejas que buscan lo quitado se actualizan citando esta regla.» La tarjeta del
ahorro de Progreso ya no lleva el chanchito: lo que 6z.2 pedía de él (uno solo, el del tema, arriba a la derecha, primero en el documento) pasa a «sin chanchito»
(ok_*_sin_chanchito, ok_*_progreso_sin_chanchito: ninguna imagen de art('piggy') a la vista, ni de día ni de noche); el orden en el documento empieza en el rótulo.
El resto de 6z (lugar, saldo grande, barra, botones, orden, Tu plata sin la tarjeta) no cambia.

Cómo se lee 6z.2 (decisiones y dudas):
  · «Tarjeta del ahorro» en Tu plata = cualquier rótulo «Ahorro de emergencia» fuera de la tarjeta «Tu mes» (la fila mn_o_fund de «Tu mes» se queda y dice lo mismo),
    o la imagen del chanchito (la misma de art('piggy'), de día o de noche), o el saldo del ahorro (money(S.fund.balance)) en cualquier tamaño,
    o «{n} de lo básico», o las marcas 1/2/3 meses, «Siguiente paso», «Entradas y salidas».
  · «Saldo grande» = un elemento visible con el texto money(S.fund.balance) y letra de 26 px o más (la tarjeta lo dice en 33,6 px; la cajita de Hoy, en 22 px o menos,
    y 6z.1 no la cambia: se imprime como información y no cuenta). Se cuenta en #view de las cuatro pestañas; las hojas (#sheet) y los avisos quedan fuera.
  · «En ese orden» = de arriba abajo y, en una misma fila, de izquierda a derecha (Agregué antes que Usé; Siguiente paso antes que Entradas y salidas), y también
    en el orden del documento (lo que lee un lector de pantalla). Hasta la v7.113 el chanchito iba primero en el documento y arriba a la derecha en la pantalla;
    desde la v7.114 (spec 6bq.5b 5) no hay chanchito a la vista en la tarjeta. Las marcas 1, 2 y 3 meses cuentan como un bloque con la barra.
  · «La barra» = un elemento sin texto, ancho (≥ 50 % de la tarjeta), de 3 a 30 px de alto, con «bar» en la clase o role=progressbar.
  · «Lleva a Progreso con la tarjeta a la vista» = después de tocar la fila de verdad, tab == 'progress', sin hoja abierta, y el centro del rótulo y del saldo
    caen dentro de la tarjeta (elementFromPoint: la barra de pestañas de abajo no los tapa). Control a 320: sin bajar, la tarjeta no está a la vista.
  · Forma de dos filas (6t.1): el ejemplo base tiene ₡60,000 al mes y su último día de pago es el 24 oct; se anota +₡20,000 el 28 oct (hoy): «Apartado ✓ −₡20,000» y
    «Por apartar −₡40,000». Se toca cada una.
  · «Agregué» y «Usé» abren sus hojas (título sh_fund_add / sh_fund_use); se escribe el monto en el campo de la hoja y se toca «Guardar». Se pide: el saldo cambia en la
    tarjeta, la hoja se cierra, la pestaña es Progreso. También se cierra una hoja sin guardar con Escape: Progreso, saldo igual.
  · «Sin lo básico» = S.essentials = 0: en la tarjeta, la frase sav_need_ess y el botón until_add_ess donde iba la barra (después del saldo y antes de Agregué/Usé), sin barra ni marcas.
  · «Nada fuera de pantalla» se mide contra document.documentElement.clientWidth (en Chromium móvil innerWidth crece cuando algo desborda; lo aprendió v782test).
    Se mide en las cuatro pestañas a 320 (lo que pide 6z.2) y, como información, a 390 y 440.
  · Paridad: las llaves de I18N.es e I18N.en son las mismas, y ninguna de las dos tiene sav_how. Que nadie llame a t('sav_how') lo vigila la consola (t() avisa con console.error).

Casos (SOLO=c01 o SOLO=c01,c04 corre algunos):
  c00_control_lector   el lector de la tarjeta, con una tarjeta hecha aquí desde el spec, pasa; con Usé antes que Agregué, el chanchito a la izquierda y el saldo chico, falla justo en eso (desde la v7.114 la tarjeta bien hecha no lleva chanchito y la mala sí: spec 6bq.5b 5)
  c01_matriz           320/390/440 × día/noche × es/en: Tu plata sin tarjeta del ahorro, subtítulo nuevo; Progreso con una tarjeta en su lugar, en orden; saldo grande una vez; nada fuera a 320
  c02_fila_tu_mes      la fila «Ahorro de emergencia» de «Tu mes» (una fila) lleva a Progreso con la tarjeta a la vista; 320/390/440 × día/noche × es/en
  c03_dos_filas        con un apartado a medias del mes: dos filas, y las dos llevan a Progreso con la tarjeta a la vista; 320/390/440 × es/en (día) y 390 noche
  c04_agregue_use      «Agregué» y «Usé» en Progreso abren sus hojas; guardar cambia el saldo de la tarjeta y vuelve a Progreso; Escape cierra y vuelve; 320/390/440 × (es día, en noche)
  c05_sin_basico       essentials 0: la frase y el botón en lugar de la barra; Tu plata sigue sin la tarjeta; saldo grande una vez; 320/390/440 × día/noche × es/en
  c06_diccionario      paridad ES/EN, sin sav_how, sav_lead nuevo en los dos idiomas (con control: el comparador ve una llave de más)
  c07_consola          sin errores de consola ni de página en todos los casos

Uso (desde pruebas/):
  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome MOTORES=chromium MOTOR=chromium
  APP=/ruta/a/app python v783test.py        (APP puede ser la carpeta o su index.html; también APP_DIR; sin nada: ../app)
Chromium sin service worker, reloj fijo (28 oct 2026, 10:00 en Costa Rica), con toque, «reducir movimiento». No comprobado en iPhone (Safari) ni en WebKit.
"""
import asyncio, functools, hashlib, http.server, json, os, sys, threading

from playwright.async_api import async_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
_app = os.environ.get('APP') or os.environ.get('APP_DIR') or os.path.join(AQUI, '..', 'app')
APP_DIR = os.path.abspath(os.path.dirname(_app) if _app.endswith('.html') else _app)
CHROME = os.environ.get('CHROME') or next((p for p in ('/opt/pw-browsers/chromium-1243/chrome-linux64/chrome', '/opt/pw-browsers/chromium') if os.path.exists(p)), None)
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]
RELOJ = '2026-10-28T10:00:00-06:00'
URL = ''
TAM = {320: 568, 390: 844, 440: 956}
ANCHOS = (320, 390, 440)
TEMAS = ('light', 'dark')
IDIOMAS = ('es', 'en')
GRANDE = 26  # px: desde aquí un monto es «grande»

# textos del spec 6z.1 (escritos aquí, no sacados de la app)
LEAD_NUEVO = {'es': 'Lo que te queda este mes.', 'en': 'What you have left this month.'}
LEAD_VIEJO = {'es': 'Lo que te queda y tu ahorro.', 'en': 'What you have left and your savings.'}
COMO_VA = {'es': 'Cómo va tu ahorro', 'en': 'How your savings are going'}

# estado de dos filas (6t.1): +₡20,000 apartados hoy, con ₡60,000 al mes en el ejemplo base
DOS_FILAS = "S.fund.balance=S.fund.balance+20000;S.fund.log=[...(S.fund.log||[]),{id:'pt_medias',date:'2026-10-28',amount:20000}];"


class _Callado(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def servir():
    h = functools.partial(_Callado, directory=APP_DIR)
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), h)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f'http://127.0.0.1:{srv.server_address[1]}/'


def norm(s):
    return ' '.join(str(s or '').replace(' ', ' ').replace(' ', ' ').split())


# ---------------------------------------------------------------------------------------------- JS
H = r"""
const N=s=>String(s==null?'':s).replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
const L=s=>N(s).toLowerCase();
const R2=r=>[r.left,r.top,r.right,r.bottom].map(x=>Math.round(x*10)/10);
const vis=e=>{if(!e||!e.getClientRects||!e.getClientRects().length)return false;const q=getComputedStyle(e);return q.display!=='none'&&q.visibility!=='hidden'&&+q.opacity>0};
const view=document.getElementById('view');
const CW=()=>document.documentElement.clientWidth;
const leaves=(root,pred)=>[...root.querySelectorAll('*')].filter(e=>vis(e)&&pred(e)&&![...e.children].some(c=>vis(c)&&pred(c)));
const own=e=>N([...e.childNodes].filter(n=>n.nodeType===3).map(n=>n.textContent).join(' '));
const eqT=(root,s)=>{const a=leaves(root,e=>L(e.textContent)===L(s));const b=[...root.querySelectorAll('*')].filter(e=>vis(e)&&L(own(e))===L(s)&&!a.some(x=>x===e||e.contains(x)||x.contains(e)));return a.concat(b).sort((x,y)=>x.compareDocumentPosition(y)&4?-1:1)};  /* el texto entero del elemento, o su texto propio (un rótulo con <small> adentro) */
const incT=(root,s)=>leaves(root,e=>L(e.textContent).includes(L(s)));
const tocable=e=>e&&e.closest('button,[role=button],a,[data-action]');
// K233 (spec 6v8.1 fila 1, «Corredor»: la pestaña es franja + hoja; el orden y las tarjetas viven dentro de `.cr-hoja`): el hijo de primer nivel es el de la hoja si está ahí
const topKid=e=>{let x=e;while(x&&x.parentElement!==view&&!(x.parentElement&&x.parentElement.classList.contains('cr-hoja')))x=x.parentElement;return x};
const recorte=e=>{const r=e.getBoundingClientRect();let l=r.left,rt=r.right;for(let x=e.parentElement;x&&x!==document.documentElement;x=x.parentElement){const ov=getComputedStyle(x).overflowX;if(ov!=='visible'){const b=x.getBoundingClientRect();l=Math.max(l,b.left);rt=Math.min(rt,b.right)}}return {l,r:rt}};  /* lo que un ancestro recorta (overflow) no se ve: no cuenta */
const fuera=root=>[root,...root.querySelectorAll('*')].filter(e=>{if(!vis(e))return false;const r=e.getBoundingClientRect();if(!(r.width>.5&&r.height>.5))return false;const c=recorte(e);return c.r-c.l>.5&&(c.l<-.5||c.r>CW()+.5)}).slice(0,6).map(e=>({tag:e.tagName,cls:String(e.className).slice(0,30),txt:N(e.textContent).slice(0,24),r:R2(e.getBoundingClientRect())}));
const piggyHoy=()=>{const d=document.createElement('div');d.innerHTML=art('piggy');const i=d.querySelector('img');return i?i.getAttribute('src'):null};
const piggyTodos=()=>{const o=[];try{if(typeof WEBP!=='undefined'&&WEBP.piggy){o.push(WEBP.piggy.day,WEBP.piggy.night)}}catch(e){}const h=piggyHoy();if(h)o.push(h);return o.filter(Boolean)};
const esPiggy=(i,lista)=>i.tagName==='IMG'&&lista.includes(i.getAttribute('src'));
const tarjetaAhorro=(l)=>{const labs=eqT(view,l.eb_fund);const tms=eqT(view,l.mn_month).map(topKid);const ks=[];labs.forEach(x=>{const k=topKid(x);if(k&&!tms.includes(k)&&!ks.includes(k))ks.push(k)});return ks};
const enVista=(e,card)=>{if(!e)return false;const r=e.getBoundingClientRect();if(r.height<1)return false;const x=Math.min(Math.max(r.left+r.width/2,1),CW()-1),y=r.top+r.height/2;if(y<0||y>innerHeight)return false;const h=document.elementFromPoint(x,y);return !!h&&card.contains(h)};
"""

MONTAR = """(cfg)=>{
  loadDemo('base');
  S.lang=cfg.lang;S.theme=cfg.theme;S.onboarded=true;S.toured=true;S.nameAsked=true;S.planDone=true;
  S.tips={today:1,debts:1,money:1,savings:1,progress:1};
  if(cfg.js)eval(cfg.js);
  save();try{applyTheme()}catch(e){}
  try{if(typeof sheetOpen==='function'&&sheetOpen())closeSheet(true)}catch(e){}
  tab=cfg.tab||'progress';render();window.scrollTo(0,0);return true}"""

DATOS = "()=>{" + H + r"""
  const f=S.fund.balance,e=S.essentials;let sn=null,fm=null;try{sn=e>0?savNext():null}catch(x){}try{fm=fundMoves()}catch(x){}
  const parse=s=>{const m=String(s).match(/[\d.]+/g)||[];return m.slice(0,3).map(Number)};
  return {f,e,saldo:money(f),meses:(f>0&&e>0)?t('sav_months',{months:monthsText(f/e)}):(f>0?'':t('sav_hero_zero')),
    sig:e>0?t(sn&&sn.done?'goal_done':'sav_next_eb'):null,hay_ent:!!(fm||f>0),lang:S.lang,oscuro:isDark(),tab,W:CW(),H:innerHeight,
    fondo:parse(getComputedStyle(document.body).backgroundColor),hay_piggy:!!piggyHoy(),
    l:{eb_fund:t('eb_fund'),mn_o_fund:t('mn_o_fund'),mn_month:t('mn_month'),add:t('sav_add'),use:t('sav_use'),m1:t('one_month'),m2:t('n_months',{n:2}),m3:t('n_months',{n:3}),
       ent:t('fl_open'),need_ess:t('sav_need_ess'),add_ess:t('until_add_ess'),sh_add:t('sh_fund_add'),sh_use:t('sh_fund_use'),save:t('save'),lead:t('sav_lead'),
       done:t('mn_o_fund_done'),to:t('mn_o_fund_to'),tab_savings:t('tab_savings'),lista:t('tl_t'),logros:t('ach_row')}}}"""

# lee una tarjeta del ahorro (la de la app o una hecha aquí): rects, tamaño del saldo y orden en el documento
LEER_TARJETA = r"""
const leerTarjeta=(card,a)=>{const l=a.l,all=[...card.querySelectorAll('*')],ix=e=>e?all.indexOf(e):-1;
  const cr=card.getBoundingClientRect(),o={id:card.id||'',rect:R2(cr)};
  const it=e=>e?{r:R2(e.getBoundingClientRect()),i:ix(e)}:null;
  const pg=[...card.querySelectorAll('img')].filter(i=>vis(i)&&esPiggy(i,[piggyHoy()]));
  const pgAny=[...card.querySelectorAll('img')].filter(i=>vis(i)&&esPiggy(i,piggyTodos()));
  o.piggy_n=pg.length;o.piggy_otro_tema=pgAny.length-pg.length;o.piggy=it(pg[0]);
  o.rotulo=it(eqT(card,l.eb_fund)[0]);o.n_rotulos=eqT(card,l.eb_fund).length;
  const sl=eqT(card,a.saldo);o.saldo=it(sl[0]);o.saldo_fs=sl[0]?parseFloat(getComputedStyle(sl[0]).fontSize):null;
  o.meses=a.meses?it(incT(card,a.meses)[0]):null;
  o.marcas=[l.m1,l.m2,l.m3].map(m=>it(eqT(card,m)[0]));
  const bars=[...card.querySelectorAll('*')].filter(e=>{if(!vis(e)||N(e.textContent))return false;const r=e.getBoundingClientRect();const c=String(e.getAttribute('class')||'');
    return r.width>=cr.width*.5&&r.height>=3&&r.height<=30&&(/bar/.test(c)||e.getAttribute('role')==='progressbar')});
  o.bar=it(bars[0]);
  const btn=s=>{const x=eqT(card,s)[0];return x?(tocable(x)&&card.contains(tocable(x))?tocable(x):x):null};
  o.add=it(btn(l.add));o.use=it(btn(l.use));o.add_tocable=!!tocable(eqT(card,l.add)[0]);o.use_tocable=!!tocable(eqT(card,l.use)[0]);
  o.sig=a.sig?it(btn(a.sig)):null;o.ent=it(btn(l.ent));
  o.need=it(incT(card,l.need_ess)[0]);const ae=eqT(card,l.add_ess)[0];o.addess=it(ae?(tocable(ae)||ae):null);o.addess_tocable=!!tocable(ae);
  o.fuera=fuera(card);o.texto=N(card.textContent).slice(0,240);o.malo=/undefined|NaN|Invalid|\[object/.test(N(card.textContent));
  return o};
"""

PROGRESO = "(a)=>{" + H + LEER_TARJETA + r"""
  // K233 (6v8.1 fila 1): las tarjetas de Progreso son hijas de `.cr-hoja`, no de #view (en #view solo están la franja y la hoja)
  const hoja=view.querySelector(':scope>.cr-hoja');const l=a.l,kids=[...(hoja||view).children],o={tab};
  const idx=s=>kids.findIndex(k=>eqT(k,s).length>0);
  const cards=tarjetaAhorro(l);o.n_tarjetas=cards.length;
  o.i_lista=idx(l.lista);o.i_logros=kids.findIndex(k=>leaves(k,e=>L(e.textContent).startsWith(L(l.logros))).length>0);
  o.i_card=cards[0]?kids.indexOf(cards[0]):-1;
  o.n_piggy_vista=[...view.querySelectorAll('img')].filter(i=>vis(i)&&esPiggy(i,piggyTodos())).length;
  o.card=cards[0]?leerTarjeta(cards[0],a):null;
  o.doc_sw=document.documentElement.scrollWidth;o.W=CW();
  return o}"""

TU_PLATA = "(a)=>{" + H + r"""
  const l=a.l,o={tab};const cuenta=()=>{const tms=eqT(view,l.mn_month).map(topKid);const fuera_tm=e=>!tms.some(k=>k&&k.contains(e));
    return {rotulo:eqT(view,l.eb_fund).filter(fuera_tm).length,saldo:incT(view,a.saldo).length,meses:a.meses?incT(view,a.meses).length:0,
      add:eqT(view,l.add).length,use:eqT(view,l.use).length,como:incT(view,a.como).length,
      piggy:[...view.querySelectorAll('img')].filter(i=>vis(i)&&esPiggy(i,piggyTodos())).length,
      marcas:[l.m1,l.m2,l.m3].reduce((s,m)=>s+eqT(view,m).length,0),sig:a.sig?eqT(view,a.sig).length:0,ent:eqT(view,l.ent).length}};
  o.c=cuenta();
  o.h1=eqT(view,l.tab_savings).length>0;o.tu_mes=eqT(view,l.mn_month).length>0;
  o.lead_nuevo=eqT(view,a.lead_nuevo).length;o.lead_viejo=incT(view,a.lead_viejo).length;
  const h1=[...view.querySelectorAll('h1')].filter(vis)[0];
  if(h1){let x=h1.nextElementSibling;while(x&&!vis(x))x=x.nextElementSibling;o.bajo_h1=x?N(x.textContent):null}
  o.fila_fondo=eqT(view,l.mn_o_fund).filter(e=>eqT(view,l.mn_month).map(topKid).some(k=>k&&k.contains(e))).length;
  // sondas (control): una tarjeta del ahorro puesta a propósito suma 1 en cada detector
  const p=document.createElement('section');p.id='pt-sonda';p.className='card';
  p.innerHTML=art('piggy')+'<div>'+l.eb_fund+'</div><div style="font-size:34px">'+a.saldo+'</div><p>'+(a.meses||'x')+'</p><span>'+l.m1+'</span><button>'+l.add+'</button><button>'+l.use+'</button><span>'+a.como+'</span><span>'+(a.sig||'x')+'</span><span>'+l.ent+'</span>';
  view.appendChild(p);const c2=cuenta();p.remove();
  o.sonda={};for(const k in o.c)o.sonda[k]=c2[k]-o.c[k];
  o.doc_sw=document.documentElement.scrollWidth;o.W=CW();o.fuera=fuera(view);
  return o}"""

# saldo grande: en la pestaña que está dibujada, fuera de #sheet
GRANDES = "(a)=>{" + H + r"""
  const big=leaves(view,e=>N(e.textContent).includes(a.saldo));
  const r=big.map(e=>({fs:parseFloat(getComputedStyle(e).fontSize),txt:N(e.textContent).slice(0,30),cls:String(e.className).slice(0,20)}));
  let sonda=null;if(a.sonda){const p=document.createElement('div');p.id='pt-sonda-big';p.style.fontSize='34px';p.textContent=a.saldo;view.appendChild(p);
    sonda=leaves(view,e=>N(e.textContent).includes(a.saldo)).filter(e=>parseFloat(getComputedStyle(e).fontSize)>=a.grande).length-r.filter(x=>x.fs>=a.grande).length;p.remove()}
  return {tab,todos:r,grandes:r.filter(x=>x.fs>=a.grande).length,sonda,doc_sw:document.documentElement.scrollWidth,W:CW(),fuera:fuera(view)}}"""

MARCAR = "(a)=>{" + H + r"""
  document.querySelectorAll('[data-pt-tocar]').forEach(e=>e.removeAttribute('data-pt-tocar'));
  let root=view,c=null;
  if(a.donde==='tu_mes'){const k=eqT(view,a.l.mn_month).map(topKid)[0];if(!k)return {ok:false};root=k}
  else if(a.donde==='tarjeta'){c=tarjetaAhorro(a.l)[0];if(!c)return {ok:false};root=c}
  else if(a.donde==='hoja'){root=document.getElementById('sheet');if(!root)return {ok:false}}
  const m=(a.eq?eqT:incT)(root,a.txt);const x=m[a.i||0];if(!x)return {ok:false,n:m.length};
  const b=tocable(x)||x;b.scrollIntoView({block:'center'});b.setAttribute('data-pt-tocar','1');return {ok:true,n:m.length,txt:N(b.textContent).slice(0,80)}}"""

FILAS_TU_MES = "(a)=>{" + H + r"""
  const k=eqT(view,a.l.mn_month).map(topKid)[0];if(!k)return {hay_tu_mes:false,filas:[]};
  const fs=eqT(k,a.l.mn_o_fund).map(e=>tocable(e)||e);
  return {hay_tu_mes:true,filas:fs.map(b=>({txt:N(b.textContent),tocable:!!tocable(b),scroll:b.getAttribute('data-scroll'),tabd:b.getAttribute('data-tab')}))}}"""

VISTA = "(a)=>{" + H + r"""
  const c=tarjetaAhorro(a.l)[0],sh=document.getElementById('sheet');const o={tab,hoja:!!sh&&sh.classList.contains('open'),hay:!!c,scrollY:Math.round(scrollY)};
  if(c){const r=eqT(c,a.l.eb_fund)[0],s=eqT(c,a.saldo)[0];o.rotulo_a_la_vista=enVista(r,c);o.saldo_a_la_vista=enVista(s,c);o.rect=R2(c.getBoundingClientRect());o.saldo_txt=s?N(s.textContent):null;
    o.saldos_en_tarjeta=leaves(c,e=>/[\d]/.test(e.textContent)&&parseFloat(getComputedStyle(e).fontSize)>=a.grande).map(e=>N(e.textContent))}
  return o}"""

HOJA = "()=>{" + H + r"""const sh=document.getElementById('sheet');const open=!!sh&&sh.classList.contains('open');
  const ins=sh?[...sh.querySelectorAll('input')].filter(vis):[];document.querySelectorAll('[data-pt-campo]').forEach(e=>e.removeAttribute('data-pt-campo'));if(open&&ins[0])ins[0].setAttribute('data-pt-campo','1');
  return {open,h3:N(((sh&&sh.querySelector('h3'))||{textContent:''}).textContent),n_campos:ins.length,f:S.fund.balance,tab}}"""


# ---------------------------------------------------------------------------------------------- juicio de una tarjeta
def _antes(a, b, tol=2):
    """a va antes que b: arriba, o en la misma fila a la izquierda."""
    if not a or not b:
        return False
    ra, rb = a['r'], b['r']
    if ra[3] <= rb[1] + tol:
        return True
    return abs(ra[1] - rb[1]) < 12 and ra[2] <= rb[0] + tol


def _union(items):
    xs = [x for x in items if x]
    if not xs:
        return None
    return {'r': [min(x['r'][0] for x in xs), min(x['r'][1] for x in xs), max(x['r'][2] for x in xs), max(x['r'][3] for x in xs)],
            'i': min(x['i'] for x in xs)}


def juzgar(M, X, k, sin_basico=False):
    """Comprobaciones de la tarjeta del ahorro (6z.1 y 6z.2) sobre lo que leyó leerTarjeta."""
    G = {}
    c = M
    if not c:
        G[f'ok_{k}_hay_tarjeta'] = False
        return G
    cw = c['rect'][2] - c['rect'][0]
    cx = (c['rect'][0] + c['rect'][2]) / 2
    # v7.114 · spec 6bq.5b 5 (M5-2): Progreso sin dibujos. Antes (6z.2): ok_*_chanchito_del_tema y ok_*_chanchito_arriba_a_la_derecha
    G[f'ok_{k}_sin_chanchito'] = c['piggy_n'] == 0 and c['piggy_otro_tema'] == 0 and c['piggy'] is None
    G[f'ok_{k}_un_rotulo'] = c['n_rotulos'] == 1
    G[f'ok_{k}_saldo_grande'] = c['saldo'] is not None and (c['saldo_fs'] or 0) >= GRANDE
    if X['meses']:
        G[f'ok_{k}_linea_de_meses'] = c['meses'] is not None
    G[f'ok_{k}_agregue_y_use_tocables'] = c['add_tocable'] and c['use_tocable']
    if X['hay_ent']:
        G[f'ok_{k}_entradas_y_salidas'] = c['ent'] is not None
    if not sin_basico:
        marcas = _union(c['marcas'])
        G[f'ok_{k}_barra_con_marcas'] = c['bar'] is not None and all(c['marcas'])
        G[f'ok_{k}_siguiente_paso'] = c['sig'] is not None
        G[f'ok_{k}_sin_frase_de_lo_basico'] = c['need'] is None
        seq = [('rotulo', c['rotulo']), ('saldo', c['saldo'])] + ([('meses', c['meses'])] if X['meses'] else []) + \
              [('barra', c['bar']), ('marcas', marcas), ('agregue', c['add']), ('use', c['use']), ('siguiente', c['sig']), ('entradas', c['ent'])]
    else:
        G[f'ok_{k}_sin_basico_frase_y_boton'] = c['need'] is not None and c['addess'] is not None and c['addess_tocable']
        G[f'ok_{k}_sin_basico_sin_barra_ni_marcas'] = c['bar'] is None and not any(c['marcas'])
        seq = [('rotulo', c['rotulo']), ('saldo', c['saldo']), ('frase', c['need']), ('boton', c['addess']), ('agregue', c['add']), ('use', c['use'])] + \
              ([('entradas', c['ent'])] if X['hay_ent'] else [])
    # la barra y sus marcas: la barra arriba de (o junto a) las marcas
    pares = list(zip(seq, seq[1:]))
    malos = [f'{a[0]}>{b[0]}' for a, b in pares if not (_antes(a[1], b[1]) or (a[0] == 'barra' and b[0] == 'marcas' and a[1] and b[1] and a[1]['r'][1] <= b[1]['r'][1] + 2))]
    G[f'ok_{k}_en_orden_en_pantalla'] = not malos
    dom = seq   # v7.114 · spec 6bq.5b 5: sin chanchito, el orden del documento empieza en el rótulo
    malos_dom = [f'{a[0]}>{b[0]}' for a, b in zip(dom, dom[1:]) if not (a[1] and b[1] and a[1]['i'] < b[1]['i'])]
    G[f'ok_{k}_en_orden_en_el_documento'] = not malos_dom
    G[f'ok_{k}_nada_fuera_de_la_tarjeta'] = not c['fuera']
    G[f'ok_{k}_sin_undefined_ni_nan'] = not c['malo']
    G['_malos'] = {'pantalla': malos, 'documento': malos_dom, 'saldo_fs': c['saldo_fs'], 'ancho': cw}
    return G


def limpiar(G):
    info = G.pop('_malos', None)
    return G, info


# ---------------------------------------------------------------------------------------------- ayudas
def solo_si(nombre):
    return not SOLO or any(nombre == s or nombre.split('_')[0] == s for s in SOLO)


async def nueva(b, W=390):
    ctx = await b.new_context(viewport={'width': W, 'height': TAM.get(W, 900)}, device_scale_factor=2, is_mobile=True, has_touch=True,
                              locale='es-CR', timezone_id='America/Costa_Rica', service_workers='block', reduced_motion='reduce')
    # K233 · spec 6v8.85 punto 6 (capa 99f): con los logros fuera de la beta no sale «Tus logros»; esta prueba mide su lugar, así que los prende
    await ctx.add_init_script('window.__v8Logros = true;')
    ctx.set_default_timeout(8000); ctx.set_default_navigation_timeout(60000)
    pg = await ctx.new_page()
    errs = []
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)[:300]))
    pg.on('console', lambda m: errs.append('console: ' + m.text[:300]) if m.type == 'error' and not m.location.get('url', '').endswith('/favicon.ico') else None)
    await pg.clock.set_fixed_time(RELOJ)
    await pg.goto(URL + 'index.html')
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await pg.wait_for_timeout(400)
    return ctx, pg, errs


async def montar(pg, lang='es', theme='light', js='', tab='progress', espera=450):
    await pg.evaluate(MONTAR, {'lang': lang, 'theme': theme, 'js': js, 'tab': tab})
    await pg.wait_for_timeout(espera)


async def ir(pg, tab_, espera=350):
    await pg.evaluate("(t)=>{tab=t;render();window.scrollTo(0,0);return true}", tab_)
    await pg.wait_for_timeout(espera)


def control_estado(X, W, lang, tema, tab_=None):
    """El estado es el que dice el caso: ancho, idioma, tema (por el fondo y por isDark), pestaña, datos del ahorro."""
    lum = sum(X['fondo'][:3]) / 3 if X['fondo'] else -1
    ok = X['W'] == W and X['lang'] == lang and X['oscuro'] == (tema == 'dark') and ((lum < 90) if tema == 'dark' else (lum > 200)) and X['hay_piggy']
    if tab_:
        ok = ok and X['tab'] == tab_
    return ok


async def tocar(pg, X, txt, donde='view', eq=True, i=0, espera=900):
    m = await pg.evaluate(MARCAR, {'l': X['l'], 'txt': txt, 'donde': donde, 'eq': eq, 'i': i})
    if not m.get('ok'):
        return m
    await pg.click('[data-pt-tocar="1"]')
    await pg.wait_for_timeout(espera)
    return m


async def saldo_grande_en_las_cuatro(pg, X, sonda_en='debts'):
    """Cuenta el saldo grande (≥ 26 px) en Hoy, Deudas, Tu plata y Progreso. Devuelve {tab: n}, la sonda y lo de 320."""
    out, todos, fuera_ = {}, {}, {}
    sonda = None
    for tb in ('today', 'debts', 'savings', 'progress'):
        await ir(pg, tb)
        r = await pg.evaluate(GRANDES, {'saldo': X['saldo'], 'grande': GRANDE, 'sonda': tb == sonda_en})
        out[tb] = r['grandes']
        todos[tb] = r['todos']
        fuera_[tb] = {'sw': r['doc_sw'], 'W': r['W'], 'fuera': r['fuera'], 'tab': r['tab']}
        if r['sonda'] is not None:
            sonda = r['sonda']
    return out, todos, sonda, fuera_


def caso(nombre, oks, medido, errs=()):
    r = {'caso': nombre}
    r.update(oks)
    r['errores'] = list(errs)
    r['medido'] = medido
    return r


# ---------------------------------------------------------------------------------------------- c00: el lector
TARJETA_HECHA = "(a)=>{" + H + LEER_TARJETA + r"""
  const l=a.l,c=document.createElement('section');c.id='pt-sint';c.style.cssText='position:relative;margin:12px;padding:16px;background:#fff;color:#222;font:16px sans-serif';
  const pig=`<span style="position:absolute;${a.mal?'left':'right'}:12px;top:12px;width:56px;height:56px;display:block">${art('piggy').replace('<img','<img style="width:56px;height:56px"')}</span>`;
  const bA=`<button style="font:16px sans-serif">${l.add}</button>`,bU=`<button style="font:16px sans-serif">${l.use}</button>`;
  c.innerHTML=(a.mal?pig:'')+`<div>${l.eb_fund}</div><div style="font-size:${a.mal?16:34}px">${a.saldo}</div><p>${a.meses}</p>`+
    (a.sinb?`<p>${l.need_ess}</p><button>${l.add_ess}</button>`:`<div class="bar" style="height:12px;width:100%;background:#ccc"></div><div style="display:flex;justify-content:space-between"><span>${l.m1}</span><span>${l.m2}</span><span>${l.m3}</span></div>`)+
    `<div style="display:flex;gap:8px">${a.mal?bU+bA:bA+bU}</div><div style="display:flex;gap:8px">${a.sinb?'':`<button>${a.sig}</button>`}<button>${l.ent}</button></div>`;
  view.appendChild(c);const o=leerTarjeta(c,a);c.remove();return o}"""


async def c00_control_lector(b):
    ctx, pg, errs = await nueva(b, 390)
    G, med = {}, {}
    try:
        for tema in TEMAS:
            await montar(pg, 'es', tema, tab='progress')
            X = await pg.evaluate(DATOS)
            G[f'ok_control_estado_{tema}'] = control_estado(X, 390, 'es', tema, 'progress')
            a = {'l': X['l'], 'saldo': X['saldo'], 'meses': X['meses'], 'sig': X['sig']}
            bien = await pg.evaluate(TARJETA_HECHA, dict(a, mal=False, sinb=False))
            J, info = limpiar(juzgar(bien, X, 'x'))
            G[f'ok_control_tarjeta_hecha_pasa_{tema}'] = all(J.values())
            med[f'bien_{tema}'] = {'falla': [k for k, v in J.items() if not v], 'info': info}
            mal = await pg.evaluate(TARJETA_HECHA, dict(a, mal=True, sinb=False))
            J2, info2 = limpiar(juzgar(mal, X, 'x'))
            falla2 = sorted(k for k, v in J2.items() if not v)
            esperado = sorted(['ok_x_sin_chanchito', 'ok_x_saldo_grande', 'ok_x_en_orden_en_pantalla', 'ok_x_en_orden_en_el_documento'])
            G[f'ok_control_tarjeta_mala_falla_justo_en_eso_{tema}'] = falla2 == esperado
            med[f'mal_{tema}'] = {'falla': falla2, 'info': info2}
            sb = await pg.evaluate(TARJETA_HECHA, dict(a, mal=False, sinb=True))
            X0 = dict(X, meses=X['meses'], hay_ent=True)
            J3, _ = limpiar(juzgar(sb, X0, 'x', sin_basico=True))
            G[f'ok_control_tarjeta_sin_basico_pasa_{tema}'] = all(J3.values())
            J4, _ = limpiar(juzgar(bien, X0, 'x', sin_basico=True))
            G[f'ok_control_tarjeta_con_barra_no_pasa_como_sin_basico_{tema}'] = not J4.get('ok_x_sin_basico_frase_y_boton') and not J4.get('ok_x_sin_basico_sin_barra_ni_marcas')
            med[f'sin_basico_{tema}'] = [k for k, v in J3.items() if not v]
        # el detector de desborde ve una sonda ancha a 320
        ctx2, pg2, e2 = await nueva(b, 320)
        errs += e2
        try:
            await montar(pg2, 'es', 'light', tab='savings')
            r = await pg2.evaluate("()=>{" + H + r"""const a=document.createElement('div');a.style.cssText='width:900px;height:6px';view.appendChild(a);const n=fuera(view).length;a.remove();return {n,w:CW(),iw:innerWidth}}""")
            G['ok_control_detector_de_desborde_320'] = r['n'] >= 1 and r['w'] == 320
            med['desborde'] = r
        finally:
            await ctx2.close()
    finally:
        await ctx.close()
    return caso('c00_control_lector', G, med, errs)


# ---------------------------------------------------------------------------------------------- c01: matriz
async def revisar_tu_plata(pg, X, lang, k, W):
    G = {}
    V = await pg.evaluate(TU_PLATA, {'l': X['l'], 'saldo': X['saldo'], 'meses': X['meses'], 'sig': X['sig'], 'como': COMO_VA[lang],
                                     'lead_nuevo': LEAD_NUEVO[lang], 'lead_viejo': LEAD_VIEJO[lang]})
    c = V['c']
    G[f'ok_control_{k}_tu_plata_dibujada'] = V['tab'] == 'savings' and V['h1'] and V['tu_mes'] and V['fila_fondo'] >= 1
    G[f'ok_control_{k}_detectores_ven_la_sonda'] = all(v == (1 if (kk not in ('meses', 'sig') or X[kk]) else 0) for kk, v in V['sonda'].items())
    G[f'ok_{k}_tu_plata_sin_tarjeta_del_ahorro'] = c['rotulo'] == 0 and c['piggy'] == 0 and c['meses'] == 0 and c['marcas'] == 0 and c['sig'] == 0 and c['ent'] == 0
    G[f'ok_{k}_tu_plata_sin_saldo_del_ahorro'] = c['saldo'] == 0
    G[f'ok_{k}_tu_plata_sin_agregue_ni_use'] = c['add'] == 0 and c['use'] == 0
    G[f'ok_{k}_tu_plata_sin_como_va_tu_ahorro'] = c['como'] == 0
    G[f'ok_{k}_subtitulo_nuevo'] = V['lead_nuevo'] == 1 and V['lead_viejo'] == 0 and norm(V.get('bajo_h1')) == LEAD_NUEVO[lang]
    if W == 320:
        G[f'ok_{k}_tu_plata_nada_fuera_320'] = not V['fuera'] and V['doc_sw'] <= V['W'] + 1
    return G, {'cuentas': c, 'bajo_h1': V.get('bajo_h1'), 'fuera': V['fuera'], 'doc_sw': V['doc_sw']}


async def revisar_progreso(pg, X, k, W, sin_basico=False):
    G = {}
    P = await pg.evaluate(PROGRESO, {'l': X['l'], 'saldo': X['saldo'], 'meses': X['meses'], 'sig': X['sig']})
    G[f'ok_control_{k}_progreso_dibujado'] = P['tab'] == 'progress' and P['i_lista'] >= 0 and P['i_logros'] >= 0
    G[f'ok_{k}_progreso_una_sola_tarjeta'] = P['n_tarjetas'] == 1
    # K233 · spec 6v8.31 (fila 41, Wil 17 nov) y 6v8.85 punto 6: «Tus logros» sube arriba de todo (primera tarjeta de la hoja); el ahorro «sigue debajo de «Tu lista»» (6z.1 vía 6v8.31).
    # Antes (6z.1): Tu lista, el ahorro, Tus logros, uno detrás de otro. Ahora: Tus logros arriba, y el ahorro justo después de Tu lista.
    G[f'ok_{k}_progreso_logros_arriba_y_ahorro_debajo_de_tu_lista'] = P['i_card'] >= 0 and P['i_logros'] == 0 and P['i_logros'] < P['i_lista'] and P['i_card'] == P['i_lista'] + 1
    G[f'ok_{k}_progreso_id_fundProg'] = bool(P['card']) and P['card']['id'] == 'fundProg'
    G[f'ok_{k}_progreso_sin_chanchito'] = P['n_piggy_vista'] == 0   # v7.114 · spec 6bq.5b 5 (antes, 6z.2: uno solo)
    J, info = limpiar(juzgar(P['card'], X, k, sin_basico=sin_basico))
    G.update(J)
    if W == 320:
        G[f'ok_{k}_progreso_nada_fuera_320'] = P['doc_sw'] <= P['W'] + 1
    return G, {'orden': info, 'i': [P['i_lista'], P['i_card'], P['i_logros']], 'n_tarjetas': P['n_tarjetas'], 'texto': (P['card'] or {}).get('texto')}


async def una_combinacion(pg, W, lang, tema, js='', sin_basico=False, sonda=True):
    G, med = {}, {}
    k = f'{W}_{tema}_{lang}'
    await montar(pg, lang, tema, js=js, tab='savings')
    X = await pg.evaluate(DATOS)
    G[f'ok_control_{k}_estado'] = control_estado(X, W, lang, tema, 'savings') and X['f'] > 0 and ((X['e'] == 0) if sin_basico else (X['e'] > 0))
    g, m = await revisar_tu_plata(pg, X, lang, k, W)
    G.update(g); med['tu_plata'] = m
    await ir(pg, 'progress')
    g, m = await revisar_progreso(pg, X, k, W, sin_basico)
    G.update(g); med['progreso'] = m
    n, todos, s, fu = await saldo_grande_en_las_cuatro(pg, X)
    if sonda:
        G[f'ok_control_{k}_detector_de_saldo_grande'] = s == 1 and all(fu[t]['tab'] == t for t in fu)
    G[f'ok_{k}_saldo_grande_una_vez_en_las_cuatro'] = sum(n.values()) == 1 and n['progress'] == 1
    if W == 320:
        G[f'ok_{k}_nada_fuera_320_en_las_cuatro'] = all(not v['fuera'] and v['sw'] <= v['W'] + 1 for v in fu.values())
    med['saldo_grande'] = n
    med['saldo_en_hoy'] = todos['today']
    med['fuera'] = {t: v['fuera'] for t, v in fu.items() if v['fuera']}
    return G, med


async def c01_matriz(b):
    G, med, errs = {}, {}, []
    for W in ANCHOS:
        ctx, pg, e = await nueva(b, W)
        errs += e
        try:
            for tema in TEMAS:
                for lang in IDIOMAS:
                    g, m = await una_combinacion(pg, W, lang, tema)
                    G.update(g); med[f'{W}_{tema}_{lang}'] = m
        finally:
            await ctx.close()
    return caso('c01_matriz', G, med, errs)


# ---------------------------------------------------------------------------------------------- c02 y c03: la fila de «Tu mes»
async def tocar_filas(pg, W, lang, tema, js, n_esperadas, k):
    G, med = {}, {}
    await montar(pg, lang, tema, js=js, tab='savings')
    X = await pg.evaluate(DATOS)
    F = await pg.evaluate(FILAS_TU_MES, {'l': X['l']})
    G[f'ok_control_{k}_estado'] = control_estado(X, W, lang, tema, 'savings')
    textos = [norm(f['txt']) for f in F['filas']]
    if n_esperadas == 1:
        G[f'ok_control_{k}_una_fila'] = len(textos) == 1 and X['l']['to'] in textos[0]
    else:
        G[f'ok_control_{k}_dos_filas_apartado_y_por_apartar'] = len(textos) == 2 and X['l']['done'] in textos[0] and X['l']['to'] in textos[1]
    med['filas'] = F['filas']
    for i in range(len(textos)):
        await montar(pg, lang, tema, js=js, tab='savings')
        X = await pg.evaluate(DATOS)
        m = await tocar(pg, X, X['l']['mn_o_fund'], donde='tu_mes', eq=True, i=i)
        V = await pg.evaluate(VISTA, {'l': X['l'], 'saldo': X['saldo'], 'grande': GRANDE})
        G[f'ok_{k}_fila{i + 1}_lleva_a_progreso'] = bool(m.get('ok')) and V['tab'] == 'progress' and not V['hoja']
        G[f'ok_{k}_fila{i + 1}_tarjeta_a_la_vista'] = bool(m.get('ok')) and V['tab'] == 'progress' and V['hay'] and bool(V.get('rotulo_a_la_vista')) and bool(V.get('saldo_a_la_vista'))
        med[f'fila{i + 1}'] = {'tocada': m, 'despues': V}
    return G, med


async def c02_fila_tu_mes(b):
    G, med, errs = {}, {}, []
    for W in ANCHOS:
        ctx, pg, e = await nueva(b, W)
        errs += e
        try:
            if W == 320:
                # control: sin bajar, en Progreso la tarjeta no está a la vista (a 320 hay que desplazarse para verla)
                await montar(pg, 'es', 'light', tab='progress')
                X = await pg.evaluate(DATOS)
                V = await pg.evaluate(VISTA, {'l': X['l'], 'saldo': X['saldo'], 'grande': GRANDE})
                G['ok_control_320_sin_bajar_la_tarjeta_no_se_ve'] = V['hay'] and V['scrollY'] == 0 and not V['saldo_a_la_vista']
                med['control_320'] = V
            for tema in TEMAS:
                for lang in IDIOMAS:
                    k = f'{W}_{tema}_{lang}'
                    g, m = await tocar_filas(pg, W, lang, tema, '', 1, k)
                    G.update(g); med[k] = m
        finally:
            await ctx.close()
    return caso('c02_fila_tu_mes', G, med, errs)


async def c03_dos_filas(b):
    G, med, errs = {}, {}, []
    for W in ANCHOS:
        ctx, pg, e = await nueva(b, W)
        errs += e
        try:
            combos = [('light', 'es'), ('light', 'en')] + ([('dark', 'es'), ('dark', 'en')] if W == 390 else [])
            for tema, lang in combos:
                k = f'{W}_{tema}_{lang}'
                g, m = await tocar_filas(pg, W, lang, tema, DOS_FILAS, 2, k)
                G.update(g); med[k] = m
        finally:
            await ctx.close()
    return caso('c03_dos_filas', G, med, errs)


# ---------------------------------------------------------------------------------------------- c04: Agregué y Usé
async def hoja_y_guardar(pg, X, cual, monto, k, G, med):
    lab = X['l']['add'] if cual == 'add' else X['l']['use']
    tit = X['l']['sh_add'] if cual == 'add' else X['l']['sh_use']
    f0 = X['f']
    m = await tocar(pg, X, lab, donde='tarjeta', eq=True, espera=750)
    h = await pg.evaluate(HOJA)
    G[f'ok_{k}_{cual}_abre_su_hoja'] = bool(m.get('ok')) and h['open'] and norm(h['h3']) == norm(tit) and h['n_campos'] >= 1
    if not (m.get('ok') and h['open'] and h['n_campos']):
        G[f'ok_{k}_{cual}_guardar_cambia_el_saldo'] = False
        G[f'ok_{k}_{cual}_vuelve_a_progreso'] = False
        med[cual] = {'tocada': m, 'hoja': h}
        return f0
    await pg.fill('[data-pt-campo="1"]', str(monto))
    ok_s = await pg.evaluate(MARCAR, {'l': X['l'], 'txt': X['l']['save'], 'donde': 'hoja', 'eq': True, 'i': 0})
    if ok_s.get('ok'):
        await pg.click('[data-pt-tocar="1"]')
    await pg.wait_for_timeout(1000)
    f1 = await pg.evaluate("()=>S.fund.balance")
    esperado = f0 + monto if cual == 'add' else f0 - monto
    saldo1 = await pg.evaluate("(n)=>money(n)", f1)
    V = await pg.evaluate(VISTA, {'l': X['l'], 'saldo': saldo1, 'grande': GRANDE})
    G[f'ok_control_{k}_{cual}_se_guardo'] = bool(ok_s.get('ok')) and abs(f1 - esperado) < .01
    G[f'ok_{k}_{cual}_guardar_cambia_el_saldo'] = abs(f1 - esperado) < .01 and V['hay'] and V.get('saldo_txt') == saldo1 and X['saldo'] not in (V.get('saldos_en_tarjeta') or [])
    G[f'ok_{k}_{cual}_vuelve_a_progreso'] = V['tab'] == 'progress' and not V['hoja'] and V['hay']
    med[cual] = {'hoja': h['h3'], 'f0': f0, 'f1': f1, 'despues': V}
    return f1


async def c04_agregue_use(b):
    G, med, errs = {}, {}, []
    for W in ANCHOS:
        ctx, pg, e = await nueva(b, W)
        errs += e
        try:
            for tema, lang in (('light', 'es'), ('dark', 'en')):
                k = f'{W}_{tema}_{lang}'
                mm = {}
                await montar(pg, lang, tema, tab='progress')
                X = await pg.evaluate(DATOS)
                G[f'ok_control_{k}_estado'] = control_estado(X, W, lang, tema, 'progress')
                V0 = await pg.evaluate(VISTA, {'l': X['l'], 'saldo': X['saldo'], 'grande': GRANDE})
                G[f'ok_control_{k}_saldo_de_antes_en_la_tarjeta'] = V0['hay'] and V0.get('saldo_txt') == X['saldo']
                f1 = await hoja_y_guardar(pg, X, 'add', 25000, k, G, mm)
                X = await pg.evaluate(DATOS)
                await hoja_y_guardar(pg, X, 'use', 5000, k, G, mm)
                # Escape cierra la hoja sin guardar y se queda en Progreso
                X = await pg.evaluate(DATOS)
                m = await tocar(pg, X, X['l']['add'], donde='tarjeta', eq=True, espera=750)
                h = await pg.evaluate(HOJA)
                await pg.keyboard.press('Escape')
                await pg.wait_for_timeout(700)
                V = await pg.evaluate(VISTA, {'l': X['l'], 'saldo': X['saldo'], 'grande': GRANDE})
                f2 = await pg.evaluate("()=>S.fund.balance")
                G[f'ok_{k}_cerrar_sin_guardar_vuelve_a_progreso'] = bool(m.get('ok')) and h['open'] and V['tab'] == 'progress' and not V['hoja'] and V['hay'] and abs(f2 - X['f']) < .01
                mm['escape'] = {'hoja_abierta': h['open'], 'despues': V}
                med[k] = mm
        finally:
            await ctx.close()
    return caso('c04_agregue_use', G, med, errs)


# ---------------------------------------------------------------------------------------------- c05: sin lo básico
async def c05_sin_basico(b):
    G, med, errs = {}, {}, []
    for W in ANCHOS:
        ctx, pg, e = await nueva(b, W)
        errs += e
        try:
            for tema in TEMAS:
                for lang in IDIOMAS:
                    g, m = await una_combinacion(pg, W, lang, tema, js='S.essentials=0;', sin_basico=True, sonda=False)
                    G.update(g); med[f'{W}_{tema}_{lang}'] = m
        finally:
            await ctx.close()
    return caso('c05_sin_basico', G, med, errs)


# ---------------------------------------------------------------------------------------------- c06: diccionario
async def c06_diccionario(b):
    ctx, pg, errs = await nueva(b, 390)
    G, med = {}, {}
    try:
        D = await pg.evaluate("""()=>{const es=Object.keys(I18N.es),en=Object.keys(I18N.en),E=new Set(es),N=new Set(en);
          const dif=(a,B)=>a.filter(k=>!B.has(k));
          const en2=new Set([...en,'pt_llave_de_mas']);  /* control: el comparador ve una llave de más */
          return {n_es:es.length,n_en:en.length,solo_es:dif(es,N),solo_en:dif(en,E),control_dif:dif([...en2],E),
            sav_how_es:'sav_how' in I18N.es,sav_how_en:'sav_how' in I18N.en,lead_es:I18N.es.sav_lead,lead_en:I18N.en.sav_lead,
            como_es:Object.values(I18N.es).some(v=>String(v)==='Cómo va tu ahorro'),como_en:Object.values(I18N.en).some(v=>String(v)==='How your savings are going')}}""")
        G['ok_control_diccionario_cargado'] = D['n_es'] > 300 and D['n_en'] > 300 and D['control_dif'] == ['pt_llave_de_mas']
        G['ok_paridad_es_en'] = not D['solo_es'] and not D['solo_en']
        G['ok_sin_sav_how'] = not D['sav_how_es'] and not D['sav_how_en']
        G['ok_sin_el_texto_como_va_tu_ahorro'] = not D['como_es'] and not D['como_en']
        G['ok_sav_lead_nuevo_es'] = D['lead_es'] == LEAD_NUEVO['es']
        G['ok_sav_lead_nuevo_en'] = D['lead_en'] == LEAD_NUEVO['en']
        med = D
    finally:
        await ctx.close()
    return caso('c06_diccionario', G, med, errs)


CASOS = [('c00_control_lector', c00_control_lector), ('c01_matriz', c01_matriz), ('c02_fila_tu_mes', c02_fila_tu_mes), ('c03_dos_filas', c03_dos_filas),
         ('c04_agregue_use', c04_agregue_use), ('c05_sin_basico', c05_sin_basico), ('c06_diccionario', c06_diccionario)]


async def main():
    global URL
    srv, URL = servir()
    res, todos_errs = [], []
    md5 = hashlib.md5(open(os.path.join(APP_DIR, 'index.html'), 'rb').read()).hexdigest()
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for nombre, fn in CASOS:
            if not solo_si(nombre):
                continue
            try:
                r = await fn(b)
            except Exception as ex:
                r = {'caso': nombre, 'ok_ejecucion': False, 'errores': [], 'medido': {'excepcion': (type(ex).__name__ + ': ' + (str(ex).splitlines() or [''])[0])[:500]}}
            todos_errs += r.get('errores', [])
            print(json.dumps(r, ensure_ascii=False, default=str)); sys.stdout.flush()
            res.append(r)
        await b.close()
    srv.shutdown()
    c7 = {'caso': 'c07_consola', 'ok_sin_errores_de_consola_ni_de_pagina': not todos_errs, 'errores': todos_errs[:10], 'medido': {'n_casos': len(res)}}
    print(json.dumps(c7, ensure_ascii=False)); sys.stdout.flush()
    res.append(c7)
    fallan = [f"{r['caso']}.{k}" for r in res for k, v in r.items() if k.startswith('ok_') and v is not True]
    n = sum(1 for r in res for k in r if k.startswith('ok_'))
    nc = sum(1 for r in res for k in r if k.startswith('ok_control'))
    fc = [x for x in fallan if '.ok_control' in x]
    print(json.dumps({'resumen': 'v783test', 'app': APP_DIR, 'md5': md5, 'n_comprobaciones': n, 'n_controles': nc, 'n_fallan': len(fallan),
                      'controles_que_fallan': fc, 'fallan': fallan}, ensure_ascii=False))
    assert not fallan, f'v783test falla ({len(fallan)} de {n}): ' + ', '.join(fallan[:40])


if __name__ == '__main__':
    asyncio.run(main())
