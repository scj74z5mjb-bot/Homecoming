"""pro_ej.py · prueba independiente de la v7.88 (spec «## 6ag, v7.88 (1 nov) · La hoja del PRO dice qué trae, con un ejemplo»).

Regla 12: la escribió un agente que NO construyó la v7.88, solo desde el texto de 6ag, 6ag.1 y 6ag.2 (y lo que nombran: 6u D4 colores, D5 «te
pasaste», 6q.4 3), sin leer el código nuevo de la hoja (`shPro`, `proEx`). De la app se usa solo lo que se ve:
  · para LLEGAR: el estado en localStorage (arnés de pruebas/v780), la fila del PRO en Tu plata (se toca por su texto, `pf_row` o `pp_off_t`) y
    `shPro()` (como lo nombra 6ag); `I18N` para leer el diccionario; `money()` solo para €, £ y MX$ (con ₡ y $ los montos van escritos a mano);
  · para LEER: el DOM de #sheet (innerText, cajas, estilos calculados), el árbol del lector de pantalla (aria_snapshot) y #bgCard (solo para
    comparar que las cajitas del ejemplo se ven «iguales a las de la tarjeta», 6ag 2).
Las cajitas se encuentran por lo que dicen (el menor elemento que trae los dos montos; sus hijos visibles son las cajitas), no por sus clases.

Qué mide (6ag.2), un caso por función:
  e01-orden      PRO apagado y prendido × ES y EN × día y noche × 320, 390 y 440 px (24 hojas, abiertas tocando la fila del PRO en Tu plata):
                 orden pp_off_1 → «Un ejemplo» → Casa → Gustitos → pp_ex_n → precio (en el DOM y en lo que lee el lector de pantalla); dentro de
                 cada cajita nombre → monto → «de …» o «te pasaste» → barrita; las dos lado a lado y del mismo alto; nada se sale ni se corta (a los
                 lados, dentro de la cajita, y de arriba abajo: cada pieza se puede ver entera al desplazarse y nada la tapa); la barrita de Casa al
                 66,7 % y lisa, la de Gustitos llena y rayada; «te pasaste» en negrita; colores de fábrica de día y de noche (D4); con el PRO prendido
                 la hoja dice lo mismo menos el botón; `shPro()` abre la misma hoja que la fila; las cajitas tienen el estilo de las de #bgCard.
  e02-no-botones las cajitas, «Un ejemplo» y la frase: sin button/a/[role=button]/[data-action]/[tabindex]/[onclick], sin «›», nada enfocable
                 con Tab; tocarlas (clic y toque) no cambia nada: la hoja sigue abierta y es la misma, localStorage y S iguales, el historial igual.
  e03-de-fabrica grupos con otro nombre y otro color, con otros montos y con gastos (PRO prendido, apagado y sin S.pro): el ejemplo dice Casa y
                 Gustitos, ₡100,000, «de ₡300,000», −₡8,900 y «te pasaste», con dorado y violeta (de día y de noche), en ES y EN.
  e04-moneda     con $: $200, «de $600», −$18 (escritos a mano); con ₡ los de arriba; con €, £ y MX$ money(200), money(600), −money(18);
                 el «−» es U+2212 y no hay «-» (U+002D) ni «–» en los montos.
  e05-nombres    pp_ex_t y pp_ex_n en I18N con el texto exacto de 6ag.1; los nombres de pp_ex_n son g_casa, pf_g_com, pf_g_pas, g_familia y
                 pf_g_gus del diccionario, en ese orden, en ES y EN; la frase en pantalla es la del diccionario; los nombres de las cajitas son
                 g_casa y pf_g_gus; paridad de claves ES/EN.
En todos: sin errores de consola ni de página.

Supuestos (nombrados, regla 12):
  · Reloj fijo (28 oct 2026, del arnés de la v7.80) y `reduced_motion='reduce'`; altos de pantalla 568 (320), 844 (390) y 956 (440).
  · «El mismo alto»: ±0,5 px. «Lado a lado»: la misma altura de arriba (±0,5 px) y Casa a la izquierda de Gustitos, a 390 y 440. A 320 se acepta
    también en columna (Casa arriba, del mismo ancho), porque 6m.2 pone toda pareja de cajitas en columna debajo de 360 px y 6ag dice «iguales a
    las de la tarjeta» (que a 320 van en columna): 6ag no lo dice; está en LEEME.md, «Ambiguo». info_menos_de_360 dice qué salió.
  · Barrita al 66,7 % ± 0,5 puntos.
  · «Iguales a las de la tarjeta» no incluye el fondo: 6m.2 c pone las cajitas de las hojas celestes (--accent-soft) y la foto de P2 que eligió
    Wilmer las trae celestes; se exige el celeste del token.
  · La barrita es el elemento de 2 a 16 px de alto y 30 px o más de ancho que tiene un hijo (el relleno); «rayada» es un `gradient` en el relleno
    o en la barrita; el color está en el relleno (fondo o gradiente). El puntito de color, si hay, también tiene que ser el de fábrica.
  · «Iguales a las de bgCaj»: el mismo borde redondeado y relleno de la cajita, y la misma letra (tamaño, peso, color) del nombre, el monto
    y lo de abajo, y el mismo alto de la barrita, que las cajitas de #bgCard con la maqueta de 6u.6 (que dan los mismos números del ejemplo).
  · En inglés los montos con ₡ son los de money() de la app (6ag dice «money(100000)»); se controla que en español money(100000) sea «₡100,000».
No comprobado en iPhone ni en Safari (WebKit no está en el contenedor): solo Chromium, con la letra que haya (corré también con
FONTCONFIG_FILE=$PWD/letra-angosta.conf desde pruebas/).

Uso:
  CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python pruebas/v788/pro_ej.py [carpeta-de-la-app]   # APP=carpeta también
  SOLO=e02 python pruebas/v788/pro_ej.py          # uno o varios (coma)
Cada caso imprime un JSON (ok_* booleanos, info_* datos, _resultado, _comprobaciones); al final, un resumen y `assert`.
"""
import asyncio, copy, json, os, sys, time, traceback

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v787'))
from _g787 import (COLOR_DE_FABRICA, async_playwright, CHROME, FUENTE, esperar, diccionario, norm, gasto, gastos_de, grp_de, ok, CNT)  # noqa: E402
from _v780 import COLOR_HEX, resultado, SOLO, LETRA  # noqa: E402
from _rev780 import aplicar_estado  # noqa: E402
import _ui780 as U  # noqa: E402
from gratis import est6ad, G800, FUERA_JS  # noqa: E402
from _v780 import hacer_nueva, RELOJ  # noqa: E402

MENOS = '−'
# 6ag.1, escritos desde el spec (no del diccionario: una app sin las claves falla en vez de caerse)
TEXTOS_6AG1 = {
    'pp_ex_t': ('Un ejemplo', 'An example'),
    'pp_ex_n': ('Son 5 grupos: Casa, Comida, Pasajes o gasolina, Familia y salud, y Gustitos.',
                'There are 5 groups: Home, Food, Bus fares or gas, Family and health, and Little treats.'),
}
CLAVES_NOMBRES = ['g_casa', 'pf_g_com', 'pf_g_pas', 'g_familia', 'pf_g_gus']
ANCHOS = [(320, 568), (390, 844), (440, 956)]
MAQUETA_S = {'casa': 200000, 'comida': 130000, 'pasajes': 40000, 'familia': 52000, 'gustos': 98900}   # 6u.6: Casa ₡100,000 de ₡300,000, Gustitos −₡8,900


def rgb(h):
    h = h.lstrip('#')
    return 'rgb(%d, %d, %d)' % (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def color(nombre, tema):
    return rgb(COLOR_HEX[nombre][0 if tema == 'light' else 1])


def T6(lang, k):
    return TEXTOS_6AG1[k][0 if lang == 'es' else 1]


# ---------------------------------------------------------------- lo que se espera (escrito desde 6ag)
async def esperado(pg, D, lang, cur='₡'):
    """Los textos del ejemplo. Con ₡ y $ los montos van escritos a mano (6ag.2); con €, £ y MX$, los de money() de la app (6ag: money(200) …)."""
    a = {'p1': norm(D[lang].get('pp_off_1') or ''), 'price': norm(D[lang].get('pp_off_price') or ''),
         't': T6(lang, 'pp_ex_t'), 'n': T6(lang, 'pp_ex_n'),
         'nameC': norm(D[lang].get('g_casa') or ''), 'nameG': norm(D[lang].get('pf_g_gus') or ''), 'over': norm(D[lang].get('bg_over') or '')}
    if cur == '₡' and lang == 'es':
        m1, m3, m8 = '₡100,000', '₡300,000', '₡8,900'
    elif cur == '$' and lang == 'es':
        m1, m3, m8 = '$200', '$600', '$18'
    else:
        div = 1 if cur == '₡' else 500
        m1, m3, m8 = await pg.evaluate("([c,v])=>{const o=S.cur;S.cur=c;const r=v.map(x=>money(x));S.cur=o;return r}", [cur, [100000 / div, 300000 / div, round(8900 / div)]])
        if cur == '$':
            assert (m1, m3, m8) == ('$200', '$600', '$18'), (m1, m3, m8)
    a['amtC'] = norm(m1)
    a['amtG'] = MENOS + norm(m8)
    a['de'] = norm((D[lang].get('bg_de') or '{amount}').replace('{amount}', m3))
    return a


# ---------------------------------------------------------------- leer la hoja (solo el DOM)
LEER_JS = r"""(a)=>{
 const N=s=>String(s==null?'':s).replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
 const sh=document.getElementById('sheet');
 const out={abierta:!!sh&&sh.classList.contains('open'),dn:sh?sh.getAttribute('data-n'):null};
 if(!out.abierta)return out;
 const vis=e=>{const r=e.getBoundingClientRect(),q=getComputedStyle(e);return r.width>0&&r.height>0&&q.visibility!=='hidden'&&q.display!=='none'&&+q.opacity>0};
 const R=e=>{const r=e.getBoundingClientRect();return {l:r.left,t:r.top,r:r.right,b:r.bottom,w:r.width,h:r.height}};
 const all=[...sh.querySelectorAll('*')].filter(vis);
 const menor=(pred,raiz)=>{const c=(raiz?[...raiz.querySelectorAll('*')].filter(vis):all).filter(pred);return c.filter(e=>!c.some(o=>o!==e&&e.contains(o)))[0]||null};
 const igual=T=>e=>N(e.textContent)===T;
 const antes=(x,y)=>!!(x&&y&&x!==y&&(x.compareDocumentPosition(y)&Node.DOCUMENT_POSITION_FOLLOWING));
 out.texto=N(sh.innerText);
 const body=sh.querySelector('#sheetBody')||sh;
 out.texto_sin_botones=N([...body.querySelectorAll('*')].filter(e=>!e.closest('button,[role=button],a')&&e.children.length===0).map(e=>e.textContent).join(' '));
 out.botones=[...sh.querySelectorAll('button,[role=button]')].filter(vis).map(b=>N(b.textContent));
 const P1=menor(igual(a.p1)),PR=menor(igual(a.price)),T=menor(igual(a.t)),NN=menor(igual(a.n));
 out.hay={p1:!!P1,precio:!!PR,t:!!T,n:!!NN};
 const cont=menor(e=>{const s=N(e.textContent);return s.includes(a.amtC)&&s.includes(a.amtG)});
 out.hay.cont=!!cont;
 document.querySelectorAll('[data-e788]').forEach(e=>e.removeAttribute('data-e788'));
 if(cont)cont.setAttribute('data-e788','cont'); if(T)T.setAttribute('data-e788','t'); if(NN)NN.setAttribute('data-e788','n');
 const caj=cont?[...cont.children].filter(vis):[];
 out.n_cajitas=caj.length;
 caj.forEach((c,i)=>c.setAttribute('data-e788','c'+i));
 out.orden={p1_t:antes(P1,T),t_cont:antes(T,cont),cont_n:antes(cont,NN),n_precio:antes(NN,PR),p1_precio:antes(P1,PR),
   casa_gus:caj.length===2&&antes(caj[0],caj[1])};
 // las dos van entre pp_off_1 y el precio, y fuera de la frase
 out.orden.cont_fuera_de_frases=!!cont&&!!P1&&!!NN&&!cont.contains(P1)&&!cont.contains(NN)&&!(T&&cont.contains(T));
 const bgv=e=>{const q=getComputedStyle(e);return {bc:q.backgroundColor,bi:q.backgroundImage}};
 const leeCaja=(c,nombre,monto)=>{
   const o={texto:N(c.textContent),visto:N(c.innerText),r:R(c)};
   const nm=menor(igual(nombre),c), nu=menor(igual(monto),c);
   o.nombre=nm?N(nm.textContent):N((c.innerText||'').split('\n')[0]); o.hay_nombre=!!nm; o.hay_monto=!!nu;
   const barras=[...c.querySelectorAll('*')].filter(e=>{if(!vis(e))return false;const r=e.getBoundingClientRect();return r.height>=2&&r.height<=16&&r.width>=30&&e.firstElementChild});
   const bar=barras[barras.length-1]||null, fill=bar?bar.firstElementChild:null;
   o.hay_barra=!!bar&&!!fill;
   if(bar&&fill){const rb=bar.getBoundingClientRect(),rf=fill.getBoundingClientRect();o.llena=Math.round(rf.width/rb.width*10000)/100;
     o.bar=bgv(bar);o.fill=bgv(fill);o.bar_h=Math.round(rb.height*10)/10;o.bar_r=R(bar);}
   const dots=[...c.querySelectorAll('*')].filter(e=>{if(!vis(e)||e===bar||e===fill)return false;const r=e.getBoundingClientRect();return r.width<=14&&Math.abs(r.width-r.height)<0.6&&getComputedStyle(e).backgroundColor!=='rgba(0, 0, 0, 0)'});
   o.dot=dots.length?getComputedStyle(dots[0]).backgroundColor:null;
   // orden dentro de la cajita: nombre, monto, lo de abajo, barrita
   o.orden_dentro=!!(nm&&nu&&bar&&antes(nm,nu)&&antes(nu,bar)&&R(nm).t<R(nu).t&&R(nu).b<=R(bar).t+0.5);
   const neg=[...c.querySelectorAll('*')].filter(e=>vis(e)&&N(e.textContent)===a.over);
   o.negrita=neg.some(e=>+getComputedStyle(e).fontWeight>=600);
   o.hay_over=neg.length>0;
   o.sub=N(o.visto.replace(o.nombre,'').replace(monto,''));
   // nada se sale de la cajita ni se corta adentro
   const rc=c.getBoundingClientRect(); o.fuera=[];
   for(const e of c.querySelectorAll('*')){if(!vis(e))continue;const r=e.getBoundingClientRect();
     if(r.left<rc.left-0.5||r.right>rc.right+0.5||r.top<rc.top-0.5||r.bottom>rc.bottom+0.5)o.fuera.push('sale:'+e.tagName+':'+N(e.textContent).slice(0,20));
     if(N(e.textContent)&&e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).overflowX!=='visible')o.fuera.push('corta:'+e.tagName+':'+N(e.textContent).slice(0,20));}
   // estilos para comparar con #bgCard
   const st=(e,ps)=>{if(!e)return null;const q=getComputedStyle(e);return ps.map(p=>q[p]).join('|')};
   o.fondo=getComputedStyle(c).backgroundColor;
   o.estilo={caja:st(c,['borderTopLeftRadius','paddingLeft','paddingTop']),nombre:st(nm,['fontSize','fontWeight','color','textTransform','letterSpacing']),
     monto:st(nu,['fontSize','fontWeight','color']),barra:bar?o.bar_h+'|'+getComputedStyle(bar).backgroundColor+'|'+getComputedStyle(bar).borderTopLeftRadius:null};
   o.oculto_al_lector=[nm,nu].some(e=>e&&e.closest('[aria-hidden="true"]'));
   return o};
 out.cajitas=caj.length>=2?[leeCaja(caj[0],a.nameC,a.amtC),leeCaja(caj[1],a.nameG,a.amtG)]:caj.map(c=>({texto:N(c.textContent)}));
 // lo que no se toca: ni en las cajitas, ni en «Un ejemplo», ni en la frase
 const zona=[cont,T,NN].filter(Boolean);
 const SEL='button,a,input,select,textarea,summary,[role=button],[role=link],[data-action],[tabindex],[onclick],[contenteditable]';
 out.tocables=[];
 for(const z of zona){for(const e of [z,...z.querySelectorAll('*')])if(e.matches(SEL))out.tocables.push(e.tagName+'['+[...e.attributes].map(x=>x.name).join(',')+']');
   const up=z.parentElement&&z.parentElement.closest(SEL); if(up&&sh.contains(up)&&up!==sh)out.tocables.push('dentro de '+up.tagName);}
 out.chev=zona.some(z=>z.textContent.includes('›'));
 out.cursor=caj.map(c=>getComputedStyle(c).cursor);
 out.eyebrow_clase=T?T.classList.contains('eyebrow'):null;
 // 6m.2 c: en las hojas las cajitas son celestes (--accent-soft); se lee el color que da ese token en esta página
 const tmp=document.createElement('div');tmp.style.cssText='position:absolute;width:1px;height:1px;background:var(--accent-soft)';sh.appendChild(tmp);
 out.celeste=getComputedStyle(tmp).backgroundColor;tmp.remove();
 return out}"""

# de arriba abajo: cada pieza se puede ver entera al desplazarse y nada la tapa
ALCANZA_JS = r"""(H)=>{const bad=[];const piezas=[...document.querySelectorAll('[data-e788]')];
 const sh=document.getElementById('sheet');piezas.push(...[...sh.querySelectorAll('button')].filter(b=>b.getBoundingClientRect().width>0&&!b.closest('#fullBar')));
 for(const e of piezas){e.scrollIntoView({block:'center'});const r=e.getBoundingClientRect();
   if(r.top<-0.5||r.bottom>H+0.5)bad.push('no cabe:'+(e.getAttribute('data-e788')||e.textContent.trim().slice(0,20))+':'+Math.round(r.top)+'-'+Math.round(r.bottom));
   const x=r.left+r.width/2,y=r.top+Math.min(r.height/2,r.height-2);const f=document.elementFromPoint(x,y);
   if(!f||!(f===e||e.contains(f)))bad.push('tapada:'+(e.getAttribute('data-e788')||e.textContent.trim().slice(0,20))+':'+(f?f.tagName+'.'+f.className:'nada'));}
 const s=document.getElementById('sheet');if(s)s.scrollTop=0;const b=document.getElementById('sheetBody');if(b)b.scrollTop=0;window.scrollTo(0,0);
 return bad}"""

CAJA_TARJETA_JS = r"""()=>{const N=s=>String(s==null?'':s).replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
 const st=(e,ps)=>{if(!e)return null;const q=getComputedStyle(e);return ps.map(p=>q[p]).join('|')};
 const r={};for(const g of ['casa','gustos']){const c=document.querySelector('#bgCard [data-g="'+g+'"]');if(!c){r[g]=null;continue}
  const hojas=[...c.querySelectorAll('*')].filter(e=>e.getBoundingClientRect().width>0);
  const txt=hojas.filter(e=>N(e.textContent)&&![...e.children].some(k=>N(k.textContent)));
  const nm=txt[0]||null,nu=txt[1]||null;
  const bar=hojas.filter(e=>{const q=e.getBoundingClientRect();return q.height>=2&&q.height<=16&&q.width>=30&&e.firstElementChild}).pop()||null;
  r[g]={texto:N(c.textContent),nombre_txt:nm?N(nm.textContent):null,monto_txt:nu?N(nu.textContent):null,
   estilo:{caja:st(c,['borderTopLeftRadius','paddingLeft','paddingTop']),nombre:st(nm,['fontSize','fontWeight','color','textTransform','letterSpacing']),
    monto:st(nu,['fontSize','fontWeight','color']),barra:bar?(Math.round(bar.getBoundingClientRect().height*10)/10)+'|'+getComputedStyle(bar).backgroundColor+'|'+getComputedStyle(bar).borderTopLeftRadius:null}}}
 return r}"""

FOTO_JS = r"""()=>{let ls={};try{for(let i=0;i<localStorage.length;i++){const k=localStorage.key(i);ls[k]=localStorage.getItem(k)}}catch(e){ls={err:String(e)}}
 const sh=document.getElementById('sheet');const N=s=>String(s==null?'':s).replace(/\s+/g,' ').trim();
 const cf=document.getElementById('confirm');const to=document.getElementById('toast');
 return {ls:JSON.stringify(ls),S:JSON.stringify(S),abierta:!!sh&&sh.classList.contains('open'),dn:sh?sh.getAttribute('data-n'):null,
   texto:sh?N(sh.innerText):'',hist:history.length,href:location.href,confirm:!!cf&&cf.classList.contains('open'),
   toast:to&&getComputedStyle(to).opacity!=='0'&&to.offsetParent!==null?N(to.textContent):''}}"""


async def leer(pg, a):
    return await pg.evaluate(LEER_JS, a)


async def abrir_por_fila(pg, D, lang, on):
    """Toca la fila del PRO en Tu plata: «Presupuesto por grupo» (apagado) o «Presupuesto PRO · Activo» (prendido)."""
    txt = D[lang].get('pf_row' if not on else 'pp_off_t') or ''
    toco = await U.tocar(pg, norm(txt), exacto=False, dentro='#view', espera=700)
    return toco


async def abrir_shpro(pg):
    await pg.evaluate("()=>{try{closeSheet(true)}catch(_){}shPro()}")
    await esperar(pg, 700)


# ---------------------------------------------------------------- comprobaciones de una hoja
def revisar(R, rd, a, tema, etq, W):
    """Lo que vale para cualquier hoja del PRO abierta: orden, cajitas, medidas, barritas y colores."""
    I = lambda x: (lambda: f'{etq} {x() if callable(x) else x}')   # noqa: E731
    ok(R, 'hoja_abierta', rd.get('abierta') and rd.get('dn') in (None, 'pro'), I(lambda: rd.get('dn')))
    if not rd.get('abierta'):
        return
    for k in ('p1', 'precio', 't', 'n', 'cont'):
        ok(R, 'hay_' + k, rd['hay'].get(k), I(lambda: rd.get('texto', '')[:400]))
    for k, v in rd.get('orden', {}).items():
        ok(R, 'orden_' + k, v, I(lambda: rd.get('texto', '')[:400]))
    ok(R, 'dos_cajitas', rd.get('n_cajitas') == 2, I(lambda: (rd.get('n_cajitas'), [c.get('texto') for c in rd.get('cajitas', [])])))
    cj = rd.get('cajitas') or []
    if len(cj) < 2 or 'r' not in cj[0]:
        return
    c, g = cj[0], cj[1]
    ok(R, 'casa_nombre', c['hay_nombre'] and c['nombre'] == a['nameC'], I(lambda: (c['nombre'], a['nameC'])))
    ok(R, 'gustitos_nombre', g['hay_nombre'] and g['nombre'] == a['nameG'], I(lambda: (g['nombre'], a['nameG'])))
    ok(R, 'casa_monto', c['hay_monto'], I(lambda: (c['visto'], a['amtC'])))
    ok(R, 'gustitos_monto', g['hay_monto'], I(lambda: (g['visto'], a['amtG'])))
    ok(R, 'casa_de', c['sub'] == a['de'], I(lambda: (c['sub'], a['de'])))
    ok(R, 'gustitos_te_pasaste', g['sub'] == a['over'] and g['hay_over'], I(lambda: (g['sub'], a['over'])))
    ok(R, 'te_pasaste_en_negrita', g['negrita'], etq)
    ok(R, 'casa_sin_te_pasaste', not c['hay_over'] and a['over'] not in c['texto'], I(lambda: c['texto']))
    for nom, x in (('casa', c), ('gustitos', g)):
        ok(R, f'{nom}_orden_dentro', x['orden_dentro'], I(lambda: x['visto']))
        ok(R, f'{nom}_hay_barrita', x['hay_barra'], I(lambda: x['visto']))
        ok(R, f'{nom}_nada_se_sale_de_la_cajita', not x['fuera'], I(lambda: x['fuera'][:4]))
        ok(R, f'{nom}_se_lee_con_el_lector', not x['oculto_al_lector'], etq)
    # lado a lado y del mismo alto. Debajo de 360 px, 6m.2 pone las cajitas en columna (Casa arriba, del mismo ancho): spec 6ag «Forma» (7658245a)
    if W >= 360:
        ok(R, 'lado_a_lado', abs(c['r']['t'] - g['r']['t']) <= 0.5 and c['r']['r'] <= g['r']['l'] + 0.5, I(lambda: (c['r'], g['r'])))
    else:
        lado = abs(c['r']['t'] - g['r']['t']) <= 0.5 and c['r']['r'] <= g['r']['l'] + 0.5
        columna = c['r']['b'] <= g['r']['t'] + 0.5 and abs(c['r']['l'] - g['r']['l']) <= 0.5 and abs(c['r']['w'] - g['r']['w']) <= 0.5
        R['info_menos_de_360'] = 'lado a lado' if lado else ('en columna (6m.2)' if columna else 'otra cosa')
        ok(R, 'menos_de_360_en_columna_6ag', columna, I(lambda: (c['r'], g['r'])))  # spec 6ag (7658245a): en columna por debajo de 360
    ok(R, 'celestes_como_las_de_las_hojas', c['fondo'] == rd.get('celeste') and g['fondo'] == rd.get('celeste'), I(lambda: (c['fondo'], g['fondo'], rd.get('celeste'))))
    ok(R, 'mismo_alto', abs(c['r']['h'] - g['r']['h']) <= 0.5, I(lambda: (round(c['r']['h'], 2), round(g['r']['h'], 2))))
    ok(R, 'dentro_de_la_pantalla', c['r']['l'] >= -0.5 and g['r']['r'] <= W + 0.5, I(lambda: (c['r'], g['r'])))
    if c['hay_barra'] and g['hay_barra']:
        ok(R, 'casa_barrita_66_7', abs(c['llena'] - 66.7) <= 0.5, I(lambda: c['llena']))
        ok(R, 'casa_barrita_lisa', 'gradient' not in (c['fill']['bi'] + c['bar']['bi']), I(lambda: c['fill']))
        ok(R, 'gustitos_barrita_llena', abs(g['llena'] - 100) <= 0.5, I(lambda: g['llena']))
        ok(R, 'gustitos_barrita_rayada', 'gradient' in (g['fill']['bi'] + g['bar']['bi']), I(lambda: (g['fill'], g['bar'])))
        dor, vio = color('dorado', tema), color('violeta', tema)
        ok(R, 'casa_color_dorado', c['fill']['bc'] == dor or dor in c['fill']['bi'], I(lambda: (c['fill'], dor)))
        ok(R, 'gustitos_color_violeta', g['fill']['bc'] == vio or vio in g['fill']['bi'], I(lambda: (g['fill'], vio)))
        ok(R, 'puntito_de_fabrica', (c['dot'] in (None, dor)) and (g['dot'] in (None, vio)), I(lambda: (c['dot'], g['dot'], dor, vio)))
        ok(R, 'mismo_alto_de_barrita', abs(c['bar_r']['t'] - g['bar_r']['t']) <= 0.5 or abs(c['bar_r']['b'] - c['r']['b'] - (g['bar_r']['b'] - g['r']['b'])) <= 0.5, I(lambda: (c['bar_r'], g['bar_r'])))


async def con_estado(pg, est, tema, lang, tab='savings', espera=200):
    e = copy.deepcopy(est); e['theme'] = tema; e['lang'] = lang
    await aplicar_estado(pg, e, RELOJ, tab=tab, espera=espera)


# ================================================================ e01
async def e01(nueva):
    R = {}
    gs = gastos_de(MAQUETA_S, '2026-10-26')
    estados = {False: est6ad(on=False), True: est6ad(on=True, grp=G800, gastos=gs)}
    n_hojas = 0
    for tema in ('light', 'dark'):
        for W, H in ANCHOS:
            ctx, pg, errs = await nueva(W, H, est6ad(), tema=tema)
            D = await diccionario(pg)
            ok(R, 'money_es_100000', await pg.evaluate("()=>money(100000)") == '₡100,000')
            for lang in ('es', 'en'):
                a = await esperado(pg, D, lang)
                texto_on_off = {}
                for on in (False, True):
                    etq = f'[{"prendido" if on else "apagado"} {lang} {tema} {W}]'
                    await con_estado(pg, estados[on], tema, lang)
                    tarjeta = await pg.evaluate(CAJA_TARJETA_JS) if on else None
                    toco = await abrir_por_fila(pg, D, lang, on)
                    ok(R, 'fila_del_pro_abre', toco, etq)
                    rd = await leer(pg, a); n_hojas += 1
                    revisar(R, rd, a, tema, etq, W)
                    bad = await pg.evaluate(FUERA_JS, {'W': W, 'raices': ['#sheet']})
                    ok(R, 'nada_se_sale_de_la_pantalla', not bad, lambda: f'{etq} {bad[:4]}')
                    bad2 = await pg.evaluate(ALCANZA_JS, H)
                    ok(R, 'de_arriba_abajo_se_ve_entero', not bad2, lambda: f'{etq} {bad2[:4]}')
                    # el lector de pantalla: «Un ejemplo», Casa, monto, «de …», Gustitos, monto, «te pasaste», la frase; nada de eso es un botón
                    try:
                        ar = await pg.locator('#sheet').aria_snapshot()
                    except Exception as ex:
                        ar = 'ERR ' + str(ex)
                    sec = [a['p1'], a['t'], a['nameC'], a['amtC'], a['de'], a['nameG'], a['amtG'], a['over'], a['n'], a['price']]
                    pos, ix = [], 0
                    for s in sec:
                        j = ar.find(s.replace('"', ''), ix)
                        pos.append(j)
                        ix = j + 1 if j >= 0 else ix
                    ok(R, 'lector_en_orden', all(p >= 0 for p in pos) and pos == sorted(pos), lambda: f'{etq} {list(zip(sec, pos))} {ar[:500]!r}')
                    lineas_boton = [l for l in ar.splitlines() if ('button' in l or 'link' in l) and any(x in l for x in (a['amtC'], a['amtG'], a['t'], a['nameG']))]
                    ok(R, 'lector_no_lo_lee_como_boton', not lineas_boton, lambda: f'{etq} {lineas_boton}')
                    texto_on_off[on] = (rd.get('texto_sin_botones'), [(round(x['r']['l'], 1), round(x['r']['t'], 1), round(x['r']['h'], 1)) for x in (rd.get('cajitas') or []) if 'r' in x])
                    # shPro() abre la misma hoja que la fila
                    t_fila = rd.get('texto')
                    await abrir_shpro(pg)
                    rd2 = await leer(pg, a)
                    ok(R, 'shpro_igual_que_la_fila', rd2.get('texto') == t_fila, lambda: f'{etq} {rd2.get("texto", "")[:200]!r} ≠ {(t_fila or "")[:200]!r}')
                    ok(R, 'eyebrow_un_ejemplo', rd.get('eyebrow_clase') is True, lambda: f'{etq} {rd.get("eyebrow_clase")}')
                    # «iguales a las de la tarjeta» (6ag 2): con la maqueta de 6u.6 #bgCard da los mismos números que el ejemplo
                    if on and tarjeta and rd.get('cajitas') and 'estilo' in rd['cajitas'][0]:
                        for i, gid in ((0, 'casa'), (1, 'gustos')):
                            tc = tarjeta.get(gid)
                            ok(R, 'tarjeta_de_control_existe', tc is not None, etq)
                            if not tc:
                                continue
                            ok(R, 'tarjeta_de_control_mismos_textos', tc['nombre_txt'] == rd['cajitas'][i]['nombre'] and tc['monto_txt'] in (a['amtC'], a['amtG']),
                               lambda: f'{etq} {gid} {tc["nombre_txt"]} {tc["monto_txt"]}')
                            for parte in ('caja', 'nombre', 'monto', 'barra'):
                                ve, vt = rd['cajitas'][i]['estilo'][parte], tc['estilo'][parte]
                                ok(R, f'igual_a_la_tarjeta_{parte}', ve == vt, lambda: f'{etq} {gid} {parte}: hoja {ve} ≠ tarjeta {vt}')
                    await U.cerrar_todo(pg, 200)
                # PRO prendido o apagado: la hoja es la misma, solo cambia el botón
                ok(R, 'prendido_y_apagado_igual_menos_el_boton', texto_on_off[False] == texto_on_off[True],
                   lambda: f'[{lang} {tema} {W}] {texto_on_off[False]} ≠ {texto_on_off[True]}')
            R.setdefault('errores', []).extend(errs)
            await ctx.close()
    R['info_hojas_revisadas'] = n_hojas
    ok(R, 'se_revisaron_24_hojas', n_hojas == 24)
    return R


# ================================================================ e02
async def e02(nueva):
    R = {}
    gs = gastos_de(MAQUETA_S, '2026-10-26')
    casos = [('apagado', est6ad(on=False, gastos=[gasto(1, '2026-10-26', 5000, 'comida')])), ('prendido', est6ad(on=True, grp=G800, gastos=gs))]
    for tema in ('light', 'dark'):
        for W, H in ((320, 568), (390, 844)):
            ctx, pg, errs = await nueva(W, H, est6ad(), tema=tema)
            D = await diccionario(pg)
            for lang in ('es', 'en'):
                a = await esperado(pg, D, lang)
                for nom, est in casos:
                    etq = f'[{nom} {lang} {tema} {W}]'
                    await con_estado(pg, est, tema, lang)
                    await abrir_por_fila(pg, D, lang, nom == 'prendido')
                    rd = await leer(pg, a)
                    ok(R, 'hay_ejemplo', rd.get('abierta') and rd.get('hay', {}).get('cont') and rd.get('n_cajitas') == 2, lambda: f'{etq} {rd.get("texto", "")[:300]!r}')
                    ok(R, 'sin_botones_ni_tabindex', not rd.get('tocables'), lambda: f'{etq} {rd.get("tocables")}')
                    ok(R, 'sin_flechita', rd.get('chev') is False, etq)
                    R.setdefault('info_cursor', set()).update(rd.get('cursor') or [])
                    # Tab: nada del ejemplo se enfoca (se pasa dos veces por toda la hoja)
                    await pg.evaluate("()=>{const s=document.getElementById('sheet');if(s)s.focus()}")
                    focos, en_ejemplo = [], []
                    for _ in range(24):
                        await pg.keyboard.press('Tab')
                        f = await pg.evaluate("""()=>{const e=document.activeElement;if(!e)return null;const z=e.closest('[data-e788]');
                          return {tag:e.tagName,t:(e.textContent||'').trim().slice(0,24),zona:z?z.getAttribute('data-e788'):null}}""")
                        focos.append(f)
                        if f and f.get('zona'):
                            en_ejemplo.append(f)
                    ok(R, 'tab_no_entra_al_ejemplo', not en_ejemplo, lambda: f'{etq} {en_ejemplo[:3]}')
                    ok(R, 'tab_si_recorre_la_hoja', any(f and f['tag'] == 'BUTTON' for f in focos), lambda: f'{etq} {focos[:6]}')   # control: Tab sí se mueve
                    # tocar: clic y toque en cada cajita, en «Un ejemplo» y en la frase
                    if rd.get('n_cajitas') == 2:
                        antes = await pg.evaluate(FOTO_JS)
                        for z in ('c0', 'c1', 't', 'n'):
                            for modo in ('clic', 'toque'):
                                caja = await pg.evaluate("""(z)=>{const e=document.querySelector('[data-e788="'+z+'"]');if(!e)return null;e.scrollIntoView({block:'center'});
                                  const r=e.getBoundingClientRect();return {x:r.left+r.width/2,y:r.top+r.height/2,x2:r.left+6,y2:r.top+6}}""", z)
                                if not caja:
                                    ok(R, 'pieza_para_tocar_' + z, False, etq)
                                    continue
                                for (x, y) in ((caja['x'], caja['y']), (caja['x2'], caja['y2'])):
                                    if modo == 'clic':
                                        await pg.mouse.click(x, y)
                                    else:
                                        await pg.touchscreen.tap(x, y)
                                    await esperar(pg, 300)
                                despues = await pg.evaluate(FOTO_JS)
                                cambio = [k for k in antes if k != 'texto' and antes[k] != despues[k]]
                                if antes['texto'] != despues['texto']:
                                    cambio.append('texto')
                                ok(R, 'tocar_no_cambia_nada', not cambio, lambda: f'{etq} {z} {modo}: cambió {cambio} · {despues["dn"]} {despues["texto"][:120]!r}')
                                ok(R, 'la_hoja_sigue_abierta', despues['abierta'] and despues['dn'] == antes['dn'], lambda: f'{etq} {z} {modo}: {despues["dn"]}')
                                if cambio:   # volver a dejar la hoja como estaba para el resto
                                    await con_estado(pg, est, tema, lang)
                                    await abrir_por_fila(pg, D, lang, nom == 'prendido')
                                    await leer(pg, a)
                                    antes = await pg.evaluate(FOTO_JS)
                    await U.cerrar_todo(pg, 200)
            R.setdefault('errores', []).extend(errs)
            await ctx.close()
    R['info_cursor'] = sorted(R.get('info_cursor', []))
    return R


# ================================================================ e03
NOMBRES_PROPIOS = {'casa': 'Mi rancho', 'comida': 'Súper Ana', 'pasajes': 'Buseta Ana', 'familia': 'Mamá Ana', 'gustos': 'Antojos'}
COLORES_PROPIOS = {'casa': 'violeta', 'comida': 'celeste', 'pasajes': 'rosado', 'familia': 'verde', 'gustos': 'dorado'}
MONTOS_PROPIOS = {'casa': 400000, 'comida': 150000, 'pasajes': 100000, 'familia': 50000, 'gustos': 100000}   # Σ = 800,000


async def e03(nueva):
    R = {}
    grp = grp_de(MONTOS_PROPIOS, NOMBRES_PROPIOS, COLORES_PROPIOS)
    gs = [gasto(1, '2026-10-25', 50000, 'casa', 'Alquiler'), gasto(2, '2026-10-26', 200000, 'gustos', 'Tele'), gasto(3, '2026-10-27', 12345, 'otros', 'X')]
    casos = []
    for on in (True, False):
        e = est6ad(on=on, gastos=gs); e['pro']['grp'] = copy.deepcopy(grp)
        casos.append(('prendido' if on else 'apagado', e, on))
    e = est6ad(on=False, pro=False); casos.append(('sin S.pro', e, False))
    for tema in ('light', 'dark'):
        ctx, pg, errs = await nueva(390, 844, est6ad(), tema=tema)
        D = await diccionario(pg)
        for lang in ('es', 'en'):
            a = await esperado(pg, D, lang)
            for nom, est, on in casos:
                etq = f'[{nom} {lang} {tema}]'
                await con_estado(pg, est, tema, lang)
                if on:   # control: la tarjeta de la persona sí dice sus nombres (si no, la prueba no prueba nada)
                    vista = norm(await pg.evaluate("()=>(document.getElementById('bgCard')||{}).innerText||''"))
                    ok(R, 'control_la_tarjeta_dice_mi_rancho', 'Mi rancho' in vista and 'Antojos' in vista, lambda: f'{etq} {vista[:200]!r}')
                await abrir_por_fila(pg, D, lang, on)
                rd = await leer(pg, a)
                revisar(R, rd, a, tema, etq, 390)
                t = rd.get('texto', '')
                ok(R, 'no_dice_mis_nombres', not any(x in t for x in NOMBRES_PROPIOS.values()), lambda: f'{etq} {t[:300]!r}')
                ok(R, 'no_dice_mis_montos', not any(x in t for x in ('₡350,000', '₡400,000', MENOS + '₡100,000', '₡12,345', '₡50,000')), lambda: f'{etq} {t[:300]!r}')
                await U.cerrar_todo(pg, 200)
        R.setdefault('errores', []).extend(errs)
        await ctx.close()
    return R


# ================================================================ e04
async def e04(nueva):
    R = {}
    for tema in ('light', 'dark'):
        ctx, pg, errs = await nueva(390, 844, est6ad(), tema=tema)
        D = await diccionario(pg)
        for cur in ('$', '₡', '€', '£', 'MX$'):
            for lang in ('es', 'en'):
                a = await esperado(pg, D, lang, cur)
                if cur == '$' and lang == 'es':
                    ok(R, 'dolares_a_mano', (a['amtC'], a['de'], a['amtG']) == ('$200', 'de $600', MENOS + '$18'), lambda: a)
                if cur == '₡' and lang == 'es':
                    ok(R, 'colones_a_mano', (a['amtC'], a['de'], a['amtG']) == ('₡100,000', 'de ₡300,000', MENOS + '₡8,900'), lambda: a)
                for on in (False, True):
                    etq = f'[{cur} {lang} {"prendido" if on else "apagado"} {tema}]'
                    est = est6ad(on=on, grp=G800 if on else None, gastos=gastos_de(MAQUETA_S, '2026-10-26') if on else [], cur=cur)
                    await con_estado(pg, est, tema, lang)
                    await abrir_por_fila(pg, D, lang, on)
                    rd = await leer(pg, a)
                    revisar(R, rd, a, tema, etq, 390)
                    cj = rd.get('cajitas') or []
                    tx = ' '.join(x.get('texto', '') for x in cj)
                    ok(R, 'menos_es_u2212', MENOS in tx and '-' not in tx and '–' not in tx, lambda: f'{etq} {tx!r} {[hex(ord(ch)) for ch in tx if not ch.isalnum() and ch not in " ,.$₡€£"]}')
                    if cur != '₡':
                        ok(R, 'sin_montos_en_colones', '100,000' not in tx and '300,000' not in tx and '8,900' not in tx, lambda: f'{etq} {tx!r}')
                    await U.cerrar_todo(pg, 200)
        R.setdefault('errores', []).extend(errs)
        await ctx.close()
    return R


# ================================================================ e05
async def e05(nueva):
    R = {}
    ctx, pg, errs = await nueva(390, 844, est6ad())
    D = await diccionario(pg)
    ok(R, 'paridad_claves', set(D['es']) == set(D['en']), lambda: sorted(set(D['es']) ^ set(D['en']))[:10])
    for lang in ('es', 'en'):
        for k in TEXTOS_6AG1:
            ok(R, f'{lang}_{k}_como_6ag1', D[lang].get(k) == T6(lang, k), lambda: f'{lang} {k}: {D[lang].get(k)!r} ≠ {T6(lang, k)!r}')
        nombres = [D[lang].get(k) for k in CLAVES_NOMBRES]
        ok(R, f'{lang}_hay_los_5_nombres', all(nombres), lambda: list(zip(CLAVES_NOMBRES, nombres)))
        frase = D[lang].get('pp_ex_n') or ''
        if all(nombres):
            armada = ('Son 5 grupos: {}, {}, {}, {}, y {}.' if lang == 'es' else 'There are 5 groups: {}, {}, {}, {}, and {}.').format(*nombres)
            ok(R, f'{lang}_frase_con_los_nombres_del_diccionario', frase == armada, lambda: f'{lang}: {frase!r} ≠ {armada!r}')
            pos = [frase.find(n) for n in nombres]
            ok(R, f'{lang}_nombres_en_orden', all(p >= 0 for p in pos) and pos == sorted(pos), lambda: f'{lang}: {list(zip(nombres, pos))}')
        # en pantalla: la frase es la del diccionario y los nombres de las cajitas son g_casa y pf_g_gus
        await con_estado(pg, est6ad(on=False), 'light', lang)
        await abrir_por_fila(pg, D, lang, False)
        a = await esperado(pg, D, lang)
        rd = await leer(pg, a)
        ok(R, f'{lang}_frase_en_pantalla', rd.get('hay', {}).get('n') and norm(frase) in rd.get('texto', ''), lambda: f'{lang}: {rd.get("texto", "")[:300]!r}')
        ok(R, f'{lang}_un_ejemplo_en_pantalla', rd.get('hay', {}).get('t'), lambda: f'{lang}: {rd.get("texto", "")[:300]!r}')
        cj = rd.get('cajitas') or []
        ok(R, f'{lang}_nombres_de_las_cajitas', len(cj) == 2 and cj[0].get('nombre') == norm(D[lang]['g_casa']) and cj[1].get('nombre') == norm(D[lang]['pf_g_gus']),
           lambda: f'{lang}: {[x.get("nombre") or x.get("texto") for x in cj]}')
        await U.cerrar_todo(pg, 200)
    R['errores'] = errs
    await ctx.close()
    return R


CASOS = [('e01-orden', e01), ('e02-no-botones', e02), ('e03-de-fabrica', e03), ('e04-moneda', e04), ('e05-nombres', e05)]


async def correr():
    fallan, resumen = [], {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        nueva = hacer_nueva(b)
        for nombre, fn in CASOS:
            if SOLO and nombre not in SOLO and nombre.split('-')[0] not in SOLO:
                continue
            c0, t0 = CNT[0], time.time()
            try:
                R = await fn(nueva)
            except Exception as ex:
                R = {'excepcion': (type(ex).__name__ + ': ' + (str(ex).splitlines() or [''])[0])[:400],
                     'traza': [l.strip() for l in traceback.format_exc().splitlines() if 'pro_ej' in l][-4:]}
            R['_comprobaciones'] = CNT[0] - c0
            malos = resultado(R)
            R['_resultado'] = 'PASA' if not malos else 'FALLA: ' + ', '.join(malos[:25]) + (f' (y {len(malos) - 25} más)' if len(malos) > 25 else '')
            R['_segundos'] = round(time.time() - t0, 1)
            resumen[nombre] = (R['_resultado'][:200], R['_comprobaciones'])
            print(json.dumps({'caso': nombre, 'app': FUENTE, 'letra': LETRA, **R}, ensure_ascii=False, indent=1, default=str)); sys.stdout.flush()
            if malos:
                fallan.append(nombre)
        await b.close()
    print(json.dumps({'resumen': 'v7.88 · pro_ej.py', 'app': FUENTE, 'comprobaciones_en_total': CNT[0], 'fallan': fallan,
                      'por_caso': {k: v[1] for k, v in resumen.items()}}, ensure_ascii=False)); sys.stdout.flush()
    assert not fallan, 'v7.88 pro_ej.py falla: ' + ', '.join(fallan)


if __name__ == '__main__':
    asyncio.run(correr())
