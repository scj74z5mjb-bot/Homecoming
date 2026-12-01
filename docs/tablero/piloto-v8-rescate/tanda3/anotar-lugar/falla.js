// Falla a propósito (solo con FALLA=1, en «Anotar en la barra»): una fila con un rótulo inventado («Pagué»), para ver fallar «textos de la hoja ya existentes».
new MutationObserver(()=>{const e=document.querySelector('#sheet .an-fila[data-an=ess] .an-t');if(e&&e.textContent!=='Pagué')e.textContent='Pagué';}).observe(document.body,{childList:true,subtree:true});
