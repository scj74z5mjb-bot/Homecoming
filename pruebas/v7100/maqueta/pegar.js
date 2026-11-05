/* maqueta/pegar.js · SOLO para probar la prueba: sobre la v7.99, quita «Pegar lo del banco» del DOM salvo con window.HC_PEGAR===true
   (decisión del 4 nov 21:19Z). No es la v7.100. Uso: V7100_INIT=v7100/maqueta/pegar.js,... */
(()=>{const q=()=>{if(window.HC_PEGAR===true)return;document.querySelectorAll('[data-action=pf-paste]').forEach(e=>e.remove());};
  new MutationObserver(q).observe(document,{childList:true,subtree:true});})();
