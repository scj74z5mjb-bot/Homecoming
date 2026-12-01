/* Homecoming v8 · maqueta «Un solo «Anotar» en Hoy» (W8, 13 nov). Se inyecta después de corredor.js con vidrio-accesos.css.
   No cambia la app: (1) en Hoy, el acceso redondo «Anotar un pago extra» se esconde (sigue en la página, la fila de la hoja lo toca)
   y a su lado va una copia del mismo acceso, con el mismo dibujo y otro rótulo, «Anotar» (texto NUEVO, lo vota Wil);
   (2) «Anotar» abre una hoja de la app (openSheet) con el título «¿Qué querés anotar?» (texto NUEVO) y una fila por acción;
   cada rótulo sale del diccionario de la app con t() (el texto exacto de su botón de hoy); la línea chica de abajo también sale de t() o del nombre de la deuda;
   (3) tocar una fila cierra esta hoja del todo (closeSheet(true)) y después toca el botón de verdad, en Hoy o en su pestaña:
   nunca queda una hoja encima de otra. Una fila sale solo si su botón existe en ese estado. */
(function(){
  const NUEVO = { acceso: 'Anotar', titulo: '¿Qué querés anotar?' };
  const q = s => document.querySelector(s);
  const esperar = (fn, ms) => new Promise(res => { const t0 = Date.now(); (function p(){ const x = fn(); if (x || Date.now() - t0 > (ms || 3000)) return res(x); setTimeout(p, 60); })(); });
  // [clave, rótulo (t), línea chica, ¿aplica?, pestaña donde vive el botón, selector del botón de hoy]
  const FILAS = () => {
    const pay = q('#view .pila [data-action=pay]'); const d = pay && (S.debts || []).find(x => x.id === pay.dataset.id);
    const card = (() => { try { return typeof bgState === 'function' && !!bgState().card; } catch (e) { return false; } })();
    return [
      ['pay', t('paid_btn'), d ? d.name : '', !!pay, 'today', '#view .pila [data-action=pay]'],
      ['extra', t('extra_door'), '', !!q('#view [data-action=extra]'), 'today', '#view [data-action=extra]'],
      ['yearly', t('yv_paid_btn'), t('eb_yearly'), !!(S.yearly && S.yearly.length), 'savings', '#view [data-action=yr-list]'],
      ['hand', t('pf_hand'), '', card, 'savings', '#view [data-action=pf-hand]'],
      ['ess', S.essentials > 0 ? t('st_ess_t') : t('until_add_ess'), '', true, 'savings', '#view [data-action=ess]'],
      ['add', t('sav_add'), t('eb_fund'), true, 'progress', '#view [data-action=fund][data-k=add]'],
      ['use', t('sav_use'), t('eb_fund'), true, 'progress', '#view [data-action=fund][data-k=use]'],
    ];
  };
  window.__anotarFilas = () => FILAS().map(f => ({ k: f[0], rotulo: f[1], sub: f[2], aplica: f[3], tab: f[4], sel: f[5] }));
  function hoja() {
    const div = document.createElement('div');
    const filas = FILAS().filter(f => f[3]).map(([k, r, s]) => { const b = document.createElement('button'); b.type = 'button'; b.className = 'an-fila'; b.dataset.an = k;
      const tx = document.createElement('span'); tx.className = 'an-txt'; const a = document.createElement('span'); a.className = 'an-t'; a.textContent = r; tx.appendChild(a);
      if (s) { const c = document.createElement('span'); c.className = 'an-s'; c.textContent = s; tx.appendChild(c); }
      const ch = document.createElement('span'); ch.className = 'an-chev'; ch.setAttribute('aria-hidden', 'true'); ch.textContent = '›';
      b.append(tx, ch); return b.outerHTML; }).join('');
    openSheet(`<h3>${NUEVO.titulo}</h3><div class="an-filas">${filas}</div>`, { k: 'anotar', f: hoja });
  }
  window.__anotarHoja = hoja;
  async function ir(k) {
    const f = FILAS().find(x => x[0] === k); if (!f) return;
    closeSheet(true); // esta hoja se va del todo antes de abrir la otra: una reemplaza a la otra
    await new Promise(r => setTimeout(r, 260));
    if (f[4] !== tab) { const n = q(`nav [data-action=tab][data-tab=${f[4]}]`); if (n) n.click(); }
    const b = await esperar(() => tab === f[4] && q(f[5]));
    if (b) b.click(); else console.warn('anotar: no está el botón', f[5]);
  }
  function acceso() {
    const A = q('#view .cr-accesos'); if (!A) return;
    const ex = A.querySelector('.door[data-action=extra]'); if (!ex) return;
    ex.classList.add('an-oculto'); ex.setAttribute('aria-hidden', 'true'); ex.tabIndex = -1;
    if (A.querySelector('[data-an-acceso]')) return;
    const c = ex.cloneNode(true); c.removeAttribute('data-action'); c.removeAttribute('aria-hidden'); c.removeAttribute('tabindex'); c.classList.remove('an-oculto'); c.dataset.anAcceso = '1';
    c.querySelector('.dl').textContent = NUEVO.acceso; ex.after(c);
  }
  document.addEventListener('click', e => {
    const a = e.target.closest && e.target.closest('[data-an-acceso]'); if (a) { hoja(); return; }
    const f = e.target.closest && e.target.closest('#sheet .an-fila'); if (f) ir(f.dataset.an);
  });
  let pend = false; new MutationObserver(() => { if (pend) return; pend = true; requestAnimationFrame(() => { pend = false; acceso(); }); }).observe(document.body, { childList: true, subtree: true });
  acceso();
})();
