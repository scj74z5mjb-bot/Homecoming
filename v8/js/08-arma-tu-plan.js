/* v8 · spec 6v8.1 fila 18 (Wilmer, tarjeta «Sí, así», 13 nov 01:42:33Z): copia de tanda1/arma-tu-plan/arma-tu-plan.js. */
/* Homecoming v8 · tanda 1 · «Armá tu plan» en «Vidrio con crema». Corre después de corredor.js.
   No escribe frases ni cifras y NO MUEVE NODOS: mover un nodo le quita el foco (en el paso 5 cerraba el campo de «Lo de más» al abrirlo,
   porque la app guarda y cierra ese campo al perder el foco). Solo pone clases en lo que renderWiz() ya dibujó:
     .atp-f    lo que va sobre la franja índigo: «‹ Atrás», el rótulo del paso, la pregunta (h1) y la frase que viene justo después del h1;
     .atp-fu   la última de esas (lleva los 32 px hasta lo primero de la crema);  .atp-c1  lo primero de la crema;
     .atp-unica en la sección sin botón principal (pasos 4 y 5 cuando el plan no termina: «Usar …» es la única acción y lleva el albaricoque);
     .atp-hoja en #sheet cuando la hoja abierta es «¿Cuál me conviene?» desde Armá tu plan.
   El orden que se ve lo pone el CSS (order): solo en el paso 2 cambia, la cajita «Tus pagos … ya está contado» (que en el marcado va entre el
   rótulo y la pregunta) se ve debajo de la franja. El orden del lector de pantalla y del teclado es el de la 7.114.
   Además pone la altura del resplandor (--cr-glow-h, como corredor.js) y achica las cifras de las dos cajas de arriba del paso 5 a un tamaño
   del sistema (20 → 17 → 15) si no caben. La sección conserva data-dir: la animación de los pasos que se deslizan no cambia. */
(function(){
  document.documentElement.classList.add('mq-atp');
  let lock=false;
  function armar(){
    const v=document.getElementById('view'); if(!v) return; const sh=document.getElementById('sheet');
    const s=v.querySelector(':scope>section.wiz');
    if(!s){ document.documentElement.classList.remove('atp-on'); if(sh) sh.classList.remove('atp-hoja'); return; }
    document.documentElement.classList.add('atp-on');
    if(sh) sh.classList.toggle('atp-hoja', sh.classList.contains('open') && !!sh.querySelector('#sheetBody [data-action=close]'));
    if(!s.dataset.atp){
      const back=s.querySelector(':scope>.onb-back'), eb=s.querySelector(':scope>.eyebrow'), h1=s.querySelector(':scope>h1');
      const tras=h1 && h1.nextElementSibling && h1.nextElementSibling.matches('p.lead,p.hint') ? h1.nextElementSibling : null;
      const F=[back,eb,h1,tras].filter(Boolean); F.forEach(n=>n.classList.add('atp-f')); if(tras) tras.classList.add('atp-bajada');
      if(F.length) F[F.length-1].classList.add('atp-fu');
      const c1=[...s.children].find(n=>!F.includes(n)); if(c1) c1.classList.add('atp-c1');
      s.dataset.atp='1';
    }
    s.classList.toggle('atp-unica', !s.querySelector('.btn.wide:not(.soft)'));
    cifras(s); brillo();
  }
  function cifras(s){
    s.querySelectorAll('.wz-top .wz-v').forEach(el=>{
      el.style.whiteSpace='nowrap';
      for(const px of [20,17,15]){ el.style.fontSize=px+'px'; el.style.lineHeight=(px===20?26:px===17?24:20)+'px'; if(el.scrollWidth<=el.clientWidth+0.5){ el.dataset.fit=px; return; } }
      el.style.whiteSpace='normal'; el.dataset.fit='15-2'; // no cabe ni a 15: baja de renglón (la 7.114 hace lo mismo con overflow-wrap)
    });
  }
  // el resplandor: índigo pleno hasta 8 px bajo la última línea de la franja (vidrio-espacios.css cuenta desde --cr-glow-h − --cr-franja-pb)
  // contra el borde de arriba de .app, no con scrollY: con el candado de las hojas (body fijo con top:−Y) scrollY vale 0 (como 01-corredor.js)
  function top0(){ return (document.querySelector('.app')||document.body).getBoundingClientRect().top; }
  function brillo(){
    const u=document.querySelector('#view>section.wiz .atp-fu'); if(!u) return;
    const pb=parseInt(getComputedStyle(document.documentElement).getPropertyValue('--cr-franja-pb'))||32;
    document.documentElement.style.setProperty('--cr-glow-h',Math.round(u.getBoundingClientRect().bottom-top0()+pb)+'px');
  }
  const run=()=>{ if(lock) return; lock=true; try{ armar(); } finally { lock=false; } };
  new MutationObserver(()=>{ if(!lock) requestAnimationFrame(run); }).observe(document.body,{childList:true,subtree:true});
  (window.__v8runs=window.__v8runs||[]).push(run); // 06-render-al-momento.js lo corre al terminar render()
  addEventListener('resize',()=>{ const s=document.querySelector('#view>section.wiz'); if(s) cifras(s); brillo(); });
  run();
})();
