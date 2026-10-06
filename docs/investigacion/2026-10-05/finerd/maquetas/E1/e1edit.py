import sys
p='app/index.html'
s=open(p,encoding='utf-8').read()
def rep(old,new):
    global s
    n=s.count(old)
    if n!=1: sys.exit(f'ERROR {n} veces: {old[:80]!r}')
    s=s.replace(old,new)
delays=''.join(f'#view.view-in>:nth-child({i}),#view.view-in>.e1-duo>:nth-child({i}){{animation-delay:{(i-1)*40}ms}}' for i in range(2,13))
css='''/* E1 · «Un número» (maqueta, foco y aire): una cosa por pantalla; número de 56, rótulo de 14 sin mayúsculas sostenidas, tarjetas sin borde y con 24 px de aire */
.eyebrow{text-transform:none;letter-spacing:0;font-size:var(--t-rotulo)}
.card,.focus-card{border-color:transparent;box-shadow:none;border-radius:20px;padding:24px;margin:0 0 20px;container-type:inline-size}
.card .big,.focus-card .big{clear:both;font-size:min(3.5rem,calc(100cqi / (var(--n,8) * .6)));letter-spacing:-.04em;line-height:1.15;margin:10px 0 6px}
.card .card-art,.focus-card .card-art{margin:-8px -8px 0 12px}
.focus-card .linea{margin:0}
.e1-row{margin:-4px 0 16px}.e1-row .door{padding:8px 0}
.e1-duo{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:0 0 20px}
.e1-duo>.card{margin:0;padding:20px;display:grid;grid-row:span 4;grid-template-rows:subgrid;row-gap:0;align-content:start}
.mini .eyebrow{margin:0 0 4px}
.mini .num{font:700 1.375rem/1.25 var(--ui);font-variant-numeric:tabular-nums;letter-spacing:-.02em;white-space:nowrap;margin:2px 0 2px;color:var(--text)}
.mini .sub{font-size:var(--t-rotulo);line-height:1.4;color:var(--muted);margin:0}
.mini .door{align-self:end;margin-top:12px}
@media (max-width:359px){.e1-duo{grid-template-columns:minmax(0,1fr);gap:20px}.e1-duo>.card{grid-row:auto;grid-template-rows:none;display:block}}
.how.e1-end{margin:4px 0 0}
.e1-bar{display:block;height:2px;border-radius:2px;background:var(--hair);overflow:hidden;margin:6px 0 4px;max-width:220px}.e1-bar i{display:block;height:100%;background:var(--cta)}
@keyframes e1in{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
#view.view-in{animation:none}
#view.view-in>.card,#view.view-in>.focus-card,#view.view-in>.e1-row,#view.view-in>.e1-duo>.card,#view.view-in>.how{animation:e1in .16s ease-out both}
'''+delays+'''
@media (prefers-reduced-motion:reduce){#view.view-in>*,#view.view-in>.e1-duo>*{animation:none!important}}
'''
rep('input,select{padding:11px 12px}\n</style>','input,select{padding:11px 12px}\n'+css+'</style>')
# ayudantes de dibujo (solo pantalla)
rep('/* v7.52 · bolsa de plata (spec 6l, F6)','''/* E1 · cuántos caracteres tiene el número grande, para que quepa a 56 px o se achique (CSS: --n) */
const bigN=h=>` style="--n:${String(h).replace(/<[^>]*>/g,'').replace(/&[a-z#0-9]+;/g,'x').length}"`;
/* E1 · barra fina de avance por deuda: capital pagado ÷ (capital pagado + saldo); solo dibuja */
function debtBar(d){const pd=S.payments.filter(p=>p.debt===d.id).reduce((a,p)=>a+principalOf(p),0),tot=pd+d.balance,pc=tot>0?Math.max(0,Math.min(100,pd/tot*100)):0;return `<span class="e1-bar" aria-hidden="true"><i style="width:${pc.toFixed(1)}%"></i></span>`;}
/* v7.52 · bolsa de plata (spec 6l, F6)''')
# Hoy
rep('<div class="big">${money(next.amount)}</div><p class="linea">${esc(next.d.name)}<br>${t(\'focus_body\'','<div class="big"${bigN(money(next.amount))}>${money(next.amount)}</div><p class="linea">${esc(next.d.name)} · ${t(\'focus_body\'')
rep('''<p class="lead">${t('today_is',{date:fmtDate(today())})}</p>${door('tour',t('ct_help'),'how',' data-tt="today"')}
  ${nameCard}${focus}
  ${live?`<section class="card fila" id="extraCard">${door('extra',t('extra_door'))}</section>`:''}${cuo}''','''<p class="lead">${t('today_is',{date:fmtDate(today())})}</p>
  ${nameCard}${focus}
  ${live?`<div class="e1-row" id="extraCard">${door('extra',t('extra_door'))}</div>`:''}${cuo}''')
old_hours=s[s.index('  <section class="card" id="hoursCard">'):s.index('  ${stepsHTML()}')]
new_hours='''  <div class="e1-duo"><section class="card mini" id="hoursCard"><div class="eyebrow">${t('eb_hours')}</div><p class="num"><span data-roll="${Math.round(th)}">${hrs(th)}</span> h</p><p class="sub"></p>${td+cuoT>.005?door('total',t('hours_open')):''}</section>
  <section class="card mini" id="untilCard">${!(S.essentials>0)?`<div class="eyebrow">${t('eb_until')}</div><p class="num"></p><p class="sub">${t('until_need_ess')}</p>${door('ess',t('until_add_ess'))}`:free>=0?`<div class="eyebrow">${t('eb_until')}</div><p class="num">${money(free)}</p><p class="sub">${t('r_left',{payday:ordDay(paydays().next.getDate())})}</p>${door('until',t('until_open'))}`:`<div class="eyebrow">${t('mn_short')}</div><p class="num">${money(-free)}</p><p class="sub"></p>${door('until',t('until_open'))}`}</section></div>
'''
assert s.count(old_hours)==1
s=s.replace(old_hours,new_hours)
rep('''<p class="body">${tp.txt}</p>`)(tipOfDay())}</section>`:''}`;''','''<p class="body">${tp.txt}</p>`)(tipOfDay())}</section>`:''}
  ${door('tour',t('ct_help'),'how e1-end',' data-tt="today"')}`;''')
# Deudas
rep('<div class="eyebrow">${t(\'eb_total\')}</div><div class="big">${money(total)}</div>','<div class="eyebrow">${t(\'eb_total\')}</div><div class="big"${bigN(money(total))}>${money(total)}</div>')
rep('<div class="eyebrow">${t(\'plan_h\')}</div><div class="big">${money(S.budget)}</div>','<div class="eyebrow">${t(\'plan_h\')}</div><div class="big"${bigN(money(S.budget))}>${money(S.budget)}</div>')
rep('<div class="name">${esc(d.name)}<small>${d.balance>.005?`${t(payKey(\'min_mo\',d)','<div class="name">${esc(d.name)}${debtBar(d)}<small>${d.balance>.005?`${t(payKey(\'min_mo\',d)')
rep('<div class="name">${esc(d.name)}<small>${d.balance>.005?`${t(\'cuo_row\'','<div class="name">${esc(d.name)}${debtBar(d)}<small>${d.balance>.005?`${t(\'cuo_row\'')
# Tu plata
rep('<div class="eyebrow">${free>=0?t(\'mn_left_eb\'):t(\'mn_short\')}</div><div class="big">${money(Math.abs(free))}</div>','<div class="eyebrow">${free>=0?t(\'mn_left_eb\'):t(\'mn_short\')}</div><div class="big"${bigN(money(Math.abs(free)))}>${money(Math.abs(free))}</div>')
rep('<div class="eyebrow">${t(\'eb_fund\')}</div><div class="big">${money(f)}</div>','<div class="eyebrow">${t(\'eb_fund\')}</div><div class="big"${bigN(money(f))}>${money(f)}</div>')
open(p,'w',encoding='utf-8').write(s)
print('ok')
