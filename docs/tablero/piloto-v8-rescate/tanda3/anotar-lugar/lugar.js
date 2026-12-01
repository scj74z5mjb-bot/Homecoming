/* Homecoming v8 · maqueta «Dónde vive Anotar» (tanda 3, 13 nov). Se inyecta después de corredor.js, en lugar de base-anotar.js.
   No cambia ninguna función de la app. Dos versiones (html[data-lugar]):
     barra     = «Anotar en la barra»: un botón «Anotar» en el centro de la barra de pestañas (Hoy, Deudas, Anotar, Tu plata, Progreso),
                 en las cuatro pestañas; abre la misma hoja «¿Qué querés anotar?» de tanda2/anotar. Salen de la vista (siguen en la página,
                 escondidos; la fila de la hoja los toca): el acceso redondo «Anotar un pago extra» de Hoy y «Anotar a mano» de Tu plata.
     barra-sin = «Anotar en la barra, sin repetidos»: lo mismo y además salen de la vista «Agregué» y «Usé» de Progreso.
   El botón de la barra NO es una pestaña: es un button sin data-action, nunca queda «on», no cambia de pantalla.
   Qué filas salen: se calcula con el estado de la app (no con la pantalla), porque la hoja se abre desde cualquier pestaña:
     pay = hay un pago pendiente este mes (monthPayments, lo mismo que dibuja «Ya pagué» en Hoy) · extra = S.debts.some(liveName) ·
     yearly = S.yearly.length · hand = bgState().card · ess = siempre · add y use = siempre.
   html[data-lugar-nombres=propuestos]: los nombres propuestos de las filas (dos textos NUEVOS: «Pagué un gasto del año», «Anotar un gasto»;
   «Agregué a mi ahorro» y «Usé mi ahorro» ya existen: sh_fund_add, sh_fund_use).
   html[data-lugar-hoy=fila]: en Hoy, «Ver los N pagos del mes» vuelve a ser una fila bajo la tarjeta (como «Corredor»), en vez de un círculo solo. */
(function(){
  const R = document.documentElement.dataset;
  const NUEVO = { es: { acceso: 'Anotar', titulo: '¿Qué querés anotar?', yearly: 'Pagué un gasto del año', hand: 'Anotar un gasto' },
                  en: { acceso: 'Log', titulo: 'What do you want to log?', yearly: 'I paid a yearly expense', hand: 'Log an expense' } };
  const N = () => NUEVO[S.lang === 'en' ? 'en' : 'es'];
  const prop = () => R.lugarNombres === 'propuestos';
  const q = s => document.querySelector(s);
  const esperar = (fn, ms) => new Promise(res => { const t0 = Date.now(); (function p(){ const x = fn(); if (x || Date.now() - t0 > (ms || 3000)) return res(x); setTimeout(p, 60); })(); });
  // el mismo dibujo del acceso aprobado («Anotar» de tanda2 = el de «Anotar un pago extra» de corredor.js)
  const DIBUJO = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="8.5"/><path d="M12 8v8M8 12h8"/></svg>';
  // [clave, rótulo, línea chica, ¿aplica?, pestaña donde vive el botón, selector del botón de hoy]
  const FILAS = () => {
    let next = null; try { next = monthPayments().filter(x => !x.paid)[0] || null; } catch (e) {}
    const card = (() => { try { return typeof bgState === 'function' && !!bgState().card; } catch (e) { return false; } })();
    const P = prop();
    return [
      ['pay', t('paid_btn'), next ? next.d.name : '', !!next, 'today', '#view .pila [data-action=pay]'],
      ['extra', t('extra_door'), '', (S.debts || []).some(d => liveName(d)), 'today', '#view [data-action=extra]'],
      ['yearly', P ? N().yearly : t('yv_paid_btn'), P ? '' : t('eb_yearly'), !!(S.yearly && S.yearly.length), 'savings', '#view [data-action=yr-list]'],
      ['hand', P ? N().hand : t('pf_hand'), '', card, 'savings', '#view [data-action=pf-hand]'],
      ['ess', S.essentials > 0 ? t('st_ess_t') : t('until_add_ess'), '', true, 'savings', '#view [data-action=ess]'],
      ['add', P ? t('sh_fund_add') : t('sav_add'), P ? '' : t('eb_fund'), true, 'progress', '#view [data-action=fund][data-k=add]'],
      ['use', P ? t('sh_fund_use') : t('sav_use'), P ? '' : t('eb_fund'), true, 'progress', '#view [data-action=fund][data-k=use]'],
    ];
  };
  window.__anotarFilas = () => FILAS().map(f => ({ k: f[0], rotulo: f[1], sub: f[2], aplica: f[3], tab: f[4], sel: f[5] }));
  function hoja() {
    const filas = FILAS().filter(f => f[3]).map(([k, r, s]) => { const b = document.createElement('button'); b.type = 'button'; b.className = 'an-fila'; b.dataset.an = k;
      const tx = document.createElement('span'); tx.className = 'an-txt'; const a = document.createElement('span'); a.className = 'an-t'; a.textContent = r; tx.appendChild(a);
      if (s) { const c = document.createElement('span'); c.className = 'an-s'; c.textContent = s; tx.appendChild(c); }
      const ch = document.createElement('span'); ch.className = 'an-chev'; ch.setAttribute('aria-hidden', 'true'); ch.textContent = '›';
      b.append(tx, ch); return b.outerHTML; }).join('');
    const h = document.createElement('h3'); h.textContent = N().titulo;
    openSheet(`${h.outerHTML}<div class="an-filas">${filas}</div>`, { k: 'anotar', f: hoja });
  }
  window.__anotarHoja = hoja;
  async function ir(k) {
    const f = FILAS().find(x => x[0] === k); if (!f) return;
    closeSheet(true); // esta hoja se va del todo antes de abrir la otra: nunca queda una encima de otra
    await new Promise(r => setTimeout(r, 260));
    if (f[4] !== tab) { const n = q(`nav [data-action=tab][data-tab=${f[4]}]`); if (n) n.click(); }
    const b = await esperar(() => tab === f[4] && q(f[5]));
    if (b) b.click(); else console.warn('anotar: no está el botón', f[5]);
  }
  const ocultar = el => { if (!el || el.classList.contains('lg-oculto')) return; el.classList.add('lg-oculto'); el.setAttribute('aria-hidden', 'true'); if ('tabIndex' in el) el.tabIndex = -1; };
  function barra() {
    const nav = q('#nav'); if (!nav) return;
    let b = nav.querySelector('[data-lg-anotar]');
    if (!b) { b = document.createElement('button'); b.type = 'button'; b.className = 'tab lg-anotar'; b.dataset.lgAnotar = '1';
      b.innerHTML = `<span class="lg-circ" aria-hidden="true">${DIBUJO}</span><span class="lg-dl"></span>`; }
    const d = nav.querySelector('[data-tab=debts]');
    if (d && d.nextElementSibling !== b) d.after(b);
    const dl = b.querySelector('.lg-dl'); if (dl.textContent !== N().acceso) dl.textContent = N().acceso;
  }
  function pantalla() {
    if (!R.lugar) return;
    barra();
    // Hoy: sale el acceso redondo «Anotar un pago extra» (escondido, la fila lo toca)
    ocultar(q('#view [data-action=extra]'));
    const A = q('#view .cr-accesos');
    if (A) {
      if (R.lugarHoy === 'fila') { // «Ver los N pagos del mes ›» vuelve bajo la tarjeta, como en «Corredor»
        const m = A.querySelector('.door[data-action=month]'), pila = q('#view .pila');
        if (m && pila) { m.classList.add('lg-fila'); pila.appendChild(m); }
      }
      A.classList.toggle('lg-uno', A.querySelectorAll('.door:not(.lg-oculto)').length === 1);
      if (!A.querySelector('.door:not(.lg-oculto)')) A.classList.add('lg-vacio');
    }
    // Tu plata: sale «Anotar a mano»
    ocultar(q('#view [data-action=pf-hand]'));
    // Progreso (solo «sin repetidos»): salen «Agregué» y «Usé»; su fila de botones también
    if (R.lugar === 'barra-sin') { const fb = q('#view #fundBtns'); if (fb) { ocultar(fb); fb.querySelectorAll('button').forEach(ocultar); } }
  }
  document.addEventListener('click', e => {
    const a = e.target.closest && e.target.closest('[data-lg-anotar]'); if (a) { hoja(); return; }
    const f = e.target.closest && e.target.closest('#sheet .an-fila'); if (f) ir(f.dataset.an);
  });
  let pend = false; new MutationObserver(() => { if (pend) return; pend = true; requestAnimationFrame(() => { pend = false; pantalla(); }); }).observe(document.body, { childList: true, subtree: true });
  pantalla();
})();
