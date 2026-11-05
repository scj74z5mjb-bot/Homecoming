/* Maquetas sin cajitas (5 nov). Solo para fotos: redefine 4 hojas. window.MV = 1 o 2. Sin textos nuevos: usa claves que ya existen. */
(function(){
const css=`
#sheet .mx-hero{clear:both;margin:14px 0 18px}
#sheet .mx-hero .mx-lab{font-size:.875rem;font-weight:650;color:var(--muted);margin:0}
#sheet .mx-hero .big{margin:2px 0 4px}
#sheet .mx-hero .hint{margin:0}
#sheet .mx-hero .bg-b{margin-top:12px;height:6px}
#sheet .mx-runs{clear:both;margin:4px 0 0}
#sheet .mx-runs .runway{padding:11px 0;border-bottom:1px solid var(--hair)}
#sheet .mx-runs .runway:first-child{border-top:1px solid var(--hair)}
#sheet .mx-runs .runway strong{font-variant-numeric:tabular-nums;white-space:nowrap}
#sheet .mx-sum{margin:6px 0 16px;border-top:2px solid var(--text);padding-top:4px}
#sheet .mx-sum .runway{padding:9px 0}
#sheet .mx-sum .runway+.runway{border-top:1px solid var(--hair)}
#sheet .mx-sum .mx-due strong{font-size:1.25rem}
#sheet .mx-split{display:flex;height:10px;border-radius:5px;overflow:hidden;margin:14px 0 10px;gap:2px}
#sheet .mx-split i{display:block;height:100%}
#sheet .mx-key{display:flex;justify-content:space-between;align-items:baseline;font-size:.9375rem;padding:4px 0}
#sheet .mx-key span{display:flex;align-items:center;gap:8px}
#sheet .mx-key span:before{content:"";width:10px;height:10px;border-radius:50%;background:var(--k)}
#sheet .mx-key strong{font-variant-numeric:tabular-nums}
#sheet .mx-row{clear:both;display:flex;justify-content:space-between;align-items:baseline;gap:12px;margin:14px 0 0;padding:0 0 14px;border-bottom:1px solid var(--hair)}
#sheet .mx-row span{font-weight:650}
#sheet .mx-row strong{font-size:1.5rem;font-variant-numeric:tabular-nums;white-space:nowrap}
#sheet .mx-name{font:700 clamp(1.9rem,5vw,2.6rem)/1.15 var(--ui);letter-spacing:-.03em;margin:2px 0 0;overflow-wrap:anywhere}
#sheet .mx-why p.body{padding:12px 0;margin:0;border-top:1px solid var(--hair)}
#sheet .mx-day{font-size:clamp(1.9rem,8vw,2.5rem)}
#sheet .mx-runs .mx-sub{display:block;color:var(--muted);font-size:.8125rem}
#sheet .mx-sec{margin:22px 0 2px;font-size:1rem}
#sheet .mx-plan{clear:both;font-size:1.125rem;margin:14px 0 8px}
`;
const st=document.createElement('style');st.textContent=css;document.head.appendChild(st);
const V=()=>window.MV||1;
const hero=(lab,num,sub,bar)=>`<div class="mx-hero"><p class="mx-lab">${lab}</p><div class="big">${num}</div>${sub?`<p class="hint">${sub}</p>`:''}${bar||''}</div>`;
const run=(a,b,cls)=>`<div class="runway${cls?' '+cls:''}"><span>${a}</span><strong>${b}</strong></div>`;
const bar=(pct,c)=>`<span class="bg-b" aria-hidden="true" style="--c:${c}"><i style="width:${Math.max(0,Math.min(100,pct)).toFixed(1)}%"></i></span>`;

/* 1 · Pagos de este mes */
const oMonth=shMonth;
window.shMonth=function(){oMonth();const sh=document.getElementById('sheet');const caj=sh&&sh.querySelector('#mpCajitas');if(!caj)return;
  const mp=monthPayments(),paid=mp.reduce((a,x)=>a+Math.round(x.paid?x.paidTotal:(x.part||0)),0),left=mp.reduce((a,x)=>a+(x.paid?0:Math.round(x.amount)),0),tot=paid+left;
  if(V()===1){caj.outerHTML=hero(t('mp_to_pay'),money(left),`${t('pa_paid')} ${money(paid)}`,bar(tot>0?paid/tot*100:0,'var(--cta)'));}
  else{caj.remove();const L=sh.querySelector('#payList');L.insertAdjacentHTML('afterend',`<div class="mx-sum">${run(t('pa_paid'),money(paid))}${run(t('mp_to_pay'),money(left),'mx-due')}</div>`);}
};
/* 8 · Qué podés mover */
const oMove=shMove;
window.shMove=function(){oMove();const sh=document.getElementById('sheet');const caj=sh&&sh.querySelector('#mvCaj');if(!caj)return;const n=money(-leftNow());
  caj.outerHTML=V()===1?hero(t('mn_short'),n,'',''):`<div class="mx-row"><span>${t('mn_short')}</span><strong>${n}</strong></div>`;
};
/* 9 · Historial de pagos */
const oPays=shPays;
window.shPays=function(){oPays();const sh=document.getElementById('sheet');const caj=sh&&sh.querySelector('#paysCaj');if(!caj)return;
  const L=paysSorted(),PH=payHours(),hr=hourly()>0;let T=0,K=0,C=0,H=0,ins=false;L.forEach(p=>{const tt=Math.round(p.total),k=Math.round(principalOf(p));T+=tt;K+=k;C+=tt-k;H+=PH[p.id]||0;if(p.ins>0)ins=true;});
  const cl=t(ins?'dh_cost_ins':'dh_cost'),h=`${hr?hrs(H):'—'} h`,cnt=sh.querySelector('.dh-runs');
  if(V()===1){caj.outerHTML=hero(t('dh_paid'),money(T),'','')+`<div class="mx-runs">${run(t('dh_principal'),money(K))}${run(cl,money(C))}${run(t('dh_hours'),h)}${run(t('pay_count'),L.length)}</div>`;}
  else{const pk=T>0?K/T*100:0;caj.outerHTML=hero(t('dh_paid'),money(T),'','')+`<div class="mx-split" aria-hidden="true"><i style="width:${pk.toFixed(1)}%;background:var(--accent)"></i><i style="flex:1;background:var(--apricot)"></i></div><div class="mx-key" style="--k:var(--accent)"><span>${t('dh_principal')}</span><strong>${money(K)}</strong></div><div class="mx-key" style="--k:var(--apricot)"><span>${cl}</span><strong>${money(C)}</strong></div><div class="mx-runs" style="margin-top:12px">${run(t('dh_hours'),h)}${run(t('pay_count'),L.length)}</div>`;}
  if(cnt)cnt.remove();const pl=sh.querySelector('#paysList');if(pl)pl.style.marginTop='14px';
};
/* 11 · ¿Cuál me conviene? */
const oWhy=shWhy;
window.shWhy=function(){oWhy();const sh=document.getElementById('sheet');const caj=sh&&sh.querySelector('#whyCaj');if(!caj)return;const nm=caj.querySelector('.cajita').textContent.replace(t('wz5_k_start'),'').trim();
  if(V()===1||V()===3){caj.outerHTML=`<div class="mx-hero"><p class="mx-lab">${t('wz5_k_start')}</p><div class="mx-name">${esc(nm)}</div></div>`;if(V()===3){const ps=[...sh.querySelectorAll('p.body')];const w=document.createElement('div');w.className='mx-why';ps[0].before(w);ps.forEach(p=>w.appendChild(p));}}
  else{caj.outerHTML=`<p class="mx-plan">${t('why_mine',{name:esc(nm)})}</p>`;const ps=[...sh.querySelectorAll('p.body')];const w=document.createElement('div');w.className='mx-why';ps[0].before(w);ps.forEach(p=>w.appendChild(p));}
};

/* 3 · Por día (Wil 5 nov 07:16Z, punto 4): el número grande y las otras dos en filas */
const oDay=shPerDay;
window.shPerDay=function(){oDay();const sh=document.getElementById('sheet');const caj=sh&&sh.querySelector('#dayCaj');if(!caj)return;
  const free=leftNow(),pd=paydays(),dy=dayAmount();
  caj.outerHTML=`<div class="mx-hero"><p class="mx-lab">${t('day_round')}</p><div class="big mx-day">${t('day_per',{amount:money(dy)})}</div></div><div class="mx-runs">${run(t('mn_left_eb'),money(free))}${run(t('day_days',{n:pd.days}),t('day_per',{amount:money(Math.floor(free/pd.days))}))}</div>`;
};
/* Historial de una deuda (punto 1): igual que Historial V2 */
const oHist=shHist;
window.shHist=function(id,pid){oHist(id,pid);const sh=document.getElementById('sheet');const caj=sh&&sh.querySelector('#dhCajitas');if(!caj)return;
  const cj=[...caj.querySelectorAll('.cajita')].map(c=>{const e=c.querySelector('.eyebrow');const lab=e?e.textContent.trim():'';return [lab,c.textContent.replace(lab,'').trim()];});
  const num=x=>Number(String(x).replace(/[^0-9]/g,''))||0,[T,K,C,H]=cj.map(x=>x[1]),cl=cj[2][0],h=H,cnt=sh.querySelector('.dh-runs'),pk=num(T)>0?num(K)/num(T)*100:0,L={length:cnt?cnt.querySelector('strong').textContent:''};
  caj.outerHTML=`<div class="mx-hero" style="margin-top:4px"><p class="mx-lab">${t('dh_paid')}</p><div class="big">${T}</div></div><div class="mx-split" aria-hidden="true"><i style="width:${pk.toFixed(1)}%;background:var(--accent)"></i><i style="flex:1;background:var(--apricot)"></i></div><div class="mx-key" style="--k:var(--accent)"><span>${t('dh_principal')}</span><strong>${K}</strong></div><div class="mx-key" style="--k:var(--apricot)"><span>${cl}</span><strong>${C}</strong></div><div class="mx-runs" style="margin-top:12px">${run(t('dh_hours'),h)}${run(t('pay_count'),L.length)}</div>`;
  if(cnt)cnt.remove();const dl=sh.querySelector('#dhList');if(dl)dl.style.marginTop='14px';
  const hv=window.HV||1,eb=[...sh.querySelectorAll('.eyebrow')].find(e=>e.textContent.trim()===t('history')),hh=sh.querySelector('#dhList')&&sh.querySelector('.mx-hero');
  if(hv>=2&&eb){eb.outerHTML=`<div class="mx-sec"><strong>${t('history')}</strong></div>`;}
  if(hv===3&&hh){const lab=hh.querySelector('.mx-lab');const big=hh.querySelector('.big');if(lab&&big){big.insertAdjacentHTML('afterend',`<p class="hint" style="margin:0">${lab.textContent}</p>`);lab.remove();}}
  if(hv===4&&hh){hh.style.textAlign='center';}
};

/* Ronda 2 (Wil 5 nov 07:16Z, «revisá si hay que cambiar algo más»): con window.FILAS, las cajitas que solo se leen pasan a filas (rótulo a la izquierda, número a la derecha, raya fina). Las cajitas que se tocan (button) se quedan. */
function aFilas(root){root.querySelectorAll('.cajitas').forEach(cs=>{if(cs.querySelector('button')||['dhCajitas','bglCaj','mpCajitas','mvCaj','paysCaj','whyCaj','dayCaj','totCaj','gastoCaj','bgGCaj','achCaj'].includes(cs.id))return;const items=[...cs.querySelectorAll(':scope>.cajita')];if(!items.length)return;
  const rows=items.map(c=>{const lab=(c.querySelector('.eyebrow')||{}).innerHTML||'',num=(c.querySelector('.num')||{}).innerHTML||'',sub=c.querySelector('.sub');const st=sub&&sub.textContent.trim()&&!sub.querySelector('.bg-b')?`<small class="mx-sub">${sub.innerHTML}</small>`:'';return `<div class="runway"><span>${lab}${st}</span><strong>${num}</strong></div>`;}).join('');
  cs.outerHTML=`<div class="mx-runs">${rows}</div>`;});}
const oOpen=openSheet;
window.openSheet=function(){const r=oOpen.apply(this,arguments);if(window.FILAS){const sh=document.getElementById('sheet');if(sh)aFilas(sh);}return r;};
/* Otros y la lista de un grupo: «Lo gastado» arriba del número, sin caja (Fable 2.ª ronda) */
const oBgl=shBgList;
window.shBgList=function(k){oBgl(k);const sh=document.getElementById('sheet');const caj=sh&&sh.querySelector('#bglCaj');if(!caj||!window.HERO)return;const c=caj.querySelector('.cajita');const lab=c.querySelector('.eyebrow').innerHTML,num=c.querySelector('.num').innerHTML,ov=window.OV||1;
  const all=bgList('all').reduce((u,x)=>u+x.a,0),mine=bgList(k).reduce((u,x)=>u+x.a,0),h=sh.querySelector('h3');
  if(ov===1)caj.outerHTML=hero(lab,num,'','');
  if(ov===2)caj.outerHTML=hero(lab,num,t('eb_until'),'');
  if(ov===3){caj.remove();const L=sh.querySelector('#bgList');L.insertAdjacentHTML('afterend',`<div class="mx-sum">${run(lab,num,'mx-due')}</div>`);}
  if(ov===4){caj.outerHTML=hero(lab,num,t('bg_de',{amount:money(all)})+' · '+t('bg_all_row').toLowerCase(),bar(all>0?mine/all*100:0,'var(--g-otros, var(--muted))'));}
  if(ov>=2&&h&&typeof bgMark==='function'&&PF_K.includes(k)){try{const g=bgState().grp.find(x=>x.id===k);if(g)h.innerHTML=bgMark(g.c,g.e)+h.innerHTML;h.classList.add('bg-h');}catch(e){}}
};
})();
