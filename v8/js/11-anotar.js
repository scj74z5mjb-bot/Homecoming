/* 6v8.1 fila 26 · «Anotar» en la barra de abajo, sin círculo y con los nombres propuestos (Wil 13 nov 15:42:12Z, 15:42:16Z y 15:42:24Z; PASE fila 25).
   Cambia la fila 23 (antes: un acceso «Anotar» en Hoy). Sale de lugar.js del hilo de diseño (tanda3/anotar-lugar, data-lugar=barra,
   data-lugar-circulo=sin, data-lugar-nombres=propuestos), con tres cambios para la app: los textos van al diccionario (an_door, an_h, an_yearly,
   an_hand; regla 7, paridad ES/EN), lo que se pinta pasa con esc() (regla 6) y todo se arma en el mismo render (window.__v8runs), no un cuadro después.
   (1) La barra lleva cinco lugares: Hoy, Deudas, Anotar, Tu plata, Progreso. «Anotar» es un botón sin data-action: nunca queda elegido,
       no cambia de pantalla y abre la hoja «¿Qué querés anotar?» desde cualquier pestaña.
   (2) Salen de la vista (siguen en la página, escondidos: la fila los toca) el acceso redondo «Anotar un pago extra» de Hoy y la fila
       «Anotar a mano» de Tu plata. «Agregué» y «Usé» de Progreso se quedan.
   (3) Qué filas salen se calcula con los datos, no con la pantalla: pay = un pago del mes sin pagar (monthPayments, lo mismo de la tarjeta de Hoy) ·
       extra = S.debts.some(liveName) (la condición del acceso de Hoy) · yearly = gastos del año · hand = bgState().card · ess, add y use = siempre.
   (4) Tocar una fila cierra la hoja del todo, va a la pestaña de su botón y lo toca: nunca una hoja encima de otra (fila 19). */
(function(){
  const R=document.documentElement.dataset; R.lugar='barra'; R.lugarCirculo='sin'; R.lugarNombres='propuestos';
  try{ Object.assign(I18N.es,{an_door:'Anotar',an_h:'¿Qué querés anotar?',an_yearly:'Pagué un gasto del año',an_hand:'Anotar un gasto'});
       Object.assign(I18N.en,{an_door:'Log',an_h:'What do you want to log?',an_yearly:'I paid a yearly expense',an_hand:'Log an expense'}); }catch(e){}
  const q=s=>document.querySelector(s);
  const esperar=(fn,ms)=>new Promise(res=>{ const t0=Date.now(); (function p(){ const x=fn(); if(x||Date.now()-t0>(ms||3000)) return res(x); setTimeout(p,60); })(); });
  // el dibujo aprobado del acceso («Anotar un pago extra» de corredor.js): círculo con «+»
  const DIBUJO='<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="8.5"/><path d="M12 8v8M8 12h8"/></svg>';
  // [clave, rótulo, línea chica, ¿sale?, pestaña donde vive el botón, selector del botón de hoy]
  const FILAS=()=>{
    let next=null; try{ next=monthPayments().filter(x=>!x.paid)[0]||null; }catch(e){}
    const card=(()=>{ try{ return typeof bgState==='function'&&!!bgState().card; }catch(e){ return false; } })();
    return [
      ['pay',t('paid_btn'),next?next.d.name:'',!!next,'today','#view .pila [data-action=pay]'],
      ['extra',t('extra_door'),'',(S.debts||[]).some(d=>liveName(d)),'today','#view [data-action=extra]'],
      ['yearly',t('an_yearly'),'',!!(S.yearly&&S.yearly.length),'savings','#view [data-action=yr-list]'],
      ['hand',t('an_hand'),'',card,'savings','#view [data-action=pf-hand]'],
      ['ess',S.essentials>0?t('st_ess_t'):t('until_add_ess'),'',true,'savings','#view [data-action=ess]'],
      ['add',t('sh_fund_add'),'',true,'progress','#view [data-action=fund][data-k=add]'],
      ['use',t('sh_fund_use'),'',true,'progress','#view [data-action=fund][data-k=use]'],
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
    if(typeof rec39Fila==='function') rec39Fila(f[4]); // spec 6v8.29 (fila 39): si venía del paso «Anotar» y la fila lleva a otra pestaña, ese recorrido queda visto
    if(f[4]!==tab){ const n=q(`nav [data-action=tab][data-tab=${f[4]}]`); if(n) n.click(); }
    const b=await esperar(()=>tab===f[4]&&q(f[5]));
    if(b) b.click();
  }
  const ocultar=el=>{ if(!el||el.classList.contains('lg-oculto')) return; el.classList.add('lg-oculto'); el.setAttribute('aria-hidden','true'); el.tabIndex=-1; };
  function barra(){
    const nav=q('#nav'); if(!nav) return;
    const d=nav.querySelector('[data-tab=debts]'); if(!d) return;
    let b=nav.querySelector('[data-lg-anotar]');
    if(!b){ b=document.createElement('button'); b.type='button'; b.className='tab lg-anotar'; b.dataset.lgAnotar='1';
      b.innerHTML=`<span class="lg-circ" aria-hidden="true">${DIBUJO}</span><span class="lg-dl"></span>`; }
    if(d.nextElementSibling!==b) d.after(b);
    const dl=b.querySelector('.lg-dl'); if(dl.textContent!==t('an_door')) dl.textContent=t('an_door');
  }
  function pantalla(){
    barra();
    ocultar(q('#view [data-action=extra]'));          // Hoy: el acceso redondo «Anotar un pago extra»
    const A=q('#view .cr-accesos');
    if(A){ const n=A.querySelectorAll('.door:not(.lg-oculto)').length; A.classList.toggle('lg-uno',n===1); A.classList.toggle('lg-vacio',n===0); }
    ocultar(q('#view [data-action=pf-hand]'));        // Tu plata: «Anotar a mano»
  }
  document.addEventListener('click',e=>{
    const a=e.target.closest&&e.target.closest('[data-lg-anotar]'); if(a){ if(typeof tourLitV8==='function') tourLitV8(a); hoja(); return; } // spec 6v8.29: «Anotar» iluminado cuenta como hecho
    const f=e.target.closest&&e.target.closest('#sheet .an-fila'); if(f) ir(f.dataset.an);
  });
  (window.__v8runs=window.__v8runs||[]).push(pantalla); // 06-render-al-momento.js lo corre al terminar render()
  let pend=false; new MutationObserver(()=>{ if(pend) return; pend=true; requestAnimationFrame(()=>{ pend=false; pantalla(); }); }).observe(document.body,{childList:true,subtree:true});
  pantalla();
})();
