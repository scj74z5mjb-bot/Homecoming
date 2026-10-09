# Ediciones de la maqueta O sobre maq-O/index.sinwebp.html (sin la línea const WEBP=). Reemplazos exactos: cada texto aparece una vez.
# Se parte siempre de index.sinwebp.N.html (la copia de N) para poder repetirlo. No imprime nunca la línea WEBP.
import os, sys
SP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
O = f'{SP}/maq-O'
s = open(f'{O}/index.sinwebp.N.html', encoding='utf-8').read()
assert 'const WEBP=' not in s.split('\n')[0] and not any(l.startswith('const WEBP=') for l in s.split('\n'))

def rep(old, new, n=1):
    global s
    assert s.count(old) == n, (s.count(old), old[:90])
    s = s.replace(old, new)

def bloque(ini, fin, nuevo, nlin_ini=None):
    """Reemplaza las líneas desde la que empieza con `ini` hasta la que termina con `fin` (inclusive)."""
    global s
    L = s.split('\n')
    i = [k for k, l in enumerate(L) if l.startswith(ini)]
    assert len(i) == 1, (len(i), ini[:60])
    i = i[0]
    j = next(k for k in range(i, len(L)) if L[k].endswith(fin))
    L[i:j + 1] = nuevo.split('\n')
    s = '\n'.join(L)

# ---------------------------------------------------------------- 1. textos (es y en), claves px_
ES = '''px_wk_eb:"Por semana", px_wk_about:"unos {amount}", px_days_n:"{n} días", px_days_one:"1 día", px_until_day:"hasta el {payday}", px_wk_sheet:"Lo que te queda, repartido en las semanas hasta que te paguen.", px_o_paid_n:"Pagadas {n} de {m}", px_to_pay:"Por pagar", px_paid_state:"Pagado ✓", px_o_fund:"Ahorro de emergencia", px_next_eb:"Siguiente paso", px_miss:"faltan {amount}", px_miss_when:"faltan {amount} · {when}", px_miss_pay_one:"falta 1 pago", px_miss_pay:"faltan {n} pagos", px_miss_h_one:"falta 1 h", px_miss_h:"faltan {n} h", px_miss_mo_one:"falta 1 mes", px_miss_mo:"faltan {n} meses", px_move_h:"Qué podés mover", px_move_fund:"Bajar el ahorro al mes", px_move_budget:"Bajar lo de más", px_move_ess:"Revisar lo básico", px_move_talk:"Si ni así alcanza, hablá con quien te prestó antes de atrasarte.", px_fund_add_sub:"Cualquier monto cuenta.", px_esc_l:"Salario escolar (llega en enero)", px_jar_left:"Faltan {n} h para {name}.", px_jar_left_one:"Falta 1 h para {name}.", px_pick_row:"Elegir {name} para anotar el pago", px_open_debt:"Abrir {name}", '''
EN = '''px_wk_eb:"Per week", px_wk_about:"about {amount}", px_days_n:"{n} days", px_days_one:"1 day", px_until_day:"until the {payday}", px_wk_sheet:"What you have left, spread over the weeks until payday.", px_o_paid_n:"Paid {n} of {m}", px_to_pay:"To pay", px_paid_state:"Paid ✓", px_o_fund:"Emergency savings", px_next_eb:"Next step", px_miss:"{amount} to go", px_miss_when:"{amount} to go · {when}", px_miss_pay_one:"1 payment to go", px_miss_pay:"{n} payments to go", px_miss_h_one:"1 h to go", px_miss_h:"{n} h to go", px_miss_mo_one:"1 month to go", px_miss_mo:"{n} months to go", px_move_h:"What you can move", px_move_fund:"Lower monthly savings", px_move_budget:"Lower what you add on top", px_move_ess:"Review your essentials", px_move_talk:"If it still falls short, talk to whoever lent you the money before you fall behind.", px_fund_add_sub:"Any amount counts.", px_esc_l:"Salario escolar (January bonus)", px_jar_left:"{n} h to go for {name}.", px_jar_left_one:"1 h to go for {name}.", px_pick_row:"Choose {name} to record the payment", px_open_debt:"Open {name}", '''
rep('px_yv_start:"Si empezás hoy de cero', ES + 'px_yv_start:"Si empezás hoy de cero')
rep('px_yv_start:"If you start from zero', EN + 'px_yv_start:"If you start from zero')

# ---------------------------------------------------------------- 1b. O3 (9 oct) · P1: shMonth de N se quita (la de O la reemplazaba en silencio: la última definición gana); así no queda ninguna función repetida
bloque('function shMonth(){const mp=monthPayments();if(!mp.length)return;', "f:shMonth});}", '')

# ---------------------------------------------------------------- 1c. O3 (9 oct) · P2-4: las barras no arrancan de 0 cuando la pantalla se redibuja (v7.57 y N lo hacían en cada render: al tocar «Ya pagué» la barra del ahorro volvía a 0 y subía otra vez)
rep("requestAnimationFrame(()=>v.querySelectorAll('.bar i[data-w]').forEach(b=>b.style.width=b.dataset.w));navSync();tipsMaybe();}",
    "{const bw=[...v.querySelectorAll('.bar i[data-w]')];if(BARW.tab===tab){bw.forEach((b,i)=>{if(BARW.w[i]!=null){b.style.transition='none';b.style.width=BARW.w[i];}});void v.offsetWidth;bw.forEach(b=>{b.style.transition='';});}BARW={tab:tab,w:bw.map(b=>b.dataset.w)};requestAnimationFrame(()=>bw.forEach(b=>b.style.width=b.dataset.w));} /* O3 · cada barra sale de donde estaba la última vez en esta pestaña y solo se mueve si su valor cambió; al entrar a la pestaña arranca de 0 como siempre */navSync();tipsMaybe();}")
rep("let tourI=-1,tourL=[],tourTab='today',", "let BARW={tab:'',w:[]};let tourI=-1,tourL=[],tourTab='today',")

# ---------------------------------------------------------------- 1d. O3 (9 oct) · P2-1: el recorrido de Deudas ya no dibuja la raya bajo el monto de «Tu plan» (v7.57 y N: tourMark pone .tour-mark rs-A, un ::after de 3 px; Wilmer: «sigues mostrando el monto subrayado»). Sin `mark`, la ventana ilumina la cajita y nada más
rep("{sel:'#planHead',alt:'#planCard',mark:'.big',t:'ct_debts1_t',b:'ct_debts1_b'}", "{sel:'#planHead',alt:'#planCard',t:'ct_debts1_t',b:'ct_debts1_b'}", 2)

# ---------------------------------------------------------------- 1e. O3 (9 oct) · P2-2: «Agregué a mi ahorro» tiene su leyenda, como «Usé mi ahorro» («Para eso está.»)
rep('''${k==='use'?`<p class="hint">${tm('sh_fund_use_sub','px_fund_use_sub')}</p>`:''}''', '''<p class="hint">${k==='use'?tm('sh_fund_use_sub','px_fund_use_sub'):t('px_fund_add_sub')}</p>''')

# ---------------------------------------------------------------- 1f. O3 (9 oct) · P2-3: meses con mayúscula inicial en «Gastos del año» (la lista y su hoja; dentro de una frase siguen en minúscula)
rep("<small>${d?t('yv_row_paid'):monthName(y.month-1)}</small>", "<small>${d?t('yv_row_paid'):capM(monthName(y.month-1))}</small>")
rep("[t('yv_month'),mn]", "[t('yv_month'),capM(mn)]")
rep("function monthName(i){return t('month_names').split(',')[i];}", "function monthName(i){return t('month_names').split(',')[i];}\nfunction capM(s){s=String(s);return s.charAt(0).toUpperCase()+s.slice(1);} /* O3 · «Marzo» solo, como etiqueta; «en marzo» dentro de una frase se queda como estaba */")

# ---------------------------------------------------------------- 1g. O3 (9 oct) · P2-5: «Pagos anotados» con raya fina arriba y abajo (la misma --hair de las demás filas), para que el número no quede suelto al otro extremo
rep('<div class="runway"><span>${t(\'pay_count\')}</span><strong>${L.length}</strong></div>', '<div class="runway px-runway"><span>${t(\'pay_count\')}</span><strong>${L.length}</strong></div>')

# ---------------------------------------------------------------- 2. Tu plata: la tarjeta y las dos cajitas (1b), estados (2c), tres puertas (6b)
rep('''    ${wk>0?`<p class="body" id="mnWeek">${t('mn_week',{week:money(wk)})}</p>`:''}${free<0?`<p class="body" id="mnShortTip">${t('r_short_b')}</p>`:'' /* spec 6l T6 · cuando no alcanza, el consejo corto va arriba en Tu plata (maqueta 14) */}</div></section>`;''',
    '''    </div></section>`; /* O · 1b: la frase de la semana pasa a una cajita debajo; 6b: el consejo corto pasa a la hoja «Qué podés mover» */''')
rep("  return top+order;}", "  return (e>0?`<div id=\"mnTop\">${top}${pxDuoO(free,wk,pd)}</div>`:top)+order;}")  # O2 · 6: un contenedor sin estilo con la tarjeta y las cajitas, para que el recorrido ilumine las dos
rep("savings:()=>[{sel:'#moneyCard',t:'ct_mn1_t'", "savings:()=>[{sel:'#mnTop',alt:'#moneyCard',t:'ct_mn1_t'")
rep("t('mn_o_debts'),debtsDone?t('mn_o_debts_done'):live?t('wz5_row_total'):t('mn_o_debts_s'),neg(p.debt)",
    "t('mn_o_debts'),debtsDone?t('mn_o_debts_done'):live?(mp.length?(mp.some(x=>x.paid)?t('px_o_paid_n',{n:mp.filter(x=>x.paid).length,m:mp.length}):t('px_to_pay')):t('wz5_row_total')):t('mn_o_debts_s'),neg(p.debt)")  # 2c
rep("t('mn_o_fund'),fundDone?t('mn_o_fund_done'):t('mn_o_fund_s')", "t('px_o_fund'),fundDone?t('mn_o_fund_done'):t('px_to_pay')")  # 2c
rep(''':''}<p class="hint" style="margin-top:8px">${t('mn_o_hint')}</p></section>`;''',
    ''':''}${e>0&&free<0?`<div class="doors px-move">${door('move',t('px_move_h'))}</div>`:''}<p class="hint" style="margin-top:8px">${t('mn_o_hint')}</p></section>`;''')  # 6b

NUEVAS_TUPLATA = r'''/* O · piezas nuevas de Tu plata y Progreso (LENGUAJE 32, 9 oct). Solo tokens y clases que ya existen. Los helpers de O llevan sufijo O (pxMiniO, pxDuoO): pxMini y pxDuo ya son de N (L) y tienen otra firma. */
function pxMiniO(id,act,lab,num,sub,ex,amt){const L=String(amt!=null?amt:num).replace(/<[^>]*>/g,'').length,cl=L>=15?' xx':L>=13?' xl':L>=11?' lg':'';return `<button class="card mini" id="${id}" data-action="${act}"${ex||''}><span class="eyebrow">${lab}</span><span class="num${cl}">${num}</span><span class="sub">${sub||''}</span><span class="chev" aria-hidden="true">›</span></button>`;}
function daysToPay(){const n=today(),t0=new Date(n.getFullYear(),n.getMonth(),n.getDate());return Math.max(1,Math.round((paydays().next-t0)/864e5));}
/* 1b · «Por semana» (abre la cuenta) y «Hasta que te paguen» (abre la hoja del ingreso); sin lo que te queda positivo no hay «Por semana» y la otra va sola */
function pxDuoO(free,wk,pd){const d=daysToPay();return `<div class="e1-duo px-duo" id="mnDuo">${wk>0?pxMiniO('wkMini','week',t('px_wk_eb'),t('px_wk_about',{amount:money(wk)}),'','',money(wk)):''}${pxMiniO('dayMini','settings',t('eb_until'),t(d===1?'px_days_one':'px_days_n',{n:d}),t('px_until_day',{payday:ordDay(pd.next.getDate())}),' data-f="sSal"')}</div>`;}
function shWeek(){const free=freeCash(),wk=weekAmount();openSheet(`<span class="card-art">${art('wallet')}</span><h3>${t('px_wk_eb')}</h3><div class="e1-duo">${kMini(t('mn_left_eb'),money(Math.max(0,free)),'')}${kMini(t('px_wk_eb'),t('px_wk_about',{amount:money(wk)}),'')}</div><p class="body">${t('px_wk_sheet')}</p>`,{k:'week',f:shWeek});}
/* 6b · tres puertas; cada una abre la hoja de siempre y, al cerrarla, se vuelve aquí */
function shMove(){openSheet(`<span class="card-art">${art('wallet')}</span><h3>${t('px_move_h')}</h3><div class="doors px-doors">${door('settings',t('px_move_fund'),'',' data-f="sFund"')}${door('budget',t('px_move_budget'))}${door('ess',t('px_move_ess'))}</div><p class="hint">${t('px_move_talk')}</p>`,{k:'move',f:shMove});}
/* 5c · «Pagos de este mes»: cada deuda es una fila con su estado; tocar la fila la elige, la flechita del nombre abre la hoja de la deuda y un solo «Ya pagué» anota la elegida */
let MSEL=null;
function pickRow(id){MSEL=id;const x=monthPayments().find(y=>y.d.id===id&&!y.paid);document.querySelectorAll('#payList .prow').forEach(r=>{const on=r.dataset.id===id;r.classList.toggle('sel',on);const b=r.querySelector('.psel');if(b)b.setAttribute('aria-pressed',on?'true':'false');});const y=$('mYa');if(y&&x){y.dataset.id=id;y.dataset.amount=Math.round(x.amount);}}
function shMonth(){const mp=monthPayments();if(!mp.length)return;
  const pend=mp.filter(x=>!x.paid);if(!pend.some(x=>x.d.id===MSEL))MSEL=pend.length?pend[0].d.id:null;const sel=pend.find(x=>x.d.id===MSEL);
  const row=x=>{const id=esc(x.d.id),on=!x.paid&&x.d.id===MSEL;return `<div class="row-btn prow${x.paid?' done':''}${on?' sel':''}" data-id="${id}">${x.paid?'':`<button class="psel" data-action="mrow-sel" data-id="${id}" aria-pressed="${on}" aria-label="${esc(t('px_pick_row',{name:x.d.name}))}"></button>`}<span class="pnw"><span class="nm">${esc(x.d.name)}</span><button class="pgo" data-action="dhist" data-id="${id}" aria-label="${esc(t('px_open_debt',{name:x.d.name}))}"><span aria-hidden="true">›</span></button></span><span class="pamt">${money(x.paid?x.paidTotal:x.amount)}</span><small class="pdue">${x.paid?t('paid_on',{day:ordDay(new Date(x.paid.date+'T12:00').getDate())}):t('due_on',{day:ordDay(dueThisMonth(x.d))})}</small><span class="pstate${x.paid?' ok':''}">${x.paid?t('px_paid_state'):t('px_to_pay')}</span></div>`;};
  openSheet(`<span class="card-art">${art('calendar')}</span><h3>${t('this_month')}</h3><div id="payList">${mp.map(row).join('')}</div>${sel?`<div class="btnrow"><button class="btn wide" id="mYa" data-action="pay" data-id="${esc(sel.d.id)}" data-amount="${Math.round(sel.amount)}">${t('paid_btn')}</button></div>`:''}<button class="btn soft wide" style="margin-top:14px" data-action="reminders">${t('rem_btn')}</button><p class="hint">${px('rem_hint')}</p>`,{k:'month',f:shMonth});}
/* 4b · el siguiente paso del ahorro: la misma cuenta de antes, en una función para la tarjeta y para su hoja (GW: el mes en que llegás, si hay ahorro al mes) */
function abbrMY(d){const m=monthName(d.getMonth()).slice(0,3);return (S.lang==='es'?m.toLowerCase():m)+' '+d.getFullYear();}
function fundGoal(){let GW=null;
@@GOAL@@
  return {f,e,months,goal,pct,nxt,goalLine,GW};}
/* O2 (9 oct) · «faltan ₡600,000 · ago 2027»: si cabe en una línea sale con el «·»; si no, en dos renglones y sin el punto (la misma clave px_miss_when, partida en el « · »). pxFitDuo decide al pintar y al cambiar el ancho; también baja un escalón el monto que no cabe en su cajita. */
function pxMW(s){const i=s.indexOf(' · ');return i<0?s:`<span class="px-mw"><span class="px-m">${s.slice(0,i)}</span> <span class="px-w"><i class="px-dot">· </i>${s.slice(i+3)}</span></span>`;}
/* O3 · P2-6 · la lista de deudas: los montos de un mismo bloque miden lo mismo (el más ancho manda), así el texto de cada fila y su barrita terminan en la misma x */
function pxFitList(){document.querySelectorAll('#view .e3-deudas .lst').forEach(l=>{const a=[...l.querySelectorAll('.lamt')];a.forEach(x=>{x.style.minWidth='';});const w=Math.max(0,...a.map(x=>x.getBoundingClientRect().width));if(w>0)a.forEach(x=>{x.style.minWidth=w+'px';x.style.textAlign='right';});});}
function pxFitDuo(){pxFitList();document.querySelectorAll('.px-mw').forEach(e=>{e.classList.remove('px-two');const m=e.firstElementChild,w=e.lastElementChild;if(w.getBoundingClientRect().top-m.getBoundingClientRect().top>4)e.classList.add('px-two');});
  document.querySelectorAll('.px-duo>.mini .num').forEach(n=>{if(n.dataset.b==null)n.dataset.b=n.className;n.className=n.dataset.b;const R=['lg','xl','xx'],cur=R.findIndex(c=>n.classList.contains(c));for(let k=cur+1;k<R.length&&n.scrollWidth>n.clientWidth+.5;k++){n.classList.remove('lg','xl','xx');n.classList.add(R[k]);}});
  const dd=document.getElementById('mnDuo');if(dd){const ns=[...dd.querySelectorAll('.num')],R=['lg','xl','xx'],rk=n=>R.findIndex(c=>n.classList.contains(c)),mx=Math.max(...ns.map(rk));ns.forEach(n=>{if(rk(n)<mx){n.classList.remove('lg','xl','xx');n.classList.add(R[mx]);}});}}
try{const v=document.getElementById('view');new MutationObserver(pxFitDuo).observe(v,{childList:true,subtree:true});new ResizeObserver(pxFitDuo).observe(v);addEventListener('resize',pxFitDuo);if(document.fonts&&document.fonts.ready)document.fonts.ready.then(pxFitDuo);}catch(e){}
function fundDuo(G){const {f,e,goal,nxt,GW}=G,n=fundLog().length,miss=nxt?Math.ceil(nxt[0]-f):0;
  const nextBox=e>0?(nxt?pxMiniO('goalMini','goal',t('px_next_eb'),money(Math.ceil(nxt[0])),GW?pxMW(t('px_miss_when',{amount:money(miss),when:abbrMY(GW)})):t('px_miss',{amount:money(miss)})):pxMiniO('goalMini','goal',t('goal_done'),money(goal),'')):'';
  const logBox=n||f>0?pxMiniO('logMini','fund-log',t('fl_open'),n,''):'';
  return nextBox||logBox?`<div class="e1-duo px-duo px-fduo">${nextBox}${logBox}</div>`:'';}
function shGoal(){const G=fundGoal(),{f,e,goal,nxt,goalLine}=G;if(!(e>0))return;
  openSheet(`<span class="card-art">${art('piggy')}</span><h3>${t('px_next_eb')}</h3><div class="e1-duo">${kMini(t('eb_fund'),money(f),'')}${kMini(t(nxt?nxt[1]:'goal_done'),money(Math.ceil(nxt?nxt[0]:goal)),'')}</div><p class="body">${goalLine||''}</p>`,{k:'goal',f:shGoal});}
/* 7b/7c · el aguinaldo vive en la hoja del ingreso (la cuenta es la de antes), con el salario escolar opcional (se guarda, todavía no entra en ninguna cuenta) */
function aguiPlan(){const {f,goal}=fundGoal(),ag=S.aguinaldo;if(!(ag>0))return '';const toFund=Math.min(Math.max(0,goal-f),Math.round(ag*.5)),tg=targetDebt(),toDebt=tg?Math.min(tg.balance,Math.round((ag-toFund)*.7)):0,you=ag-toFund-toDebt;return t('agui_plan',{amount:money(ag),fund:money(toFund),debt:money(toDebt),name:tg?esc(tg.name):'—',you:money(you)});}
function salExtra(){const ag=S.aguinaldo,sc=S.escolar,agi=aguiPlan();return `<div class="px-extra"><label for="sAgui">${t('agui_amount')}</label><input inputmode="numeric" id="sAgui" value="${esc(ag?fmtIn(ag):'')}"><p class="hint">${t('agui_sub')}</p>${agi?`<p class="body">${agi}</p>`:''}<label for="sEsc">${t('px_esc_l')}</label><input inputmode="numeric" id="sEsc" value="${esc(sc?fmtIn(sc):'')}"></div>`;}
'''
# el bloque de la cuenta del ahorro se copia tal cual de vSavings (una sola fuente)
L = s.split('\n')
iv = [k for k, l in enumerate(L) if l == 'function vSavings(){']
assert len(iv) == 1
iv = iv[0]
ij = next(k for k in range(iv, iv + 12) if L[k].startswith("  const ym=yearlyMonthly(),ag=S.aguinaldo;"))
goal_block = '\n'.join(L[iv + 1:ij])
assert goal_block.startswith('  const f=S.fund.balance,e=S.essentials') and 'let goalLine' in goal_block and goal_block.count("goalLine=t('sav_goal',") == 1
a1 = "if(n<=600&&isFinite(d.getTime()))goalLine=t('sav_goal',"
assert goal_block.count(a1) == 1
goal_block = goal_block.replace(a1, "if(n<=600&&isFinite(d.getTime())){GW=d;goalLine=t('sav_goal',")
a2 = "});else goalLine=t('sav_goal_nomo',{missing:money(miss)});}"
assert goal_block.count(a2) == 1
goal_block = goal_block.replace(a2, "});}else goalLine=t('sav_goal_nomo',{missing:money(miss)});}")
NUEVAS_TUPLATA = NUEVAS_TUPLATA.replace('@@GOAL@@', goal_block)
# vSavings usa fundGoal(); la tarjeta del ahorro (4b) y sin la tarjeta del aguinaldo (7b)
L[iv + 1:ij] = ['  const G=fundGoal(),{f,e,months,goal,pct,nxt,goalLine}=G;']
s = '\n'.join(L)
# la línea de ag/agi
L = s.split('\n')
ia = [k for k, l in enumerate(L) if l.startswith("  const ym=yearlyMonthly(),ag=S.aguinaldo;let agi='';")]
assert len(ia) == 1
L[ia[0]] = "  const ym=yearlyMonthly();"
s = '\n'.join(L)
# se inserta lo nuevo justo antes de vSavings
rep('function vSavings(){', NUEVAS_TUPLATA + 'function vSavings(){')
# la tarjeta del ahorro: de «<section class="card" id="fundCard">» a la línea con fl-open
bloque('  <section class="card" id="fundCard">', "</section>",
'''  <section class="card" id="fundCard"><span class="card-art">${art('piggy')}</span><div class="eyebrow">${t('eb_fund')}</div><div class="big">${money(f)}</div><p class="money">${f>0&&e>0?t('sav_months',{months:monthsText(months)}):f>0?'':t('sav_hero_zero')}</p>
    ${e>0?`<div class="bar fundbar thick"><i data-w="${Math.floor(pct)}%" style="width:0"></i></div>${fundMarks(months)}`:`<p class="body" style="margin-top:10px">${t('sav_need_ess')}</p><button class="btn soft small" style="margin-top:12px" data-action="ess">${t('until_add_ess')}</button>`}
    <div class="btnrow" id="fundBtns"><button class="btn soft" data-action="fund" data-k="add">${t('sav_add')}</button><button class="btn soft" data-action="fund" data-k="use">${t('sav_use')}</button></div>${fundDuo(G)}</section>''')
# fuera la tarjeta del aguinaldo (dos líneas)
L = s.split('\n')
ig = [k for k, l in enumerate(L) if l.startswith('''  <section class="card"><span class="card-art">${art('wings')}</span><div class="eyebrow">${t('agui_h')}</div>''')]
assert len(ig) == 1 and 'id="agui"' in L[ig[0] + 1] and L[ig[0] + 1].endswith('</section>')
del L[ig[0]:ig[0] + 2]
s = '\n'.join(L)

# ---------------------------------------------------------------- 3. acciones nuevas
rep("    case 'month':shMonth();break;", "    case 'month':MSEL=null;shMonth();break;\n    case 'week':shWeek();break;\n    case 'goal':shGoal();break;\n    case 'move':shMove();break;\n    case 'mrow-sel':pickRow(id);break;\n    case 'agui-open':if(S.aguinaldo>0){S.aguiYear=today().getFullYear();save();}shSettings('sSal');break; /* O · 7b: el paso «Tu aguinaldo» de Hoy abre la hoja del ingreso */")
rep("setTimeout(shMonth,60);", "setTimeout(()=>{MSEL=null;shMonth();},60);")
rep('''a:'data-action="tab" data-tab="savings" data-scroll="agui"'}''', '''a:'data-action="agui-open"'}''')

# ---------------------------------------------------------------- 4. la hoja del ingreso (7b/7c)
rep("+(k==='sal'?`<p class=\"hint\">${t('sal_hint')}</p>`:'')+", "+(k==='sal'?`<p class=\"hint\">${t('sal_hint')}</p>`+salExtra():'')+")
rep("  else if(k==='sal'){if(edited('sSal')){const v=num('sSal');if(v>0)S.salary=v;}}",
    "  else if(k==='sal'){if(edited('sSal')){const v=num('sSal');if(v>0)S.salary=v;}if(edited('sAgui')){S.aguinaldo=num('sAgui');S.aguiYear=today().getFullYear();}if(edited('sEsc'))S.escolar=Math.max(0,num('sEsc'))||0;} /* O · 7b/7c */")
rep("return edited(id)&&numS(e.value)!==numS(e.defaultValue);}", "return (edited(id)&&numS(e.value)!==numS(e.defaultValue))||(k==='sal'&&['sAgui','sEsc'].some(i=>edited(i)&&numS($(i).value)!==numS($(i).defaultValue)));}")

# ---------------------------------------------------------------- 5. Progreso: 12b, 13b, 14b
rep('''${next?`<p class="body" style="margin-top:10px"><strong>${t('jar_l',{name:t('ms_'+next)})}</strong><br>${(left=>t(left===1?'jar_sub_one':'jar_sub',{left:hrs(left)}))(J.need-J.have)}</p>`:''}
    ${door('way',t('eb_way'),'','',t('way_pct',{pct:pct.toFixed(0)}))}</section>''',
    '''${next?`<p class="body" style="margin-top:10px">${(left=>left===1?t('px_jar_left_one',{name:t('ms_'+next)}):t('px_jar_left',{n:hrs(left),name:t('ms_'+next)}))(J.need-J.have)}</p>`:''}
    <button class="door px-way" data-action="way"><span class="dl">${t('eb_way')}</span><span class="val">${t('way_pct',{pct:pct.toFixed(0)})}</span><span class="chev" aria-hidden="true">›</span><span class="bar thick" aria-hidden="true"><i style="width:${Math.min(100,Math.max(0,pct)).toFixed(1)}%"></i></span></button></section>''')  # 12b
bloque('function paysCardHTML(){', "</section>`;}",
'''function paysCardHTML(){const L=paysSorted(),n=L.length,PH=payHours();
  return `<section class="card" id="paysCard"><h2>${t('history')}</h2>${n?`${L.slice(0,3).map(p=>payRow(p,PH)).join('')}<div class="doors">${n>3?door('pays',t('pays_all',{n})):''}${door('undo-pay',t('undo_pay'))}</div>`:`<p class="body">${t('history_empty')}</p>`}</section>`;}''')  # 14b
bloque('function stkCardHTML(){', "</section>`;}",
r'''/* 13b · bajo cada sticker que sigue, lo que falta, en minúscula; el que es la misma meta del tarrito no lleva línea. La tira se desliza de lado con los 26 (los tres de siempre primero) */
function pxMissTxt(a,jn){const pr=a.prog?a.prog():null;if(!pr||a.ok||(jn!=null&&a.id==='h'+jn))return '';const miss=pr[1]-pr[0];if(!(miss>0))return '';
  if(a.g==='cushion'){const e=S.essentials;if(!(e>0))return '';const m=Math.ceil(pr[1]*e-S.fund.balance);return m>0?t('px_miss',{amount:money(m)}):'';}
  const m=Math.ceil(miss-1e-9);
  if(a.g==='hours')return t(m===1?'px_miss_h_one':'px_miss_h',{n:hrs(m)});
  if(a.g==='ontime')return t(m===1?'px_miss_mo_one':'px_miss_mo',{n:m});
  return t(m===1?'px_miss_pay_one':'px_miss_pay',{n:m});}
function stkCardHTML(){const k=stkPick(),total=ACH.length,jn=jarState().next;
  const fig=a=>{const no=String(a.i+1).padStart(2,'0');if(a.ok){const drop=achDrop.has(a.id);if(drop)achDrop.delete(a.id);const rot=((a.i*37)%13)-6;
      return `<figure><button class="ach-slot on" data-action="stk-zoom" data-id="${a.id}" aria-label="${t('ach_zoom_aria',{name:t('ach_'+a.id)})}"><span class="ach-stk ${drop?'drop':''}" style="--r:${rot}deg">${stickerFR(a,a.i,'t')}</span></button><figcaption>${t('ach_'+a.id)}<span>${t('stk_have')}</span></figcaption></figure>`;}
    const nm=a.secret?t('ach_secret'):t('ach_'+a.id),prt=a.secret?'':pxMissTxt(a,jn);return `<figure><button class="ach-slot" data-action="stk-zoom" data-id="${a.id}" aria-label="${t('ach_zoom_aria_empty',{name:nm})}"><span class="slot-wm">homecoming</span><span class="slot-no">${t('ach_no',{n:no})}</span></button><figcaption>${nm}${prt?`<span>${prt}</span>`:''}</figcaption></figure>`;};
  const L=achievements(),first=[...k.last,...k.next],ids=new Set(first.map(a=>a.id)),rest=[...achEarnedOrder(L).filter(a=>!ids.has(a.id)),...L.filter(a=>!a.ok&&!a.secret&&!ids.has(a.id)),...L.filter(a=>!a.ok&&a.secret&&!ids.has(a.id))];
  return `<section class="card" id="stkCard"><h2>${t('milestones')}</h2><div class="stk-tira">${[...first,...rest].map(fig).join('')}</div>${door('album',t('album_door'),'','',t('ach_count',{done:k.got,total}))}</section>`;}''')

# ---------------------------------------------------------------- 6. CSS (solo tokens que ya existen)
CSS = '''
/* O (9 oct) · Tu plata y Progreso con lo que eligió Wilmer (LENGUAJE 32). Solo tokens que ya existen: ningún color escrito a mano. */
.px-duo{margin:0 0 20px}
.px-duo>.card{grid-row:auto;grid-template-rows:none;display:flex;flex-direction:column;justify-content:flex-start;align-items:stretch;text-align:left}.px-duo>.card>*{min-width:0} /* cada cajita se arma sola: si un rótulo largo baja de renglón, el monto de la otra no baja con él (Wilmer: «mucho espacio arribita del monto») */
.px-fduo{margin:16px 0 0}
.px-fduo>.card{padding:12px 8px 12px 10px}#view[data-tab="savings"] .px-fduo>.card{border-color:var(--hair);background:var(--ink)}.px-fduo>.card .chev{top:10px;right:8px}
.px-duo .mini .eyebrow{padding-right:20px}.px-duo.px-fduo .mini .eyebrow{padding-right:14px}
.px-move{margin-top:14px}
#payList .prow{position:relative;display:grid;grid-template-columns:minmax(0,1fr) auto;grid-template-rows:minmax(44px,auto) auto;column-gap:12px;row-gap:0;align-items:center;margin:0 -12px;width:calc(100% + 24px);padding:2px 12px 0;border-bottom:0;border-radius:0}
#payList .prow+.prow{border-top:1px solid var(--hair)}
#payList .psel{position:absolute;left:0;top:0;width:100%;height:100%;padding:0;border:0;border-radius:inherit;background:none;cursor:pointer;z-index:0;-webkit-tap-highlight-color:transparent}
#payList .psel:focus-visible{outline:2px solid var(--accent);outline-offset:-2px}
#payList .pnw{position:relative;grid-column:1;grid-row:1;justify-self:start;display:inline-flex;align-items:center;min-height:44px;max-width:100%;font-weight:600;color:var(--text);pointer-events:none}
#payList .pnw .nm{min-width:0;overflow-wrap:anywhere}
#payList .pgo{position:relative;z-index:1;pointer-events:auto;flex:none;min-width:44px;min-height:44px;padding:0 0 0 4px;border:0;background:none;display:inline-flex;align-items:center;justify-content:flex-start;font:400 1.375rem/1 var(--ui);color:var(--muted);cursor:pointer}
#payList .pamt{position:relative;grid-column:2;grid-row:1;font-weight:650;font-variant-numeric:tabular-nums;text-align:right;pointer-events:none}
#payList .pdue,#payList .pstate{position:relative;grid-row:2;margin:0;padding-bottom:8px;font-size:var(--t-rotulo);line-height:1.35;color:var(--muted);pointer-events:none}
#payList .pdue{grid-column:1}
#payList .pstate{grid-column:2;text-align:right;white-space:nowrap}
#payList .pstate.ok{color:var(--green);font-weight:650}
#payList .prow.done .pamt{text-decoration:line-through;font-weight:500;color:var(--muted)}
#payList .prow.sel{background:var(--accent-soft);box-shadow:inset 0 0 0 2px var(--accent);border-radius:14px}
#payList .prow.sel+.prow,#payList .prow.sel{border-top-color:transparent}
#sheet #mYa,#sheet [data-action=yearly-paid]:not(.soft){background:var(--apricot);color:var(--on-apricot)}
.door.px-way{flex-wrap:wrap;row-gap:4px}
.door.px-way .bar{flex:0 0 100%;margin:6px 0 6px}
.stk-tira{display:flex;gap:12px;overflow-x:auto;overscroll-behavior-x:contain;scroll-snap-type:x mandatory;-webkit-overflow-scrolling:touch;scrollbar-width:none;margin:6px -22px 4px;padding:2px 22px 8px;scroll-padding:0 22px}
.stk-tira::-webkit-scrollbar{display:none}
.stk-tira figure{flex:0 0 calc((100% - 44px)/3);min-width:0;scroll-snap-align:start}
.doors.px-doors{margin-top:40px}
.card .doors .door{margin-top:0;border-top:0} /* O2 · una sola raya: la de .doors */
.px-mw .px-m,.px-mw .px-w{white-space:nowrap}.px-mw .px-dot{font-style:normal}.px-mw.px-two .px-m,.px-mw.px-two .px-w{white-space:normal}.px-mw.px-two,.px-mw.px-two .px-w{display:block}.px-mw.px-two .px-dot{display:none} /* O2 · «faltan · fecha»: una línea con el punto, o dos renglones sin él */
#paysCard .doors{margin-top:8px}
.px-extra label{display:block;margin-top:14px}
.px-runway{padding:12px 0;margin:14px 0 4px;border-top:1px solid var(--hair);border-bottom:1px solid var(--hair)} /* O3 · P2-5 */
.chips.order{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,13rem),1fr));gap:8px}.chips.order .chip{min-width:0;flex:none;justify-content:center;text-align:center;overflow-wrap:anywhere} /* O3 · P2 nuevo: «cuál va primero», siempre del mismo ancho: uno debajo del otro en el teléfono (como v7.48) y dos columnas iguales si hay lugar; el texto no se parte */
'''
rep("\n.bar.thick{height:18px}", "\n.bar.thick{height:18px}" + CSS)

open(f'{O}/index.sinwebp.html', 'w', encoding='utf-8').write(s)
assert '(?<' not in s
print('ok', len(s))
