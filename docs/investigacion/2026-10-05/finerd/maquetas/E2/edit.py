import sys
P='/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad/maq-E2/app/index.html'
s=open(P,encoding='utf-8').read()
def rep(old,new):
    global s
    n=s.count(old)
    if n!=1: sys.exit(f'ERROR {n} veces: {old[:80]!r}')
    s=s.replace(old,new)

# 1. CSS al final del <style>
CSS=r'''
/* maqueta E2 · «Lista» (WhatsApp): todo es una lista de filas; sin tarjetas en Hoy, Deudas y Tu plata. Solo tokens existentes. */
.lstv .card{background:none;border:0;border-radius:0;padding:0;margin:0 0 8px}
.lstv .card-art{display:none}
.lstv .how{margin:0}
.lst{border-top:1px solid var(--hair);margin:0 0 4px}
.lrow{display:flex;align-items:center;gap:12px;width:100%;min-height:64px;padding:10px 0;border-bottom:1px solid var(--hair);background:var(--ink);color:var(--text);text-align:left;-webkit-tap-highlight-color:transparent;list-style:none;cursor:pointer}
.lrow::-webkit-details-marker{display:none}
.lico{flex:none;width:40px;height:40px;border-radius:50%;background:var(--accent-soft);color:var(--accent);display:grid;place-items:center}
.lico svg{width:22px;height:22px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.lico svg .sym{fill:currentColor;stroke:none;font:700 8px/1 var(--ui)}
.lico.art{background:var(--accent-soft);overflow:hidden}.lico.art img,.lico.art svg{width:40px;height:40px;object-fit:contain;stroke:none}
.lt{flex:1;min-width:0;display:block}
.ltt{display:block;font-size:var(--t-lectura);line-height:1.3;font-weight:600;color:var(--text)}
.lt small{display:block;font-size:var(--t-rotulo);line-height:1.35;color:var(--muted);margin-top:2px;font-weight:400}
.lamt{flex:none;font-size:var(--t-lectura);font-weight:650;font-variant-numeric:tabular-nums;white-space:nowrap;color:var(--text)}
.lrow .chev{flex:none;font-size:1.375rem;line-height:1;color:var(--muted);margin-left:-4px}
.lrow.door-row .ltt{color:var(--accent)}
.lrow.ok .lamt{color:var(--green)}
.lrow.done .ltt,.lrow.done .lamt{color:var(--muted)}
.lrow.hot{background:var(--accent-soft);border-left:4px solid var(--cta);padding-left:12px;padding-right:12px;border-bottom:0;border-radius:0 12px 12px 0}
.lrow.hot .lico{background:var(--card)}
.lpay{margin:12px 0 18px}
.lsec{font-size:var(--t-rotulo);line-height:1.4;color:var(--muted);font-weight:600;padding-top:12px;margin:16px 0 8px}
.lhead{padding:4px 0 14px}
.lhead .lsec{margin:0;padding-top:0}
.lhead .big{font-size:2.75rem;line-height:1.15;margin:4px 0 4px;font-family:var(--ui)}
.lhead .money,.lhead .body{font-size:var(--t-lectura);color:var(--muted);margin:0}
.lbar{display:block;height:2px;background:var(--hair);border-radius:2px;margin-top:8px;overflow:hidden}.lbar i{display:block;height:100%;background:var(--cta)}
.lnote{font-size:var(--t-rotulo);color:var(--muted);margin:10px 0 0}
.lblock{padding:12px 0 6px}
.lsw{position:relative;overflow:hidden}
.lsw .lrow{position:relative;z-index:1;transition:transform .22s ease}
.lsw-pay{position:absolute;right:0;top:0;bottom:1px;width:104px;display:grid;place-items:center;background:var(--cta);color:var(--on-cta);font-weight:650;font-size:var(--t-rotulo);text-align:center;visibility:hidden}
.lsw.open .lrow{transform:translateX(-104px)}.lsw.open .lsw-pay{visibility:visible}
details.lplan>summary{list-style:none}details.lplan>summary::-webkit-details-marker{display:none}
details.lplan[open]>summary .chev{transform:rotate(90deg)}
details.lplan .lplan-in{padding:14px 0 6px}
.lstv .add{margin-top:12px}
@media (prefers-reduced-motion:reduce){.lsw .lrow{transition:none}}
</style>'''
rep('input,select{padding:11px 12px}\n</style>','input,select{padding:11px 12px}'+CSS)

# 2. helpers antes de vToday
HELP=r'''/* maqueta E2 · fila de lista: círculo con icono de trazo (interfaz, no ilustración), título, bajada, monto y chevrón */
const LICO={home:'<path d="M3 11l9-8 9 8v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/>',card:'<rect x="3" y="6" width="18" height="13" rx="2"/><path d="M3 10h18M7 15h4"/>',clock:'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',cal:'<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',plus:'<circle cx="12" cy="12" r="9"/><path d="M12 8v8M8 12h8"/>',help:'<circle cx="12" cy="12" r="9"/><path d="M9.6 9.4a2.5 2.5 0 1 1 3.4 2.4c-.6.3-1 .8-1 1.4v.6M12 17.2v.1"/>',wallet:'<path d="M4 7h14a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2z"/><path d="M4 7l11-3v3M16 13.5h1.5"/>',list:'<path d="M9 6h12M9 12h12M9 18h12M4 6h.01M4 12h.01M4 18h.01"/>',pie:'<path d="M12 3a9 9 0 1 0 9 9h-9z"/><path d="M15 3.5A9 9 0 0 1 20.5 9H15z"/>',check:'<circle cx="12" cy="12" r="9"/><path d="M8 12.5l2.7 2.7L16 10"/>'};
LICO.bag=()=>`<path d="M9.5 3h5l-2 3.5h-1z"/><path d="M11.5 6.5h1c3.8 3.4 6 6.5 6 9.4A4.8 4.8 0 0 1 13.7 21h-3.4A4.8 4.8 0 0 1 5.5 15.9c0-2.9 2.2-6 6-9.4z"/><text class="sym" x="12" y="17.6" text-anchor="middle">${esc(curSym())}</text>`;
const lico=k=>`<span class="lico" aria-hidden="true"><svg viewBox="0 0 24 24">${typeof LICO[k]==='function'?LICO[k]():LICO[k]}</svg></span>`;
const lrow=(attrs,ic,title,sub,amt,cls,inner,tag)=>{const T=tag||'button';return `<${T} class="lrow${cls?' '+cls:''}" ${attrs||''}>${ic}<span class="lt"><span class="ltt">${title}</span>${sub?`<small>${sub}</small>`:''}${inner||''}</span>${amt!=null&&amt!==''?`<span class="lamt">${amt}</span>`:''}<span class="chev" aria-hidden="true">›</span></${T}>`;};
/* avance de cada deuda: capital pagado (de los pagos anotados) sobre capital pagado + saldo */
const debtPct=d=>{const p=S.payments.filter(x=>x.debt===d.id).reduce((a,x)=>a+principalOf(x),0),b=Math.max(0,d.balance);return p+b>0?Math.max(0,Math.min(100,p/(p+b)*100)):0;};
function vToday(){'''
rep('function vToday(){',HELP)

# 3. Hoy
rep('''  const listDoor=mp.length>1?door('month',t('focus_list',{n:mp.length})+(nPaid?`<small>${t(nPaid===1?'focus_list_paid1':'focus_list_paid',{n:nPaid})}</small>`:'')):mp.length===1&&live?door('reminders',t('rem_btn_one')):'';''',
'''  const listDoor=mp.length>1?lrow('data-action="month"',lico('cal'),t('focus_list',{n:mp.length}),nPaid?t(nPaid===1?'focus_list_paid1':'focus_list_paid',{n:nPaid}):'','','door-row'):mp.length===1&&live?lrow('data-action="reminders"',lico('cal'),t('rem_btn_one'),'','','door-row'):''; /* maqueta E2 · la puerta es fila */''')
old_focus_start="  const focus=next?`<div class=\"focus-card\">"
i=s.index(old_focus_start); j=s.index('\n',s.index("\n    :`<div class=\"focus-card\">",i)+1)
old_focus=s[i:j]
assert s.count(old_focus)==1
s=s.replace(old_focus,'''  const focus=next?`<div class="lst" style="border-top:0">${lrow(`data-action="dhist" data-id="${esc(next.d.id)}"`,lico(next.d.type==='card'?'card':'home'),esc(next.d.name),t('focus_body',{day:ordDay(dueThisMonth(next.d))}),money(next.amount),'hot')}</div><button class="btn wide lpay" data-action="pay" data-id="${esc(next.d.id)}" data-amount="${Math.round(next.amount)}">${t('paid_btn')}</button><div class="lst">${listDoor}`
    :`<div class="lst" style="border-top:0">${lrow('data-action="month"',lico('check'),t('focus_done_t'),t('focus_done_b',{total:money(mp.reduce((s,x)=>s+(x.paid?x.paidTotal:x.amount),0)),payday:ordDay(paydays().next.getDate())}),'','hot')}</div><div class="lst" style="margin-top:12px">${listDoor}`; /* maqueta E2 · el pago que sigue es la fila 1 destacada; la lista sigue abierta y la cierra el return */
''')
old_ret_start="  return `<h1>${S.name?t('hello_name'"
i=s.index(old_ret_start); j=s.index("\n}\n",i)
old_ret=s[i:j]
new_ret='''  const lt=hrs(th);
  return `<div class="lstv"><h1>${S.name?t('hello_name',{name:esc(S.name)}):t('hello')}</h1><p class="lead">${t('today_is',{date:fmtDate(today())})}</p>
  ${nameCard}${focus}
  ${live?lrow('id="extraCard" data-action="extra"',lico('plus'),t('extra_door'),'','','door-row'):''}
  ${lrow(`id="hoursCard"${td+cuoT>.005?' data-action="total"':''}`,lico('clock'),t('eb_hours'),money(td),`<span data-roll="${Math.round(th)}">${lt}</span> h`)}
  ${!(S.essentials>0)?lrow('id="untilCard" data-action="ess"',lico('wallet'),t('eb_until'),t('until_need_ess'),''):lrow('id="untilCard" data-action="until"',lico('wallet'),t('eb_until'),free>=0?t('until_to',{payday:ordDay(paydays().next.getDate())}):t('mn_short'),money(Math.abs(free)),free>=0?'':'done')}
  ${lrow('data-action="tour" data-tt="today"',lico('help'),t('ct_help'),'','','door-row how')}</div>${cuo}
  ${stepsHTML()}

  ${justPaid?`<section class="tip-card" id="tipCard"><span class="card-art">${art('mug')}</span>${(tp=>`<div class="eyebrow">${t(tp.k==='s'?'tip_eb_s':tp.k==='v'?'tip_eb_v':'tip_eb')}</div><p class="body">${tp.txt}</p>`)(tipOfDay())}</section>`:''}</div>`;'''
s=s.replace(old_ret,new_ret)

# 4. textos nuevos
rep('until_left:"Te quedan {amount} hasta\\u00a0el\\u00a0{payday}"','until_left:"Te quedan {amount} hasta\\u00a0el\\u00a0{payday}", until_to:"hasta el {payday}"')
rep('until_left:"You have {amount} left until\\u00a0the\\u00a0{payday}"','until_left:"You have {amount} left until\\u00a0the\\u00a0{payday}", until_to:"until the {payday}"')
open(P,'w',encoding='utf-8').write(s)
print('ok')
