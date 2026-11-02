/* maqueta.js · una v7.90 de mentira, SOLO para probar la prueba (que arreglos.py PUEDE pasar). No es la v7.90 ni una propuesta de cómo hacerla.
   Se pone antes de que cargue la app (V790_INIT=maqueta.js) sobre la v7.89, y hace por fuera, con lo que se ve (eventos, campos, S, save, render),
   lo que 6ah pide. window.__SIN = 'b3,d1' (en un guion anterior) apaga esas piezas. La escribió quien escribe la prueba: si la prueba y la
   maqueta leen mal el spec de la misma forma, esto no lo ve (para eso está la revisión). */
(() => {
  const SIN = String(window.__SIN || '').split(',');
  const on = k => !SIN.includes(k);
  const INV = /[\s\u00ad\u034f\u115f\u1160\u17b4\u17b5\u180e\u200b-\u200f\u202a-\u202e\u2060-\u2064\u2066-\u206f\u3164\ufeff\uffa0]/g;
  const sheet = () => document.getElementById('sheet');
  const body = () => document.getElementById('sheetBody');
  const titulo = () => { const h = body() && body().querySelector('h3,h2'); return h ? h.textContent.trim() : ''; };
  const campos = root => root ? [...root.querySelectorAll('input[id],textarea[id]')] : [];

  // ---------------------------------------------------------- b1 y b2 · gestos que la hoja no ve
  let interno = false, varios = false, ultimoY = null, blanco = null;
  const puedeSubir = t => {
    for (let e = t; e && e !== sheet() && e !== document.body; e = e.parentElement) {
      const q = getComputedStyle(e);
      if (/(auto|scroll)/.test(q.overflowY) && e.scrollHeight > e.clientHeight + 1 && e.scrollTop > 0) return true;
    }
    return false;
  };
  const tapar = e => { e.stopPropagation(); };
  window.addEventListener('touchstart', e => {
    const s = sheet(); if (!s || !s.contains(e.target)) return;
    if (on('b2') && e.touches.length >= 2) {
      if (!varios && !interno && blanco) {   // ya había un dedo arrastrando: la hoja recibe un «soltar» donde iba ese dedo
        try { blanco.dispatchEvent(new TouchEvent('touchend', { bubbles: true, cancelable: true, touches: [], targetTouches: [], changedTouches: [] })); } catch (_) {}
      }
      varios = true; tapar(e); return;
    }
    if (e.touches.length === 1) { blanco = e.target; varios = false; interno = on('b1') && puedeSubir(e.target); if (interno) tapar(e); }
  }, { capture: true, passive: true });
  window.addEventListener('touchmove', e => { if (interno || varios) tapar(e); }, { capture: true, passive: true });
  ['touchend', 'touchcancel'].forEach(n => window.addEventListener(n, e => {
    if (interno || varios) { tapar(e); if (e.touches.length === 0) { interno = false; varios = false; blanco = null; } }
    else if (e.touches.length === 0) blanco = null;
  }, { capture: true, passive: true }));

  // ---------------------------------------------------------- b3 · al volver a una hoja, sus campos traen lo escrito
  const fotos = {};   // título y campos de la hoja → {id: valor}
  let antes = '';
  const clave = () => { const t = titulo(), ids = campos(body()).map(c => c.id).join(','); return ids ? t + '|' + ids : ''; };
  const fotoDe = () => { const k = clave(); if (!k) return; fotos[k] = {}; campos(body()).forEach(c => { fotos[k][c.id] = c.value; }); };
  document.addEventListener('click', e => { if (on('b3') && body() && body().contains(e.target)) fotoDe(); }, true);
  window.addEventListener('popstate', () => { if (on('b3')) fotoDe(); }, true);
  window.addEventListener('touchstart', () => { if (on('b3') && sheet() && sheet().classList.contains('open')) fotoDe(); }, { capture: true, passive: true });

  // ---------------------------------------------------------- b4 · al volver del color: mismo lugar y foco en el círculo
  let colorDe = null, lugar = 0, vioColor = false;
  document.addEventListener('click', e => {
    const c = e.target.closest && e.target.closest('[data-action=bg-color][data-g]');
    if (c && on('b4')) { colorDe = c.getAttribute('data-g'); lugar = sheet().scrollTop; vioColor = false; }
  }, true);

  const alCambiar = () => {
    const t = clave();
    if (on('b3') && t && t !== antes && fotos[t]) {
      const f = fotos[t];
      campos(body()).forEach(c => { if (f[c.id] != null && f[c.id] !== '' && c.value === '' && c.type !== 'hidden') c.value = f[c.id]; });
    }
    if (colorDe && document.querySelector('#sheetBody [data-action=bg-c-ok]')) vioColor = true;
    if (on('b4') && colorDe && vioColor && document.getElementById('bgA_casa') && !document.querySelector('#sheetBody [data-action=bg-c-ok]')) {
      const g = colorDe, y = lugar; colorDe = null; vioColor = false;
      const fijar = () => { const s = sheet(); if (!s) return; s.scrollTop = y; const b = document.querySelector(`#sheetBody [data-action=bg-color][data-g="${g}"]`); if (b) b.focus({ preventScroll: true }); s.scrollTop = y; };
      [0, 30, 120, 260, 310, 340, 400].forEach(ms => setTimeout(fijar, ms));
    }
    antes = t;
  };
  new MutationObserver(() => {
    const s = sheet();
    if (s && !s.classList.contains('open')) { for (const k in fotos) delete fotos[k]; antes = ''; return; }
    alCambiar();
  }).observe(document.documentElement || document, { childList: true, subtree: true, attributes: true, attributeFilter: ['class'] });

  // ---------------------------------------------------------- b5 · el tema del teléfono no borra lo escrito
  const guardarCampos = () => { const o = {}; ['view', 'sheetBody'].forEach(id => campos(document.getElementById(id)).forEach(c => { o[c.id] = c.value; })); return o; };
  const reponer = o => { for (const id in o) { const c = document.getElementById(id); if (c && c.value !== o[id] && c.value === '') c.value = o[id]; } };
  const envolver = fn => function (ev) { if (!on('b5')) return fn.apply(this, arguments); const o = guardarCampos(); const r = fn.apply(this, arguments); reponer(o); setTimeout(() => reponer(o), 0); setTimeout(() => reponer(o), 60); return r; };
  const MQL = window.MediaQueryList && MediaQueryList.prototype;
  if (MQL) {
    const ael = MQL.addEventListener, al = MQL.addListener;
    MQL.addEventListener = function (n, fn, o) { return ael.call(this, n, (/color-scheme/.test(this.media) && typeof fn === 'function') ? envolver(fn) : fn, o); };
    if (al) MQL.addListener = function (fn) { return al.call(this, /color-scheme/.test(this.media) && typeof fn === 'function' ? envolver(fn) : fn); };
  }

  // ---------------------------------------------------------- d1 y d2 · lo pegado en un campo de monto
  const NUM = /\d(?:[\d.,\s\u00a0\u2009\u202f]*\d)?/g;
  const leer = s => {
    let x = String(s).trim();
    const m = x.match(NUM); if (!m || m.length !== 1) return null;            // dos números: no adivina
    let n = m[0].replace(/[\s\u00a0\u2009\u202f]/g, '');
    n = n.replace(/[.,]+$/, '');
    const dec = n.match(/^(.*\d)[.,](\d{1,2})$/);
    let ent = dec ? dec[1] : n, cen = dec ? dec[2] : '';
    if (/[.,]/.test(ent)) { if (!/^\d{1,3}([.,]\d{3})+$/.test(ent)) return null; ent = ent.replace(/[.,]/g, ''); }
    return cen && +cen ? ent + '.' + cen : ent;
  };
  window.addEventListener('paste', e => {
    const c = e.target; if (!c || !c.matches || !c.matches('input[data-amt]')) return;
    if (!on('d1') && !on('d2')) return;
    const s = (e.clipboardData && e.clipboardData.getData('text/plain')) || '';
    const finPunto = /[.,]\s*$/.test(s), letras = /[^\d.,\s\u00a0\u2009\u202f]/.test(s.replace(/[₡¢]/g, '')) || /\d[\s\u00a0\u2009\u202f]+\d/.test(s.trim());
    if ((finPunto && !on('d1')) || (letras && !on('d2'))) return;
    const v = leer(s); if (v == null) return;
    e.preventDefault(); e.stopImmediatePropagation();
    c.value = ''; document.execCommand('insertText', false, v);
  }, true);

  // ---------------------------------------------------------- d3 · espacio fino en «Pegar lo del banco»
  document.addEventListener('click', e => {
    if (!on('d3')) return;
    if (e.target.closest && e.target.closest('[data-action=pf-paste-add]')) { const t = document.getElementById('pfTxt'); if (t) t.value = t.value.replace(/\u2009/g, ' '); }
  }, true);

  // ---------------------------------------------------------- d4 y d5 · después de restaurar un archivo; d5 al guardar nombres
  const arreglarS = () => {
    if (typeof S === 'undefined' || !S) return false;
    let cambio = false;
    if (on('d4') && S.pro && Array.isArray(S.pro.g)) {
      const vistos = new Set();
      S.pro.g.forEach((x, i) => { if (vistos.has(x.id)) { let n = 0, id; do { id = 'r' + Date.now().toString(36) + (n++) + i; } while (vistos.has(id)); x.id = id; cambio = true; } vistos.add(x.id); });
    }
    if (on('d5') && S.pro && Array.isArray(S.pro.grp)) S.pro.grp.forEach(g => { if (g && typeof g.n === 'string' && g.n && !g.n.replace(INV, '')) { g.n = ''; cambio = true; } });
    if (cambio) { try { save(true); render(true); } catch (_) {} }
    return cambio;
  };
  const tanda = () => [100, 300, 700, 1100, 1500, 2000, 3000].forEach(ms => setTimeout(arreglarS, ms));
  document.addEventListener('change', e => { if (e.target && e.target.id === 'restoreFile') tanda(); }, true);
  document.addEventListener('click', e => { if (e.target && e.target.id === 'confirmYes') tanda(); }, true);
  document.addEventListener('click', e => {
    if (!on('d5') || !e.target.closest) return;
    if (e.target.closest('[data-action=bg-save]')) campos(body()).filter(c => !c.hasAttribute('data-amt') && /^bgN_/.test(c.id)).forEach(c => { if (c.value && !c.value.replace(INV, '')) { c.value = ''; c.dispatchEvent(new Event('input', { bubbles: true })); c.dispatchEvent(new Event('change', { bubbles: true })); } });
    if (e.target.closest('[data-action=debt-save]')) { const d = document.getElementById('dName'); if (d && !d.value.replace(INV, '')) d.value = ''; }
  }, true);
})();
