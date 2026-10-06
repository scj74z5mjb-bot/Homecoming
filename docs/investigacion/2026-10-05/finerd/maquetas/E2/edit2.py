import sys
P='/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad/maq-E2/app/index.html'
s=open(P,encoding='utf-8').read()
def rep(old,new):
    global s
    n=s.count(old)
    if n!=1: sys.exit(f'ERROR {n} veces: {old[:80]!r}')
    s=s.replace(old,new)
# Deudas: cabecera
rep('''  return `<h1>${t('tab_debts')}</h1><p class="lead">${t('debts_lead')}</p>${door('tour',t('ct_help'),'how',' data-tt="debts"')}''',
'''  const mpD=monthPayments(),drow=d=>{const x=mpD.find(y=>y.d===d),mo=x?(x.paid?x.paidTotal:x.amount):dueMin(d),sub=d.balance>.005?(d.type==='cuotas'?`${t('cuo_row',{cuota:money(d.min),n:cuoLeft(d)})} · ${t('due_day',{day:ordDay(d.due)})}`:`${t('due_day',{day:ordDay(d.due)})} · ${t('per_mo_amt',{amount:money(mo)})}`):(d.type==='cuotas'?t('cuo_done'):t('dh_zero'));
    return `<div class="lsw">${x&&!x.paid?`<button class="lsw-pay" tabindex="-1" aria-hidden="true" data-action="pay" data-id="${esc(d.id)}" data-amount="${Math.round(x.amount)}">${t('paid_btn')}</button>`:''}${lrow(`data-action="dhist" data-id="${esc(d.id)}"`,lico(d.type==='card'?'card':d.type==='cuotas'?'bag':'home'),esc(d.name),sub,money(d.balance),d.balance>.005?'':'done',d.balance>.005?`<span class="lbar"><i style="width:${debtPct(d).toFixed(1)}%"></i></span>`:'')}</div>`;}; /* maqueta E2 · fila por deuda; deslizar a la izquierda muestra «Ya pagué» (solo maqueta) */
  return `<div class="lstv"><h1>${t('tab_debts')}</h1><p class="lead">${t('debts_lead')}</p>''')
rep('''  <section class="card" id="totalCard"><span class="card-art">${art('hourglass')}</span><div class="eyebrow">${t('eb_total')}</div><div class="big">${money(total)}</div>${S.debts.length>1?`<p class="money">${t('debts_hero',{count:S.debts.length})}</p>`:''}${total>.005?door('total',t('tot_open')):''}</section>
  <section class="card" id="planCard"><div id="planHead"><div class="eyebrow">${t('plan_h')}</div><div class="big">${money(S.budget)}</div><p class="money">${t('per_month')}</p>''',
'''  <div class="lhead" id="totalCard"><div class="lsec">${t('eb_total')}</div><div class="big">${money(total)}</div>${S.debts.length>1?`<p class="money">${t('debts_hero',{count:S.debts.length})}</p>`:''}</div>
  <div class="lst">${total>.005?lrow('data-action="total"',lico('pie'),t('tot_open'),'','','door-row'):''}</div>
  <div class="lsec">${t('your_debts')}</div><div class="lst">${S.debts.filter(d=>d.type!=='cuotas').map(drow).join('')}</div>
    ${(cu=>cu.length?`<div class="lsec" id="cuoGroup">${(a=>a>.005?t('cuo_group',{amount:money(a)}):t('cuo_eb'))(cu.reduce((s,d)=>s+(d.balance>.005?dueMin(d):0),0))}</div><div class="lst">${cu.map(drow).join('')}</div>`:'')(S.debts.filter(d=>d.type==='cuotas'))}
    <button class="add" data-action="edit" data-id="">+ ${t('add_debt')}</button>
  <div class="lsec">${t('plan_h')}</div><details class="lplan lst" id="planCard">${lrow('',lico('list'),t('plan_h'),t('per_month'),money(S.budget),'','','summary')}<div class="lplan-in"><div id="planHead">''')
old_tail='''    <div class="btnrow col"><button class="btn soft" data-action="budget">${t('change_budget')}</button><button class="btn" data-action="whatif">${t('whatif')}</button></div>${needsPlan()?'':`<div class="btnrow"><button class="btn soft wide" data-action="wiz-open">${t('wz_redo')}</button></div>`}</section>'''
i=s.index(old_tail); j=s.index("\n}\n",i)
s=s[:i]+'''    <div class="btnrow col"><button class="btn soft" data-action="budget">${t('change_budget')}</button><button class="btn" data-action="whatif">${t('whatif')}</button></div>${needsPlan()?'':`<div class="btnrow"><button class="btn soft wide" data-action="wiz-open">${t('wz_redo')}</button></div>`}</div></details>
  ${lrow('data-action="tour" data-tt="debts"',lico('help'),t('ct_help'),'','','door-row how')}</div>`;'''+s[j:]
open(P,'w',encoding='utf-8').write(s); print('ok')
