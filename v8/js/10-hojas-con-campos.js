/* 6v8.1 fila 22. Copia de hc-campos.js del hilo de diseño. */
/* Tanda 1 · hojas con campos · el monto de «Ya pagué» que no cabe ni a 36 px. Corre después de corredor.js (que lo encoge de 68 a 36).
   Con «₡1,116,220,000» a 320 px, a 36 el último «0» quedaba cortado. Acá, si todavía no cabe, baja a 28 y después a 20 (tamaños del sistema).
   No escribe texto ni mueve nada: solo el tamaño de letra del campo que ya existe. */
(function(){
  function ajustar(){
    const inp=document.querySelector('#sheet .yp-amt>input'); if(!inp) return;
    for(const s of [28,20]){ if(inp.scrollWidth<=inp.clientWidth+1) break; inp.style.fontSize=s+'px'; inp.dataset.fit=s; }
  }
  // después de corredor.js: mismo disparador (cambios en la página y lo que se escribe), un cuadro más tarde
  const luego=()=>requestAnimationFrame(()=>requestAnimationFrame(ajustar));
  new MutationObserver(luego).observe(document.body,{childList:true,subtree:true});
  addEventListener('input',e=>{ if(e.target&&e.target.closest&&e.target.closest('.yp-amt')) luego(); });
  luego();
})();
