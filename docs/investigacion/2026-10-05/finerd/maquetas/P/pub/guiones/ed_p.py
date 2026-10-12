# Maqueta P · el PRO de «Tu plata» sobre la maqueta O cerrada (12 oct). Lo que eligió Wilmer el 9 y 10 oct: 8c (anotar lo gastado), 9b (quincena sin rojo),
# 10b (una barra de 12 px por grupo con los colores del carrusel de Deudas), 11b (puerta en contexto) y S2a («por semana» con lo gastado, con cajitas).
# Ediciones exactas: cada texto a reemplazar aparece una sola vez (se comprueba). Parte siempre de maq-P/index.sinwebp.O.html (copia de la O cerrada,
# md5 cbee521a…, la O después de su revisión del 12 oct; antes era 910c0c51…; sin la línea const WEBP=) y escribe maq-P/index.sinwebp.html: se puede repetir. Después armar_app.py pone la línea WEBP.
# No imprime nunca la línea WEBP. No abre ningún .xlsx.
# Todo lo del PRO depende de una clase en <body>: «pp-on» (con el PRO) o «pp-door» (sin el PRO, con la puerta de 11b). Sin ninguna de las dos, la app es la O tal cual.
# SOLO MAQUETA: la matemática nueva (lo gastado, S2a, la quincena, las barras) va aparte, en funciones pp*; weekAmount, simulate, freeCash y paydays no se tocan.
import os, sys, hashlib
SP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
P = f'{SP}/maq-P'
base = open(f'{P}/index.sinwebp.O.html', encoding='utf-8').read()
assert hashlib.md5(base.encode()).hexdigest().startswith('cbee521a'), 'la base no es la maqueta O cerrada (revisada el 12 oct)'
s = base
assert not any(l.startswith('const WEBP=') for l in s.split('\n'))

def rep(old, new, n=1):
    global s
    assert s.count(old) == n, (s.count(old), old[:90])
    s = s.replace(old, new)

# ---------------------------------------------------------------- textos nuevos (es y en): mismas claves y mismos {marcadores}. Todos «texto nuevo, lo aprueba Wilmer» (ver NOTAS.md §2)
ES = {
 'pp_spent_eb': 'Lo gastado este mes', 'pp_spent_in': 'Gasto de hoy', 'pp_from': 'Sale de', 'pp_g_q': 'Lo que te queda', 'pp_add': 'Anotar',
 'pp_added': 'Anotado: {amount}', 'pp_none': 'Todavía no anotaste nada este mes.', 'pp_total': 'Total', 'pp_rm': 'Quitar',
 'pp_rm_q': '¿Quitar este gasto de {amount}?', 'pp_rm_aria': 'Quitar el gasto de {amount}', 'pp_spent_amt': 'Gastaste {amount}', 'pp_short_amt': 'No alcanza por {amount}',
 'pp_logged': 'con lo anotado', 'pp_until': 'Hasta el {payday}', 'pp_spent_k': 'Lo gastado', 'pp_spent_sub': 'de lo que te queda', 'pp_today': 'Te queda hoy', 'pp_over': 'entre {n} días', 'pp_x7': 'por 7, redondeado',
 'pp_s2a_b': 'Lo que te queda en el mes, menos lo gastado, repartido hasta que te paguen.', 'pp_s2a_n': 'Lo básico ya está restado: de ahí solo cuenta lo que te pasés.',
 'pp_q_eb': 'Por quincena', 'pp_q1': 'Del 1 al 15', 'pp_q2': 'Del 16 al fin de mes', 'pp_in': 'Entra', 'pp_out': 'Sale', 'pp_rest': 'Queda',
 'pp_move': 'Pasá {amount} de la otra quincena.', 'pp_q_ask': '¿Cada cuánto te pagan?', 'pp_q_m': 'Una vez al mes', 'pp_q_q': 'Por quincena', 'pp_q_first': 'Lo que te llega del 1 al 15',
 'pp_door': 'Anotar lo que gastás', 'pp_off_t': 'Presupuesto PRO', 'pp_off_1': 'Anotá lo que gastás y mirá cuánto te queda por semana.', 'pp_off_2': 'Tu mes en barras, grupo por grupo.',
 'pp_off_3': 'Si te pagan por quincena, lo de cada una.', 'pp_off_price': 'Precio en colones: por definir', 'pp_off_see': 'Ver el PRO', 'pp_off_no': 'Ahora no',
 'pp_ct_mn1_b': 'Es lo que te queda del mes para lo que no está en lo básico, y cuánto es por semana con lo que anotaste. Tu ahorro de emergencia sigue aquí, más abajo.',
}
EN = {
 'pp_spent_eb': 'Spent this month', 'pp_spent_in': "Today's spending", 'pp_from': 'Comes out of', 'pp_g_q': "What's left", 'pp_add': 'Log it',
 'pp_added': 'Logged: {amount}', 'pp_none': "You haven't logged anything this month.", 'pp_total': 'Total', 'pp_rm': 'Remove',
 'pp_rm_q': 'Remove this {amount} expense?', 'pp_rm_aria': 'Remove the {amount} expense', 'pp_spent_amt': 'You spent {amount}', 'pp_short_amt': 'Short by {amount}',
 'pp_logged': 'with what you logged', 'pp_until': 'Until the {payday}', 'pp_spent_k': 'Spent', 'pp_spent_sub': "from what's left", 'pp_today': 'You have left today', 'pp_over': 'over {n} days', 'pp_x7': 'times 7, rounded',
 'pp_s2a_b': 'What you have left this month, minus what you spent, spread until payday.', 'pp_s2a_n': 'Essentials are already taken out: from those, only what goes over counts.',
 'pp_q_eb': 'By paycheck', 'pp_q1': '1st to 15th', 'pp_q2': '16th to end of month', 'pp_in': 'Comes in', 'pp_out': 'Goes out', 'pp_rest': 'Left',
 'pp_move': 'Move {amount} from your other paycheck.', 'pp_q_ask': 'How often are you paid?', 'pp_q_m': 'Once a month', 'pp_q_q': 'Twice a month', 'pp_q_first': 'What you get for the 1st to 15th',
 'pp_door': 'Log what you spend', 'pp_off_t': 'PRO budget', 'pp_off_1': "Log what you spend and see what's left per week.", 'pp_off_2': 'Your month in bars, group by group.',
 'pp_off_3': "If you're paid twice a month, each paycheck's share.", 'pp_off_price': 'Price in colones: to be decided', 'pp_off_see': 'See PRO', 'pp_off_no': 'Not now',
 'pp_ct_mn1_b': 'It is what is left of the month for what is not in your essentials, and how much that is per week with what you logged. Your emergency savings are still here, further down.',
}
assert list(ES) == list(EN)
def js(d): return ''.join('%s:"%s", ' % (k, v.replace('"', '\\"')) for k, v in d.items())
rep('px_yv_start:"Si empezás hoy de cero', js(ES) + 'px_yv_start:"Si empezás hoy de cero')
rep('px_yv_start:"If you start from zero', js(EN) + 'px_yv_start:"If you start from zero')

# ---------------------------------------------------------------- CSS (solo tokens que ya existen: --hair, --line, --muted, --text, --t-rotulo, --t-lectura, --ui, --cta y los --ring-N del anillo y del carrusel de Deudas)
CSS = r'''/* ===== P · PRO (maqueta, 12 oct): anotar lo gastado (8c), barras de 12 px con los colores del carrusel de Deudas (10b), quincena (9b), puerta en contexto (11b), «por semana» con lo gastado (S2a). Solo tokens que ya existen; :root no cambia ===== */
.row-btn.pp-r{flex-wrap:wrap}
.pp-bar{display:block;flex:0 0 100%;height:12px;border-radius:999px;background:var(--hair);overflow:hidden;margin:6px 0 2px}
.pp-bar i{display:block;height:100%;border-radius:999px;background:var(--pc,var(--cta))}
#payOrder .pp-tot .pp-bar{margin-top:8px}
.pp-tot small{display:block;margin-top:6px;color:var(--muted);font-size:var(--t-rotulo);line-height:1.4}
#ppSpent label{margin-top:0}
.pp-fl{display:block;font-size:var(--t-lectura);line-height:1.5;color:var(--text);font-weight:550;margin:18px 0 7px}
#ppSpent .seg,.pp-qset .seg{margin-top:0}
#ppSpent .seg button,.pp-qset .seg button{min-height:44px}
#ppSpent .pp-addb{margin-top:14px}
#ppSpent .pp-row:first-of-type{margin-top:8px}
.pp-sum{border-top:2px solid var(--line);font-weight:700}
.pp-sum .amt{font-weight:700}
.pp-list .row-btn{gap:10px}
.pp-list .row-btn .btn{flex:none;min-width:44px}
.pp-q+.pp-q{margin-top:16px}
.pp-qh{font-weight:700;font-size:var(--t-lectura);line-height:1.4;margin:4px 0 2px}
.pp-move{margin-top:8px}
.pp-3l{display:grid;gap:6px;margin:10px 0 14px}
.pp-price{border:2px dashed var(--line);border-radius:14px;padding:16px;text-align:center;font:700 1.375rem/1.3 var(--ui);margin:0 0 16px}
.pp-pair .btn{width:100%;min-width:0}
.pp-qset{margin-top:6px}
.pp-doors{margin-top:18px}
'''
rep('</style>', CSS + '</style>')

# ---------------------------------------------------------------- JS: las piezas del PRO (después de shMove, antes de 5c)
JS = r'''/* ===== P · PRO (maqueta; Wilmer, 9 oct: «8c PRO que anota lo gastado» · «9b quincena en el PRO, sin rojo» · «10b El mes con una barra por grupo… que los colores matcheen los colores que tienen en el carrusel» · «11b puerta en contexto»; 10 oct: «S2a · 2 con lo gastado», «s2a veo demasiado texto… con cajitas se puede simplificar»).
   SOLO MAQUETA: lo gastado, «por semana» con lo gastado (S2a), la quincena y las barras son cuentas nuevas que no están en simulate ni en el spec: van al spec antes que a la app (regla 1).
   Lo gastado vive en S.pro (no está en SH_KEYS: no viaja en el respaldo cifrado). Todo depende de body.pp-on (con el PRO) o body.pp-door (sin el PRO, con la puerta de 11b); sin ninguna, la O tal cual. ===== */
function ppOn(){return document.body.classList.contains('pp-on');}
function ppS(){return S.pro&&typeof S.pro==='object'&&!Array.isArray(S.pro)?S.pro:{};}
/* un gasto: {id, d: fecha 'AAAA-MM-DD', a: monto > 0, g: 'b' lo básico o 'q' lo que te queda}; lo que no tenga esa forma no cuenta */
function ppGastos(){const g=ppS().g;return (Array.isArray(g)?g:[]).filter(x=>x&&typeof x==='object'&&typeof x.id==='string'&&/^\d{4}-\d{2}-\d{2}$/.test(String(x.d))&&(x.g==='b'||x.g==='q')&&isFinite(+x.a)&&+x.a>0);}
/* los de este mes: del último día de pago a hoy, el mismo corte de «lo que te queda» (paydays) */
function ppMes(){const since=localISO(paydays().last),now=localISO();return ppGastos().filter(x=>x.d>=since&&x.d<=now);}
/* b: gastado de lo básico; q: de lo que te queda; G: lo que cuenta para «por semana» = lo de lo que te queda + lo que te pasaste de lo básico (lo básico ya está restado);
   debt: lo pagado de las deudas este mes (los mismos pagos de «Pagos de este mes»); fund: lo apartado desde el día de pago (el mismo ✓ de «Tu mes») */
function ppSums(){const p=monthParts(),L=ppMes(),r=n=>Math.round(n)||0,since=localISO(paydays().last),b=r(L.filter(x=>x.g==='b').reduce((a,x)=>a+(+x.a),0)),q=r(L.filter(x=>x.g==='q').reduce((a,x)=>a+(+x.a),0));
  const debt=p.live?r(monthPayments().reduce((a,x)=>a+(x.paid?x.paidTotal||0:0),0)):p.paid,fund=r(fundLog().filter(x=>x.amount>0&&x.date>=since).reduce((a,x)=>a+x.amount,0));
  return {b,q,G:q+Math.max(0,b-p.ess),debt,fund,n:L.length};}
/* S2a (solo maqueta): (lo que te queda en el mes − lo gastado) ÷ días que faltan para el pago × 7, hacia abajo al millar (a la unidad en otra moneda).
   Sin lo que te queda positivo, no hay cajita (como «Por día»). Si lo gastado pasa de lo que te queda: «No alcanza por», sin rojo. Con menos de 7 días no hay «por semana»: «Hasta el {día}» con lo que queda, hacia abajo al millar */
function ppS2a(){const free=freeCash(),d=daysToPay(),st=(S.cur||'₡')==='₡'?1000:1,G=ppSums().G,q=free-G;
  if(!(free>0))return null;
  if(q<0)return {k:'short',free,G,q,d,amt:-q};
  if(d<7)return {k:'until',free,G,q,d,amt:Math.floor(q/st)*st};
  const pdia=Math.floor(q/d);return {k:'week',free,G,q,d,pdia,amt:Math.floor(7*pdia/st)*st};}
function ppLab(r){return r.k==='short'?t('mn_short'):r.k==='until'?t('pp_until',{payday:ordDay(paydays().next.getDate())}):t('px_wk_eb');}
function ppAbout(n){return n>0?t('px_wk_about',{amount:money(n)}):money(0);}
function ppMiniS2a(){const r=ppS2a();if(!r)return '';return pxMiniO('ppWk','pp-week',ppLab(r),r.k==='short'?money(r.amt):ppAbout(r.amt),t('pp_logged'),'',money(r.amt));}
/* la hoja de S2a: la cuenta en cajitas, una por paso, y dos frases */
function shS2a(){const r=ppS2a();if(!r)return;const L=[kMini(t('mn_left_eb'),money(r.free),''),kMini(t('pp_spent_k'),r.G>0?'−'+money(r.G):money(0),t('pp_spent_sub'))];
  if(r.k==='short')L.push(kMini(t('mn_short'),money(r.amt),'','wide'));
  else{L.push(kMini(t('pp_today'),money(r.q),''));
    if(r.k==='week')L.push(kMini(t('px_day_eb'),money(r.pdia),t('pp_over',{n:r.d})),kMini(t('px_wk_eb'),ppAbout(r.amt),t('pp_x7'),'wide'));
    else L.push(kMini(ppLab(r),ppAbout(r.amt),t('px_day_round')));}
  openSheet(`<span class="card-art">${art('wallet')}</span><h3>${r.k==='until'?ppLab(r):t('px_wk_eb')}</h3><div class="e1-duo pp-s2a">${L.join('')}</div><p class="body">${t('pp_s2a_b')}</p><p class="hint">${t('pp_s2a_n')}</p>`,{k:'ppweek',f:shS2a});}
/* 8c · anotar lo gastado: monto de hoy y de dónde sale (lo básico o lo que te queda); la lista corta de este mes con el total, que abre la lista entera */
let PPG='q';
function ppGLab(g){return g==='b'?t('mn_o_ess'):t('pp_g_q');}
function ppSorted(){return ppMes().map((x,i)=>({x,i})).sort((a,b)=>b.x.d.localeCompare(a.x.d)||b.i-a.i).map(o=>o.x);}
function ppRow(x,rm){return `<div class="row-btn pp-row"><div class="name">${ppGLab(x.g)}<small>${dateWords(x.d)}</small></div><div class="amt">${money(x.a)}</div>${rm?`<button class="btn soft small" data-action="pp-rm" data-id="${esc(x.id)}" aria-label="${esc(t('pp_rm_aria',{amount:money(x.a)}))}">${t('pp_rm')}</button>`:''}</div>`;}
function ppSpentCard(){const L=ppSorted(),tot=L.reduce((a,x)=>a+(+x.a),0);
  return `<section class="card" id="ppSpent"><div class="eyebrow">${t('pp_spent_eb')}</div><label for="ppAmt">${t('pp_spent_in')}</label><input id="ppAmt" inputmode="decimal" autocomplete="off" enterkeyhint="done">
  <span class="pp-fl" id="ppFromL">${t('pp_from')}</span><div class="seg" role="group" aria-labelledby="ppFromL">${['b','q'].map(g=>`<button class="${PPG===g?'on':''}" aria-pressed="${PPG===g}" data-action="pp-g" data-v="${g}">${ppGLab(g)}</button>`).join('')}</div>
  <button class="btn wide pp-addb" data-action="pp-add">${t('pp_add')}</button>
  ${L.length?L.slice(0,3).map(x=>ppRow(x)).join('')+`<button class="row-btn pp-sum" data-action="pp-spent"><div class="name">${t('pp_total')}</div><div class="amt">${money(tot)}</div><span class="chev">›</span></button>`:`<p class="hint">${t('pp_none')}</p>`}</section>`;}
function ppPick(g){if(g!=='b'&&g!=='q')return;PPG=g;document.querySelectorAll('#ppSpent .seg button').forEach(x=>{const o=x.dataset.v===g;x.classList.toggle('on',o);x.setAttribute('aria-pressed',o);});}
function ppShake(f){f.classList.remove('shake');void f.offsetWidth;f.classList.add('shake');f.focus();}
function ppAdd(){const f=$('ppAmt');if(!f)return;const a=Math.round(numS(f.value));if(!(a>=1&&a<1e12)){ppShake(f);return;}
  const P=ppS();S.pro=Object.assign({},P,{g:(Array.isArray(P.g)?P.g:[]).concat([{id:uid(),d:localISO(),a,g:PPG}])});save();render(true);toast(t('pp_added',{amount:money(a)}));}
function shSpent(){const L=ppSorted(),s=ppSums();openSheet(`<span class="card-art">${art('wallet')}</span><h3>${t('pp_spent_eb')}</h3><div class="e1-duo">${kMini(t('mn_o_ess'),money(s.b),'')}${kMini(t('pp_g_q'),money(s.q),'')}</div>${L.length?`<div class="pp-list">${L.map(x=>ppRow(x,1)).join('')}</div>`:`<p class="body">${t('pp_none')}</p>`}`,{k:'ppspent',f:shSpent});}
function ppRm(id){const x=ppGastos().find(y=>y.id===id);if(!x)return;ask(t('pp_rm_q',{amount:money(x.a)}),t('pp_rm')).then(y=>{if(!y)return;const P=ppS();S.pro=Object.assign({},P,{g:(Array.isArray(P.g)?P.g:[]).filter(z=>!(z&&z.id===id))});save();render(true);if(sheetOpen())shSpent();});}
/* 10b · una barra de 12 px por grupo, del color del carrusel de Deudas (--ring-N, en orden fijo: lo básico 1, deudas 2, ahorro 3, gastos del año 4 (sin barra), lo que te queda 5).
   La barra es lo planeado del grupo; lo pintado es lo que ya salió este mes (gastado, pagado o apartado). El número va siempre en texto: el color no dice nada solo */
function ppBar(k,used,plan){const f=plan>0?Math.max(0,Math.min(1,used/plan)):0;return `<span class="pp-bar" aria-hidden="true" style="--pc:var(--ring-${k})"><i style="width:${(f*100).toFixed(1)}%"></i></span>`;}
function ppTotBar(PB,free){return `<div class="pp-tot">${ppBar(5,PB.G,free)}${PB.G>0?`<small>${PB.G>free?t('pp_short_amt',{amount:money(PB.G-free)}):t('pp_spent_amt',{amount:money(PB.G)})}</small>`:''}</div>`;}
/* 9b · la quincena (solo maqueta; ejemplo del informe, decisión 9): lo que entra del 1 al 15 lo escribe la persona y lo del 16 es el resto; lo básico y los gastos del año, mitad y mitad
   (la primera hacia abajo, la segunda el resto, como 6k); cada deuda en la quincena de su día de pago; el ahorro en la segunda. Las dos suman lo que te queda del mes. Sin rojo (6k D1) */
function ppQ(){const q=ppS().q;return q&&typeof q==='object'&&q.on===true&&isFinite(+q.a)&&+q.a>0?q:null;}
function ppQuin(){const Q=ppQ(),p=monthParts();if(!Q||!(p.inc>0))return null;const a=Math.min(Math.round(+Q.a),p.inc),b=p.inc-a,h=n=>Math.floor(n/2);
  const dA=p.live?Math.min(p.debt,Math.round(monthPayments().filter(x=>dueThisMonth(x.d)<=15).reduce((s,x)=>s+x.amount,0))):0,dB=p.debt-dA;
  const sA=h(p.ess)+dA+h(p.yr),sB=(p.ess-h(p.ess))+dB+(p.yr-h(p.yr))+p.fund;return {a,b,sA,sB,qA:a-sA,qB:b-sB};}
function ppQuinCard(){const R=ppQuin();if(!R)return '';
  const blk=(lab,inn,out,q,o)=>`<div class="pp-q"><div class="pp-qh">${lab}</div><div class="brk-row"><span>${t('pp_in')}</span><strong>${money(inn)}</strong></div><div class="brk-row"><span>${t('pp_out')}</span><strong>−${money(out)}</strong></div><div class="brk-row tot"><span>${t('pp_rest')}</span><strong>${q<0?'−':''}${money(Math.abs(q))}</strong></div>${q<0&&o>=-q?`<p class="body pp-move">${t('pp_move',{amount:money(-q)})}</p>`:''}</div>`;
  return `<section class="card" id="ppQuin"><div class="eyebrow">${t('pp_q_eb')}</div>${blk(t('pp_q1'),R.a,R.sA,R.qA,R.qB)}${blk(t('pp_q2'),R.b,R.sB,R.qB,R.qA)}</section>`;}
/* la línea de la quincena en la hoja del ingreso (6e9 B: «Si te pagan por quincena…»), solo con el PRO */
function ppQField(){const Q=ppQ(),on=!!Q,a=Q?Math.round(+Q.a):Math.floor((S.salary||0)/2);return `<div class="pp-qset"><span class="pp-fl" id="pQonL">${t('pp_q_ask')}</span><div class="seg" id="pQon" data-o="${on?'1':'0'}" role="group" aria-labelledby="pQonL"><button class="${on?'':'on'}" aria-pressed="${!on}" data-action="pp-qon" data-v="0">${t('pp_q_m')}</button><button class="${on?'on':''}" aria-pressed="${on}" data-action="pp-qon" data-v="1">${t('pp_q_q')}</button></div><div id="pQaW"${on?'':' hidden'}>${field('pQa',t('pp_q_first'),a||'')}</div></div>`;}
function ppQPick(v){const g=$('pQon');if(!g)return;g.querySelectorAll('button').forEach(x=>{const o=x.dataset.v===v;x.classList.toggle('on',o);x.setAttribute('aria-pressed',o);});const w=$('pQaW');if(w)w.hidden=v!=='1';}
function ppQOn(){const g=$('pQon'),o=g&&g.querySelector('.on');return !!o&&o.dataset.v==='1';}
function ppQDirty(){return !!$('pQon')&&(edited('pQon')||(ppQOn()&&edited('pQa')&&numS($('pQa').value)!==numS($('pQa').defaultValue)));}
function ppQOk(){if(!$('pQon')||!ppQOn())return true;const inc=edited('sSal')&&num('sSal')>0?num('sSal'):S.salary,v=Math.round(num('pQa'));if(v>0&&v<inc)return true;ppShake($('pQa'));return false;}
function ppQSave(){if(!$('pQon'))return;const P=ppS();S.pro=Object.assign({},P,{q:ppQOn()?{on:true,a:Math.round(num('pQa'))}:{on:false,a:P.q&&+P.q.a||0}});}
/* 11b · la puerta en contexto, en la hoja «Lo básico». Sin el PRO abre la oferta; no sale si no alcanza, si la hoja se abrió desde «Qué podés mover» (6b) ni con una deuda atrasada.
   Con el PRO, la misma fila lleva a «Lo gastado este mes» en Tu plata */
function ppDoorOk(){if(ppOn())return true;if(!document.body.classList.contains('pp-door'))return false;if(freeCash()<0)return false;if(sheetOpen()&&SHCUR&&SHCUR.k==='move')return false;const n=today().getDate();return !monthPayments().some(x=>!x.paid&&!x.d.gone&&dueThisMonth(x.d)<n);}
function shOffer(){openSheet(`<h3>${t('pp_off_t')}</h3><div class="pp-3l"><p class="body">${t('pp_off_1')}</p><p class="body">${t('pp_off_2')}</p><p class="body">${t('pp_off_3')}</p></div><div class="pp-price">${t('pp_off_price')}</div><div class="two pp-pair"><button class="btn soft" data-action="pp-see">${t('pp_off_see')}</button><button class="btn soft" data-action="pp-no">${t('pp_off_no')}</button></div>`,{k:'ppoffer',f:shOffer});}
function ppGo(){closeSheet(true);tab='savings';render();setTimeout(()=>{const c=$('ppSpent');if(c)c.scrollIntoView({block:'start'});const f=$('ppAmt');if(f)f.focus({preventScroll:true});},350);}
/* el panel de la maqueta: 'pro' con el PRO, 'sin' sin el PRO (con la puerta), 'o' la O tal cual */
function ppMode(v,go){const B=document.body.classList;B.toggle('pp-on',v==='pro');B.toggle('pp-door',v==='sin');try{if(typeof window.maqProSync==='function')window.maqProSync(v);}catch(e){}if(go){closeSheet(true);tab='savings';render();}else render(true);}
window.maqProDemo=function(){const go=()=>{loadDemo('base');const n=today(),since=paydays().last,iso=k=>{const d=new Date(n.getFullYear(),n.getMonth(),n.getDate()-k);return localISO(d<since?since:d);};
  S.pro={g:[{id:uid(),d:iso(4),a:35000,g:'b'},{id:uid(),d:iso(2),a:8000,g:'q'},{id:uid(),d:iso(0),a:12000,g:'q'}],q:{on:true,a:700000}};S.demoSig=dataSig();save();closeSheet(true);setScr=null;tab='savings';applyTheme();ppMode('pro');pgTo(0);toast(t('demo_loaded',{name:t('demo_base')}));};
  if(S.demoSig===dataSig())go();else ask(t('demo_confirm',{name:t('demo_base')}),t('demo_confirm_ok'),true).then(y=>{if(y)go();});};
document.addEventListener('keydown',e=>{if(e.key==='Enter'&&e.target&&e.target.id==='ppAmt'){e.preventDefault();ppAdd();}});
'''
rep('/* 5c · «Pagos de este mes»: cada deuda es una fila con su estado;', JS + '/* 5c · «Pagos de este mes»: cada deuda es una fila con su estado;')

# ---------------------------------------------------------------- Tu plata: la cajita S2a en lugar de «Por día» (solo con el PRO)
rep("${dy>0?pxMiniO('wkMini','week',t('px_day_eb'),t('px_wk_about',{amount:money(dy)}),t('px_day_sub'),'',money(dy)):''}",
    "${ppOn()?ppMiniS2a():dy>0?pxMiniO('wkMini','week',t('px_day_eb'),t('px_wk_about',{amount:money(dy)}),t('px_day_sub'),'',money(dy)):''}")
# «Tu mes» con una barra por fila (10b); sin el PRO, row() da exactamente lo mismo que antes (bar vacío)
rep("const row=(act,lab,sub,amt,done,cls)=>`<button class=\"row-btn${done?' ok':''}\" ${act}><div class=\"name\">${lab}${sub?`<small>${sub}</small>`:''}</div><div class=\"amt${cls?' '+cls:''}\">${amt}</div><span class=\"chev\">›</span></button>`;",
    "const row=(act,lab,sub,amt,done,cls,bar)=>`<button class=\"row-btn${done?' ok':''}${bar?' pp-r':''}\" ${act}><div class=\"name\">${lab}${sub?`<small>${sub}</small>`:''}</div><div class=\"amt${cls?' '+cls:''}\">${amt}</div><span class=\"chev\">›</span>${bar||''}</button>`;const PB=e>0&&ppOn()?ppSums():null; /* P · 10b (solo con el PRO) */")
rep("${row('data-action=\"ess\"',t('mn_o_ess'),e>0?t('mn_o_ess_s'):t('until_add_ess'),e>0?neg(p.ess):'—',false)}",
    "${row('data-action=\"ess\"',t('mn_o_ess'),e>0?(PB&&PB.b>0?t('pp_spent_amt',{amount:money(PB.b)}):t('mn_o_ess_s')):t('until_add_ess'),e>0?neg(p.ess):'—',false,'',PB?ppBar(1,PB.b,p.ess):'')}")
rep("t('mn_o_debts_s'),neg(p.debt),debtsDone):''", "t('mn_o_debts_s'),neg(p.debt),debtsDone,'',PB?ppBar(2,PB.debt,p.debt):''):''")
rep("fm>0?t('per_mo_amt',{amount:neg(fm)}):t('mn_o_fund_any'),fundDone,fm>0?'mo':'mo any')",
    "fm>0?t('per_mo_amt',{amount:neg(fm)}):t('mn_o_fund_any'),fundDone,fm>0?'mo':'mo any',PB&&fm>0?ppBar(3,PB.fund,fm):'')")
rep("<span class=\"amt\">${money(Math.abs(free))}</span><span class=\"chev\" aria-hidden=\"true\">›</span></div>`:''}",
    "<span class=\"amt\">${money(Math.abs(free))}</span><span class=\"chev\" aria-hidden=\"true\">›</span></div>${PB&&free>0?ppTotBar(PB,free):''}`:''}")
# la tarjeta de lo gastado (8c) va debajo de las cajitas; la de la quincena (9b), debajo de «Tu mes»
rep("return (e>0?`<div id=\"mnTop\">${top}${pxDuoO(free,wk,pd)}</div>`:top)+order;}",
    "return (e>0?`<div id=\"mnTop\">${top}${pxDuoO(free,wk,pd)}</div>`:top)+(PB?ppSpentCard():'')+order+(PB?ppQuinCard():'');}")

# ---------------------------------------------------------------- 11b · la puerta en la hoja «Lo básico» (al final, antes de «Guardar», como en la página de decisiones)
rep("function shEss(){openSheet(`<span class=\"card-art\">${art('wallet')}</span><h3>${t('st_ess_t')}</h3>",
    "function shEss(){const ppd=ppDoorOk();openSheet(`<span class=\"card-art\">${art('wallet')}</span><h3>${t('st_ess_t')}</h3>")
rep("${field('eEss',t('f_ess'),S.essentials||'')}\n  <div class=\"btnrow\"><button class=\"btn wide\" data-action=\"ess-save\">${t('save')}</button></div>`);setTimeout(",
    "${field('eEss',t('f_ess'),S.essentials||'')}${ppd?`<div class=\"doors pp-doors\">${door(ppOn()?'pp-go':'pp-offer',t('pp_door'))}</div>`:''}\n  <div class=\"btnrow\"><button class=\"btn wide\" data-action=\"ess-save\">${t('save')}</button></div>`,ppd?{k:'ess',f:shEss}:undefined);setTimeout(")

# ---------------------------------------------------------------- 9b · la quincena en la hoja del ingreso (solo con el PRO): guardar, «¿Salir sin guardar?» y el monto que no cabe
rep("+(k==='sal'?`<p class=\"hint\">${t('sal_hint')}</p>`+salExtra():'')", "+(k==='sal'?`<p class=\"hint\">${t('sal_hint')}</p>`+salExtra()+(ppOn()?ppQField():''):'')")
rep("(k==='sal'&&['sAgui','sEsc'].some(i=>edited(i)&&numS($(i).value)!==numS($(i).defaultValue)))",
    "(k==='sal'&&['sAgui','sEsc'].some(i=>edited(i)&&numS($(i).value)!==numS($(i).defaultValue)))||(k==='sal'&&ppOn()&&ppQDirty())")
rep("else if(k==='sal'){if(edited('sSal')){const v=num('sSal');if(v>0)S.salary=v;}", "else if(k==='sal'){if(ppOn()&&!ppQOk())return;if(edited('sSal')){const v=num('sSal');if(v>0)S.salary=v;}")
rep("if(edited('sEsc'))S.escolar=Math.max(0,num('sEsc'))||0;} /* O · 7b/7c */", "if(edited('sEsc'))S.escolar=Math.max(0,num('sEsc'))||0;if(ppOn())ppQSave();} /* O · 7b/7c · P · 9b */")

# ---------------------------------------------------------------- el primer consejo del recorrido de Tu plata habla de la cajita de al lado: con el PRO dice «por semana con lo que anotaste»
rep("b:S.essentials>0?'ct_mn1_b':'ct_mn1n_b'", "b:S.essentials>0?(ppOn()?'pp_ct_mn1_b':'ct_mn1_b'):'ct_mn1n_b'")

# ---------------------------------------------------------------- las acciones nuevas
rep("    case 'close':if(confirmResolve){answer(false);}else closeSheet();break;",
    "    case 'pp-week':shS2a();break;case 'pp-g':ppPick(b.dataset.v);break;case 'pp-add':ppAdd();break;case 'pp-spent':shSpent();break;case 'pp-rm':ppRm(id);break; /* P · PRO (maqueta) */\n"
    "    case 'pp-offer':shOffer();break;case 'pp-see':ppMode('pro',true);break;case 'pp-no':closeSheet();break;case 'pp-qon':ppQPick(b.dataset.v);break;case 'pp-go':ppGo();break;\n"
    "    case 'close':if(confirmResolve){answer(false);}else closeSheet();break;")

assert s.count('(?<') == base.count('(?<') == 0
assert not any(l.startswith('const WEBP=') for l in s.split('\n'))
open(f'{P}/index.sinwebp.html', 'w', encoding='utf-8').write(s)
print('ed_p: listo · claves nuevas por idioma:', len(ES), '· bytes', len(s.encode()), '· md5', hashlib.md5(s.encode()).hexdigest()[:8])
