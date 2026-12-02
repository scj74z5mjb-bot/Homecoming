/* Sin PRO: lo que era del PRO es de todos y la palabra «PRO» no sale (spec 6v8.45; Wil 19 nov 23:26:24Z y 23:26:42Z; votos del 20 nov).
   Reemplaza 6v8.41 (el PRO prendido una vez y «Gratis durante la beta»). El archivo conserva su nombre para no mover el orden de las capas.
   1. Siempre prendido: después de cada render(), si S.pro.on no es true, se prende como con pfToggle (S.pro.on = true y, si estaba apagado,
      S.proTour = 1). Sin abrir hojas ni cambiar de pestaña. La marca S.proBeta ya no se lee: también se prende para quien lo había apagado.
      Durante la bienvenida (onb()) se prende sin guardar: lo guarda onbFinish() (Revisión 20 nov, H2).
   2. «Gratis durante la beta» sale (6v8.41 punto 4 ya no va).
   3. Tu plata: sale la fila «Presupuesto PRO · Activo ›» (pf-pro); si su bloque de puertas queda vacío, sale entero.
   4. La hoja corta «Lo básico» (shEss): la puerta «Presupuesto por grupo ›» sale solo si lleva a la hoja de lo básico (bg-go); la que iba a la
      hoja del PRO (pf-pro) se quita. La hoja del PRO (shPro, capa 60) queda sin entrada; su código y «Lo que viene» se quedan (voto 00:06:50Z).
   5. P178: la hoja «Lo básico hasta tu día de pago» (k 'tpbg', capa 52) sin grupos válidos trae, debajo del título, el número, la línea
      «te quedan de / te pasaste de» y la barra de #bgCard (6ad.3). Con grupos no cambia. Copias de nodos de la app: ni texto ni cifra nuevos.
   window.__v8ProBeta = false la apaga entera; window.__v8LoBasicoNum = false apaga solo el punto 5; window.__v8K342 = false deja el render()
   del punto 1 sin volver a poner los carretes, como antes de K342 (las tres, solo pruebas). */
(function () {
  if (typeof proS !== 'function' || typeof proOn !== 'function' || typeof t !== 'function') return;
  const apagada = () => window.__v8ProBeta === false;
  const $i = id => document.getElementById(id);

  function prender() {
    if (apagada() || !S || proOn()) return false;
    const P = proS(), was = P.on === true;
    P.on = true;
    if (!was && S.proTour !== 1) S.proTour = 1;   // como pfToggle: el recorrido de los grupos pendiente hasta verse
    if (!onb()) save();   // en la bienvenida no se guarda nada (v751 r2-08 caso 8, Revisión 20 nov H2): queda en S y onbFinish() lo guarda
    return true;
  }

  // 3. la fila del final de Tu plata
  function sinFila() {
    if (apagada()) return;
    document.querySelectorAll('#view [data-action="pf-pro"]').forEach(b => {
      const caja = b.closest('.doors'); b.remove();
      if (caja && !caja.querySelector('button,a,[data-action]')) caja.remove();
    });
  }

  function enHoja() {
    if (apagada()) return;
    const body = $i('sheetBody'), sh = $i('sheet');
    if (!body || !sh || !sh.classList.contains('open')) return;
    const k = typeof SHCUR !== 'undefined' && SHCUR ? SHCUR.k : null;
    // 4. la hoja corta de lo básico: sin la puerta a la hoja del PRO
    body.querySelectorAll('[data-action="pf-pro"]').forEach(b => {
      const caja = b.closest('.doors'); b.remove();
      if (caja && !caja.querySelector('button,a,[data-action]')) caja.remove();
    });
    // 5. P178: la hoja de lo básico sin grupos, con el número y la barra
    if (k !== 'tpbg' || window.__v8LoBasicoNum === false || body.querySelector('.tp-num')) return;
    if (typeof bgState !== 'function' || bgState().ok) return;
    const bc = $i('bgCard'), h3 = body.querySelector('h3'); if (!bc || !h3) return;
    const w = document.createElement('div'); w.className = 'tp-num';
    ['.big', 'p.money', '.bar.bg-big'].forEach(sel => { const o = bc.querySelector(':scope > ' + sel); if (o) { const c = o.cloneNode(true); c.removeAttribute('id'); w.appendChild(c); } });
    if (!w.children.length) return;
    const hint = h3.nextElementSibling && h3.nextElementSibling.classList.contains('bg-hint') ? h3.nextElementSibling : null;
    (hint || h3).after(w);
    if (typeof window.__v8P196Arriba === 'function') window.__v8P196Arriba(w);   // spec 6v8.61 (P196): «Te quedan», los días y la barra con lo que queda
  }

  let pintando = false;
  (window.__v8runs = window.__v8runs || []).push(() => {
    if (pintando) return;
    // K342 (6v8.45, nota): si el primer render() acaba de poner los carretes (6h), este render() los vuelve a poner; si no, Hoy queda sin rodar
    if (prender()) { pintando = true; try { if (window.__v8K342 !== false && document.querySelector('#view .reel')) rollNext = true; render(); } finally { pintando = false; } }
    sinFila();
  });
  const mo = new MutationObserver(() => { try { enHoja(); } catch (e) { setTimeout(() => { throw e; }); } });
  const arrancar = () => { const b = $i('sheetBody'); if (b) mo.observe(b, { childList: true }); else setTimeout(arrancar, 200); };
  arrancar();
  if (prender() && typeof render === 'function') { if (window.__v8K342 !== false && document.querySelector('#view .reel')) rollNext = true; render(); }   // K342: lo mismo al abrir la app
  sinFila();
})();
