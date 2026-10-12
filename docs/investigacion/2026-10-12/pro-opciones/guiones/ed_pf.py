# Página de opciones del PRO (12 oct): las variantes de PF1, PF2 (2a y 2b), PF3, PF4 y PF6 sobre la maqueta P, en una sola copia con selector.
# Parte de maq-P/index.sinwebp.html (la P, md5 1179a92a…, sin la línea const WEBP=) y escribe maq-PF/index.sinwebp.html. Se puede repetir.
# Después: python3 armar_app.py PF (pone la línea WEBP otra vez en su lugar).
# Selector: la variable PFV (también ?pf=e-a,c-a,w-1,q-a,t-b,y-si en la dirección):
#   e (PF1, entrada al PRO): p (como la P) · a · b · c
#   c (PF2a, ¿cuenta de una?): p · a (cuenta de una) · b (por confirmar)
#   w (PF2b, lo gastado en Tu plata): p (la tarjeta de la P con «Gasto de hoy») · 1 (una línea) · 2 (barra de la semana) · 3 (cuadre de la semana)
#   q (PF3, por quincena): p · a (dos cajitas) · b (una fila en «Tu mes») · c (barra partida en dos)
#   t (PF4, Tu plata más corta): p · a · b · c   (con t distinto de p, la copia usa PF2·1 y PF3·A, como pide el encargo)
#   y (PF6, «Ya pagué» se llena solo): p · si
# Con todo en «p», la copia es la P: lo nuevo solo se ve con una letra puesta. Sin clase pp-on ni pp-door en <body>, es la O cerrada tal cual.
# Reglas: ediciones exactas (cada texto a reemplazar aparece una sola vez; se comprueba), nada de (?<, colores solo con tokens que ya existen,
# toda frase nueva en el diccionario en español y en inglés, lo que escribe la persona (el comercio pegado) pasa por esc(). No imprime nunca la línea WEBP.
# SOLO MAQUETA: la barra de la semana (2b·2) y el cuadre (2b·3) son cuentas nuevas en funciones pf*; simulate, weekAmount, freeCash, paydays y las pp* de la P no se tocan.
# PF6: estInterest, payInt y payIntText se copian de la v7.60 (origin/proto/v760, app/index.html) sin cambiarlas (se comprueba con su fuente).
import os, sys, hashlib, re, subprocess
AQUI = os.path.dirname(os.path.abspath(__file__)); SP = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)
from funcs import fuente
base = open(f'{SP}/maq-P/index.sinwebp.html', encoding='utf-8').read()
assert hashlib.md5(base.encode()).hexdigest().startswith('1179a92a'), 'la base no es la maqueta P'
assert not any(l.startswith('const WEBP=') for l in base.split('\n'))
s = base
def rep(old, new, n=1):
    global s
    assert s.count(old) == n, (s.count(old), old[:90])
    s = s.replace(old, new)

# ---------------------------------------------------------------- PF6 · las tres funciones de la v7.60, tal cual (y sus textos)
V760 = open(f'{SP}/v760/index.sinwebp.html', encoding='utf-8').read()
assert 'const WEBP=' not in V760
F760 = [fuente(V760, n) for n in ('estInterest', 'payInt', 'payIntText')]
assert all(F760) and all(fuente(base, n) is None for n in ('estInterest', 'payInt', 'payIntText'))
# payIntText termina en una línea con un comentario después de la llave: se copia la línea entera, como está
i0 = V760.index(F760[0]); i1 = V760.index(F760[2]) + len(F760[2]); i1 = V760.index('\n', i1)
COPIA760 = V760[i0:i1]
assert COPIA760.count('function ') == 3, COPIA760.count('function ')
PI_KEYS = ['pay_int_est_card', 'pay_int_est_loan', 'pay_int_est_guess', 'pay_int_est_assumed', 'pay_int_done', 'pay_int_eq', 'pay_int_over']
pares = re.findall(r'\b(pay_int_\w+):"((?:[^"\\]|\\.)*)"', V760)
PI_ES = dict(pares[:7]); PI_EN = dict(pares[7:14])
assert list(PI_ES) == PI_KEYS == list(PI_EN) and len(pares) == 14, pares

# ---------------------------------------------------------------- textos nuevos (es y en): mismas claves y mismos {marcadores}. Todos «texto nuevo, lo aprueba Wilmer» salvo los pay_int_ (de la v7.60)
ES = {
 # PF1
 'pf_on': 'Activar el PRO', 'pf_off': 'Apagar el PRO', 'pf_active': 'Activo', 'pf_row': 'Anotá lo que gastás', 'pf_tag': 'PRO',
 # PF2
 'pf_paste': 'Pegar lo del banco', 'pf_grp': 'Grupo', 'pf_g_com': 'Comida', 'pf_g_pas': 'Pasajes o gasolina', 'pf_g_rec': 'Recibos', 'pf_g_gus': 'Gustitos', 'pf_nog': 'Sin grupo',
 'pf_a_hint': 'Ya cuenta. Si no elegís un grupo, queda sin grupo.', 'pf_b_hint': 'No cuenta hasta que lo confirmés.', 'pf_later': 'Después',
 'pf_week': 'Esta semana anotaste {amount}', 'pf_nog_1': '1 sin grupo', 'pf_nog_n': '{n} sin grupo', 'pf_pend_1': '1 por confirmar', 'pf_pend_n': '{n} por confirmar',
 'pf_wk_h': 'Esta semana', 'pf_pend_h': 'Por confirmar', 'pf_none_wk': 'Esta semana no anotaste nada.',
 'pf_wk_left': 'Te quedan unos {amount} de {week}', 'pf_wk_over': 'Te pasaste por {amount} de {week}',
 'pf_k_eb': 'Cuadre de la semana', 'pf_k_q': '¿Cuánto tenés hoy en la cuenta?', 'pf_k_res': 'Gastaste unos {amount} esta semana.', 'pf_k_det': 'De eso, {amount} con detalle.',
 # PF3
 'pf_q_left': 'queda', 'pf_q_two': '{a} y {b}', 'pf_q_left_amt': 'queda {amount}',
}
EN = {
 'pf_on': 'Turn on PRO', 'pf_off': 'Turn off PRO', 'pf_active': 'On', 'pf_row': 'Log what you spend', 'pf_tag': 'PRO',
 'pf_paste': 'Paste from your bank', 'pf_grp': 'Group', 'pf_g_com': 'Food', 'pf_g_pas': 'Bus fares or gas', 'pf_g_rec': 'Bills', 'pf_g_gus': 'Little treats', 'pf_nog': 'No group',
 'pf_a_hint': "It already counts. If you don't pick a group, it stays without one.", 'pf_b_hint': "It doesn't count until you confirm it.", 'pf_later': 'Later',
 'pf_week': 'This week you logged {amount}', 'pf_nog_1': '1 without a group', 'pf_nog_n': '{n} without a group', 'pf_pend_1': '1 to confirm', 'pf_pend_n': '{n} to confirm',
 'pf_wk_h': 'This week', 'pf_pend_h': 'To confirm', 'pf_none_wk': "You haven't logged anything this week.",
 'pf_wk_left': 'About {amount} left of {week}', 'pf_wk_over': 'You went over {week} by {amount}',
 'pf_k_eb': 'Weekly check', 'pf_k_q': 'How much is in your account today?', 'pf_k_res': 'You spent about {amount} this week.', 'pf_k_det': '{amount} of that is itemized.',
 'pf_q_left': 'left', 'pf_q_two': '{a} and {b}', 'pf_q_left_amt': '{amount} left',
}
assert list(ES) == list(EN)
for k in ES: assert sorted(re.findall(r'\{\w+\}', ES[k])) == sorted(re.findall(r'\{\w+\}', EN[k])), k
def js(d): return ''.join('%s:"%s", ' % (k, v.replace('"', '\\"')) for k, v in d.items())
rep('px_yv_start:"Si empezás hoy de cero', js(ES) + ''.join('%s:"%s", ' % (k, PI_ES[k]) for k in PI_KEYS) + 'px_yv_start:"Si empezás hoy de cero')
rep('px_yv_start:"If you start from zero', js(EN) + ''.join('%s:"%s", ' % (k, PI_EN[k]) for k in PI_KEYS) + 'px_yv_start:"If you start from zero')

# ---------------------------------------------------------------- CSS (solo tokens que ya existen)
CSS = r'''/* ===== PF · página de opciones del PRO (maqueta, 12 oct): entrada al PRO (PF1), lo gastado sin «Gasto de hoy» (PF2), por quincena (PF3), Tu plata más corta (PF4). Solo tokens que ya existen; :root no cambia ===== */
#pfSpent{display:grid;gap:12px}
#pfSpent .pf-row{padding-top:2px}
.pf-mes{margin-top:10px;border-top:1px solid var(--hair)}
.pf-mes .row-btn:last-child{border-bottom:0}
.pf-pb{width:100%}
.pf-solo{margin:0 0 16px}
.pf-amt{font:700 2rem/1.15 var(--ui);font-variant-numeric:tabular-nums;margin:4px 0 0}
#sheet .pf-when{margin-top:2px}
.pf-chips{margin-top:0}
.pf-btns{margin-top:18px}
.pf-btns .btn{width:100%;min-width:0}
.pf-it{border-bottom:1px solid var(--hair);padding-bottom:12px}
.pf-it .row-btn{border-bottom:0;padding-bottom:6px}
.pf-ib{display:flex;gap:8px}
.pf-ib .btn{flex:1 1 0;min-width:0}
.pf-sec{margin-bottom:14px}
#sheet .pf-pb{margin-top:16px}
.pf-line{border-bottom:0;padding-top:4px}
.pf-bs{display:block;flex:0 0 100%;color:var(--muted);font-size:var(--t-rotulo);line-height:1.4;margin-top:2px}
.pf-kr{margin:10px 0 0;font-weight:650}
#pfSpent .pf-kr+.hint{margin-top:2px}
#pfSpent .btn.wide{margin-top:0}
.pf-qa{margin:0 0 16px}
.pf-qeb{margin:0 0 8px}
.pf-qa .e1-duo{margin-top:0}
.pf-mv{margin:8px 0 0}
.pf-qc{display:block;width:100%;text-align:left;font:inherit;color:inherit;position:relative}
.pf-qc .chev{position:absolute;top:16px;right:16px}
.pf-qbars{display:grid;grid-template-columns:1fr 1fr;gap:2px;margin-top:10px}
.pf-qbars .pp-bar{margin:0}
.pf-qt{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:8px}
.pf-qt span{display:grid;gap:1px;min-width:0;font-size:var(--t-rotulo);line-height:1.35;color:var(--muted)}
.pf-qt strong{color:var(--text);font-weight:650;font-variant-numeric:tabular-nums;overflow-wrap:anywhere}
.pf-short .doors{margin-top:0;border-top:0}
.pf-entry{margin:0 0 16px}
.pf-qs{clear:both} /* el dibujo de la hoja flota a la derecha: las filas Entra/Sale/Queda empiezan debajo */
#view .pf-entry .door{padding-right:23px} /* LENGUAJE 11: fuera de una tarjeta, la flechita termina en 347 (a 390) */
'''
rep('</style>', CSS + '</style>')

# ---------------------------------------------------------------- JS: las piezas de PF (después de las del PRO de la P, antes de 5c)
JS = r'''/* ===== PF · página de opciones del PRO (maqueta, 12 oct). Wilmer, 12 oct: «no veo ni siquiera una opción que diga que esto activa el pro…» (PF1) · «eso de gasto de hoy se complica…» (PF2) ·
   «la tabla de por quincena está larga y confusa» (PF3) · «hay tanta cosa en tu plata que creo que el sabías que, sobra» (PF4) · «Se llenan solas» (PF6).
   El selector PFV elige la variante de cada tema; con todo en 'p' es la P. SOLO MAQUETA: la barra de la semana y el cuadre son cuentas nuevas (pf*), no están en simulate ni en el spec ===== */
let PFV={e:'p',c:'p',w:'p',q:'p',t:'p',y:'p'};
(function(){try{const m=/[?&]pf=([^&#]*)/.exec(location.search);if(m)decodeURIComponent(m[1]).split(',').forEach(x=>{const p=x.split('-');if(p.length===2&&(p[0] in PFV)&&p[1])PFV[p[0]]=p[1];});}catch(e){}})();
function pfW(){return PFV.t!=='p'?'1':PFV.w;} /* PF4 usa lo recomendado de PF2 (1) y de PF3 (A) */
function pfQv(){return PFV.t!=='p'?'a':PFV.q;}
function pfCv(){return PFV.c==='b'?'b':'a';}
function pfT(){return ppOn()?PFV.t:'p';}
/* ---- PF1 · la misma hoja del PRO desde cualquier entrada: tres líneas, el precio en caja punteada y dos botones del mismo tamaño, peso y color; nada marcado de antemano */
function pfShown(){return ppOn()||document.body.classList.contains('pp-door');}
function shPro(){const on=ppOn();openSheet(`<h3>${t('pp_off_t')}</h3><div class="pp-3l"><p class="body">${t('pp_off_1')}</p><p class="body">${t('pp_off_2')}</p><p class="body">${t('pp_off_3')}</p></div><div class="pp-price">${t('pp_off_price')}</div><div class="two pp-pair"><button class="btn soft" data-action="${on?'pf-off':'pp-see'}">${t(on?'pf_off':'pf_on')}</button><button class="btn soft" data-action="pp-no">${t('pp_off_no')}</button></div>`,{k:'ppoffer',f:shPro});}
function pfAjEntry(){return (PFV.e==='a'||PFV.e==='b')&&pfShown()?door('pf-pro',t('pp_off_t'),'','',ppOn()?t('pf_active'):''):'';}
function pfPlataEntry(){return (PFV.e==='a'||PFV.e==='c')&&pfShown()?`<div class="doors pf-entry">${door('pf-pro',ppOn()?t('pp_off_t'):t('pf_row'),'','',ppOn()?t('pf_active'):t('pf_tag'))}</div>`:'';}
/* ---- PF2 · lo gastado sin «Gasto de hoy»: se pega lo del banco. Grupos para tocar: tres de lo básico (Comida, Pasajes o gasolina, Recibos) y Gustitos; sin tocar, «Sin grupo».
   Para la cuenta de la P (ppSums), cada grupo sale de un lado: los tres de lo básico de 'b', Gustitos y «Sin grupo» de 'q' (lo que te queda: así «por semana» no promete plata que no está). Decisión de maqueta: va al spec */
const PFG=['com','pas','rec','gus'];
function pfGB(k){return k==='com'||k==='pas'||k==='rec'?'b':'q';}
function pfGLab(x){return x.k?t('pf_g_'+x.k):x.k===''?t('pf_nog'):ppGLab(x.g);}
function pfNorm(m){return String(m||'').replace(/\s+/g,' ').trim().toUpperCase().slice(0,60);}
/* el aviso pegado: el monto después de ₡, CRC o «colones»; el comercio después de «en». Si no hay monto, no se anota nada */
function pfParse(txt){const s=String(txt||'');const a=/(?:₡|CRC|colones?)\s*(\d[\d.,]*)/i.exec(s);if(!a)return null;const v=Math.round(numS(a[1]));if(!(v>=1&&v<1e12))return null;const m=/\ben\s+(.+?)(?:\s+el\s+\d|[.,;](?:\s|$)|$)/i.exec(s);return {a:v,m:pfNorm(m?m[1]:'')};}
function pfArr(L){const P=ppS();return Array.isArray(P[L])?P[L]:[];}
function pfPend(){return pfArr('p').filter(x=>x&&typeof x==='object'&&typeof x.id==='string'&&/^\d{4}-\d{2}-\d{2}$/.test(String(x.d))&&isFinite(+x.a)&&+x.a>0);}
function pfLast(m){if(!m)return '';const L=pfArr('g').concat(pfArr('p')).filter(x=>x&&pfNorm(x.m)===m&&PFG.includes(x.k)).map((x,i)=>({x,i})).sort((a,b)=>String(b.x.d).localeCompare(String(a.x.d))||b.i-a.i);return L.length?L[0].x.k:'';}
/* maqueta: el botón pega un aviso de ejemplo inventado (comercio y monto inventados); en la app leería lo copiado */
const PFX=['Compra aprobada por ₡6,450.00 en SUPER EL EJEMPLO el 05/10/2026. Aviso inventado para la maqueta.','Compra aprobada por ₡3,200.00 en SODA LA PRUEBA el 05/10/2026. Aviso inventado para la maqueta.'];
let PFXI=0;
function pfTake(txt){const r=pfParse(txt);if(!r)return;const k=pfLast(r.m),x={id:uid(),d:localISO(),a:r.a,g:pfGB(k),k,m:r.m},P=ppS(),L=pfCv()==='b'?'p':'g',o={};o[L]=pfArr(L).concat([x]);S.pro=Object.assign({},P,o);save();render(true);shPfItem(x.id);}
function pfPaste(){pfTake(PFX[PFXI++%PFX.length]);}
window.maqPegar=function(i){pfTake(PFX[(+i||0)%PFX.length]);};
function pfFind(id){for(const L of ['g','p']){const x=pfArr(L).find(y=>y&&y.id===id);if(x)return {x,L};}return null;}
function shPfItem(id){const f=pfFind(id);if(!f)return;const x=f.x,pend=f.L==='p',ix=esc(x.id);
  openSheet(`<span class="card-art">${art('wallet')}</span><h3>${x.m?esc(x.m):pfGLab(x)}</h3><div class="pf-amt">${money(x.a)}</div><p class="hint pf-when">${dateWords(x.d)}</p>
  <span class="pp-fl" id="pfGL">${t('pf_grp')}</span><div class="chips pf-chips" role="group" aria-labelledby="pfGL">${PFG.map(k=>`<button class="chip${x.k===k?' on':''}" aria-pressed="${x.k===k}" data-action="pf-k" data-id="${ix}" data-v="${k}">${t('pf_g_'+k)}</button>`).join('')}</div>
  <p class="hint">${t(pend?'pf_b_hint':'pf_a_hint')}</p>
  <div class="two pf-btns">${pend?`<button class="btn soft" data-action="pf-later">${t('pf_later')}</button><button class="btn" data-action="pf-ok" data-id="${ix}">${t('sy_conf_btn')}</button>`:`<button class="btn soft" data-action="pf-rm" data-id="${ix}">${t('pp_rm')}</button><button class="btn" data-action="pf-done">${t('tour_done')}</button>`}</div>`,{k:'pfitem',f:()=>shPfItem(id)});}
/* tocar el grupo marcado lo quita («Sin grupo»); el grupo decide de dónde sale para la cuenta de la P */
function pfSetK(id,v){const f=pfFind(id);if(!f||!PFG.includes(v))return;const k=f.x.k===v?'':v,P=ppS(),o={};o[f.L]=pfArr(f.L).map(y=>y&&y.id===id?Object.assign({},y,{k,g:pfGB(k)}):y);S.pro=Object.assign({},P,o);save();render(true);shPfItem(id);}
function pfOk(id){const f=pfFind(id);if(!f||f.L!=='p')return;const P=ppS();S.pro=Object.assign({},P,{p:pfArr('p').filter(y=>!(y&&y.id===id)),g:pfArr('g').concat([f.x])});save();render(true);closeSheet();toast(t('pp_added',{amount:money(f.x.a)}));}
function pfRm(id){const f=pfFind(id);if(!f)return;ask(t('pp_rm_q',{amount:money(f.x.a)}),t('pp_rm')).then(y=>{if(!y)return;const P=ppS(),o={};o[f.L]=pfArr(f.L).filter(z=>!(z&&z.id===id));S.pro=Object.assign({},P,o);save();render(true);if(SHCUR&&SHCUR.k==='pfitem')closeSheet();else if(sheetOpen())shPfList();});}
/* «esta semana»: del lunes a hoy */
function pfMon(){const n=today(),d=(n.getDay()+6)%7;return localISO(new Date(n.getFullYear(),n.getMonth(),n.getDate()-d));}
function pfWeek(){const m=pfMon(),now=localISO(),L=ppGastos().filter(x=>x.d>=m&&x.d<=now);return {L,tot:Math.round(L.reduce((a,x)=>a+(+x.a),0)),nog:L.filter(x=>x.k==='').length,pend:pfPend().length};}
function pfSub(W){const a=[];if(W.nog)a.push(W.nog===1?t('pf_nog_1'):t('pf_nog_n',{n:W.nog}));if(W.pend)a.push(W.pend===1?t('pf_pend_1'):t('pf_pend_n',{n:W.pend}));return a.join(' · ');}
function pfSorted(L){return L.map((x,i)=>({x,i})).sort((a,b)=>b.x.d.localeCompare(a.x.d)||b.i-a.i).map(o=>o.x);}
function pfItRow(x,pend){const ix=esc(x.id);return `<div class="pf-it"><div class="row-btn pf-r"><div class="name">${x.m?esc(x.m):pfGLab(x)}<small>${x.m?pfGLab(x)+' · ':''}${dateWords(x.d)}</small></div><div class="amt">${money(x.a)}</div></div><div class="pf-ib"><button class="btn soft small" data-action="pf-item" data-id="${ix}">${t(pend?'sy_conf_btn':'r_change')}</button><button class="btn soft small" data-action="pf-rm" data-id="${ix}">${t('pp_rm')}</button></div></div>`;}
function shPfList(){const W=pfWeek(),P=pfPend();openSheet(`<span class="card-art">${art('wallet')}</span><h3>${t('pf_wk_h')}</h3>${P.length?`<div class="pf-sec"><div class="pp-qh">${t('pf_pend_h')}</div>${pfSorted(P).map(x=>pfItRow(x,1)).join('')}</div>`:''}${W.L.length?pfSorted(W.L).map(x=>pfItRow(x)).join(''):`<p class="body">${t('pf_none_wk')}</p>`}<button class="btn soft wide pf-pb" data-action="pf-paste">${t('pf_paste')}</button>`,{k:'pflist',f:shPfList});}
/* 2b·2 · la barra de la semana (SOLO MAQUETA). La cajita «Por semana» de la P ya resta lo gastado, así que la barra no se mide contra ella:
   se mide contra lo que tocaba para esta semana al empezarla (el lunes, o el día de pago si fue después), con la misma cuenta de la P (S2a) pero sin lo gastado desde ese día.
   W = lo que cuenta para «por semana» gastado desde ese día (lo que te queda y lo que te pasaste de lo básico). Sin lo que te queda positivo, no hay barra */
function pfWkBar(){const free=freeCash();if(!(free>0))return null;const since=localISO(paydays().last),mon=pfMon(),ws=mon>since?mon:since,p=monthParts(),st=(S.cur||'₡')==='₡'?1000:1,r=n=>Math.round(n)||0;
  const pre=ppMes().filter(x=>x.d<ws),bq=r(pre.filter(x=>x.g==='q').reduce((a,x)=>a+(+x.a),0)),bb=r(pre.filter(x=>x.g==='b').reduce((a,x)=>a+(+x.a),0)),Gp=bq+Math.max(0,bb-p.ess),W=ppSums().G-Gp;
  const n=today(),t0=new Date(n.getFullYear(),n.getMonth(),n.getDate()),q=ws.split('-').map(Number),back=Math.round((t0-new Date(q[0],q[1]-1,q[2]))/864e5),d0=daysToPay()+back,rem=free-Gp;
  if(!(rem>0))return null;const A0=d0<7?Math.floor(rem/st)*st:Math.floor(7*Math.floor(rem/d0)/st)*st;if(!(A0>0))return null;return {W,A0,ws,d0};}
/* 2b·3 · el cuadre de la semana (SOLO MAQUETA: toca el motor). Gastaste = lo que tenías la vez pasada + lo que entró − lo pagado a deudas − lo apartado − lo que tenés hoy */
function pfKref(){const k=ppS().k;return k&&typeof k==='object'&&/^\d{4}-\d{2}-\d{2}$/.test(String(k.d))&&isFinite(+k.a)?k:null;}
function pfKres(){const r=ppS().kr;return r&&typeof r==='object'&&r.d===localISO()&&isFinite(+r.x)?r:null;}
function pfKdays(k){const q=k.d.split('-').map(Number),n=today();return Math.round((new Date(n.getFullYear(),n.getMonth(),n.getDate())-new Date(q[0],q[1]-1,q[2]))/864e5);}
function pfKcalc(bal){const k=pfKref();if(!k)return null;const a=k.d,b=localISO(),inr=d=>typeof d==='string'&&d>a&&d<=b,P=Math.max(1,Math.min(31,+S.payday||1));let inc=0;
  for(let i=pfKdays(k)-1;i>=0;i--){const n=today(),x=new Date(n.getFullYear(),n.getMonth(),n.getDate()-i),last=new Date(x.getFullYear(),x.getMonth()+1,0).getDate();if(x.getDate()===Math.min(P,last))inc+=Math.max(0,+S.salary||0);}
  const pays=S.payments.filter(p=>inr(p.date)).reduce((s,p)=>s+(+p.total||0),0),fund=fundLog().filter(x=>inr(x.date)).reduce((s,x)=>s+(+x.amount||0),0);
  return {x:Math.round(+k.a+inc-pays-fund-bal),z:Math.round(ppGastos().filter(y=>inr(y.d)).reduce((s,y)=>s+(+y.a),0))};}
function pfKgo(){const f=$('pfKa');if(!f)return;const v=numS(f.value);if(!(v>=0&&v<1e12)||!/\d/.test(f.value)){ppShake(f);return;}const r=pfKcalc(v),P=ppS();S.pro=Object.assign({},P,{k:{d:localISO(),a:Math.round(v)},kr:r?{d:localISO(),a:Math.round(v),x:r.x,z:r.z}:null});save();render(true);}
function pfCuadre(){const k=pfKref(),R=pfKres(),st=(S.cur||'₡')==='₡'?1000:1;if(!R&&k&&pfKdays(k)<7)return '';
  return `<div><div class="eyebrow">${t('pf_k_eb')}</div>${field('pfKa',t('pf_k_q'),R?R.a:'')}${R?`<p class="body pf-kr">${t('pf_k_res',{amount:money(Math.max(0,Math.round(R.x/st)*st))})}</p>${R.z>0?`<p class="hint">${t('pf_k_det',{amount:money(R.z)})}</p>`:''}`:''}<button class="btn wide pf-kgo" data-action="pf-k-go" style="margin-top:12px">${t('tour_done')}</button></div>`;}
/* la pieza de lo gastado debajo de las cajitas (PF2) */
function pfPasteBtn(){return `<button class="btn soft wide pf-pb" data-action="pf-paste">${t('pf_paste')}</button>`;}
function pfSpentBlock(){const w=pfW(),W=pfWeek(),sub=pfSub(W),has=W.L.length||W.pend;
  if(w==='3')return `<section class="card" id="pfSpent">${pfCuadre()}${pfPasteBtn()}</section>`;
  let line='';
  if(has&&w==='2'){const B=pfWkBar();line=`<button class="row-btn pp-r pf-line" data-action="pf-list"><div class="name">${t('pf_week',{amount:money(W.tot)})}${sub?`<small>${sub}</small>`:''}</div><span class="chev">›</span>${B?ppBar(5,B.W,B.A0)+`<small class="pf-bs">${B.W>B.A0?t('pf_wk_over',{amount:money(B.W-B.A0),week:money(B.A0)}):t('pf_wk_left',{amount:money(Math.floor((B.A0-B.W)/((S.cur||'₡')==='₡'?1000:1))*((S.cur||'₡')==='₡'?1000:1)),week:money(B.A0)})}</small>`:''}</button>`;}
  else if(has)line=pfWkRow(W,sub);
  return `<section class="card" id="pfSpent">${line}${pfPasteBtn()}</section>`;}
/* ---- PF3 · por quincena: las mismas cuentas de la P (ppQuin); solo cambia cómo se ve. Sin rojo */
function pfSg(q){return `${q<0?'−':''}${money(Math.abs(q))}`;}
function pfMove(R){return R.qA<0&&R.qB>=-R.qA?t('pp_move',{amount:money(-R.qA)}):R.qB<0&&R.qA>=-R.qB?t('pp_move',{amount:money(-R.qB)}):'';}
function pfQuinA(){const R=ppQuin();if(!R)return '';const mv=pfMove(R);return `<section class="pf-qa" id="pfQuin"><div class="eyebrow pf-qeb">${t('pp_q_eb')}</div><div class="e1-duo">${pxMiniO('pfQ1','pf-q',t('pp_q1'),pfSg(R.qA),t('pf_q_left'),'',pfSg(R.qA))}${pxMiniO('pfQ2','pf-q',t('pp_q2'),pfSg(R.qB),t('pf_q_left'),'',pfSg(R.qB))}</div>${mv?`<p class="body pf-mv">${mv}</p>`:''}</section>`;}
function pfQuinC(){const R=ppQuin();if(!R)return '';const mv=pfMove(R),f=(o,i)=>i>0?Math.max(0,Math.min(1,o/i)):1,bar=(o,i)=>`<span class="pp-bar" aria-hidden="true" style="--pc:var(--ring-1)"><i style="width:${(f(o,i)*100).toFixed(1)}%"></i></span>`; /* --ring-1: de noche --cta sale del rango del validador de dataviz (muy clara); de día es el mismo color */
  return `<button class="card pf-qc" id="pfQuin" data-action="pf-q"><span class="eyebrow">${t('pp_q_eb')}</span><span class="chev" aria-hidden="true">›</span><span class="pf-qbars">${bar(R.sA,R.a)}${bar(R.sB,R.b)}</span><span class="pf-qt"><span>${t('pp_q1')}<strong>${t('pf_q_left_amt',{amount:pfSg(R.qA)})}</strong></span><span>${t('pp_q2')}<strong>${t('pf_q_left_amt',{amount:pfSg(R.qB)})}</strong></span></span>${mv?`<span class="body pf-mv" style="display:block">${mv}</span>`:''}</button>`;}
function pfQRow(){const R=ppQuin();return R?`<button class="row-btn pf-row" data-action="pf-q"><div class="name">${t('pp_q_eb')}<small>${t('pf_q_two',{a:pfSg(R.qA),b:pfSg(R.qB)})}</small></div><span class="chev">›</span></button>`:'';}
/* la línea de lo gastado (2b·1 y, en PF4 B y C, dentro de «Tu mes»): una fila como las de «Tu mes», que abre la lista */
function pfWkRow(W,sub){return `<button class="row-btn pf-row" data-action="pf-list"><div class="name">${t('pf_week',{amount:money(W.tot)})}${sub?`<small>${sub}</small>`:''}</div><span class="chev">›</span></button>`;}
/* la hoja del detalle (A, B y C): Entra, Sale y Queda de cada quincena, igual que la tarjeta de la P */
function shPfQuin(){const R=ppQuin();if(!R)return;const blk=(lab,inn,out,q,o)=>`<div class="pp-q"><div class="pp-qh">${lab}</div><div class="brk-row"><span>${t('pp_in')}</span><strong>${money(inn)}</strong></div><div class="brk-row"><span>${t('pp_out')}</span><strong>−${money(out)}</strong></div><div class="brk-row tot"><span>${t('pp_rest')}</span><strong>${q<0?'−':''}${money(Math.abs(q))}</strong></div>${q<0&&o>=-q?`<p class="body pp-move">${t('pp_move',{amount:money(-q)})}</p>`:''}</div>`;
  openSheet(`<span class="card-art">${art('wallet')}</span><h3>${t('pp_q_eb')}</h3><div class="pf-qs">${blk(t('pp_q1'),R.a,R.sA,R.qA,R.qB)}${blk(t('pp_q2'),R.b,R.sB,R.qB,R.qA)}</div>`,{k:'pfquin',f:shPfQuin});}
/* debajo de las cajitas, con el PRO: la tarjeta de la P o lo de PF2; en PF4 B y C solo el botón de pegar (lo gastado pasa a «Tu mes») */
function pfTop(){const T=pfT();if(T==='b'||T==='c')return `<div class="pf-solo">${pfPasteBtn()}</div>`;return pfW()==='p'?ppSpentCard():pfSpentBlock();}
/* debajo de «Tu mes», con el PRO */
function pfBelow(){const T=pfT();if(T==='b'||T==='c')return '';const q=pfQv();return q==='p'?ppQuinCard():q==='a'?pfQuinA():q==='c'?pfQuinC():'';}
/* filas dentro de «Tu mes», con el PRO: PF3·B (la quincena) y PF4 B y C (lo gastado y la quincena) */
function pfInMes(){const T=pfT(),rows=[];if(T==='b'||T==='c'){const W=pfWeek();if(W.L.length||W.pend)rows.push(pfWkRow(W,pfSub(W)));rows.push(pfQRow());}else if(PFV.q==='b'&&T==='p')rows.push(pfQRow());const h=rows.join('');return h?`<div class="pf-mes">${h}</div>`:'';}
/* ---- PF4 · sale «¿Sabías que…?» de Tu plata (las tres) y, en C, el ahorro y los gastos del año pasan a filas cortas que abren su hoja */
function pfNoTip(){return pfT()!=='p';}
function pfC4(){return pfT()==='c';}
function pfShort(G,ym){return `<section class="card pf-short" id="pfShort"><div class="doors">${door('pf-fund',t('px_o_fund'),'wrapv','',money(G.f))}${door('pf-year',t('mn_o_year'),'wrapv','',S.yearly.length?t('per_mo_amt',{amount:money(ym)}):'')}</div></section>`;}
function shPfFund(){const G=fundGoal(),{f,e,months,pct}=G;openSheet(`<span class="card-art">${art('piggy')}</span><h3>${t('eb_fund')}</h3><div class="big">${money(f)}</div><p class="money">${f>0&&e>0?t('sav_months',{months:monthsText(months)}):f>0?'':t('sav_hero_zero')}</p>
  ${e>0?`<div class="bar fundbar thick"><i style="width:${Math.floor(pct)}%"></i></div>${fundMarks(months)}`:`<p class="body" style="margin-top:10px">${t('sav_need_ess')}</p>`}
  <div class="btnrow" id="fundBtns"><button class="btn soft" data-action="fund" data-k="add">${t('sav_add')}</button><button class="btn soft" data-action="fund" data-k="use">${t('sav_use')}</button></div>${fundDuo(G)}`,{k:'pffund',f:shPfFund});}
function shPfYear(){const ym=yearlyMonthly();openSheet(`<span class="card-art">${art('receipt')}</span><h3>${t('yearly_h')}</h3><p class="body" style="margin-bottom:8px">${S.yearly.length?t('yearly_sub',{monthly:money(ym)}):t('yearly_empty')}</p>
  ${S.yearly.slice().sort((a,b)=>a.month-b.month).map(y=>{const d=yrDone(y),gone=y.once&&y.paid;return `<button class="row-btn${gone?' done':''}" data-action="yearly-view" data-id="${esc(y.id)}"><div class="name">${esc(y.name)}<small>${d?t('yv_row_paid'):capM(monthName(y.month-1))}</small></div><div class="amt">${money(y.amount)}<small>${gone?t('yv_once'):t('per_mo_amt',{amount:money(y.amount/12)})}</small></div><span class="chev">›</span></button>`;}).join('')}
  <button class="add" data-action="yearly" data-id="">+ ${t('add_yearly')}</button>`,{k:'pfyear',f:shPfYear});}
'''
rep('/* 5c · «Pagos de este mes»: cada deuda es una fila con su estado;', JS + COPIA760 + ' /* PF6 · copiadas de la v7.60 sin cambios */\n' + '/* 5c · «Pagos de este mes»: cada deuda es una fila con su estado;')

# ---------------------------------------------------------------- Tu plata
rep("+(PB?ppSpentCard():'')+order+(PB?ppQuinCard():'');}", "+(PB?pfTop():'')+order+(PB?pfBelow():'');}")
rep("${PB&&free>0?ppTotBar(PB,free):''}", "${PB&&free>0?ppTotBar(PB,free):''}${PB?pfInMes():''}")
rep("'data-action=\"tab\" data-tab=\"savings\" data-scroll=\"fundCard\"'", "(pfC4()?'data-action=\"pf-fund\"':'data-action=\"tab\" data-tab=\"savings\" data-scroll=\"fundCard\"')")
rep("'data-action=\"tab\" data-tab=\"savings\" data-scroll=\"yearlyCard\"'", "(pfC4()?'data-action=\"pf-year\"':'data-action=\"tab\" data-tab=\"savings\" data-scroll=\"yearlyCard\"')")
rep('${moneyTip()}', "${pfNoTip()?'':moneyTip()}")
rep('<section class="card" id="fundCard">', '${pfC4()?pfShort(G,ym):`<section class="card" id="fundCard">')
rep("+ ${t('add_yearly')}</button></section>", "+ ${t('add_yearly')}</button></section>`}")
rep("${tourRow('savings')}", "${pfPlataEntry()}${tourRow('savings')}")
# Ajustes (11a): la fila «Presupuesto PRO ›», en aj-2 (la que eligió Wilmer) y en aj-1
rep("${aj2?`<section class=\"set-sec set-solo\"><div class=\"doors\">${sub('sync')}", "${aj2?`<section class=\"set-sec set-solo\"><div class=\"doors\">${pfAjEntry()}${sub('sync')}")
rep("${aj2?'':`<section class=\"set-sec set-solo\"><div class=\"doors\">${sub('demo')}</div></section>`}", "${aj2?'':`<section class=\"set-sec set-solo\"><div class=\"doors\">${pfAjEntry()}${sub('demo')}</div></section>`}")
# la puerta de 11b en «Lo básico» abre la misma hoja
rep("function shOffer(){openSheet(", "function shOffer(){if(PFV.e!=='p')return shPro();openSheet(")
rep("const c=$('ppSpent')", "const c=$('ppSpent')||$('pfSpent')")
# el ejemplo del PRO: los mismos tres gastos (montos, fechas y de dónde salen), con comercio y grupo inventados, y el saldo de hace una semana para el cuadre
rep("S.pro={g:[{id:uid(),d:iso(4),a:35000,g:'b'},{id:uid(),d:iso(2),a:8000,g:'q'},{id:uid(),d:iso(0),a:12000,g:'q'}],q:{on:true,a:700000}};",
    "S.pro={g:[{id:uid(),d:iso(4),a:35000,g:'b',m:'SUPER EL EJEMPLO',k:'com'},{id:uid(),d:iso(2),a:8000,g:'q',m:'SODA LA PRUEBA',k:'gus'},{id:uid(),d:iso(0),a:12000,g:'q',m:'TIENDA INVENTADA',k:''}],q:{on:true,a:700000},k:{d:localISO(new Date(n.getFullYear(),n.getMonth(),n.getDate()-7)),a:150000}};")

# ---------------------------------------------------------------- PF6 · «Ya pagué» (yp-3): las cajitas se llenan solas con el interés estimado de la v7.59 (W43a, opción A)
rep("const today=localISO(),ty=debtType(d),f=ypF();",
    "const today=localISO(),ty=debtType(d),f=ypF(),y6=PFV.y==='si'&&ty!=='cuotas',PI0=y6?payInt(d,Number(amount)||0,ty==='loan'?(d.ins||0):0,today.slice(0,7)):{field:0,key:null}; /* PF6 · como la v7.60: «Intereses» arranca con el interés del mes */")
rep("  const fI=ty==='cuotas'?'':ty==='loan'?`<div class=\"two\">${field('pInt',t('f_interest'),0)}${field('pIns',t('f_ins'),d.ins||0)}</div>`:field('pInt',t('f_interest'),0),",
    "  const fI=ty==='cuotas'?'':ty==='loan'?`<div class=\"two\">${field('pInt',t('f_interest'),PI0.field)}${field('pIns',t('f_ins'),d.ins||0)}</div>`:field('pInt',t('f_interest'),PI0.field),")
rep("let tch=false;", "let tch=y6; /* PF6 · con la estimación, las cajitas se llenan desde el primer número */")
rep("if($('pHint'))$('pHint').innerHTML=bad?'':", "const R6=y6?payInt(d,tot,ins,okDate(($('pDate')||{}).value||today).slice(0,7)):null;if($('pHint'))$('pHint').innerHTML=bad?'':R6&&R6.key?payIntText(d,R6):")
rep("  ['pTotal','pInt','pIns','pDate'].forEach(k=>{if($(k)){$(k).addEventListener('input',upd);$(k).addEventListener('change',upd);}});",
    "  if(y6){const sync=()=>{if(!$('pInt'))return;const r=payInt(d,num('pTotal'),$('pIns')?num('pIns'):0,okDate(($('pDate')||{}).value||today).slice(0,7));if(!edited('pInt'))$('pInt').value=$('pInt').defaultValue=plainIn(r.field);};['pTotal','pIns','pDate'].forEach(k=>{if($(k)){$(k).addEventListener('input',sync);$(k).addEventListener('change',sync);}});} /* PF6 · v7.59 U2 reglas 4 y 5: si la persona no escribió en «Intereses», se recalcula al cambiar el monto, la póliza o la fecha */\n"
    "  ['pTotal','pInt','pIns','pDate'].forEach(k=>{if($(k)){$(k).addEventListener('input',upd);$(k).addEventListener('change',upd);}});")

# ---------------------------------------------------------------- las acciones nuevas
rep("    case 'pp-offer':shOffer();break;",
    "    case 'pf-pro':shPro();break;case 'pf-off':closeSheet();ppMode('sin');break;case 'pf-paste':pfPaste();break;case 'pf-k':pfSetK(id,b.dataset.v);break;case 'pf-ok':pfOk(id);break;case 'pf-later':case 'pf-done':closeSheet();break;case 'pf-rm':pfRm(id);break;case 'pf-item':shPfItem(id);break;case 'pf-list':shPfList();break;case 'pf-k-go':pfKgo();break;case 'pf-q':shPfQuin();break;case 'pf-fund':shPfFund();break;case 'pf-year':shPfYear();break; /* PF · opciones del PRO (maqueta) */\n"
    "    case 'pp-offer':shOffer();break;")

assert s.count('(?<') == base.count('(?<') == 0
assert not any(l.startswith('const WEBP=') for l in s.split('\n'))
for n in ('estInterest', 'payInt', 'payIntText'): assert fuente(s, n) == fuente(V760, n), n
os.makedirs(f'{SP}/maq-PF', exist_ok=True)
open(f'{SP}/maq-PF/index.sinwebp.html', 'w', encoding='utf-8').write(s)
print('ed_pf: listo · claves nuevas por idioma:', len(ES), '+', len(PI_KEYS), '(v7.60) · bytes', len(s.encode()), '· md5', hashlib.md5(s.encode()).hexdigest()[:8])
