/* maqueta/hojas.js · las hojas de 6u.4 (2, 2b, 3, 4 y «Anotar a mano»), también de maqueta: solo para probar la prueba. Va después de cuerpo.js. */
(function(){
const MUT=window.__MUT||'';
const IDS=['casa','comida','pasajes','familia','gustos'];
const FAB={casa:'dorado',comida:'verde',pasajes:'celeste',familia:'rosado',gustos:'violeta'};
const NOMK={casa:'g_casa',comida:'pf_g_com',pasajes:'pf_g_pas',familia:'g_familia',gustos:'pf_g_gus'};
const COLS=['dorado','verde','celeste','rosado','violeta'];
const $=id=>document.getElementById(id);
const nm=x=>x.n?x.n:t(NOMK[x.id]);
const sg2=n=>n<0?'−'+money(-n):money(n);
const grupos=()=>{const P=S.pro||{};return Array.isArray(P.grp)&&P.grp.length===5?P.grp:IDS.map(i=>({id:i,n:'',a:0,c:FAB[i]}))};
const del=i=>grupos().find(x=>x.id===i);
const nombreDe=i=>i==='otros'?t('bg_other'):nm(del(i));
function periodo(){const L=localISO(paydays().last),h=localISO();return (S.pro.g||[]).filter(x=>x&&x.d>=L&&x.d<=h)}
function ordenados(l){if(MUT==='lista_sin_ordenar')return l;return l.map((x,i)=>({x,i})).sort((a,b)=>b.x.d.localeCompare(a.x.d)||b.i-a.i).map(o=>o.x)}
let DR=null;

/* ---- 3 · «Cuánto va a cada grupo» */
function abrirSplit(){const g=grupos();DR=IDS.map(i=>{const o=g.find(y=>y.id===i);return {id:i,n:o.n||'',a:Number.isInteger(o.a)?o.a:0,c:COLS.includes(o.c)?o.c:FAB[i]}});dibujarSplit()}
function dibujarSplit(){if(!DR)return abrirSplit();const M=DR.reduce((a,x)=>a+x.a,0),b0=!(bgState().ok);
  openSheet(`<h3>${t('bg_split_t')}</h3><p class="body">${t('bg_split_b')}</p>${b0?`<p class="hint" id="bgNow">${t('bg_now',{amount:money(S.essentials)})}</p>`:''}`
   +DR.map(x=>`<div class="bgrow" style="display:flex;gap:8px;align-items:center;margin:8px 0"><button class="btn soft" data-bg="nombre" data-id="${x.id}" style="flex:1;text-align:left">${esc(nm(x))}</button><button data-bg="color" data-id="${x.id}" aria-label="${t('c_'+x.c)}" style="width:48px;height:48px;border-radius:50%;border:0;background:var(--g-${x.c})"></button><input data-amt data-bgi="${x.id}" inputmode="numeric" value="${x.a?x.a.toLocaleString('en-US'):''}" style="width:110px;height:48px"></div>`).join('')
   +`<p class="body">${t('f_ess')} <strong id="bgSum">${money(M)}</strong></p><div class="btnrow"><button class="btn wide" data-bg="guardar">${t('save')}</button></div>`,{k:'bgsplit',f:dibujarSplit});}
function guardarSplit(){const M=DR.reduce((a,x)=>a+x.a,0);if(!(M>0))return;const P=proS();P.grp=DR.map(x=>({id:x.id,n:x.n||'',a:x.a,c:x.c}));if(MUT!=='no_guarda_ess')S.essentials=M;save();DR=null;closeSheet(true);render(true)}
/* ---- 4 · «Color de {grupo}» */
function abrirColor(id){const x=DR.find(y=>y.id===id);
  openSheet(`<h3>${t('bg_color_t',{group:esc(nm(x))})}</h3><p class="body">${t('bg_color_b')}</p><div style="display:flex;gap:8px;flex-wrap:wrap">${COLS.map(c=>`<div style="text-align:center;width:56px"><button data-bg="elige" data-id="${id}" data-c="${c}" aria-label="${t('c_'+c)}" style="width:48px;height:48px;border-radius:50%;background:var(--g-${c});border:${x.c===c?'3px solid var(--text)':'0'}"></button><div>${t('c_'+c)}</div></div>`).join('')}</div><div class="bgmuestra" style="margin:12px 0;padding:10px;border-radius:12px;background:var(--ink);border:1px solid var(--hair)"><span style="display:inline-block;width:10px;height:10px;border-radius:50%;background:var(--g-${x.c})"></span> ${esc(nm(x))}<div style="height:8px;border-radius:4px;background:var(--g-${x.c})"></div></div><div class="btnrow"><button class="btn wide" data-action="sheet-back">${t('tour_done')}</button></div>`,{k:'bgcolor',f:()=>abrirColor(id)});}
/* ---- 2 · la hoja de un grupo */
function abrirGrupo(id){const bs=bgState();if(!bs.ok)return;const x=bs.grp.find(y=>y.id===id),per=ordenados(periodo().filter(y=>y.k===id)),pct=x.a>0?Math.min(1,x.s/x.a):(x.s>0?1:0);
  openSheet(`<h3><span style="display:inline-block;width:10px;height:10px;border-radius:50%;background:var(--g-${x.c});margin-right:6px"></span>${esc(nm(del(id)))}</h3>`
   +`<p class="body">${x.a>0?t('bg_left_of',{left:sg2(x.r),amount:money(x.a)}):t('bg_none')}</p><div class="bgt" style="height:8px;border-radius:4px;background:var(--hair);overflow:hidden"><i style="display:block;height:100%;width:${(pct*100).toFixed(1)}%;background:var(--g-${x.c})"></i></div>`
   +`<div style="margin-top:12px">${field('bgAmt',t('pf_hand_q'),'','data-amt')}</div><div class="btnrow"><button class="btn wide" data-bg="anotar" data-id="${id}">${t('bg_log',{group:esc(nm(del(id)))})}</button></div>`
   +(per.length?`<div class="eyebrow" style="margin-top:14px">${t('bg_last')}</div>`+per.slice(0,2).map(y=>`<button class="row-btn" data-bg="gasto" data-id="${esc(y.id)}"><div class="name">${y.m?esc(y.m):esc(nm(del(id)))}<small>${dateWords(y.d)}</small></div><div class="amt">${money(y.a)}</div><span class="chev">›</span></button>`).join('')+`<button class="row-btn" data-bg="lista" data-id="${id}"><div class="name">${t('bg_all',{n:per.length})}</div><span class="chev">›</span></button>`:''),{k:'bggrupo:'+id,f:()=>abrirGrupo(id)});}
/* ---- 2b · la lista */
function abrirLista(id){const per=ordenados((MUT==='lista_con_el_de_antes'?(S.pro.g||[]):periodo()).filter(y=>y.k===id)),tot=per.reduce((a,y)=>a+y.a,0);
  openSheet(`<h3>${esc(nombreDe(id))}</h3><div class="big">${money(tot)}</div>`+per.map(y=>`<button class="row-btn" data-bg="gasto" data-id="${esc(y.id)}"><div class="name">${y.m?esc(y.m):esc(nombreDe(id))}<small>${dateWords(y.d)}</small></div><div class="amt">${money(y.a)}</div><span class="chev">›</span></button>`).join(''),{k:'bglista:'+id,f:()=>abrirLista(id)});}
/* ---- el gasto */
function abrirGasto(id){const x=(S.pro.g||[]).find(y=>y&&y.id===id);if(!x){closeSheet();return}
  openSheet(`<h3>${x.m?esc(x.m):esc(nombreDe(x.k))}</h3><div class="big">${money(x.a)}</div><p class="hint">${dateWords(x.d)}</p><div class="eyebrow">${t('pf_grp')}</div>`
   +`<div class="pf-grid" style="display:grid;grid-template-columns:1fr 1fr;gap:8px">${[...IDS,'otros'].map(k=>`<button class="chip${x.k===k?' on':''}" data-bg="k" data-id="${esc(id)}" data-k="${k}" aria-pressed="${x.k===k}">${esc(nombreDe(k))}</button>`).join('')}</div>`
   +`<p class="hint">${t(x.k==='otros'?'pf_a_hint':'pf_a_hint_g')}</p><div class="pf-two"><button class="btn soft" data-bg="rm" data-id="${esc(id)}">${t('remove_short')}</button><button class="btn" data-action="sheet-back">${t('tour_done')}</button></div>`,{k:'bgg:'+id,f:()=>abrirGasto(id)});}
/* ---- «Anotar a mano»: los 5 grupos y «Otros» en 2 × 3 */
let HK='';
shHand=function(msg){HK='';openSheet(`<h3>${t('pf_hand')}</h3>${msg?`<p class="body pf-warn" id="pfMsg">${t(msg)}</p>`:''}${field('pfAmt',t('pf_hand_q'),'','data-amt')}<div class="eyebrow" style="margin-top:14px">${t('pf_grp')}</div>`
  +`<div class="pf-grid" id="pfHandG" style="display:grid;grid-template-columns:1fr 1fr;gap:8px">${[...IDS,'otros'].map(k=>`<button class="chip" data-bg="hk" data-k="${k}" aria-pressed="false">${esc(nombreDe(k))}</button>`).join('')}</div><div class="btnrow"><button class="btn wide" data-bg="hand-add">${t('pp_add')}</button></div>`,{k:'pfhand',f:()=>shHand(msg)})};
/* ---- activar el PRO abre «Cuánto va a cada grupo» (B0) */
const pfToggle0=pfToggle;
pfToggle=function(){const was=proOn();pfToggle0();if(!was&&proOn()&&MUT!=='activar_sin_hoja'){abrirSplit()}};
/* ---- las puertas */
const shPro0=shPro;
shPro=function(){if(proOn()&&monthParts().ess>0&&monthParts().inc>0&&MUT!=='puerta_a_la_hoja'){closeSheet(true);tab='savings';render();setTimeout(()=>{const c=$('bgCard');if(c)c.scrollIntoView({block:'center'})},50);return}shPro0()};

document.addEventListener('input',ev=>{const i=ev.target&&ev.target.getAttribute&&ev.target.getAttribute('data-bgi');if(!i||!DR)return;const x=DR.find(y=>y.id===i);x.a=Math.max(0,Math.min(1e12-1,Math.round(numS(ev.target.value))||0));const s=$('bgSum');if(s)s.textContent=money(DR.reduce((a,y)=>a+y.a,0))},true);
document.addEventListener('click',ev=>{const b=ev.target.closest&&ev.target.closest('[data-bg],#bgCard [data-g],#bgCard[data-action=bg-split],#bgCard [data-action=bg-split],#bgOther');if(!b)return;
  if(b.id==='bgOther'){abrirLista('otros');return}
  if(b.hasAttribute('data-g')&&b.closest('#bgCard')){abrirGrupo(b.getAttribute('data-g'));return}
  if(b.getAttribute('data-action')==='bg-split'){abrirSplit();return}
  const a=b.getAttribute('data-bg'),id=b.getAttribute('data-id');
  if(a==='color'){abrirColor(id);return}
  if(a==='elige'){const x=DR.find(y=>y.id===id);x.c=b.getAttribute('data-c');abrirColor(id);return}
  if(a==='guardar'){guardarSplit();return}
  if(a==='nombre'){const x=DR.find(y=>y.id===id);const inp=document.createElement('input');inp.type='text';inp.maxLength=30;inp.value=x.n||'';inp.placeholder=nm({id:x.id,n:''});inp.setAttribute('data-bgname',id);inp.setAttribute('aria-label',t('f_myname'));inp.style.cssText='flex:1;height:44px';
    b.replaceWith(inp);inp.focus();inp.addEventListener('input',()=>{x.n=String(inp.value||'').replace(/[<>]/g,'').slice(0,30)});return}
  if(a==='anotar'){const n=Math.round(numS(($('bgAmt')||{}).value));if(!(n>=1&&n<1e12))return;proS().g.push({id:uid(),d:localISO(),a:n,k:MUT==='anotar_va_a_otros'?'otros':id,m:'',src:'mano'});save();closeSheet(true);render(true);toast(t('pp_added',{amount:money(n)}));return}
  if(a==='lista'){abrirLista(id);return}
  if(a==='gasto'){abrirGasto(id);return}
  if(a==='k'){const x=S.pro.g.find(y=>y.id===id),k=b.getAttribute('data-k');x.k=(x.k===k&&k!=='otros'&&MUT!=='marcado_se_queda')?'otros':k;save();render(true);abrirGasto(id);return}
  if(a==='rm'){const x=S.pro.g.find(y=>y.id===id);ask(t('pp_rm_q',{amount:money(x.a)}),t('remove_short'),true).then(y=>{if(!y)return;S.pro.g=S.pro.g.filter(z=>z.id!==id);save();closeSheet(true);render(true)});return}
  if(a==='hk'){HK=HK===b.getAttribute('data-k')?'':b.getAttribute('data-k');document.querySelectorAll('#pfHandG .chip').forEach(c=>{const on=c.getAttribute('data-k')===HK;c.classList.toggle('on',on);c.setAttribute('aria-pressed',String(on))});return}
  if(a==='hand-add'){const n=Math.round(numS(($('pfAmt')||{}).value));if(!(n>=1&&n<1e12))return;proS().g.push({id:uid(),d:localISO(),a:n,k:HK||'otros',m:'',src:'mano'});save();closeSheet(true);render(true);toast(t('pp_added',{amount:money(n)}));return}
},true);
})();
