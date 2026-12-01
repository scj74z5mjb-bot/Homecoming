/* Tanda 3b · la hoja de una deuda: que ninguna parte se parta (pedido del hilo que construye; en su rama es cambio de marcado, prueba v8/partes.cjs).
   La maqueta NO envuelve partes en nodos nuevos (eso cambiaría la lista de textos de «no se pierde nada»): dentro del MISMO nodo de texto cambia
   los espacios de cada parte por espacios duros (U+00A0), y el espacio antes del «·» también, para que el «·» quede pegado al final de la primera parte.
   Así el único lugar donde la línea puede bajar es el espacio después del «·». La fecha de cada pago («5 de setiembre de 2026») también va entera.
   El texto que se lee es el mismo (textos-lib.js trata el espacio duro como espacio). Con window.SIN_PARTES = true no hace nada (para ver fallar). */
(function(){
  const NB=' ';
  function partes(){
    if(window.SIN_PARTES) return;
    const s=document.querySelector('#sheet[data-n=hist] #dhList'); if(!s) return;
    for(const n of s.querySelectorAll('.row-btn .name')){
      // la fecha, entera desde 360 px. Más angosto no cabe al lado del monto (a 320: «5 de setiembre de 2026» mide más que su columna) y, con la
      // regla overflow-wrap:break-word de #sheet en la 7.114, se partía DENTRO del año («202 / 6»): ahí se deja partir entre palabras
      if(innerWidth>=360) for(const t of n.childNodes){ if(t.nodeType!==3||!t.nodeValue.trim()) continue; const v=t.nodeValue.replace(/ /g,NB); if(v!==t.nodeValue) t.nodeValue=v; }
      const sm=n.querySelector('small'); if(!sm) continue;
      for(const t of sm.childNodes){ if(t.nodeType!==3) continue; // «Bajó ₡117,864 · intereses ₡22,136» → «Bajó␣₡117,864␣· intereses␣₡22,136»
        const v=t.nodeValue.split(' · ').map(p=>p.replace(/ /g,NB)).join(NB+'· '); if(v!==t.nodeValue) t.nodeValue=v; }
    }
  }
  let lock=false;
  new MutationObserver(()=>{ if(lock) return; lock=true; requestAnimationFrame(()=>{ try{ partes(); } finally { lock=false; } }); }).observe(document.body,{childList:true,subtree:true});
  partes();
})();
