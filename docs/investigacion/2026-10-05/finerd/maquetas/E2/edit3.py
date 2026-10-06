import sys
P='/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad/maq-E2/app/index.html'
s=open(P,encoding='utf-8').read()
def rep(old,new):
    global s
    n=s.count(old)
    if n!=1: sys.exit(f'ERROR {n} veces: {old[:80]!r}')
    s=s.replace(old,new)
rep('''  if(!(e>0))top=`<section class="card" id="moneyCard"><span class="card-art">${art('wallet')}</span><div class="eyebrow">${t('mn_left_eb')}</div><p class="body">${t('until_need_ess')}</p><button class="btn soft small" style="margin-top:12px" data-action="ess">${t('until_add_ess')}</button></section>`;
  else top=`<section class="card" id="moneyCard"><span class="card-art">${art('wallet')}</span><div class="eyebrow">${free>=0?t('mn_left_eb'):t('mn_short')}</div><div class="big">${money(Math.abs(free))}</div>
    ${wk>0?`<p class="body" id="mnWeek">${t('mn_week',{week:money(wk)})}</p>`:''}${door('until',t('mn_see'))}</section>`;''',
'''  if(!(e>0))top=`<div class="lhead" id="moneyCard"><div class="lsec">${t('mn_left_eb')}</div><p class="body">${t('until_need_ess')}</p></div><div class="lst">${lrow('data-action="ess"',lico('home'),t('until_add_ess'),'','','door-row')}</div>`;
  else top=`<div class="lhead" id="moneyCard"><div class="lsec">${free>=0?t('mn_left_eb'):t('mn_short')}</div><div class="big">${money(Math.abs(free))}</div>
    ${wk>0?`<p class="body" id="mnWeek">${t('mn_week',{week:money(wk)})}</p>`:''}</div><div class="lst">${lrow('data-action="until"',lico('wallet'),t('mn_see'),'','','door-row')}</div>`; /* maqueta E2 · cabecera + fila */''')
rep('''  const row=(act,lab,sub,amt,done)=>`<button class="row-btn${done?' ok':''}" ${act}><div class="name">${lab}<small>${sub}</small></div><div class="amt">${amt}</div><span class="chev">›</span></button>`;
  const order=`<section class="card" id="payOrder"><div class="eyebrow">${t('mn_order_eb')}</div><p class="body" style="margin-bottom:8px">${t('mn_order_sub')}</p>
    ${row('data-action="ess"',t('mn_o_ess'),e>0?t('mn_o_ess_s'):t('until_add_ess'),e>0?money(e):'—',false)}
    ${live.length?row('data-action="tab" data-tab="today" data-sheet="month"',t('mn_o_debts'),debtsDone?t('mn_o_debts_done'):t('mn_o_debts_s'),money(S.budget),debtsDone):''}
    ${row('data-action="fund" data-k="add"',t('mn_o_fund'),fundDone?t('mn_o_fund_done'):t('mn_o_fund_s'),fm>0?money(fm):t('mn_o_fund_any'),fundDone)}
    ${ym>0?row('data-action="tab" data-tab="savings" data-scroll="yearlyCard"',t('mn_o_year'),t('mn_o_year_s'),money(ym),false):''}
    ${e>0&&wk>0?`<p class="body" style="margin-top:10px">${t('mn_o_rest',{week:money(wk)})}</p>`:''}<p class="hint" style="margin-top:8px">${t('mn_o_hint')}</p></section>`;
  const tp=tipOfDay(),tip=`<section class="card" id="moneyTip"><div class="eyebrow">${t(tp.k==='s'?'tip_eb_s':tp.k==='v'?'tip_eb_v':'mn_tip_eb')}</div><p class="body">${tp.txt}</p></section>`;''',
'''  const row=(act,ic,lab,sub,amt,done)=>lrow(act,lico(done?'check':ic),lab,sub,amt,done?'ok':''); /* maqueta E2 · las mismas filas, con icono */
  const order=`<div id="payOrder"><div class="lsec">${t('mn_order_eb')}</div><p class="lnote" style="margin:0 0 8px">${t('mn_order_sub')}</p><div class="lst">
    ${row('data-action="ess"','home',t('mn_o_ess'),e>0?t('mn_o_ess_s'):t('until_add_ess'),e>0?money(e):'—',false)}
    ${live.length?row('data-action="tab" data-tab="today" data-sheet="month"','card',t('mn_o_debts'),debtsDone?t('mn_o_debts_done'):t('mn_o_debts_s'),money(S.budget),debtsDone):''}
    ${row('data-action="fund" data-k="add"','bag',t('mn_o_fund'),fundDone?t('mn_o_fund_done'):t('mn_o_fund_s'),fm>0?money(fm):t('mn_o_fund_any'),fundDone)}
    ${ym>0?row('data-action="tab" data-tab="savings" data-scroll="yearlyCard"','cal',t('mn_o_year'),t('mn_o_year_s'),money(ym),false):''}</div>
    ${e>0&&wk>0?`<p class="body" style="margin-top:10px">${t('mn_o_rest',{week:money(wk)})}</p>`:''}<p class="hint" style="margin-top:8px">${t('mn_o_hint')}</p></div>`;
  const tp=tipOfDay(),tip=`<div id="moneyTip"><div class="lsec">${t(tp.k==='s'?'tip_eb_s':tp.k==='v'?'tip_eb_v':'mn_tip_eb')}</div><p class="body">${tp.txt}</p></div>`;''')
# vSavings
rep('''  return `<h1>${t('tab_savings')}</h1><p class="lead">${t('sav_lead')}</p>${door('tour',t('ct_help'),'how',' data-tt="savings"')}
  ${moneyTop()}
  <section class="card" id="fundCard"><span class="card-art">${art('piggy')}</span><div class="eyebrow">${t('eb_fund')}</div><div class="big">${money(f)}</div><p class="money">${f>0&&e>0?t('sav_months',{months:monthsText(months)}):f>0?'':t('sav_hero_zero')}</p>''',
'''  return `<div class="lstv"><h1>${t('tab_savings')}</h1><p class="lead">${t('sav_lead')}</p>
  ${moneyTop()}
  <section id="fundCard"><div class="lsec">${t('eb_fund')}</div><div class="lst">${lrow('data-action="fund-log"',`<span class="lico art" aria-hidden="true">${art('piggy')}</span>`,t('eb_fund'),f>0&&e>0?t('sav_months',{months:monthsText(months)}):f>0?'':t('sav_hero_zero'),money(f))}</div><div class="lblock">''')
rep('''<button class="btn soft wide small fl-open" data-action="fund-log">${t('fl_open')}</button>`:''}</section>
  <section class="card" id="yearlyCard"><span class="card-art">${art('receipt')}</span><div class="eyebrow">${t('eb_yearly')}</div><h2>${t('yearly_h')}</h2><p class="body" style="margin-bottom:8px">${S.yearly.length?t('yearly_sub',{monthly:money(ym)}):t('yearly_empty')}</p>
    ${S.yearly.slice().sort((a,b)=>a.month-b.month).map(y=>{const d=yrDone(y),gone=y.once&&y.paid;return `<button class="row-btn${gone?' done':''}" data-action="yearly-view" data-id="${esc(y.id)}"><div class="name">${esc(y.name)}<small>${d?t('yv_row_paid'):monthName(y.month-1)}</small></div><div class="amt">${money(y.amount)}<small>${gone?t('yv_once'):t('per_mo_amt',{amount:money(y.amount/12)}) /* v7.51 · R2-10 · R6-06 */}</small></div><span class="chev">›</span></button>`;}).join('')}
    <button class="add" data-action="yearly" data-id="">+ ${t('add_yearly')}</button></section>
  <section class="card"><span class="card-art">${art('wings')}</span><div class="eyebrow">${t('agui_h')}</div><h2>${t('agui_t')}</h2><p class="body">${t('agui_sub')}</p>
    <label for="agui">${t('agui_amount')}</label><input inputmode="numeric" id="agui" value="${esc(ag?fmtIn(ag):'')}">${agi?`<p class="body" style="margin-top:14px">${agi}</p>`:''}</section>`;''',
'''<button class="btn soft wide small fl-open" data-action="fund-log">${t('fl_open')}</button>`:''}</div></section>
  <section id="yearlyCard"><div class="lsec">${t('eb_yearly')}</div><p class="lnote" style="margin:0 0 8px">${S.yearly.length?t('yearly_sub',{monthly:money(ym)}):t('yearly_empty')}</p><div class="lst">
    ${S.yearly.slice().sort((a,b)=>a.month-b.month).map(y=>{const d=yrDone(y),gone=y.once&&y.paid;return lrow(`data-action="yearly-view" data-id="${esc(y.id)}"`,lico(d?'check':'cal'),esc(y.name),`${d?t('yv_row_paid'):monthName(y.month-1)} · ${gone?t('yv_once'):t('per_mo_amt',{amount:money(y.amount/12)})}`,money(y.amount),gone?'done':'');}).join('')}</div>
    <button class="add" data-action="yearly" data-id="">+ ${t('add_yearly')}</button></section>
  <section><div class="lsec">${t('agui_h')}</div><p class="body">${t('agui_sub')}</p>
    <label for="agui">${t('agui_amount')}</label><input inputmode="numeric" id="agui" value="${esc(ag?fmtIn(ag):'')}">${agi?`<p class="body" style="margin-top:14px">${agi}</p>`:''}</section>
  <div class="lst" style="margin-top:18px">${lrow('data-action="tour" data-tt="savings"',lico('help'),t('ct_help'),'','','door-row how')}</div></div>`;''')
# gesto de deslizar (solo maqueta)
rep('''document.addEventListener('click',e=>{const b=e.target.closest('[data-action]');if(!b)return;''',
'''/* maqueta E2 · deslizar una fila de deuda a la izquierda muestra «Ya pagué»; a la derecha o tocar afuera la cierra. El toque que termina un deslizamiento no abre la hoja. */
(()=>{let x0=null,y0=0,row=null,moved=false;
  document.addEventListener('pointerdown',e=>{row=e.target.closest('.lsw');if(!row)return;x0=e.clientX;y0=e.clientY;moved=false;},{passive:true});
  document.addEventListener('pointermove',e=>{if(!row||x0==null)return;const dx=e.clientX-x0;if(Math.abs(dx)>24&&Math.abs(dx)>Math.abs(e.clientY-y0)){moved=true;row.classList.toggle('open',dx<0);x0=null;}},{passive:true});
  document.addEventListener('pointerup',()=>{x0=null;});
  document.addEventListener('click',e=>{if(moved){moved=false;e.stopPropagation();e.preventDefault();return;}if(!e.target.closest('.lsw-pay'))document.querySelectorAll('.lsw.open').forEach(r=>{if(!r.contains(e.target)||e.target.closest('.lrow')){r.classList.remove('open');if(r.contains(e.target)){e.stopPropagation();e.preventDefault();}}});},true);})();
document.addEventListener('click',e=>{const b=e.target.closest('[data-action]');if(!b)return;''')
open(P,'w',encoding='utf-8').write(s); print('ok')
