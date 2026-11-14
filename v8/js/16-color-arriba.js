/* El color de arriba del navegador (meta theme-color) sigue al de lo que está arriba en la pantalla (revisión de entrega, punto 5).
   La 7.114 lo dejaba en papel (#F6F1E7) o #202532; con la v8 arriba está la franja índigo, la hoja oscura o el fondo de la bienvenida,
   y Safari podía pintar una franja crema encima. No cambia nada dentro de la página.
   · bienvenida, primera pantalla: el fondo de 34-bienvenida-flotando.css (día #304DB5, noche #12151E);
   · Ajustes y las hojas de pantalla completa (#sheet.full): la hoja oscura (--vd-sheet-solid);
   · pestañas, las otras pantallas de la bienvenida y Armá tu plan: la franja (--cr-franja);
   · lo demás: lo de la 7.114 (applyTheme). */
(function(){
  if (typeof applyTheme !== 'function') return;
  const meta = () => document.querySelector('meta[name=theme-color]');
  const tok = n => getComputedStyle(document.documentElement).getPropertyValue(n).trim();
  function arriba(){
    const m = meta(); if (!m) return; const b = document.body; let c = '';
    const sh = document.getElementById('sheet');
    if (b.classList.contains('onb-barrio')) c = isDark() ? '#12151E' : '#304DB5';
    else if (b.classList.contains('set-mode') || (sh && sh.classList.contains('open') && sh.classList.contains('full'))) c = tok('--vd-sheet-solid');
    else if (document.querySelector('#view .cr-franja, #view .bv-franja, #view>section.wiz .atp-fu')) c = tok('--cr-franja');
    if (c && m.content !== c) m.content = c;
  }
  const base = applyTheme;
  applyTheme = function(){ const r = base.apply(this, arguments); arriba(); return r; };
  (window.__v8runs = window.__v8runs || []).push(arriba);
  const sh = document.getElementById('sheet');
  if (sh) new MutationObserver(arriba).observe(sh, { attributes:true, attributeFilter:['class'] });
  new MutationObserver(arriba).observe(document.body, { attributes:true, attributeFilter:['class'] });
  arriba();
})();
