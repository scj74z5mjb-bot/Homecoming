// Solo para medir «qué pierde el recorrido de hoy con las capas que ya tienen voto», sin mi capa: pone en <html> el data-reac de la capa
// de cada pestaña (Deudas: camino · Tu plata: barritas con data-reac-pct="1" · lo demás: sin valor de ninguna capa) antes de que corran las otras capas.
(function(){
  const H=document.documentElement, V={debts:'camino',savings:'barritas'};
  function pon(){ const v=V[typeof tab!=='undefined'?tab:'']||'ninguna'; if(H.getAttribute('data-reac')!==v) H.setAttribute('data-reac',v); if(H.dataset.reacPct!=='1') H.dataset.reacPct='1'; }
  (window.__v8runs=window.__v8runs||[]).unshift(pon); pon();
})();
