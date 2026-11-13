/* 6v8.1 fila 23 · Un solo «Anotar» en Hoy, como atajo (Wil 13 nov 03:28:27Z; tarjeta «Atajo ya, repetidos después» 03:29:46Z).
   Sale de anotar.js del hilo de diseño (tanda2/anotar), con dos cambios para la app: los dos textos nuevos van al diccionario (an_door, an_h;
   regla 7, paridad ES/EN) y el acceso se arma en el mismo render (window.__v8runs), no un cuadro después.
   (1) En Hoy, el acceso «Anotar un pago extra» se esconde (sigue en la página: la fila lo toca) y a su lado va una copia con el mismo dibujo que dice «Anotar».
   (2) «Anotar» abre una hoja que sube desde abajo, «¿Qué querés anotar?», con una fila por acción que existe en ese estado; cada rótulo es el texto
       exacto de su botón de hoy (t()) y la línea chica es un texto que ya existe o el nombre de la deuda (con esc(), regla 6).
   (3) Tocar una fila cierra la hoja del todo y después toca el botón de verdad, en Hoy o en su pestaña: nunca una hoja encima de otra (fila 19). */
(function(){
  try{ Object.assign(I18N.es,{an_door:'Anotar',an_h:'¿Qué querés anotar?'}); Object.assign(I18N.en,{an_door:'Log',an_h:'What do you want to log?'}); }catch(e){}
  const q=s=>document.querySelector(s);
  const esperar=(fn,ms)=>new Promise(res=>{ const t0=Date.now(); (function p(){ const x=fn(); if(x||Date.now()-t0>(ms||3000)) return res(x); setTimeout(p,60); })(); });
  // [clave, rótulo, línea chica, ¿sale?, pestaña donde vive el botón, selector del botón de hoy]
  const FILAS=()=>{
    const pay=q('#view .pila [data-action=pay]'); const d=pay&&(S.debts||[]).find(x=>x.id===pay.dataset.id);
    const card=(()=>{ try{ return typeof bgState==='function'&&!!bgState().card; }catch(e){ return false; } })();
    return [
      ['pay',t('paid_btn'),d?d.name:'',!!pay,'today','#view .pila [data-action=pay]'],
      ['extra',t('extra_door'),'',!!q('#view [data-action=extra]'),'today','#view [data-action=extra]'],
      ['yearly',t('yv_paid_btn'),t('eb_yearly'),!!(S.yearly&&S.yearly.length),'savings','#view [data-action=yr-list]'],
      ['hand',t('pf_hand'),'',card,'savings','#view [data-action=pf-hand]'],
      ['ess',S.essentials>0?t('st_ess_t'):t('until_add_ess'),'',true,'savings','#view [data-action=ess]'],
      ['add',t('sav_add'),t('eb_fund'),true,'progress','#view [data-action=fund][data-k=add]'],
      ['use',t('sav_use'),t('eb_fund'),true,'progress','#view [data-action=fund][data-k=use]'],
    ];
  };
  function hoja(){
    const filas=FILAS().filter(f=>f[3]).map(([k,r,s])=>`<button type="button" class="an-fila" data-an="${k}"><span class="an-txt"><span class="an-t">${esc(r)}</span>${s?`<span class="an-s">${esc(s)}</span>`:''}</span><span class="an-chev" aria-hidden="true">›</span></button>`).join('');
    openSheet(`<h3>${esc(t('an_h'))}</h3><div class="an-filas">${filas}</div>`,{k:'anotar',f:hoja});
  }
  async function ir(k){
    const f=FILAS().find(x=>x[0]===k); if(!f) return;
    closeSheet(true); // esta hoja se va del todo antes de abrir la otra
    await new Promise(r=>setTimeout(r,260));
    if(f[4]!==tab){ const n=q(`nav [data-action=tab][data-tab=${f[4]}]`); if(n) n.click(); }
    const b=await esperar(()=>tab===f[4]&&q(f[5]));
    if(b) b.click();
  }
  function acceso(){
    const A=q('#view .cr-accesos'); if(!A) return;
    const ex=A.querySelector('.door[data-action=extra]'); if(!ex) return;
    ex.classList.add('an-oculto'); ex.setAttribute('aria-hidden','true'); ex.tabIndex=-1;
    let c=A.querySelector('[data-an-acceso]');
    if(!c){ c=ex.cloneNode(true); c.removeAttribute('data-action'); c.removeAttribute('aria-hidden'); c.removeAttribute('tabindex'); c.classList.remove('an-oculto'); c.dataset.anAcceso='1'; ex.after(c); }
    const dl=c.querySelector('.dl'); if(dl&&dl.textContent!==t('an_door')) dl.textContent=t('an_door');
  }
  document.addEventListener('click',e=>{
    const a=e.target.closest&&e.target.closest('[data-an-acceso]'); if(a){ hoja(); return; }
    const f=e.target.closest&&e.target.closest('#sheet .an-fila'); if(f) ir(f.dataset.an);
  });
  (window.__v8runs=window.__v8runs||[]).push(acceso); // 06-render-al-momento.js lo corre al terminar render()
  // la primera pintura de la app pasa antes de que cargue esta capa: también un cuadro después de cada cambio de la página (como corredor)
  let pend=false; new MutationObserver(()=>{ if(pend) return; pend=true; requestAnimationFrame(()=>{ pend=false; acceso(); }); }).observe(document.body,{childList:true,subtree:true});
  acceso();
})();
