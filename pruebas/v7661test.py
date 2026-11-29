"""v7661test.py · v7.66.1 (spec 6p, 21 oct): arriba, el encabezado, la barra de estado del iPhone y «Cambiar».
Simula el inset de arriba con CDP (Emulation.setSafeAreaInsetsOverride; solo Chromium, no hay WebKit con esto), 62 px como el iPhone 17 Pro Max,
a 440x956 (y 402x874 en H), de noche y de día. Imprime JSON con cada valor y usa assert.

  A  6p.1 (A2, Wilmer 21 oct «A2»): a 440x956 con inset, en la bienvenida, Hoy y Armá tu plan, lo de arriba del encabezado (logo, tema,
     idioma, ajustes) queda AIRE=48 px o más debajo de la barra                falla con ab39654: 12 px
  S  6p.1 a: como instalada con inset 0 (modelo: las reglas @media (display-mode: standalone) de la página se copian a una hoja sin condición,
     porque Chromium no emula display-mode), lo de arriba queda a 48 px o más   falla con ab39654: 12 px
  B  6p.2, sin salto: con una hoja abierta (arriba del todo y con la página corrida 200 px), con una confirmación y con el recorrido, el encabezado
     queda donde estaba; al cerrar, también.                                    falla con ab39654: salta -62 (el body fijo pierde el padding de :root)
  C  ningún antepasado del encabezado (html, body, .app, header) tiene filter, backdrop-filter, transform ni will-change (guarda; lo borroso de la
     captura de Wilmer no viene de la página)
  D  en la bienvenida no hay nada de la página en el borde derecho a media pantalla (y 290–360): la pestaña gris con «<» de la captura es de iOS (guarda)
  E  sin inset (compu, Android) el encabezado queda igual que en la v7.66: arriba en 0 y los controles a 12 px (guarda)
  F  el hueco del recorrido calza con lo que ilumina, con inset (guarda)
  G  sin errores de consola
  H  6p.1 c: a 402x874 con inset, cuando el recorrido corre la página, lo iluminado queda debajo de la barra y del aire (inset + 48)
     y el hueco no entra en la barra                                          falla con ab39654: lo iluminado en y=14, el hueco en y=5
  I  6p.5 (Wilmer 21 oct: «el icono hay que quitar»): en las cuatro pestañas, ES y EN, de noche y de día, a 440 y 390, «¿Cómo funciona esta
     pantalla?» no tiene ::before (content none) y el texto empieza en el margen, como las otras filas fuera de tarjeta (±1 px); el texto es
     t('ct_help')                                                              falla con ab39654: el «?» y el texto en x=58
  T  6p.6 (Wilmer 21 oct: «Tu ahorro de emergencia, está abajo - si»; «Sin coma da igual»; desde la v7.83.1, spec 6z.3, «está en Progreso.»): ct_mn1_b y ct_mn1n_b terminan en
     FRASE_AHORRO (ES y EN); en el recorrido de Tu plata, con lo básico y sin lo básico, a 440x956 y 320x568, el consejo se ve entero: la
     tarjeta dentro de la pantalla, el texto sin cortarse y nada encima       falla con ab39654: «sigue aquí, más abajo»
  M  6p.7 (Wilmer 21 oct: «Aqui si quiero»): en la hoja del gasto del año (Riteve de los datos de ejemplo, marzo; reloj fijo 21 oct 2026),
     la cajita «Mes» dice «Marzo» (ES) y «March» (EN), y la frase de arriba sigue en minúscula: «Se paga en marzo: faltan 5 meses.»
                                                                              falla con ab39654: la cajita dice «marzo»
  N  6p.8 (Wilmer 21 oct: «A»): reloj fijo 21 oct; la hoja del Riteve (₡14,500, marzo) dice «Si empezás hoy de cero: ₡2,417 al mes durante
     6 meses, hasta marzo.»; con 8 meses (nov. n=2, dic. n=3, ene., mar., jun., ago., set. n=12, oct. sin línea) × 5 montos, ES y EN, la línea es
     la que sale del spec (linea_n: n = meses que faltan + 1, techo(monto ÷ n), solo si es más que monto ÷ 12); yv_start_one y yv_start
     en los dos idiomas; sin errores (solo de noche)                         falla con ab39654: «… al mes hasta marzo.», 34 de 40 por idioma
  L  6p.9 (Wilmer 21 oct: «quita la línea del fondo»; «A» para el pago marcado): a 390x844 y 440x956, de noche y de día, en las 4 pestañas,
     38 hojas y los 6 pasos de Armá tu plan (datos de ejemplo, reloj fijo): ninguna raya doble (dos rayas a menos de 24 px sin nada entre ellas)
     ni raya de fondo sin nada debajo hasta el borde de su tarjeta, caja u hoja; el Préstamo del banco abierto desde su pago del 15 de setiembre en
     Progreso y el anillo de «Lo que debés» con cada pedazo tocado: entre filas hay raya, la última no lleva, y la fila marcada tiene fondo
     --accent-soft, sin esquinas redondas ni relleno a los lados (el texto donde el de las otras)
                                     falla con ab39654: doble en Progreso (Carro y «Ver los 5 pagos», 13 px), raya de fondo en «Más» y en el
                                     paso 4, y la fila marcada con esquinas de 12 px y el texto corrido 10 px (en la hoja y en el anillo)
  J  6p.3: en todas las hojas, a 440, 390 y 320, «Cambiar» termina a la derecha con los montos de su caja (±2 px); se mide lo que se ve:
     la palabra si la píldora es del color de la caja, la píldora si no   falla con ab39654: -93 px en la hoja de cada deuda
  K  6p.3: en todas las hojas, el dibujo de arriba (.card-art) no tapa ninguna caja con borde                       falla con ab39654: 22 px sobre «Sus datos»

No mide lo borroso de arriba (el desenfoque de iOS 26; Chromium no lo dibuja): A y S miden que lo de arriba quede fuera de lo que midió la captura
de Wilmer (34 px debajo de la barra) con el aire elegido. No comprobado en iPhone.

Uso (desde pruebas/):  SOLO=I,J corre solo esos grupos (letras de arriba).
  CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome python v7661test.py [carpeta-de-la-app o index.html]   (o APP=...)
                       INSET=59 python v7661test.py    otro inset
Las escribió quien construye la v7.66.1 (regla 12): se vieron fallar con ab39654 y con copias rotas a propósito de C, D, E y F.
"""
import asyncio, json, os, sys
from playwright.async_api import async_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
_a = (sys.argv[1] if len(sys.argv) > 1 else os.environ.get('APP')) or os.path.join(AQUI, '..', 'app')
_a = os.path.abspath(_a)
APP = 'file://' + (os.path.join(_a, 'index.html') if os.path.isdir(_a) else _a)
INSET = int(os.environ.get('INSET', '62'))
AIRE = 48   # 6p.1, A2
W, H = 440, 956
UA = 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1'
LISTO = "S.onboarded=true;S.toured=true;S.tips={today:1,debts:1,savings:1,progress:1,money:1};"
LIMPIO = "S=sample();" + LISTO + "save(true);render();"
MED = r"""()=>{const R=e=>{const r=e.getBoundingClientRect();return [+r.left.toFixed(1),+r.top.toFixed(1),+r.right.toFixed(1),+r.bottom.toFixed(1)]};
 const vis=e=>e&&e.offsetParent!==null&&getComputedStyle(e).display!=='none';
 const c={};for(const [k,s] of [['logo','.brand i'],['tema','[data-action=theme]'],['idioma','#langPill'],['ajustes','[data-action=settings]']]){const e=document.querySelector(s);if(vis(e))c[k]=R(e);}
 return {encabezado:R(document.querySelector('.brand-bar')),controles:c,arribaDeControles:Math.min(...Object.values(c).map(r=>r[1]))};}"""
ANC = r"""()=>{const o=[];for(let e=document.querySelector('.brand-bar');e;e=e.parentElement){const s=getComputedStyle(e),m={};
 if(s.filter!=='none')m.filter=s.filter;const bd=s.backdropFilter||s.webkitBackdropFilter;if(bd&&bd!=='none')m.backdrop=bd;
 if(s.transform!=='none')m.transform=s.transform;if(s.willChange!=='auto')m.willChange=s.willChange;
 if(Object.keys(m).length)o.push([e.tagName+'.'+e.className,m]);}return o;}"""
DER = r"""()=>{const o=new Set(),ig=new Set();for(let y=290;y<=360;y+=10)for(const e of document.elementsFromPoint(innerWidth-8,y)){const s=getComputedStyle(e);
 const nom=(e.id||e.className||e.tagName).toString().slice(0,30)+':'+s.position;
 if(s.position!=='static'||/^(BUTTON|A|IMG|svg|INPUT)$/.test(e.tagName)){
  /* spec 6av = 6p: la bienvenida viva dibuja la calle con capas de imagen puestas (position) dentro de .bz-escena[aria-hidden=true]; es arte, no un control.
     Solo se ignora lo que no es botón, enlace ni campo y está dentro de esa escena (o es ella); un control o una capa puesta fuera de la escena sigue contando.
     v8, spec 6v8.1 fila 28 (PASE fila 29): «Objetos flotando» reemplaza la casa; la franja vive en .fl-cielo[aria-hidden=true], hermana de la escena escondida: también es arte. */
  const arte=!/^(BUTTON|A|INPUT|SELECT|TEXTAREA)$/.test(e.tagName)&&!e.closest('button,a,input,select,textarea,[tabindex],[role=button]')&&(e.matches('.bz-escena')||(e.closest('.bz-escena[aria-hidden=true],.fl-cielo[aria-hidden=true]')&&true));
  if(arte)ig.add(nom);else o.add(nom);}}
 return {v:[...o],ignora:[...ig]};}"""
HUECO = r"""()=>{if(tourI<0)return null;const el=tourEl(),h=document.getElementById('tourHole');if(!el||!h)return null;const a=el.getBoundingClientRect(),b=h.getBoundingClientRect();
 return {objetivo:[+a.top.toFixed(1),+a.bottom.toFixed(1)],hueco:[+b.top.toFixed(1),+b.bottom.toFixed(1)],dCentro:+(((b.top+b.bottom)-(a.top+a.bottom))/2).toFixed(1)};}"""
HOJAS = ["shMonth()","shTotal()","shSettings()","shSync()","shMore()","shDebt('d1')","shDebt('')","shPay('d1')","shExtra()","shEss()","shBudget()","shFund('add')",
         "shYearly(S.yearly[0].id)","shYearlyView(S.yearly[0].id)","shHist('d1')","shHist('d2')","shHist('d3')","shSyncJoin()","shAlbum()","shPays()","shWay()",
         "shSetField('name')","shSetField('sal')","shIng(true)","shIng(false)","shSetField('pay')","shPerDay()","shMove()","shCuotas()","shFundLog()","shWhy()","shSavNext()"]
HOJA = r"""()=>{const sh=document.getElementById('sheet');const R=e=>{const r=e.getBoundingClientRect();return {l:r.left,t:r.top,r:r.right,b:r.bottom}};const ri=v=>[v.l,v.t,v.r,v.b].map(Math.round);
 const res={cambiar:[],solape:[]};
 for(const b of sh.querySelectorAll('.rc-edit')){if(!b.offsetParent)continue;const row=b.parentElement;const box=row.closest('.result,.dv')||row.parentElement;
   const vals=[...box.querySelectorAll('.runway strong')].filter(x=>x.offsetParent).map(x=>R(x).r);const ref=vals.length?Math.max(...vals):R(row.nextElementSibling||row).r;
   /* lo que se ve: si el fondo del botón es el mismo que el de lo que tiene detrás (o no tiene), se ve solo la palabra; si no, se ve la píldora */
   const bgOf=e=>{for(let x=e;x;x=x.parentElement){const c=getComputedStyle(x).backgroundColor;if(c&&c!=='rgba(0, 0, 0, 0)'&&c!=='transparent')return c;}return '';};
   const rg=document.createRange();rg.selectNodeContents(b);const tr=rg.getBoundingClientRect();const pildora=getComputedStyle(b).backgroundColor,detras=bgOf(b.parentElement);
   const solo=(pildora==='rgba(0, 0, 0, 0)'||pildora===detras);const vis=solo?tr.right:R(b).r;
   res.cambiar.push({fila:row.className,cambiar:ri(R(b)),palabraDerecha:Math.round(tr.right),seVe:solo?'palabra':'pildora',derechaMontos:Math.round(ref),dif:Math.round(vis-ref)});}
 for(const a of sh.querySelectorAll('.card-art')){if(!a.offsetParent)continue;const ar=R(a);
   for(const e of sh.querySelectorAll('*')){if(!e.offsetParent||e.contains(a)||a.contains(e))continue;const s=getComputedStyle(e);if(!(parseFloat(s.borderTopWidth)>0&&s.borderTopStyle!=='none'))continue;
     const er=R(e);const ix=Math.min(ar.r,er.r)-Math.max(ar.l,er.l),iy=Math.min(ar.b,er.b)-Math.max(ar.t,er.t);if(ix>1&&iy>1)res.solape.push({caja:(e.id||e.className||e.tagName).toString().slice(0,30),arte:ri(ar),cajaRect:ri(er),tapa:Math.round(iy)});}}
 return res;}"""
STANDALONE = r"""()=>{let t='';for(const sh of document.styleSheets){let rs;try{rs=sh.cssRules}catch(e){continue}for(const r of rs)if(r.media&&/standalone/.test(r.media.mediaText))for(const x of r.cssRules)t+=x.cssText+'\n';}const st=document.createElement('style');st.textContent=t;document.head.appendChild(st);return t.length;}"""
INS = "()=>{const d=document.createElement('div');d.style.cssText='position:fixed;top:0;height:env(safe-area-inset-top,0px);width:1px';document.body.appendChild(d);const h=d.getBoundingClientRect().height;d.remove();return h}"


async def abrir(b, tema, inset, w=W, h=H, reloj=None):
    ctx = await b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=3, is_mobile=True, has_touch=True, user_agent=UA, locale='es-CR', color_scheme=tema)
    pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:160]))
    pg.on('console', lambda m: errs.append('console:' + m.text[:160]) if m.type == 'error' else None)
    if reloj: await pg.clock.install(time=reloj)
    cdp = await ctx.new_cdp_session(pg)
    await cdp.send('Emulation.setSafeAreaInsetsOverride', {'insets': {'top': inset, 'topMax': inset, 'left': 0, 'right': 0, 'bottom': 34 if inset else 0, 'bottomMax': 34 if inset else 0}})
    await pg.goto(APP); await pg.wait_for_timeout(400)
    await pg.evaluate("localStorage.clear()"); await pg.reload(); await pg.wait_for_timeout(500)
    return ctx, pg, errs


async def tema_(pg, t):
    await pg.evaluate("t=>{S.theme=t;save(true);applyTheme();}", t); await pg.wait_for_timeout(150)


SOLO = set(os.environ.get('SOLO', '').replace(' ', '').split(',')) - {''}
def quiere(g): return not SOLO or g in SOLO
FRASE_AHORRO = {'es': 'Tu ahorro de emergencia está en Progreso.', 'en': 'Your emergency savings are in Progress.'}   # 6p.6: la frase, en un solo lugar; v7.83.1 · spec 6z.3: «está en Progreso.»
AHORRO = {'es': {'ct_mn1_b': 'Es lo que te llega, menos lo que sale. ' + FRASE_AHORRO['es'],   # sin la tarjeta del presupuesto
                 'pp_ct_mn1_b': 'Es lo que te llega, menos lo que sale. ' + FRASE_AHORRO['es'],  # con la tarjeta del presupuesto (bgState().card); desde el 24 nov, spec 6v8.69 (Wil 07:55:34Z); antes v7.80, 6u: «…menos lo que anotaste en «Otros» y lo que te pasaste.»
                 'ct_mn1n_b': 'Anotá lo básico y te decimos cuánto te queda. ' + FRASE_AHORRO['es']},
          'en': {'ct_mn1_b': 'It is what comes in, minus what goes out. ' + FRASE_AHORRO['en'],
                 'pp_ct_mn1_b': 'It is what comes in, minus what goes out. ' + FRASE_AHORRO['en'],  # spec 6v8.69 (antes v7.80, 6u)
                 'ct_mn1n_b': 'Add your essentials and we will tell you what is left. ' + FRASE_AHORRO['en']}}
CONSEJO = r"""()=>{if(tourI<0)return null;const c=document.getElementById('tour'),b=document.getElementById('tourB'),r=c.getBoundingClientRect(),rb=b.getBoundingClientRect();
 const enc=document.elementFromPoint((rb.left+rb.right)/2,(rb.top+rb.bottom)/2);
 return {texto:b.textContent,tarjeta:[r.left,r.top,r.right,r.bottom].map(Math.round),adentro:r.top>=0&&r.left>=0&&r.right<=innerWidth+0.5&&r.bottom<=innerHeight+0.5,
   cortado:b.scrollHeight>b.clientHeight+1||b.scrollWidth>b.clientWidth+1,encima:enc&&!c.contains(enc)?(enc.id||enc.className||enc.tagName).toString().slice(0,30):null};}"""
RELOJ = '2026-10-21T10:00:00-06:00'   # 21 oct 2026 en Costa Rica
# v7.101 · spec 6ba.9 1 c: «Sus datos» del gasto del año en filas (#yvRows .runway: rótulo y valor), ya no en cajitas (#yvCajitas .eyebrow / .num)
ANUAL = r"""(lab)=>{const c=[...document.querySelectorAll('#yvRows .runway')].find(e=>e.firstElementChild.textContent===lab);const n=c&&c.querySelector('strong');
 const h=document.querySelector('#sheet .hint'),b=[...document.querySelectorAll('#sheet p.body')].map(e=>e.textContent);return {mes:n?n.textContent:null,arriba:h?h.textContent:null,linea:b};}"""
RITEVE = 'Si empezás hoy de cero: ₡2,417 al mes durante 6 meses, hasta marzo.'   # 6p.8, con RELOJ: 14,500 ÷ 6
INICIO = {'es': 'Si empezás hoy de cero:', 'en': 'If you start from zero today:'}
MESES = {'es': 'enero febrero marzo abril mayo junio julio agosto setiembre octubre noviembre diciembre'.split(),
         'en': 'January February March April May June July August September October November December'.split()}
UNO = {'es': {'uno': 'Si empezás hoy de cero: X al mes durante 1 mes, hasta M.', 'varios': 'Si empezás hoy de cero: X al mes durante 7 meses, hasta M.'},
       'en': {'uno': 'If you start from zero today: X a month for 1 month, until M.', 'varios': 'If you start from zero today: X a month for 7 months, until M.'}}


def linea_n(lg, mes, monto):
    """6p.8 escrito desde el spec, con hoy = octubre: n = meses que faltan + 1; al mes = techo(monto ÷ n); sale si faltan meses y es más que monto ÷ 12."""
    falta = (mes - 10) % 12; n = falta + 1; al_mes = -(-monto // n); por_mes = int(monto / 12 + 0.5)
    if falta == 0 or al_mes <= por_mes: return None
    m = '₡' + f'{al_mes:,}'
    if lg == 'es': return f'Si empezás hoy de cero: {m} al mes durante {n} ' + ('mes' if n == 1 else 'meses') + f', hasta {MESES[lg][mes - 1]}.'
    return f'If you start from zero today: {m} a month for {n} ' + ('month' if n == 1 else 'months') + f', until {MESES[lg][mes - 1]}.'


# L · 6p.9: rayas. RAYAS mide, en una pestaña u hoja, cada raya de un solo lado (borde de arriba o de abajo, sin bordes a los lados: las cajas no
# cuentan) y lo que se ve (texto, imágenes, cajitas, botones). dobles: dos rayas a menos de 24 px, solapadas, sin nada entre ellas.
# colgando: una raya de abajo sin nada debajo hasta el borde de su tarjeta, caja u hoja. ultimos (solo informa): la última fila de una lista con raya.
RAYAS = r"""(sel)=>{const root=document.querySelector(sel);if(!root)return {error:'sin '+sel};
 const vis=e=>{for(let x=e;x&&x!==document.body;x=x.parentElement){const s=getComputedStyle(x);if(s.display==='none'||s.visibility==='hidden'||+s.opacity<.05)return false;}return true;};
 const caja=e=>{const s=getComputedStyle(e);return ['Top','Right','Bottom','Left'].every(k=>parseFloat(s['border'+k+'Width'])>0&&s['border'+k+'Style']!=='none');};
 const sup=e=>{for(let x=e.parentElement;x&&x!==root;x=x.parentElement){if(x.classList.contains('card')||caja(x))return x;}return root;};
 const nombre=e=>(e.id?'#'+e.id:'')+(e.className&&e.className.baseVal===undefined?'.'+String(e.className).trim().split(/\s+/).join('.'):'')||e.tagName;
 const txt=e=>(e.textContent||'').trim().replace(/\s+/g,' ').slice(0,28);
 const L=[];
 for(const e of root.querySelectorAll('*')){if(!e.getClientRects().length||!vis(e))continue;const s=getComputedStyle(e);
   if(parseFloat(s.borderLeftWidth)>0&&s.borderLeftStyle!=='none'||parseFloat(s.borderRightWidth)>0&&s.borderRightStyle!=='none')continue;
   const r=e.getBoundingClientRect();if(r.width<40)continue;
   for(const k of ['Top','Bottom']){const w=parseFloat(s['border'+k+'Width']);if(!(w>0)||s['border'+k+'Style']==='none'||s['border'+k+'Style']==='hidden')continue;
     const c=s['border'+k+'Color'];if(/rgba\(.*,\s*0\)$/.test(c)||c==='transparent')continue;
     L.push({e,lado:k==='Top'?'arriba':'abajo',y:k==='Top'?r.top+w/2:r.bottom-w/2,x0:r.left,x1:r.right});}}
 // lo que se ve: texto e imágenes
 const C=[];const tw=document.createTreeWalker(root,NodeFilter.SHOW_TEXT);let n;
 while(n=tw.nextNode()){if(!n.nodeValue.trim()||!vis(n.parentElement))continue;const rg=document.createRange();rg.selectNodeContents(n);for(const r of rg.getClientRects())if(r.width>0&&r.height>0)C.push({t:r.top,b:r.bottom,l:r.left,r:r.right,e:n.parentElement});}
 for(const e of root.querySelectorAll('img,svg,canvas,input,select,textarea,.ring-dot,.cajita,.btn')){if(!vis(e))continue;const r=e.getBoundingClientRect();if(r.width>0&&r.height>0)C.push({t:r.top,b:r.bottom,l:r.left,r:r.right,e});}
 const solapa=(a0,a1,b0,b1)=>Math.min(a1,b1)-Math.max(a0,b0);
 const dobles=[],colgando=[];
 for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++){const a=L[i],b=L[j];if(a.e===b.e)continue;const dy=Math.abs(a.y-b.y);if(dy>=24)continue;
   const ov=solapa(a.x0,a.x1,b.x0,b.x1);if(ov<0.5*Math.min(a.x1-a.x0,b.x1-b.x0))continue;
   const y0=Math.min(a.y,b.y),y1=Math.max(a.y,b.y);
   const entre=C.some(c=>c.b>y0+1&&c.t<y1-1&&solapa(c.l,c.r,Math.max(a.x0,b.x0),Math.min(a.x1,b.x1))>0);
   if(!entre)dobles.push({a:[nombre(a.e),a.lado,txt(a.e)],b:[nombre(b.e),b.lado,txt(b.e)],dy:Math.round(dy*10)/10,y:Math.round(y0)});}
 for(const l of L){if(l.lado!=='abajo')continue;const S=sup(l.e),sr=S.getBoundingClientRect();
   const debajo=C.some(c=>S.contains(c.e)&&c.t>l.y+0.5&&solapa(c.l,c.r,l.x0,l.x1)>-1e9);
   const masRayas=L.some(m=>m!==l&&S.contains(m.e)&&m.y>l.y+0.5);
   if(!debajo&&!masRayas)colgando.push({raya:[nombre(l.e),txt(l.e)],superficie:nombre(S),aire:Math.round(sr.bottom-l.y)});}
 const ultimos=[];for(const l of L){if(l.lado!=='abajo')continue;let sib=l.e.nextElementSibling;while(sib&&!(sib.getClientRects().length&&vis(sib)))sib=sib.nextElementSibling;
   const prev=l.e.previousElementSibling;if(!sib&&prev&&prev.tagName===l.e.tagName||(!sib&&l.e.parentElement&&l.e.parentElement.classList.contains('doors')))ultimos.push({raya:[nombre(l.e),txt(l.e)],padre:nombre(l.e.parentElement)});}
 return {rayas:L.length,dobles,colgando,ultimos};}"""
# el pago o la deuda marcada (.dh-on, 6p.9 c): cada fila de la lista con su raya, su fondo, sus esquinas y su relleno
FILAS = r"""(sel)=>{const rows=[...document.querySelectorAll(sel)].filter(e=>e.getClientRects().length);
 const pr=document.createElement('div');pr.style.background='var(--accent-soft)';document.body.appendChild(pr);const soft=getComputedStyle(pr).backgroundColor;pr.remove();
 const izq=e=>{const n=e.querySelector('.name');if(!n)return null;const rg=document.createRange();rg.selectNodeContents(n);const r=rg.getClientRects()[0];return r?Math.round(r.left):null;};
 const v8=!!getComputedStyle(document.documentElement).getPropertyValue('--cr-hoja').trim();
 const ve=(w,st,c)=>parseFloat(w)>0&&st!=='none'&&!/^rgba\(.*,\s*0\)$/.test(c);
 return {celeste:soft,v8,filas:rows.map((e,i)=>{const s=getComputedStyle(e);return {i,on:e.classList.contains('dh-on'),ultima:i===rows.length-1,
   raya:ve(s.borderBottomWidth,s.borderBottomStyle,s.borderBottomColor),rayaArriba:ve(s.borderTopWidth,s.borderTopStyle,s.borderTopColor),
   radio:Math.max(...['TopLeft','TopRight','BottomLeft','BottomRight'].map(k=>parseFloat(s['border'+k+'Radius']))),padL:parseFloat(s.paddingLeft),padR:parseFloat(s.paddingRight),
   fondo:s.backgroundColor,textoIzq:izq(e),texto:e.textContent.trim().slice(0,24)};})};}"""
HOJAS_L = ["shMonth()","shCuotas()","shTotal()","shTotal();ringPick(0)","shFundLog()","shPerDay()","shMove()","shSavNext()","shWay()","shPays()","shInst()","shPay('d1')",
           "shExtra()","shHist('d1')","shHist('d2','p4')","shHist('d3')","shWhy()","shAlbum()","shDebt('d1')","shDebt('')","shBudget()","shWhatIf()","shFund('add')",
           "shYearlyView(S.yearly[0].id)","shYearly(S.yearly[0].id)","shEss()","shSettings()","shSetField('name')","shSetField('sal')","shSetField('pay')",
           "shSetField('lang')","shSetField('theme')","shIng(true)","shIng(false)","shSync()","shCurrency()","shMore()","shSyncJoin()"]


BLANCO12 = 'rgba(255, 255, 255, 0.12)'


def filas_bien(m, anillo=False):
    """6p.9 c: entre filas, raya; la última, sin; la marcada con fondo celeste, sin esquinas redondas y con el texto donde las otras.
    En la v8 (m['v8']; spec 6v8.107 punto 5): la raya del Corredor va arriba de cada fila, así que entre dos filas cuenta la de abajo de la
    primera o la de arriba de la segunda; el pago marcado va en blanco al 12 % (6v8.107, lectura de la directora) y la fila del anillo en
    el blanco al 12 % de 6v8.1 fila 11, con sus esquinas de 12 y su relleno de 8 (v8/css/11-vidrio-fila-resaltada.css, Ronda 10 b)."""
    F = m['filas']; off = [f for f in F if not f['on']]; malo = []; v8 = m.get('v8')
    for f in F:
        if v8:
            if f['ultima'] and f['raya']: malo.append(['raya de fondo en la última', f['i'], f['texto']])
            # la raya de arriba de la fila siguiente a la marcada del anillo es transparente a propósito (fila 11): la marcada tiene fondo
            if not f['ultima'] and not f['raya'] and not F[f['i'] + 1]['rayaArriba'] and not (anillo and (f['on'] or F[f['i'] + 1]['on'])):
                malo.append(['raya', f['i'], f['texto']])
        elif f['raya'] == f['ultima']: malo.append(['raya' if not f['raya'] else 'raya de fondo en la última', f['i'], f['texto']])
        if f['on']:
            tono = BLANCO12 if v8 else m['celeste']
            if f['fondo'] != tono: malo.append(['fondo', f['fondo'], tono])
            if v8 and anillo:
                if (f['radio'], f['padL'], f['padR']) != (12, 8, 8): malo.append(['forma de la fila 11', f['radio'], f['padL'], f['padR']])
            else:
                if f['radio'] > 0: malo.append(['esquinas', f['radio']])
                if off and (f['padL'] != off[0]['padL'] or f['padR'] != off[0]['padR']): malo.append(['relleno', [f['padL'], f['padR']], [off[0]['padL'], off[0]['padR']]])
            if off and f['textoIzq'] != off[0]['textoIzq']: malo.append(['texto corrido', f['textoIzq'], off[0]['textoIzq']])
    return malo


CT_HELP = {'es': '¿Cómo funciona esta pantalla?', 'en': 'How does this screen work?'}
COMO = r"""()=>{const h=document.querySelector('#view .how');const hb=document.querySelector('.brand-bar .how[data-action=tour]');
 if(!h&&hb){const dl=hb.querySelector('.dl');return {barra:true,before:'none',textoIzq:0,margen:0,texto:dl?dl.textContent:''};} /* v8 (6v8.2, fila 6): la fila pasa a un «?» en la barra; I mide que esté con su texto */
 if(!h)return null;const dl=h.querySelector('.dl'),b=getComputedStyle(h,'::before'),v=document.getElementById('view');
 return {before:b.content,textoIzq:Math.round(dl.getBoundingClientRect().left),margen:Math.round(v.getBoundingClientRect().left+parseFloat(getComputedStyle(v).paddingLeft)),texto:dl.textContent};}"""


async def main():
    R = {'app': APP, 'inset': INSET}; F = []

    def chk(k, ok, v):
        R[k] = {'ok': bool(ok), **(v if isinstance(v, dict) else {'v': v})}
        if not ok: F.append(k)

    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ.get('CHROME') or None)
        for tema in ('dark', 'light'):
          if quiere('I'):
            for w in (440, 390):
                ctx, pg, e6 = await abrir(b, tema, 0, w, 956)
                for lg in ('es', 'en'):
                    await pg.evaluate(f"S=sample();{LISTO}S.lang='{lg}';save(true);render()"); await tema_(pg, tema)
                    for tb in ('today', 'debts', 'savings', 'progress'):
                        await pg.evaluate(f"tab='{tb}';render()"); await pg.wait_for_timeout(250)
                        c = await pg.evaluate(COMO)
                        ok = c is not None and c['before'] in ('none', 'normal', '') and abs(c['textoIzq'] - c['margen']) <= 1 and c['texto'] == CT_HELP[lg]
                        chk(f'I-{tema}-{w}-{lg}-{tb}', ok and not e6, {'v': c, 'errores': e6})
                await ctx.close()
          if quiere('T'):
            for lg in ('es', 'en'):
                if tema == 'light':
                    ctx, pg, e7 = await abrir(b, tema, 0)
                    txt = await pg.evaluate(f"({{a:I18N.{lg}.ct_mn1_b,b:I18N.{lg}.ct_mn1n_b,p:I18N.{lg}.pp_ct_mn1_b}})")
                    chk(f'T-{lg}-textos', txt['a'] == AHORRO[lg]['ct_mn1_b'] and txt['b'] == AHORRO[lg]['ct_mn1n_b'] and txt['p'] == AHORRO[lg]['pp_ct_mn1_b'], {'v': txt})
                    await ctx.close()
                for w, h in ((440, 956), (320, 568)):
                    for ess in (True, False):
                        ctx, pg, e7 = await abrir(b, tema, 0, w, h)
                        await pg.evaluate(f"S=sample();{LISTO}S.lang='{lg}';" + ("" if ess else "S.essentials=0;") + "save(true);render()"); await tema_(pg, tema)
                        await pg.evaluate("tab='savings';render();startTour('savings')"); await pg.wait_for_timeout(1800)
                        c = await pg.evaluate(CONSEJO); k = 'ct_mn1_b' if ess else 'ct_mn1n_b'
                        kk = 'pp_ct_mn1_b' if ess and await pg.evaluate("!!bgState().card") else k   # el consejo usa pp_ct_mn1_b cuando hay tarjeta del presupuesto (v7.80)
                        ok = c is not None and c['texto'] == AHORRO[lg][kk] and c['adentro'] and not c['cortado'] and not c['encima'] and not e7
                        chk(f'T-{tema}-{lg}-{w}-{k}', ok, {'v': c, 'errores': e7})
                        await ctx.close()
          if quiere('M'):
            ctx, pg, e8 = await abrir(b, tema, 0, reloj=RELOJ)
            for lg, lab, mes, arriba in (('es', 'Mes', 'Marzo', 'Se paga en marzo: faltan 5 meses.'), ('en', 'Month', 'March', 'Due in March: 5 months to go.')):
                await pg.evaluate(f"S=sample();{LISTO}S.lang='{lg}';save(true);render()"); await tema_(pg, tema)
                await pg.evaluate("closeSheet(true);shYearlyView(S.yearly.find(y=>y.name==='Riteve').id)"); await pg.wait_for_timeout(450)
                v = await pg.evaluate(ANUAL, lab)
                chk(f'M-{tema}-{lg}-riteve', v['mes'] == mes and v['arriba'] == arriba and not e8, {'v': v, 'esperado': [mes, arriba], 'errores': e8})
            await ctx.close()
          if quiere('N') and tema == 'dark':
            # N · 6p.8: «… al mes durante {n} meses, hasta {month}.»; n = meses que faltan + 1 = el divisor de start (reloj: 21 oct)
            ctx, pg, e9 = await abrir(b, tema, 0, reloj=RELOJ)
            await pg.evaluate(f"S=sample();{LISTO}S.lang='es';save(true);render()"); await tema_(pg, tema)
            await pg.evaluate("closeSheet(true);shYearlyView(S.yearly.find(y=>y.name==='Riteve').id)"); await pg.wait_for_timeout(450)
            v = await pg.evaluate(ANUAL, 'Mes')
            chk('N-riteve-es', v['linea'] == [RITEVE], {'v': v['linea'], 'esperado': [RITEVE]})
            casos = []
            for mes in (11, 12, 1, 3, 6, 8, 9, 10):
                for monto in (1000, 14500, 100000, 120000, 123457):
                    casos.append((mes, monto))
            for lg in ('es', 'en'):
                await pg.evaluate(f"S.lang='{lg}';S.yearly=[];save(true);render()")
                malos = []
                for mes, monto in casos:
                    await pg.evaluate(f"closeSheet(true);S.yearly=[{{id:'yN',name:'Prueba',amount:{monto},month:{mes}}}];save(true);shYearlyView('yN')")
                    await pg.wait_for_timeout(60)
                    lin = [x for x in (await pg.evaluate(ANUAL, 'Mes'))['linea'] if x.startswith(INICIO[lg])]
                    esp = linea_n(lg, mes, monto)
                    if lin != ([esp] if esp else []):
                        malos.append({'mes': mes, 'monto': monto, 'v': lin, 'esperado': esp})
                chk(f'N-{lg}-{len(casos)}-casos', not malos, {'malos': malos[:6], 'nMalos': len(malos)})
            k = await pg.evaluate("()=>{const r={};for(const lg of ['es','en']){S.lang=lg;r[lg]={uno:t('yv_start_one',{amount:'X',n:1,month:'M'}),varios:t('yv_start',{amount:'X',n:7,month:'M'})};}S.lang='es';return r;}")
            chk('N-claves', k == UNO, {'v': k, 'esperado': UNO})
            chk('N-sin-errores', not e9, {'errores': e9})
            await ctx.close()
          if quiere('L'):
            # L · 6p.9: rayas en las 4 pestañas, las hojas y Armá tu plan, a 390x844 y 440x956; y el pago y la deuda marcados (.dh-on)
            for (w, h) in ((390, 844), (440, 956)):
                ctx, pg, e10 = await abrir(b, tema, 0, w=w, h=h, reloj=RELOJ)
                await pg.evaluate(f"window.HC_RESPALDO=true;S=sample();{LISTO}S.lang='es';save(true);render()"); await tema_(pg, tema)
                vistas = [('tab:' + t, f"closeSheet(true);tab='{t}';render()", '#view') for t in ('today', 'debts', 'savings', 'progress')]
                vistas += [('hoja:' + x, 'closeSheet(true);' + x, '#sheet') for x in HOJAS_L]
                vistas += [('wiz:%d' % st, "closeSheet(true);wiz=null;wizOpen();for(let k=0;k<12&&wiz&&wiz.step<%d;k++){const s=wiz.step;if(s===4){const c=document.querySelector('.wiz [data-action=wiz-choose]');if(c)c.click();}else wizNext();if(!wiz||wiz.step===s)break;}" % st, '.wiz') for st in range(6)]
                vistas += [('pantalla:ajustes', "closeSheet(true);wiz=null;setScr={y:0};render()", '#view')]   # K011 (29 oct): Ajustes fuera de Armá tu plan se dibuja en #view, no en #sheet; la raya bajo «Más ›» (6p.9 b) se mide aquí
                malos, info = {}, {}
                for n, js, sel in vistas:
                    try: await pg.evaluate(js)
                    except Exception as e: malos[n] = {'error': str(e)[:120]}; continue
                    await pg.wait_for_timeout(420)
                    m = await pg.evaluate(RAYAS, sel)
                    if m.get('error') or m['dobles'] or m['colgando']: malos[n] = m
                    if m.get('ultimos'): info[n] = m['ultimos']
                await pg.evaluate("wiz=null;setScr=null;closeSheet(true);render()")
                chk(f'L-{tema}-{w}-rayas', not malos, {'malos': malos, 'nVistas': len(vistas), 'ultimaFilaConRayaInfo': info})
                # el Préstamo del banco abierto desde su pago del 15 de setiembre en Progreso (como en la captura de Wilmer)
                await pg.evaluate("closeSheet(true);tab='progress';render()"); await pg.wait_for_timeout(400)
                # v7.111 · spec 6cb (7) y 6cb.2: el historial ya no es la tarjeta #paysCard: es la fila «Historial de pagos ›», que abre la hoja de todos los
                # pagos (shPays, #paysList); el pago del 15 de setiembre se toca ahí y abre la misma hoja de la deuda con ese pago marcado
                await pg.click('#view [data-action=pays]'); await pg.wait_for_timeout(700)
                await pg.click('#sheet.open #paysList [data-p="p4"]'); await pg.wait_for_timeout(700)
                m = await pg.evaluate(FILAS, '#dhList .row-btn')
                mal = filas_bien(m); n_on = sum(f['on'] for f in m['filas'])
                chk(f'L-{tema}-{w}-pago-marcado', n_on == 1 and len(m['filas']) >= 2 and not mal, {'malo': mal, 'marcadas': n_on, **m})
                # K187 (Revisión 29 nov; spec 6v8.107 punto 5): con 4 pagos de la deuda y el del medio marcado hay dos filas sin marcar seguidas,
                # así una raya que falte entre filas sin marcar también se nota (con 2 filas, una marcada, no se medía)
                await pg.evaluate("closeSheet(true);S.payments.push({id:'p4b',debt:'d2',date:'2026-08-15',total:165000,interest:97000,ins:0},{id:'p4c',debt:'d2',date:'2026-07-15',total:165000,interest:97000,ins:0});save(true);render();shHist('d2','p4b')"); await pg.wait_for_timeout(700)
                m = await pg.evaluate(FILAS, '#dhList .row-btn')
                mal = filas_bien(m); F4 = m['filas']; n_on = sum(f['on'] for f in F4)
                juntas = any(not F4[i]['on'] and not F4[i + 1]['on'] for i in range(len(F4) - 1))
                chk(f'L-{tema}-{w}-historial-4', n_on == 1 and len(F4) >= 4 and juntas and not mal, {'malo': mal, 'marcadas': n_on, 'juntas': juntas, **m})
                await pg.evaluate("closeSheet(true);S.payments=S.payments.filter(p=>p.id!=='p4b'&&p.id!=='p4c');save(true);render()"); await pg.wait_for_timeout(300)
                # el anillo de «Lo que debés, deuda por deuda» con cada pedazo tocado, y sin tocar
                await pg.evaluate("closeSheet(true);shTotal()"); await pg.wait_for_timeout(500)
                np_ = await pg.evaluate("RING?RING.parts.length:0"); malr = []
                for k in list(range(np_)) + [None]:
                    await pg.evaluate(f"ringPick({'null' if k is None else k})"); await pg.wait_for_timeout(120)
                    m = await pg.evaluate(FILAS, '#sheet .ring-rows .row-btn'); mal = filas_bien(m, anillo=True)
                    if mal or (k is not None and not any(f['on'] for f in m['filas'])): malr.append({'pedazo': k, 'malo': mal, 'filas': m['filas']})
                chk(f'L-{tema}-{w}-anillo', np_ >= 2 and not malr, {'pedazos': np_, 'malos': malr[:3]})
                chk(f'L-{tema}-{w}-sin-errores', not e10, {'errores': e10})
                await ctx.close()
          if any(quiere(g) for g in 'ABCDEFGHJKS'):
            ctx, pg, errs = await abrir(b, tema, INSET)
            R[f'{tema}-inset-medido'] = await pg.evaluate(INS)
            await tema_(pg, tema)
            m = await pg.evaluate(MED); chk(f'A-{tema}-bienvenida', m['arribaDeControles'] - INSET >= AIRE, {'aire': m['arribaDeControles'] - INSET, **m})
            anc = await pg.evaluate(ANC); chk(f'C-{tema}-antepasados-bienvenida', not anc, {'v': anc})
            d = await pg.evaluate(DER); chk(f'D-{tema}-borde-derecho-bienvenida', not d['v'], {'v': d['v'], 'ignora_arte_de_la_escena': d['ignora']})
            await pg.evaluate(LIMPIO); await tema_(pg, tema); await pg.wait_for_timeout(300)
            anc = await pg.evaluate(ANC); chk(f'C-{tema}-antepasados-hoy', not anc, {'v': anc})
            m = await pg.evaluate(MED); chk(f'A-{tema}-hoy', m['arribaDeControles'] - INSET >= AIRE, {'aire': m['arribaDeControles'] - INSET, **m})
            await pg.evaluate("wiz=null;wizOpen()"); await pg.wait_for_timeout(400)
            m = await pg.evaluate(MED); chk(f'A-{tema}-arma-tu-plan', m['arribaDeControles'] - INSET >= AIRE, {'aire': m['arribaDeControles'] - INSET, **m})
            await pg.evaluate("wiz=null;" + LIMPIO); await pg.wait_for_timeout(300)
            # B · hoja, arriba del todo y con la página corrida
            for y in (0, 200):
                await pg.evaluate(f"closeSheet(true);window.scrollTo(0,{y})"); await pg.wait_for_timeout(250)
                antes = (await pg.evaluate(MED))['encabezado'][1]
                await pg.evaluate("shPay('d1')"); await pg.wait_for_timeout(500)
                con = (await pg.evaluate(MED))['encabezado'][1]
                chk(f'B-{tema}-hoja-scroll{y}', abs(con - antes) <= 1, {'sinHoja': antes, 'conHoja': con, 'salto': round(con - antes, 1)})
                await pg.evaluate("closeSheet(true)"); await pg.wait_for_timeout(400)
                despues = (await pg.evaluate(MED))['encabezado'][1]
                chk(f'B-{tema}-hoja-scroll{y}-al-cerrar', abs(despues - antes) <= 1, {'antes': antes, 'alCerrar': despues})
            # B · confirmación
            await pg.evaluate("closeSheet(true);window.scrollTo(0,120)"); await pg.wait_for_timeout(250)
            antes = (await pg.evaluate(MED))['encabezado'][1]
            await pg.evaluate("()=>{ask('¿Seguro?','Sí',true,'No');}")  # sin esperar la promesa de ask(); await pg.wait_for_timeout(500)
            con = (await pg.evaluate(MED))['encabezado'][1]; abierta = await pg.evaluate("askOpen()")
            chk(f'B-{tema}-confirmacion-scroll120', abierta and abs(con - antes) <= 1, {'abierta': abierta, 'sinConfirmacion': antes, 'conConfirmacion': con, 'salto': round(con - antes, 1)})
            await pg.evaluate("document.getElementById('confirmNo').click()"); await pg.wait_for_timeout(400)
            despues = (await pg.evaluate(MED))['encabezado'][1]
            chk(f'B-{tema}-confirmacion-al-cerrar', abs(despues - antes) <= 1, {'antes': antes, 'alCerrar': despues})
            # B y F · recorrido
            await pg.evaluate("window.scrollTo(0,0)"); await pg.wait_for_timeout(200)
            antes = (await pg.evaluate(MED))['encabezado'][1]
            await pg.evaluate("S.toured=false;S.tips={};save(true);startTour('today')"); await pg.wait_for_timeout(1500)
            con = (await pg.evaluate(MED))['encabezado'][1]; y = await pg.evaluate("pgY()")
            chk(f'B-{tema}-recorrido', abs(con - (antes - y)) <= 1, {'sinRecorrido': antes, 'pgY': y, 'esperado': antes - y, 'conRecorrido': con, 'salto': round(con - (antes - y), 1)})
            hu = await pg.evaluate(HUECO); chk(f'F-{tema}-hueco-recorrido', hu is not None and abs(hu['dCentro']) <= 2, {'v': hu})
            chk(f'G-{tema}-errores', not errs, {'v': errs})
            await ctx.close()
            # H · recorrido a 402x874
            ctx, pg, e2 = await abrir(b, tema, INSET, 402, 874)
            await pg.evaluate("S=sample();S.onboarded=true;S.toured=false;S.tips={};save(true);render();startTour('today')"); await pg.wait_for_timeout(1500)
            pasos = []
            for i in range(6):
                r = await pg.evaluate("()=>{if(tourI<0)return null;const h=document.getElementById('tourHole').getBoundingClientRect(),a=tourEl().getBoundingClientRect();return {paso:tourI,objetivoArriba:Math.round(a.top),huecoArriba:Math.round(h.top),pgY:pgY()}}")
                if not r: break
                pasos.append(r); await pg.evaluate("tourStep(1)"); await pg.wait_for_timeout(1600)
            chk(f'H-{tema}-recorrido-402-bajo-la-barra', bool(pasos) and all(x['huecoArriba'] >= INSET and (x['pgY'] == 0 or x['objetivoArriba'] >= INSET + AIRE) for x in pasos), {'pasos': pasos, 'errores': e2})
            await ctx.close()
            # S · como instalada con inset 0
            ctx, pg, e4 = await abrir(b, tema, 0); await tema_(pg, tema)
            n = await pg.evaluate(STANDALONE); await pg.wait_for_timeout(100)
            m = await pg.evaluate(MED); chk(f'S-{tema}-instalada-inset-0', m['arribaDeControles'] >= AIRE and not e4, {'reglasStandalone': n, **m, 'errores': e4})
            await ctx.close()
            # J y K · «Cambiar» y el dibujo en todas las hojas
            for w, h in ((440, 956), (390, 844), (320, 568)):
                ctx, pg, e5 = await abrir(b, tema, 0, w, h)
                await pg.evaluate(LIMPIO); await tema_(pg, tema)
                malJ, malK, vistos = [], [], 0
                for hj in HOJAS:
                    await pg.evaluate("closeSheet(true);" + hj); await pg.wait_for_timeout(450)
                    r = await pg.evaluate(HOJA)
                    vistos += len(r['cambiar'])
                    malJ += [[hj, x] for x in r['cambiar'] if abs(x['dif']) > 2]
                    malK += [[hj, x] for x in r['solape']]
                chk(f'J-{tema}-{w}-cambiar-a-la-derecha', vistos > 0 and not malJ, {'cambiarVistos': vistos, 'mal': malJ})
                chk(f'K-{tema}-{w}-dibujo-sin-tapar', not malK and not e5, {'mal': malK, 'errores': e5})
                await ctx.close()
            # E · sin inset
            ctx, pg, e3 = await abrir(b, tema, 0); await tema_(pg, tema)
            m = await pg.evaluate(MED)
            chk(f'E-{tema}-sin-inset', m['encabezado'][1] == 0 and abs(m['arribaDeControles'] - 12) <= 0.5 and not e3, {**m, 'errores': e3})
            await ctx.close()
        await b.close()
    R['FALLAS'] = F
    print(json.dumps(R, ensure_ascii=False, indent=1))
    assert not F, 'falla: ' + ', '.join(F)

asyncio.run(main())
