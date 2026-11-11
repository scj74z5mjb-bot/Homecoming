// MAQUETA (solo para probar la prueba, regla 12): una «tarjeta» mínima que cumple CONTRATO.md para el estado de t14 (filas del mes de hoy sin pagar).
// No es la implementación: no hay marca, ni «Recordame», ni hoja. Sirve para ver que la geometría de t14 puede PASAR con un diseño razonable y FALLAR con un mutante.
// Uso: V764_INIT=maqueta/tarjeta.js python t14_pantalla.py   ·   MUTANTE=1 (montos con space-between y sin columna a 320) · MUTANTE=2 (dos cajitas por fila)
(function(){
  const M=(window.__MUTANTE||'')+'';
  document.addEventListener('DOMContentLoaded',()=>setTimeout(arrancar,0));
  function arrancar(){
    try{
      const add=(l,o)=>Object.assign(I18N[l],o);
      add('es',{yp_t:'¿Ya pagaste?',yp_yes:'Sí',yp_later:'Recordame',yp_still:'Todavía no',yp_ok:'Listo, te lo recuerdo en 3 días.',yp_sheet:'Pagos hasta el {date}',yp_d30:'¿Te pagan el 30?'});
      add('en',{yp_t:'Did you pay?',yp_yes:'Yes',yp_later:'Remind me',yp_still:'Not yet',yp_ok:'Done, I will remind you in 3 days.',yp_sheet:'Payments until {date}',yp_d30:'Do they pay you on the 30th?'});
      const st=document.createElement('style');
      st.textContent=`.p006-row{display:grid;grid-template-columns:1fr auto;gap:2px 12px;padding:10px 12px;border:1px solid var(--line,#ccc);border-radius:12px;margin:6px 0}
        .p006-row .n{font-weight:700;min-width:0;overflow-wrap:anywhere}.p006-row .d{grid-column:1}.p006-row .a{grid-column:2;grid-row:1 / span 2;align-self:center;font-weight:700;white-space:nowrap}
        @media (max-width:359px){.p006-row{grid-template-columns:1fr}.p006-row .a{grid-column:1;grid-row:auto;text-align:left}.p006-row .d{grid-row:3}}`
        +(M==='1'?`.p006-row{display:flex;justify-content:space-between}.p006-row .n,.p006-row .a{flex:1}.p006-row .a{text-align:center}`:'')
        +(M==='2'?`#p006Card .rows{display:flex;flex-wrap:wrap;gap:6px}.p006-row{width:calc(50% - 6px)}`:'');
      document.head.appendChild(st);
      const r0=render;
      window.render=function(){const x=r0.apply(this,arguments);try{pone()}catch(e){}return x};setTimeout(()=>{try{render(true)}catch(e){console.warn('maqueta render',e)}},300);
    }catch(e){console.warn('maqueta',e)}
  }
  function pone(){
    if(tab!=='today'||onb()||wiz||S.demo)return;const v=document.getElementById('view');if(!v||v.querySelector('#p006Card'))return;
    const mp=monthPayments().filter(x=>!x.paid&&x.amount>0);if(!mp.length)return;
    const L=S.lang,D=I18N[L],mes=monthName(new Date().getMonth());
    const rows=mp.map(x=>`<div class="p006-row" data-yp-row="${esc(x.d.id)}" data-mes="${localISO().slice(0,7)}"><span class="n" data-yp-n>${esc(x.d.name)}</span><span class="d" data-yp-d>${t('date_dm',{day:dueThisMonth(x.d),month:mes})}</span><span class="a" data-yp-a>${money(x.amount)}</span></div>`).join('');
    const c=document.createElement('section');c.className='card nudge';c.id='p006Card';
    c.innerHTML=`<p class="nudge-q" data-yp-t>${D.yp_t}</p><div class="rows">${rows}</div><div class="btnrow"><button class="btn small">${D.yp_yes}</button><button class="btn soft small">${D.yp_later}</button></div>`;
    const ref=v.querySelector('[data-action=extra]');(ref&&ref.closest('section,div')?ref.closest('section,div'):v.lastElementChild).before(c);
  }
})();
