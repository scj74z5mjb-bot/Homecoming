/* Maqueta: hoja de intereses con poco texto (Diseño, 6 nov). Textos nuevos: esperan el sí de Wil. Los números salen de la app (yearInt, minVsPlan). */
(function(){
const st=document.createElement('style');st.textContent=`
#sheet .int2-caj{margin:22px 0 14px}
#sheet .int2-caj .mx-lab{margin:0;font-weight:650;color:var(--text)}
#sheet .int2-caj .big{margin:6px 0 0}
#sheet .int2-caj p.body{margin:0;font-weight:650}
#sheet .int2-note{margin:14px 0 0}
#sheet .mx-runs .runway .mx-sub{margin-top:2px}`;document.head.appendChild(st);
const L=window.INT2={
 es:{h:'Tus intereses',lab:'en intereses este año, de lo que anotaste',caj:'Con tu plan te ahorrás en intereses',plan:'Con tu plan',min:'Solo el mínimo',end:'terminás {t}',
     never:'Con solo el mínimo, {name} no termina. Tu plan sí.',never_n:'Con solo el mínimo, {names} no terminan. Tu plan sí.',
     same:'Hoy pagás lo mismo que con solo el mínimo. Subí el pago y ahorrás.',
     note:'Desde el 1 de {mes} hasta terminar.',def:'Solo el mínimo: cada deuda paga su mínimo de hoy, nada más.',
     guess:'La tasa de {name} la supusimos ({rate}% al año). Con la real, los números cambian.',guess_n:'Las tasas de {names} las supusimos. Con las reales, los números cambian.'}};
const f=(s,o)=>s.replace(/\{(\w+)\}/g,(_,k)=>o[k]);
window.shInt=function(){const Y=yearInt(),V=minVsPlan(),T=L.es;
 const top=Y.n?`${mxHero(T.lab,money(Y.T),'','','intHero','',true)}${Y.rows.length?`<div class="mx-runs" id="intRows">${Y.rows.map(r=>mxRun(esc(r.name),money(r.v))).join('')}</div>`:''}`:mxHero(t('int_none'),money(Y.T),'','','intHero','',true);
 let sav='';
 if(V){const g=S.debts.filter(d=>d.balance>.005&&aprAssumed(d));
  const mes=new Date().toLocaleDateString('es-CR',{month:'long'});
  const gs=g.length?`<p class="hint int2-note">${g.length===1?f(T.guess,{name:esc(g[0].name),rate:esc(g[0].apr)}):f(T.guess_n,{names:andList(g.map(d=>esc(d.name)))})}</p>`:'';
  if(V.never.length){sav=`<div class="int2-caj"><p class="body">${V.never.length===1?f(T.never,{name:esc(V.never[0])}):f(T.never_n,{names:andList(V.never.map(esc))})}</p></div><p class="hint int2-note">${T.def}</p>${gs}`;}
  else{const caj=V.save>0?`<div class="int2-caj"><p class="mx-lab">${T.caj}</p><div class="big">${money(V.save)}</div></div>`:V.save===0&&V.mA>1&&V.later?`<div class="int2-caj"><p class="body">${T.same}</p></div>`:'<div class="int2-caj"></div>';
   sav=caj+`<div class="mx-runs" id="intCmp">${mxRun(T.plan,money(V.A),f(T.end,{t:tlIn(V.mA)}))}${mxRun(T.min,money(V.B),f(T.end,{t:tlIn(V.mB)}))}</div><p class="hint int2-note">${f(T.note,{mes})} ${T.def}</p>${gs}`;}}
 openSheet(`<h3>${T.h}</h3>${top}${sav}`,{k:'intereses',f:shInt});};
})();
