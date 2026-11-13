/* Homecoming v8 · «Vidrio con crema» · ronda 7: hojas de detalle. Corre después de corredor.js.
   No escribe frases ni cifras: solo agrupa nodos que la app ya dibujó, como en la hoja de una deuda (ronda 3).
   Hoja de un gasto del año: «Sus datos · Cambiar» y sus filas pasan a un bloque (.cr-bloque.cr-yv). */
(function(){
  let lock=false;
  function gasto(){
    const b=document.getElementById('sheetBody'); if(!b) return;
    const h=b.querySelector(':scope>.yv-h'), r=b.querySelector(':scope>#yvRows');
    if(h && r && !h.closest('.cr-bloque')){ const B=document.createElement('div'); B.className='cr-bloque cr-yv'; h.before(B); B.append(h,r); }
  }
  const run=()=>{ if(lock) return; lock=true; try{ gasto(); } finally { lock=false; } };
  new MutationObserver(()=>{ if(!lock) requestAnimationFrame(run); }).observe(document.body,{childList:true,subtree:true});
  (window.__v8runs=window.__v8runs||[]).push(run); // 06-render-al-momento.js lo corre al terminar render()
  run();
})();
