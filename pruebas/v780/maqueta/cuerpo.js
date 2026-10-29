/* maqueta/cuerpo.js · UNA MAQUETA de la v7.80 escrita aparte, solo para probar la prueba (que pasa con una v7.80 correcta y falla con un error a propósito).
   NO es la v7.80: se pega, en memoria, antes de </body> de la v7.70.4 (V780_MAQUETA=decl-var.js,cuerpo.js) y arregla la pantalla después de cada render().
   Está escrita desde 6u.2 y 6u.4, por la misma persona que escribió la prueba: sirve para ver que los lectores y el comparador funcionan, no para
   demostrar que 6u se entendió bien. Los mutantes (window.__MUT = 'nombre') cambian UNA cosa de la cuenta o de la pantalla. */
(function(){
const MUT=window.__MUT||'';
const IDS=['casa','comida','pasajes','familia','gustos'];
const FAB={casa:'dorado',comida:'verde',pasajes:'celeste',familia:'rosado',gustos:'violeta'};
const NOMK={casa:'g_casa',comida:'pf_g_com',pasajes:'pf_g_pas',familia:'g_familia',gustos:'pf_g_gus'};
const OLD={com:'comida',pas:'pasajes',rec:'casa',gus:'gustos','':'otros'};
const COLS=['dorado','verde','celeste','rosado','violeta'];
const ownP=(o,k)=>Object.prototype.hasOwnProperty.call(o,k);
const $=id=>document.getElementById(id);
/* ---- 6u.5 · los textos (los pone la prueba desde la tabla del spec); salen pp_s2a_n y pf_g_rec */
if(window.__TEXTOS){Object.assign(I18N.es,window.__TEXTOS.es);Object.assign(I18N.en,window.__TEXTOS.en);for(const l of ['es','en']){delete I18N[l].pp_s2a_n;delete I18N[l].pf_g_rec;if(MUT!=='quedan_textos'){delete I18N[l].pf_nog;delete I18N[l].pf_wk_h;delete I18N[l].px_wk_eb}}}
/* la v7.70.4 todavía arma las cajitas de «Por semana» y «Esta semana» y la maqueta las quita después: sus textos ya no están, así que se piden en blanco */
if(MUT!=='quedan_textos'){const t0=t;t=function(k,v){if(k==='px_wk_eb'||k==='pf_wk_h'||k==='pf_nog')return '';return t0(k,v)}}

/* ---- tokens (D4) */
const st=document.createElement('style');
st.textContent=':root{--g-dorado:#B17F21;--g-verde:#37875A;--g-celeste:#2794C6;--g-rosado:#D06C98;--g-violeta:#7B5FC3}:root.light{--g-dorado:#A77612;--g-verde:#297A4F;--g-celeste:#3D93BF;--g-rosado:#C0688E;--g-violeta:#8867DA}'
+'#bgCard{display:block;width:100%;text-align:left;font:inherit;color:inherit}#bgCard .bgg{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:12px}'
+'#bgCard .bgb{display:flex;flex-direction:column;gap:2px;padding:10px;border:1px solid var(--hair);border-radius:14px;background:var(--ink);text-align:left;font:inherit;color:inherit;min-width:0;overflow-wrap:anywhere}'
+'#bgCard .bgt{height:8px;border-radius:4px;background:var(--hair);overflow:hidden;margin-top:6px}#bgCard .bgt i{display:block;height:100%}'
+'#bgCard .bgp{display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:6px}#bgOther{display:flex;justify-content:space-between;width:100%;margin-top:10px;padding:10px;border:1px solid var(--hair);border-radius:14px;background:none;font:inherit;color:inherit}';
{const L={parejas_desiguales:'#bgCard .bgg{align-items:start}',scroll_de_lado:'#bgCard{width:calc(100% + 60px)}',caja_recortada:'#bgCard .bgb{height:52px;overflow:hidden}',una_columna:'#bgCard .bgg{grid-template-columns:1fr}',
  caja_sale:'#bgCard .bgb{position:relative;left:34px}',numero_cortado:'#bgCard .big{display:block;width:90px;overflow:hidden;white-space:nowrap}',contraste_noche:':root:not(.light) #bgCard .bgb{color:#2a2a30}'};
if(L[MUT])st.textContent+=L[MUT];}
document.head.appendChild(st);

/* ---- B1 */
function grpOk(g){if(!Array.isArray(g)||g.length!==5)return false;const ids=g.map(x=>x&&x.id);if(ids.slice().sort().join()!==IDS.slice().sort().join())return false;
  for(const x of g){if(!x||typeof x!=='object'||ownP(x,'__proto__'))return false;if(!Number.isInteger(x.a)||x.a<0||x.a>=1e12)return false;if(!COLS.includes(x.c))return false;if(x.n!=null&&(typeof x.n!=='string'||x.n.length>30))return false}
  return g.reduce((a,x)=>a+x.a,0)>0}
const nombre=(x)=>x.n?x.n:t(NOMK[x.id]);
/* ---- B0, B4, B5, B6, B7 */
window.bgState=function(){
  const P=S.pro,p=monthParts(),ess=p.ess,inc=p.inc;
  if(!(P&&typeof P==='object'&&(P.on===true||MUT==='apagado_resta'))||!(inc>0||MUT==='b1b_resta')||!(ess>0))return {ok:false,M:ess,X:0,Sg:0,O:0,G:0,grp:[]};
  const g=Array.isArray(P.grp)&&grpOk(P.grp)?P.grp:null;
  const M=g?g.reduce((a,x)=>a+x.a,0):0;
  const stale=MUT==='ess_viejo'?false:true;
  if(!g||(M!==ess&&stale))return {ok:false,M:ess,X:0,Sg:0,O:0,G:0,grp:g||[]};
  let L=localISO(paydays().last);const h=localISO();
  if(MUT==='periodo_estricto')L=(d=>{d.setDate(d.getDate()+1);return localISO(d)})(paydays().last);
  const hasta=MUT==='hasta_manana'?(d=>{d.setDate(d.getDate()+1);return localISO(d)})(today()):h;
  if(MUT==='desde_el_1')L=h.slice(0,8)+'01';
  const list=(Array.isArray(P.g)?P.g:[]).filter(x=>x&&x.d>=L&&x.d<=hasta);
  const s={};IDS.forEach(i=>s[i]=list.filter(x=>x.k===i).reduce((a,x)=>a+x.a,0));
  const O=list.filter(x=>x.k==='otros').reduce((a,x)=>a+x.a,0);
  const Sg=IDS.reduce((a,i)=>a+s[i],0);
  const X=MUT==='X_menos_O'?M-Sg-O:M-Sg;
  let G=MUT==='G_sin_O'?Math.max(0,Sg-M):MUT==='G_sin_max'?(Sg-M)+O:MUT==='G_solo_O'?O:Math.max(0,Sg-M)+O;
  if(MUT==='G_doble')G=Math.max(0,Sg-M)+O+Math.max(0,Sg-M);
  const grp=IDS.map(i=>{const x=g.find(y=>y.id===i);let r=x.a-s[i];if(MUT==='r_sin_negativos')r=Math.max(0,r);return {id:i,n:x.n||'',a:x.a,c:x.c,s:s[i],r}});
  return {ok:true,M,X,Sg,O,G,grp,_cuenta:list.length};
};
/* ---- B8 */
window.bgSave=function(m){const r=n=>Math.round(+n)||0;const a=IDS.map(i=>Math.max(0,Math.min(1e12-1,r(m&&m[i]))));const M=a.reduce((x,y)=>x+y,0);if(!(M>0)&&MUT!=='suma_cero_guarda')return false;
  const P=proS(),old=Array.isArray(P.grp)&&grpOk(P.grp)?P.grp:(Array.isArray(P.grp)&&P.grp.length===5?P.grp:null);
  P.grp=IDS.map((i,j)=>{const o=old&&old.find(y=>y&&y.id===i);return {id:i,n:o&&typeof o.n==='string'?o.n:'',a:a[j],c:o&&COLS.includes(o.c)?o.c:FAB[i]}});
  if(MUT!=='no_guarda_ess')S.essentials=M;
  save();render(true);return true};
/* ---- B3 · los gastos de la v7.70 se pasan al abrir la app y al leer un archivo viejo */
PRO_K.push('casa','comida','pasajes','familia','gustos','otros');
function mig(x){if(!x||typeof x!=='object'||Array.isArray(x)||ownP(x,'__proto__'))return null;let k=x.k;if(ownP(OLD,k)&&typeof k==='string')k=OLD[k];else if(![...IDS,'otros'].includes(k))return null;
  if(MUT==='mig_gus_a_otros'&&x.k==='gus')k='otros';
  const o={id:x.id,d:x.d,a:x.a,k,m:x.m==null?'':x.m,src:x.src};return proOk(Object.assign({},o,{k}))?o:null}
function migrarS(){if(S&&S.pro&&typeof S.pro==='object'&&Array.isArray(S.pro.g)){S.pro.g=S.pro.g.map(mig).filter(Boolean)}}
cleanPro=function(o){if(!o||typeof o!=='object'||Array.isArray(o)||!ownP(o,'pro'))return o;const p=o.pro;
  if(!p||typeof p!=='object'||Array.isArray(p)||ownP(p,'__proto__')){delete o.pro;return o}
  const q=p.q&&typeof p.q==='object'&&!Array.isArray(p.q)?p.q:{};
  const g=Array.isArray(p.g)?p.g.map(mig).filter(Boolean).map(x=>({id:x.id,d:x.d,a:x.a,k:x.k,m:String(x.m||'').slice(0,60),src:x.src})):[];
  o.pro={on:p.on===true,g,q:{on:q.on===true,a:typeof q.a==='number'&&isFinite(q.a)&&q.a>0?q.a:0}};
  if(ownP(p,'grp')){let grp=p.grp;const limpio=Array.isArray(grp)&&grp.every(x=>x&&typeof x==='object'&&!ownP(x,'__proto__')&&(typeof x.n!=='string'||!/[<>&"']/.test(x.n)));
    if(limpio&&grpOk(grp))o.pro.grp=grp.map(x=>({id:x.id,n:typeof x.n==='string'?x.n:'',a:x.a,c:x.c}))}
  return o};
/* subir de la v7.70 a la v7.80: al abrir la app los gastos de antes se pasan; los montos de los grupos siguen sin guardar → B0 */
migrarS();
/* ---- B1c · cargar un ejemplo deja los nombres y los colores y pone los montos en 0 */
const loadDemo0=loadDemo;
loadDemo=function(k){const old=S&&S.pro&&Array.isArray(S.pro.grp)?S.pro.grp:null;loadDemo0.apply(this,arguments);
  if(old&&S.pro&&S.pro.on===true&&MUT!=='ejemplo_conserva_montos')S.pro.grp=old.map(x=>({id:x.id,n:x.n||'',a:0,c:x.c}));
  else if(old&&S.pro&&S.pro.on===true)S.pro.grp=old.map(x=>({id:x.id,n:x.n||'',a:x.a,c:x.c}))};

/* ---- la pantalla */
const money2=n=>money(Math.abs(n));
const sg2=n=>n<0?'−'+money(-n):money(n);
function caja(x,s,r,a){const nm=esc(nombre(x)),col='var(--g-'+x.c+')';let cuerpo;
  if(a>0){const f=MUT==='barra_sin_tope'?s/a:Math.min(1,s/a);cuerpo=`<span class="bgn">${sg2(r)}</span><small>${t('bg_of').indexOf('{amount}')>=0?'de '+money(a):''}${r<0?' · <b>'+t('bg_over')+'</b>':''}</small><span class="bgt"><i style="width:${(f*100).toFixed(1)}%;background:${MUT==='barra_color_fijo'?'var(--cta)':col}"></i></span>`}
  else{cuerpo=`<span class="bgn">${s>0?sg2(-s):''}</span><small>${t('bg_none')}</small><span class="bgt"><i style="width:${s>0?100:0}%;background:${col}"></i></span>`}
  return `<button class="bgb" data-g="${x.id}"><span><span class="bgp" style="background:${MUT==='color_cta'?'var(--cta)':col}"></span>${nm} ›</span>${cuerpo}</button>`}
function parche(){
  if(onb()||wiz||setScr)return;
  if(tab!=='savings'&&tab!=='today')return;
  const P=S.pro,on=P&&P.on===true,p=monthParts(),free=p.inc-p.ess-p.debt-p.fund-p.yr;
  const bs=on?bgState():{G:0,ok:false};let G=bs.G||0;
  if(MUT==='hoy_sin_G'&&tab==='today')G=0;
  const q=free-G,cur=S.cur||'₡',stp=cur==='₡'?100:1,days=paydays().days;
  if(tab==='today'){const u=$('untilCard');if(u&&p.ess>0&&on){const n=u.querySelector('.num');if(n){if(q>=0){n.classList.remove('txt');n.textContent=money(q)}else{n.classList.add('txt');n.textContent=t('r_h_short',{amount:money(-q)})}}}return}
  if(!on||!(p.inc>0)||!(p.ess>0)){return}
  const mc=$('moneyCard');if(mc){const e=mc.querySelector('.eyebrow'),b=mc.querySelector('.big');if(b){b.textContent=money(Math.abs(MUT==='queda_sin_G'?free:q));if(e)e.textContent=q>=0?t('mn_left_eb'):t('mn_short')}}
  /* Por día */
  const top=$('mnTop');if(top){const cj=top.querySelector('.cajitas');const w=$('mnWeek');if(w)w.remove();const old=$('mnDay');if(old)old.remove();
    const qq=MUT==='pordia_sin_G'?free:q;let dy=qq>0?(MUT==='pordia_sin_piso'?Math.round(qq/days/stp)*stp:Math.floor(Math.floor(qq/days)/stp)*stp):0;if(MUT==='pordia_dias_que_faltan')dy=qq>0?Math.floor(Math.floor(qq/daysToPayday())/stp)*stp:0;
    if(cj){if(dy>0){const b=document.createElement('button');b.className='cajita';b.id='mnDay';b.setAttribute('data-action','perday');b.innerHTML=`<span class="eyebrow">${t('day_eb')}</span><span class="num">${money(dy)}</span><span class="sub">${t('day_sub')}</span><span class="chev" aria-hidden="true">›</span>`;cj.insertBefore(b,cj.firstChild);cj.classList.remove('uno')}else cj.classList.add('uno')}}
  /* Tu mes */
  const po=$('payOrder');if(po){po.querySelectorAll('.pfbar').forEach(e=>e.remove());const tl=$('pfTLine');if(tl)tl.remove();
    const tot=$('mnTot');if(tot){tot.querySelector('.name').textContent=q>=0?t('mn_left_eb'):t('mn_short');tot.querySelector('.amt').textContent=money(Math.abs(MUT==='tumes_total_sin_G'?free:q))}
    const old=$('bgMore');if(old)old.remove();
    if(G>0&&tot&&MUT!=='tumes_sin_fila'){const b=document.createElement('button');b.className='row-btn';b.id='bgMore';b.innerHTML=`<div class="name">${t('bg_more_row')}</div><div class="amt"><span class="nw">−${money(G)}</span></div><span class="chev">›</span>`;po.insertBefore(b,tot)}}
  /* la tarjeta */
  const old=$('bgCard');if(old)old.remove();const old2=$('bgOtherW');if(old2)old2.remove();
  const view=$('view');const sec=document.createElement(bs.ok?'section':'button');sec.id='bgCard';sec.className='card';
  if(!bs.ok&&MUT!=='b0_con_cajitas'){sec.setAttribute('data-action','bg-split');sec.innerHTML=`${t('bg_start')} <span class="chev">›</span>`}
  else{const M=bs.M,X=MUT==='b0_con_cajitas'&&!bs.ok?0:bs.X,Sg=bs.Sg||0;const f=MUT==='barra_sin_tope'?Sg/M:Math.min(1,Sg/M);
    const gr=bs.ok?bs.grp:(P.grp||[]).map(x=>({...x,s:0,r:x.a}));
    sec.innerHTML=`<div class="eyebrow">${t('bg_title')}</div><div class="big">${sg2(X)}</div><p class="body">${X<0?t('bg_over_of',{amount:money(M)}):t('bg_of',{amount:money(M)})}</p>`
     +`<div class="bgt" style="height:12px"><i style="width:${(f*100).toFixed(1)}%;background:var(--cta)"></i></div><p class="hint">${t('bg_hint')}</p>`
     +`<div class="bgg">${gr.map(x=>caja(x,x.s,x.r,x.a)).join('')}<button class="bgb" data-action="bg-split"><span>${t('f_ess')}</span><span class="bgn">${money(M)}</span><small>${t('bg_edit')}</small></button></div>`
     +(bs.ok&&bs.O>0?`<button id="bgOther"><span>${t('bg_other_row')}</span><span>${money(bs.O)}</span></button>`:'')}
  const anchor=BG_ARRIBA?$('mnTop'):(document.querySelector('#view .pf-paste')||$('payOrder'));
  if(anchor)anchor.parentNode.insertBefore(sec,anchor);else view.appendChild(sec);
  if(BG_ARRIBA&&$('mnTop')&&sec.nextSibling!==$('mnTop')){}
}
/* ---- B9 · la quincena de hoy: Gh = máx(0, Sgh − eh) + Oh */
const proQuin0=proQuin;
proQuin=function(){const Q=proQuin0();if(!Q)return Q;
  const bs=bgState(),hoy=localISO(),I=Q.I;let Sgh=0,Oh=0;
  for(const x of ((S.pro&&S.pro.g)||[])){if(x&&x.d>=I&&x.d<=hoy){if(x.k==='otros')Oh+=x.a;else if(IDS.includes(x.k))Sgh+=x.a}}
  let Gh=bs.ok?Math.max(0,Sgh-Q.eh)+Oh:0;
  if(MUT==='quin_sin_O')Gh=bs.ok?Math.max(0,Sgh-Q.eh):0;
  if(MUT==='quin_sin_max')Gh=bs.ok?(Sgh-Q.eh)+Oh:0;
  if(MUT==='quin_todo')Gh=bs.ok?Sgh+Oh:0;
  if(MUT==='quin_en_b0')Gh=Math.max(0,Sgh-Q.eh)+Oh;
  const qh=Q.h===1?Q.q1:Q.q2,qhp=qh-Gh,q1p=Q.h===1?qhp:Q.q1,q2p=Q.h===2?qhp:Q.q2,pl=(u,v)=>u<0&&v>=-u?-u:v<0&&u>=-v?-v:null;
  const move=Gh>0&&Q.h===1?pl(q1p,Q.q2):pl(Q.q1,Q.q2),short=move==null&&qh>=0&&qhp<0?-qhp:null;
  return Object.assign({},Q,{Gh,qh,qhp,q1p,q2p,move,short});};
const render0=render;
render=function(){const r=render0.apply(this,arguments);try{parche()}catch(e){console.error('maqueta: '+e)}return r};
try{render()}catch(e){}
})();
