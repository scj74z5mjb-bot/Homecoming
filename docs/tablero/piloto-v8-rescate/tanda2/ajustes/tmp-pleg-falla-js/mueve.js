// Ajustes · grupos que se abren y se cierran. Maqueta probada (encargo del 13 nov; el ejemplo del hilo de diseño quedó en plegable.js.antes-encargo).
// Va después de ajustes-agrupado.js. El rótulo de cada grupo pasa a ser un botón (aria-expanded, aria-controls) dentro del h2, y lo demás del grupo va en .aj-cuerpo.
// Reglas (decisión de Wil, 12–13 nov):
//  · Al ENTRAR a Ajustes, siempre la misma forma: solo «Tus números» abierto (ENTRADA). Lo que el usuario abrió antes no se recuerda entre una visita y otra.
//  · Mientras está en Ajustes, lo que abrió sigue abierto: la app vuelve a pintar Ajustes al volver de una hoja, al cambiar tema o idioma, y se respeta.
//    Cómo se sabe que es una visita nueva: la app crea un objeto setScr nuevo cada vez que se entra (shSettings: «if(!setScr)setScr={…}») y lo pone en null al salir.
//  · Rótulos: UN solo lugar, ROT, en los dos idiomas. Cambiar el nombre de un grupo = cambiar una línea aquí. «Tus datos» lo pone la app (t()).
// window.AJ_ABIERTOS (solo para las pruebas y las capturas) cambia la forma de entrada.
(() => {
  const ROT = {
    es: { num: 'Tus números', app: 'Preferencias', ayuda: 'Ayuda' },   // «Preferencias»: Wil, tarjeta del 13 nov 01:59:11Z (antes «La app»)
    en: { num: 'Your numbers', app: 'Preferences', ayuda: 'Help' },
  };
  const ENTRADA = () => window.AJ_ABIERTOS || ['num'];
  let abiertos = new Set(ENTRADA()), visita = null;
  const lang = () => (typeof S !== 'undefined' && S.lang === 'en') ? 'en' : 'es';
  const visitaActual = () => { try { return setScr; } catch (e) { return null; } };   // setScr es un let de la app (alcance global de los scripts)
  function plegar() {
    const v = visitaActual();
    if (v !== visita) { visita = v; if (v) abiertos = new Set(ENTRADA()); }   // visita nueva: vuelve a la forma de entrada
    document.querySelectorAll('#view .aj-grupo').forEach(g => {
      const k = g.dataset.g, h = g.querySelector('.aj-rot');
      if (g.dataset.pleg) { const b = h.querySelector('.aj-cab'), r = ROT[lang()][k]; if (b && r && b.textContent !== r) b.textContent = r; return; }
      g.dataset.pleg = '1';
      const b = document.createElement('button'); b.type = 'button'; b.className = 'aj-cab'; b.id = 'ajCab-' + k;
      b.textContent = ROT[lang()][k] || h.textContent; h.textContent = ''; h.appendChild(b);
      const c = document.createElement('div'); c.className = 'aj-cuerpo'; c.id = 'ajCuerpo-' + k;
      [...g.children].forEach(x => { if (x !== h) c.appendChild(x); }); g.appendChild(c);
      b.setAttribute('aria-controls', c.id);
      const pon = a => { b.setAttribute('aria-expanded', a ? 'true' : 'false'); c.hidden = !a; };
      pon(abiertos.has(k));
      b.addEventListener('click', () => { const abrir = c.hidden; abiertos[abrir ? 'add' : 'delete'](k); if (!abrir) sostener(); pon(abrir); document.querySelectorAll('#view .aj-grupo').forEach(x => { if (x !== g) { x.querySelector('.aj-cab').setAttribute('aria-expanded', 'false'); x.querySelector('.aj-cuerpo').hidden = true; } }); scrollTo(0, 0); });
    });
    document.documentElement.dataset.ajustesPlegable = '1';
  }
  // Cerrar un grupo con la página deslizada hasta abajo la achica: el navegador sube la página y todo lo de arriba salta (lo halló plegable-toque2.js, punto 3).
  // Para que nada se mueva: antes de cerrar, la pantalla guarda su alto (min-height); ese alto de más se suelta solo a medida que la persona desliza hacia arriba
  // (lo que se suelta está debajo de lo que se ve, así que nada salta). La app vuelve a pintar Ajustes (hoja, tema, idioma) y el alto de más desaparece.
  const scr = () => document.querySelector('#view .set-scr');
  function sostener() { const s = scr(); if (s && !s.style.minHeight) s.style.minHeight = s.getBoundingClientRect().height + 'px'; }
  function relajar() { const s = scr(); if (!s || !s.style.minHeight) return; const sobra = document.documentElement.scrollHeight - (scrollY + innerHeight); if (sobra <= 0) return;
    const m = parseFloat(s.style.minHeight) - sobra; s.style.minHeight = ''; const nat = s.getBoundingClientRect().height; if (m > nat + 0.5) s.style.minHeight = m + 'px'; }
  addEventListener('scroll', relajar, { passive: true });
  plegar(); new MutationObserver(plegar).observe(document.querySelector('#view'), { childList: true, subtree: true });
})();
