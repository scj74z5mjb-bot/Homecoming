/* spec 6v8.1 fila 37 (PASE fila 37; tarjetas de Wil del 16 nov): «Anotar» sin repetir, sin lo básico anotado (essentials en 0).
   (b) «Solo el botón de arriba» (20:51:31Z): en Tu plata, la fila «Lo básico» de «Tu mes» pierde la línea chica «Anotar lo básico»
       (until_add_ess); queda «Lo básico» con «—» y «›», y se sigue tocando. El botón de arriba (#moneyCard) no cambia.
   (d) «Como fila» (21:31:28Z): en Progreso, «Anotar lo básico» es una fila más encima de «Agregué» y «Usé»; la forma está en
       v8/css/53-anotar-repetido.css, que solo vale con la clase html.v8-fila37 que pone esta capa.
   Sin texto nuevo; ninguna cifra cambia. Las pruebas la apagan con window.__v8AnotarRepetido=false (pruebas/v8/anotar-repetido.cjs). */
(function(){
  if (typeof render !== 'function' || typeof t !== 'function') return;
  if (window.__v8AnotarRepetido === false) return;
  document.documentElement.classList.add('v8-fila37');
  function correr(){
    if (window.__v8AnotarRepetido === false) return;
    const po = document.getElementById('payOrder'); if (!po) return;
    const fila = po.querySelector(':scope > button.row-btn[data-action="ess"]'); if (!fila) return;
    const txt = t('until_add_ess');
    fila.querySelectorAll('.name > small').forEach(s => { if (s.textContent.trim() === txt) s.remove(); });
  }
  (window.__v8runs = window.__v8runs || []).push(correr);   // 06-render-al-momento.js lo corre al terminar render()
})();
