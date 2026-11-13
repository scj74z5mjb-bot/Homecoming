/* Homecoming v8 · «Vidrio con crema» · ronda 6: «¿Cómo funciona esta pantalla?» pasa a un «?» en la barra de arriba.
   Corre después de corredor.js. No crea otro botón ni cambia textos: MUEVE la fila que la app dibujó al final de cada pestaña
   (button.door.how[data-action=tour][data-tt]) a la barra, a la izquierda del engranaje, y le agrega un icono de trazo
   (aria-hidden). El texto queda en el botón como nombre accesible (vidrio-ayuda.css lo esconde a la vista, no lo borra).
   Cada vez que la app vuelve a dibujar la pestaña, el botón nuevo reemplaza al de la barra (nunca hay dos). Si la pantalla
   ya no es una pestaña (bienvenida, Armá tu plan, Ajustes), el de la barra se quita: ahí la fila no existía.
   La fila de Ajustes «Ver el recorrido otra vez» no tiene data-tt y no se toca. */
(function(){
  const Q = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9.25"/><path d="M9.5 9.4a2.6 2.6 0 0 1 5 .9c0 1.8-2.5 2.2-2.5 3.9"/><path d="M12 17.3h.01"/></svg>';
  let lock=false;
  function preparar(b){
    if(b.querySelector('.cr-q')) return;
    b.classList.add('cr-ayuda');
    const i=document.createElement('span'); i.className='cr-q'; i.setAttribute('aria-hidden','true'); i.innerHTML=Q; b.prepend(i);
  }
  function armar(){
    const icons=document.querySelector('.brand-bar .icons'), set=icons && icons.querySelector('[data-action=settings]'); if(!set) return;
    const v=document.getElementById('view');
    const nuevo=v && v.querySelector('.door.how[data-action=tour][data-tt]');
    const viejo=icons.querySelector('.cr-ayuda');
    if(nuevo){
      preparar(nuevo); nuevo._ancla=v.querySelector('h1')||v.firstElementChild;
      if(viejo) viejo.replaceWith(nuevo); else set.before(nuevo);
    } else if(viejo && !(viejo._ancla && v.contains(viejo._ancla))) viejo.remove();
  }
  const run=()=>{ if(lock) return; lock=true; try{ armar(); } finally { lock=false; } };
  new MutationObserver(()=>{ if(!lock) requestAnimationFrame(run); }).observe(document.body,{childList:true,subtree:true});
  (window.__v8runs=window.__v8runs||[]).push(run); // 06-render-al-momento.js lo corre al terminar render()
  run();
})();
