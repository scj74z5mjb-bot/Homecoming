/* Tanda 5 · el recorrido de la v8 · maqueta (14 nov 2026). Se inyecta encima de la v8 real, ANTES de las capas de Deudas, Tu plata y «¿Y si…?».
   <html data-reac="recorrido-al-dia">      → «El mismo recorrido, al día»
   <html data-reac="recorrido-por-paradas"> → «Un solo recorrido, por paradas»
   La propuesta se lee una vez, al cargar, y queda en <html data-rec="al-dia|paradas">. Después data-reac cambia solo: es UN atributo y cada capa
   lee su valor, así que en Deudas vale «camino», en Tu plata «barritas» (con data-reac-pct="1") y en Hoy y Progreso el nombre de la propuesta.
   No reescribe funciones de la app: envuelve TIPS (como v8/js/05-recorrido-franja.js), startTour, tourStep y endTour, y llama a las de siempre.
   No pinta cifras. Frases nuevas (3, por votar; en la app irían en el diccionario I18N): rec_an_b, rec_debts3_b, rec_pro_b. */
(function(){
  if(window.__recorrido) return; window.__recorrido=true;
  const H=document.documentElement, PROP=H.getAttribute('data-reac')||'recorrido-al-dia', BARRA=PROP==='recorrido-en-la-barra', PARADAS=PROP==='recorrido-por-paradas'||BARRA;
  // «El recorrido en la barra» (tercera propuesta) es el mismo viaje de «por paradas» con otra forma: sin tarjeta flotante, una franja sobre la barra
  H.dataset.rec=BARRA?'barra':PARADAS?'paradas':'al-dia';
  const q=s=>document.querySelector(s);
  const CAPA={debts:'camino',savings:'barritas'};
  function pon(){ const v=CAPA[typeof tab!=='undefined'?tab:'']||PROP; if(H.getAttribute('data-reac')!==v) H.setAttribute('data-reac',v); if(H.dataset.reacPct!=='1') H.dataset.reacPct='1'; }
  (window.__v8runs=window.__v8runs||[]).unshift(pon); pon();

  // ---------------------------------------------------------------- frases nuevas (por votar)
  try{
    Object.assign(I18N.es,{
      rec_an_b:'Cuando pagués o ahorrés, anotalo aquí. Está en las cuatro pantallas.',
      rec_debts3_b:'Deslizá una deuda a la izquierda y tocá «Ya pagué». Deslizar solo no anota nada.',
      rec_pro_b:'Tus grupos están en «Lo básico». Tocá para verlos y anotar un gasto.'});
    Object.assign(I18N.en,{
      rec_an_b:'When you pay or save, log it here. It is on all four screens.',
      rec_debts3_b:'Swipe a debt to the left and tap “I paid”. Swiping alone records nothing.',
      rec_pro_b:'Your groups are in “Essentials”. Tap to see them and log a purchase.'});
  }catch(e){}

  // ---------------------------------------------------------------- los recorridos por pestaña, al día (las dos propuestas)
  const ANOTAR='#nav [data-lg-anotar]';
  const O={today:TIPS.today,debts:TIPS.debts,savings:TIPS.savings,progress:TIPS.progress,pro:TIPS.pro};
  // Hoy: un paso para «Anotar» (regla del 7 nov: es parte del gancho), antes del último, que sigue siendo «Tu plan está en Deudas»
  // (tocar la pestaña que pide el último paso termina el recorrido: eso no cambia)
  function hoyAlDia(){
    const L=O.today.apply(TIPS,arguments), an={sel:ANOTAR,t:'an_door',b:'rec_an_b'};
    const k=L.findIndex(x=>x.t==='ct_today4_t'); if(k<0) return L.concat([an]);
    return L.slice(0,k).concat([an],L.slice(k));
  }
  // Deudas con «El camino a casa»: «A cuál le toca primero» ilumina el camino entero (las paradas en orden y la marca con «Terminás todo en…»),
  // no solo la frase del final; el atajo de «Ya pagué» ya no dice «En la lista» (ahora es un camino): la frase queda más corta. Sin camino (sin deudas), como hoy.
  TIPS.debts=function(){
    const L=O.debts.apply(TIPS,arguments); if(!q('#view .rc-ruta')) return L;
    return L.map(x=>x.t==='ct_debts2_t'?Object.assign({},x,{sel:'#view .rc-ruta',alt:'#planOrder'}):x.t==='ct_debts3_t'?Object.assign({},x,{b:'rec_debts3_b'}):x);
  };
  // PRO con el reacomodo de Tu plata: la tarjeta de los grupos (#bgCard) ya no está en la pestaña; los grupos viven en la pantalla «Lo básico».
  // Un paso: la fila «Lo básico» de «Tu mes», que los abre. Los pasos 2 a 4 de hoy (anotar en un grupo, cambiar montos, pegar lo del banco)
  // quedan dentro de esa pantalla, donde el recorrido de hoy no puede entrar: abrir una hoja lo cierra.
  TIPS.pro=function(){
    const L=O.pro.apply(TIPS,arguments), bc=q('#view #bgCard'); if(!L.length||(bc&&bc.getClientRects().length)) return L;
    const f='#view #payOrder button.row-btn[data-action="ess"]';
    return [{sel:f,tap:f,t:'pro_t1_t',b:'rec_pro_b'}];
  };

  // ---------------------------------------------------------------- «Un solo recorrido, por paradas»
  // Cinco paradas, en el orden de la barra. Cada parada dice a qué pestaña va (tab) y lleva de respaldo (alt) su lugar en la barra: startTour
  // arma la lista en Hoy, cuando lo de las otras pestañas todavía no existe, y bota el paso que no encuentra nada.
  let modo='detalle', pide=null, cruza=0;
  function viaje(){
    const T=O.today.apply(TIPS), vivas=S.debts.filter(d=>d.balance>.005).length, extra=Math.round(S.budget-mins());
    const pago=T.find(x=>x.t==='ct_today2_t'), hayPago=pago&&(q(pago.sel)||(pago.alt&&q(pago.alt)));
    const L=[
      Object.assign({},hayPago?pago:T[0],{parada:0}),                                       // Hoy: tu próximo pago y «Ya pagué» (sin pago pendiente: tus horas)
      vivas>1&&extra>0 ? {parada:1,tab:'debts',sel:'#view .rc-ruta',alt:'#nav [data-tab=debts]',t:'ct_debts2_t',b:'ct_debts2_b'}   // Deudas: el camino
                       : {parada:1,tab:'debts',sel:'#planHead',alt:'#nav [data-tab=debts]',mark:'.big',t:'ct_debts1_t',b:'ct_debts1_b'}, // una sola deuda, ₡0 de más o sin deudas: «Tu plan»
      {parada:2,sel:ANOTAR,t:'an_door',b:'rec_an_b'},                                        // Anotar (no cambia de pestaña)
      {parada:3,tab:'savings',sel:'#view .cr-franja',alt:'#nav [data-tab=savings]',t:'ct_mn1_t',b:S.essentials>0?'ct_mn2p_b':'ct_mn1n_b'},
      {parada:4,tab:'progress',sel:'#jarHero',alt:'#nav [data-tab=progress]',t:'ct_prog1_t',b:'ct_prog1_b'},
      {parada:4,tab:'progress',sel:'#intCard',alt:'#nav [data-tab=progress]',opc:true,t:'ct_prog_int_t',b:'ct_prog_int_b0'} // los intereses SÍ llevan paso (7 nov); sin la tarjeta, no sale
    ];
    return L;
  }
  TIPS.today=function(){ return PARADAS&&modo==='viaje'?viaje():hoyAlDia.apply(this,arguments); };

  // quién pide el recorrido: el «?» (lleva data-tt) pide el detalle de la pestaña; «Ver el recorrido otra vez» (Ajustes, sin data-tt) pide el viaje
  document.addEventListener('click',e=>{ const b=e.target.closest&&e.target.closest('[data-action=tour]'); if(b) pide=b.dataset.tt?'detalle':'viaje'; },true);
  const start0=startTour;
  window.startTour=function(tb,from,keep){
    const hoy=!tb||tb==='today'||!TIPS[tb];
    if(!PARADAS||!hoy) modo='detalle';
    else if(pide) modo=pide;
    else if(arguments.length>=3) modo=modo;           // vuelve de una hoja que abrió lo iluminado (tourBack): el mismo de antes
    else modo=S.toured?'detalle':'viaje';             // sale solo (después de Armá tu plan o al volver a abrir la app): el viaje
    pide=null; cruza++;
    return start0.apply(this,arguments);
  };

  const ir=tb=>{ tab=tb; render(); if(typeof pgTo==='function') pgTo(0); };
  // los pasos de la pestaña que acaba de abrirse se terminan de armar aquí: los que no tienen qué iluminar se quitan, y «Tus intereses» toma la frase que le toca
  function alLlegar(k){
    let x=tourL[k];
    while(x&&x.opc&&x.tab===tab&&!q(x.sel)){ tourL.splice(k,1); x=tourL[k]; }
    if(x&&x.t==='ct_prog_int_t'&&tab==='progress'){ const p=O.progress.apply(TIPS).find(y=>y.t==='ct_prog_int_t'); if(p) x.b=p.b; }
    // si después de esta parada ya no queda ningún paso con qué iluminar, se quitan ahora (el botón tiene que decir «Listo»)
    for(let j=tourL.length-1;j>k;j--){ const y=tourL[j]; if(y.opc&&y.tab===tab&&!q(y.sel)) tourL.splice(j,1); }
  }
  const step0=tourStep;
  window.tourStep=function(d){
    const k=tourI+d, x=modo==='viaje'&&k>=0&&k<tourL.length?tourL[k]:null;
    if(BARRA&&modo==='viaje') prepara();
    if(!x||!x.tab||x.tab===tab){ if(x) alLlegar(k); const r=step0.apply(this,arguments); linea(); return r; }
    const L=document.getElementById('tourLayer'), c=document.getElementById('tour');
    if(BARRA&&!L.hidden&&tourMo()){
      // en la barra: la franja no se mueve ni se apaga. La ventana se apaga de una vez, la pestaña cambia a oscuras y el paso sale enseguida:
      // la capa ya no espera los 120 ms de apagado ni los 260 del fundido de pestaña (la app lo termina sola antes de medir, tourGo)
      if(L.classList.contains('rec-cruza')) return;
      const n=++cruza; L.classList.add('rec-cruza'); tourScB=true; ir(x.tab);
      const fin=()=>{ L.classList.remove('rec-cruza'); };
      setTimeout(()=>{ if(n!==cruza||tourI<0) return fin();
        alLlegar(k);
        // la página va de una vez a donde el paso la quiere, con el texto del paso ya puesto (la franja mide lo mismo que va a medir):
        // así el paso no espera el viaje de la página de la app, que dura 550 ms aunque sean 14 px
        try{ const y=tourL[k], el=y&&q(y.sel); if(el&&!el.closest('.tabs')){ document.getElementById('tourT').textContent=t(y.t); document.getElementById('tourB').textContent=t(y.b); pgTo(tourFit(el)); } }catch(e){}
        step0.call(window,d); linea();
        setTimeout(fin,400);   // respaldo: lo normal es que se quite justo cuando la app enciende la ventana en su lugar nuevo (tourFd, abajo)
      },0);
      return;
    }
    // al abrir (la capa todavía no se ve) o con «reducir movimiento»: la pestaña cambia de una vez
    if(L.hidden||!tourMo()){ ir(x.tab); alLlegar(k); const r=step0.apply(this,arguments); linea(); return r; }
    // «Siguiente» hacia otra pestaña: la ventana y la tarjeta se apagan (120 ms, como entre pasos), la pestaña entra con el fundido de la app
    // (softIn, 260 ms) con todo oscuro, y el paso se enciende con el viaje de siempre
    if(L.classList.contains('rec-cruza')) return;      // ya va en camino: un segundo toque no hace nada
    const n=++cruza; L.classList.add('rec-cruza'); c.style.opacity='0'; tourScB=true;
    setTimeout(()=>{ if(n!==cruza||tourI<0) return fin();
      ir(x.tab);
      // la página va de una vez a donde el paso la quiere (tourFit, la cuenta de la app), mientras la pestaña entra: así el paso no espera
      // después el viaje de la página, que dura 550 ms aunque sean 8 px (Deudas → Tu plata tardaba 1,3 s a oscuras)
      try{ alLlegar(k); const y=tourL[k], el=y&&q(y.sel); if(el&&!el.closest('.tabs')) pgTo(tourFit(el)); }catch(e){}
      setTimeout(()=>{ if(n!==cruza||tourI<0) return fin();
        alLlegar(k); step0.call(window,d); linea();
        // la app deja una copia de la tarjeta de antes para fundirla con la nueva (tourGhost); aquí la de antes ya se apagó: sin copia
        document.querySelectorAll('.tour.ghost').forEach(g=>g.remove());
        setTimeout(fin,150);
      },260);
    },120);
    function fin(){ L.classList.remove('rec-cruza'); if(tourI<0){ c.style.opacity=''; } }
  };

  const end0=endTour;
  window.endTour=function(done,fade){
    const era=modo==='viaje'&&typeof tourI==='number'&&tourI>=0&&tourTab==='today';
    cruza++; const L=document.getElementById('tourLayer'); L.classList.remove('rec-cruza','rec-en-barra');
    const r=end0.apply(this,arguments);
    document.getElementById('tour').style.opacity='';
    if(era&&S.toured){
      // visto («Listo» o «Saltar»): los recorridos por pestaña ya no salen solos; quedan en el «?» de cada una. Y la app vuelve a Hoy, donde empezó
      S.tips={debts:true,money:true,progress:true}; save(true);
      if(tab!=='today'){ ir('today'); }
    }
    quitaLinea();
    return r;
  };

  // ---------------------------------------------------------------- la línea de paradas en la tarjeta (reemplaza a «2 de 5» y a los puntos)
  const PAR=5;
  function quitaLinea(){ const l=q('#tour .rec-linea'); if(l) l.remove(); document.getElementById('tour').classList.remove('rec-viaje','rec-barra');
    if(BARRA){ document.body.classList.remove('rec-b'); document.querySelectorAll('.tabs .rec-aqui').forEach(e=>e.classList.remove('rec-aqui')); const L=document.getElementById('tourLayer'); if(L) L.classList.remove('rec-en-barra'); } }
  function linea(){
    const c=document.getElementById('tour'); if(!c) return;
    if(modo!=='viaje'||typeof tourI!=='number'||tourI<0||!tourL[tourI]){ quitaLinea(); return; }
    if(BARRA) return riel();
    const p=tourL[tourI].parada||0; c.classList.add('rec-viaje');
    let l=q('#tour .rec-linea');
    if(!l){ l=document.createElement('div'); l.className='rec-linea'; l.setAttribute('role','img'); document.getElementById('tourN').after(l); }
    l.setAttribute('aria-label',document.getElementById('tourN').textContent); // «2 de 6» (tour_count): el lector de pantalla lo sigue diciendo
    if(l.dataset.p===String(p)) return;
    // un solo dibujo (svg): 4 px entre cada punto y su tramo, como en el camino de Deudas. Vista: punto lleno y tramo seguido.
    // La de ahora: punto más grande con aro. Las que faltan: punto hueco y tramo punteado. Al final, la marca (tallo y puerta de .rc-marca, a 12 × 15).
    // Variante por votar (<html data-rec-nombre="1">): al lado de la línea, el nombre del lugar con las palabras de la barra (ninguna frase nueva)
    // y los tramos de 12 px en vez de 20 para que quepa a 320. Sin esa marca no cambia nada.
    const NOM=H.dataset.recNombre==='1', TR=NOM?12:20;
    let x=0, h='';
    for(let i=0;i<PAR;i++){
      if(i===p){ h+=`<circle class="rec-p ahora" cx="${x+10}" cy="10" r="6"/><circle class="rec-aro" cx="${x+10}" cy="10" r="9"/>`; x+=20; }
      else if(i<p){ h+=`<circle class="rec-p vista" cx="${x+4}" cy="10" r="4"/>`; x+=8; }
      else { h+=`<circle class="rec-p" cx="${x+4}" cy="10" r="3"/>`; x+=8; }
      x+=4; h+=`<line class="rec-t${i<p?' llena':''}" x1="${x}" y1="10" x2="${x+TR}" y2="10"/>`; x+=TR+4;
    }
    h+=`<rect class="rec-casa rec-tallo" x="${x}" y="2.5" width="6" height="15" rx="1.5"/><rect class="rec-puerta" x="${x+6}" y="8.5" width="6" height="9" rx="1.5"/>`; x+=12;
    l.innerHTML=`<svg viewBox="0 0 ${x} 20" width="${x}" height="20" focusable="false" aria-hidden="true">${h}</svg>`+(NOM?`<span class="tour-n rec-donde" aria-hidden="true">${esc(t(['tab_today','tab_debts','an_door','tab_savings','tab_progress'][p]))}</span>`:''); l.dataset.p=String(p);
  }
  // ---------------------------------------------------------------- «El recorrido en la barra» (data-rec=barra)
  // No hay tarjeta flotante: #tour es una franja fija, 8 px encima de la barra. Los cinco lugares de la barra son las paradas: el riel de la franja
  // pone un punto encima de cada lugar (dos en Progreso si tiene dos pasos) y los une con la línea del camino. La barra queda a la vista
  // (encima de la capa oscura) y tocar el lugar que sigue avanza. Lo iluminado queda siempre arriba de la franja: la cuenta de la app
  // (tourGeo, tourFit, tourLay) se hace con el borde de arriba de la franja como piso.
  const enBarra=()=>BARRA&&modo==='viaje'&&typeof tourI==='number'&&tourI>=0;
  let sinArriba=false;
  if(BARRA){
    const geo0=tourGeo, fit0=tourFit, fd0=tourFd;
    // al cambiar de pestaña todo queda oscuro parejo (la capa cubre la pantalla entera) hasta el momento en que la app enciende la ventana
    // en su lugar nuevo: ahí la capa ya está puesta para la pestaña nueva y lo oscuro parejo se quita
    window.tourFd=function(els,a,b){ if(a===0&&b===1&&els&&els[0]&&els[0].id!=='tourVeil'&&enBarra()){ /* las piezas de la ventana, no el velo (que va de 0 a 1 al apagar) */ const L=document.getElementById('tourLayer'); if(L) L.classList.remove('rec-cruza'); } return fd0.apply(this,arguments); };
    window.tourGeo=function(sy){
      const g=geo0.apply(this,arguments); if(!enBarra()) return g;
      const n=q('.tabs'); if(n&&getComputedStyle(n).display!=='none'){ const y=n.getBoundingClientRect().top-8; g.bot0=Math.min(g.bot0,y); g.bot1=g.bot0; H.style.setProperty('--rec-dock',Math.max(0,Math.round(innerHeight-y))+'px'); }
      if(sinArriba) g.top0=1e6;   // la franja va siempre abajo: «la tarjeta encima de lo iluminado» no existe aquí
      return g;
    };
    window.tourFit=function(el){
      if(!enBarra()||el.closest('.tabs')) return fit0.apply(this,arguments);
      const ch=document.getElementById('tour').offsetHeight, g=tourGeo(), r=tourRect(el);
      if(r.top>=g.top0&&r.bottom+TP+TG+ch<=g.bot0) return pgY();          // ya cabe entero arriba de la franja: la página no se mueve
      sinArriba=true; try{ return fit0.apply(this,arguments); } finally{ sinArriba=false; }   // si no, lo iluminado sube al tope (la cuenta de la app)
    };
    // la barra: tocar el lugar que sigue avanza; cualquier otro toque en la barra no hace nada (la tarjeta se sacude, como al tocar lo oscuro)
    addEventListener('click',e=>{
      if(!enBarra()||!e.target.closest) return; const g=e.target.closest('.tabs'); if(!g) return;
      e.preventDefault(); e.stopPropagation(); e.stopImmediatePropagation();
      const it=e.target.closest('.tab'), i=it?[...g.querySelectorAll('.tab')].indexOf(it):-1, sig=tourL[tourI+1];
      if(i>=0&&sig&&(sig.parada||0)===i&&i!==(tourL[tourI].parada||0)) document.getElementById('tourNext').click();
      else if(typeof tourNudge==='function') tourNudge();
    },true);
    (window.__v8runs=window.__v8runs||[]).push(()=>{ if(enBarra()) marca(); });
    addEventListener('resize',()=>{ if(enBarra()) setTimeout(riel,0); });
  }
  // antes de que la app mida la franja: ya tiene su forma y el renglón del riel (si no, la app contaría con una franja más baja)
  function prepara(){
    const c=document.getElementById('tour'); c.classList.add('rec-viaje','rec-barra'); document.body.classList.add('rec-b');
    if(!q('#tour .rec-linea')){ const l=document.createElement('div'); l.className='rec-linea'; l.setAttribute('role','img'); document.getElementById('tourN').after(l); }
  }
  // la parada donde estás, marcada en la barra: si es una pestaña, la app ya la marca (la pastilla); «Anotar» no es pestaña y lleva un aro
  function marca(){
    const x=tourL[tourI], tabs=[...document.querySelectorAll('.tabs .tab')], p=x?(x.parada||0):-1, L=document.getElementById('tourLayer');
    const enTabs=!!x&&!!q(x.sel)&&!!q(x.sel).closest('.tabs');
    tabs.forEach((e,i)=>e.classList.toggle('rec-aqui',enTabs&&i===p));
    if(L) L.classList.toggle('rec-en-barra',enTabs);   // lo iluminado es el botón de la barra: la página entera queda oscura, sin ventana
  }
  function riel(){
    const c=document.getElementById('tour'); if(!c||!enBarra()||!tourL[tourI]){ return; }
    prepara(); marca();
    const l=q('#tour .rec-linea'); l.setAttribute('aria-label',document.getElementById('tourN').textContent);
    const tabs=[...document.querySelectorAll('.tabs .tab')]; if(tabs.length<PAR) return;
    const b=l.getBoundingClientRect(), W=Math.round(b.width), clave=[tourI,tourL.length,W,Math.round(b.left),innerWidth].join('|');
    if(l.dataset.p===clave) return;
    // un punto por paso, encima de su lugar de la barra; los pasos de un mismo lugar van juntos (18 px entre centros)
    const P=[]; for(let i=0;i<PAR;i++){ const r=tabs[i].getBoundingClientRect(), cx=r.left+r.width/2-b.left, ks=tourL.map((y,k)=>(y.parada||0)===i?k:-1).filter(k=>k>=0);
      ks.forEach((k,j)=>P.push({k,x:Math.round(cx+(j-(ks.length-1)/2)*18)})); }   // en píxeles enteros: los puntos y el aro salen nítidos
    let h='';
    P.forEach((d,j)=>{ const R=d.k===tourI?9:d.k<tourI?4:4;   // 4: el radio que ocupa (el hueco mide 3 más su borde)
      d.R=R;
      h+=d.k===tourI?`<circle class="rec-p ahora" cx="${d.x.toFixed(1)}" cy="10" r="6"/><circle class="rec-aro" cx="${d.x.toFixed(1)}" cy="10" r="9"/>`
        :d.k<tourI?`<circle class="rec-p vista" cx="${d.x.toFixed(1)}" cy="10" r="4"/>`:`<circle class="rec-p" cx="${d.x.toFixed(1)}" cy="10" r="3"/>`; });
    for(let j=0;j<P.length-1;j++){ const a=P[j], z=P[j+1], x1=a.x+a.R+5, x2=z.x-z.R-5; if(x2-x1>=6) h+=`<line class="rec-t${a.k<tourI?' llena':''}" x1="${x1.toFixed(1)}" y1="10" x2="${x2.toFixed(1)}" y2="10"/>`; }
    l.innerHTML=`<svg viewBox="0 0 ${W} 20" width="${W}" height="20" focusable="false" aria-hidden="true">${h}</svg>`; l.dataset.p=clave;
  }
  // ---------------------------------------------------------------- parche para la demostración del atajo sobre el camino
  // Defecto de la capa del camino con el recorrido (no es de esta capa, se avisa en el informe): la fila del camino no tiene fondo, y la app
  // deja «Ya pagué» visible detrás de la fila durante toda la demostración (cuenta con que la fila lo tapa). Sobre el camino, «Ya pagué» se
  // veía encima del saldo antes de que la fila se corriera. Aquí «Ya pagué» se destapa al mismo paso que la fila: mismos tiempos y la misma curva
  // que la animación de la app (swTourRun), atada a su reloj. Con «reducir movimiento» la app deja la fila abierta y quieta: no hace falta nada.
  new MutationObserver(()=>{
    const r=q('#view .rc-ruta .sw-row.sw-tour'); if(!r||r.dataset.recSw) return;
    const b=r.querySelector('.row-btn'), p=r.querySelector('.sw-pay'); if(!b||!p||!p.animate||!tourMo()) return;
    r.dataset.recSw='1'; p.style.clipPath='inset(0 0 0 100%)';
    const limpia=()=>{ p.style.clipPath=''; delete r.dataset.recSw; };
    (function busca(){
      if(!r.isConnected||!r.classList.contains('sw-tour')) return limpia();
      const A=b.getAnimations().find(a=>a.effect&&a.effect.getKeyframes&&a.effect.getKeyframes().some(k=>k.transform&&k.transform!=='none'));
      if(!A) return requestAnimationFrame(busca);
      const W=p.offsetWidth, I=x=>'inset(0 0 0 '+x+'px)', E=typeof TEASE==='string'?TEASE:'ease';
      const a=p.animate([{clipPath:I(W),offset:0},{clipPath:I(W),offset:.09375,easing:E},{clipPath:I(0),offset:.375},{clipPath:I(0),offset:.625,easing:E},{clipPath:I(W),offset:.84375},{clipPath:I(W),offset:1}],{duration:3200,delay:500,easing:'linear',fill:'both'});
      try{ a.startTime=A.startTime; }catch(e){}
      const fin=()=>{ try{a.cancel();}catch(e){} limpia(); };
      A.finished.then(fin,fin);
    })();
  }).observe(document.body,{subtree:true,attributes:true,attributeFilter:['class']});

  // para las pruebas: en qué modo está
  window.__recModo=()=>modo;
})();
