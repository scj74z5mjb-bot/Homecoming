// SOLO PARA PROBAR LA PRUEBA (no es el arreglo, no se entrega como app): una hoja K123 hecha a mano, encima de la base,
// para ver que k123-otro.cjs encuentra la hoja, marca, guarda y lee bien cuando la hoja sí existe, y para ver fallar cada comprobación
// con un error metido a propósito (MUTANTE=N).
// La escribió el mismo agente que escribió la prueba: su cuenta (uno) es la misma idea que pagoEsperado. Lo independiente es la referencia.
// Hace el punto 1, 2 y 3, y P1 en okShared y okFile (punto 5 y punto 9). No hace el resto del punto 5 (logros, aviso de las horas, Deshacer): a propósito.
// Los textos q54_t y q54_lead van al diccionario I18N, como en un arreglo de verdad, con un <script> dentro de <body> (como el diccionario de
// la app): así body.textContent trae el título aunque la hoja no esté, y se ve si la prueba se deja engañar por eso (revisión 2, punto 1).
// Uso: INIT=falso-k123.js node k123-otro.cjs (con BASE y lo demás). Con MUTANTE=N la prueba pone window.__falsoMut = N antes de este archivo,
// y con FORMA=rol o FORMA=dialogo pone window.__falsoForma:
//   (sin FORMA)  la hoja en #sheet (openSheet), cada fila un <label> con <input type=checkbox>
//   rol          la hoja en #sheet, cada fila un <div role="checkbox" aria-checked> (se marca con un toque, Espacio o Intro)
//   dialogo      la hoja es un <dialog> propio (showModal), fuera de #sheet, con <input type=checkbox>; tocar afuera, Escape y atrás = ninguna
// Los mutantes (la tabla con lo que hace fallar cada uno está en el LEEME):
//   1 el saldo baja dos veces (B − capital al guardar)          13 la proyección: el fin de este mes resta el capital otra vez (monthEnd)
//   2 el interés sale de B, no de S0                              14 la hoja sale con Armá tu plan ya cerrado
//   3 sin el tope de P2 (interest > total − ins)                  15 «las deudas al abrir» en una variable que se pierde al recargar
//   4 P3: el monto es dueMin(d) recortado a B                     16 «Guardar» de 52 px, sin albaricoque (la hoja de antes)
//   5 P15: el monto es d.min tal cual (sin ceil)                  17 un 2.º toque en «Guardar» guarda otra vez (era falso-doble.js)
//   6 el nombre sin esc()                                         18 P1: un pago antes malo pierde la marca y entra como pago normal
//   7 las casillas empiezan marcadas                              19 P1: acepta cualquier antes verdadero (true, "1", 2)
//   8 las filas en el orden al revés                              20 la hoja pregunta también por la que vence hoy (<=)
//   9 la deuda que ya estaba al abrir entra en la hoja            21 un pago regular de este mes no saca la deuda de la hoja
//  10 «Faltan de anotar» entra en la hoja                         22 cerrar la hoja guarda las marcadas
//  11 después de Guardar sale el aviso «Pago anotado…»            23 la fecha del pago es hoy, no el día de la deuda
//  12 la proyección: el inicio del mes no suma el capital del pago antes (principalOf = 0)
//  24 la frase q54_lead arriba del título                       26 un pago «extra» de este mes saca la deuda de la hoja
//  25 casillas y filas chicas (menos de 44 px)                    27 una deuda nueva en ₡0 entra en la hoja
//  28 el pago antes suma lo de más (₡76,000 en vez de ₡46,000)    32 «Guardar» con algo marcado no termina Armá tu plan
//  29 un dibujo (img) en la hoja                                  33 pregunta por todas las nuevas, sin mirar el día
//  30 la hoja más ancha que la pantalla                           34 «Guardar» arriba de las filas
//  31 los nombres cortados con «…»                                35 un campo de monto en cada fila
//  36 P1: rechaza todo pago antes, también los buenos              38 tocar afuera no cierra la hoja
//  37 el CSV no trae los pagos antes                               39 dos pagos por casilla marcada
//  40 la hoja se arma pero no se ve (visibility: hidden) y a los 400 ms se cierra sola como «ninguna»
//  41 la hoja no sale nunca: «Empezar mi plan» termina el plan sin preguntar (el título queda solo en el diccionario)
(() => {
  const M = +window.__falsoMut || 0, FORMA = window.__falsoForma || 'label';
  let dlg = null, dlgPila = false, volviendo = false, pendiente = null, finActual = null;   // FORMA=dialogo
  if (FORMA === 'dialogo') {
    // registrado al empezar la página, antes que el de la app: atrás con la hoja abierta la cierra (= ninguna) y no le llega a la app
    addEventListener('popstate', e => {
      if (volviendo) { volviendo = false; e.stopImmediatePropagation(); const m = pendiente; pendiente = null; if (finActual) finActual(m); return; }
      if (dlg) { e.stopImmediatePropagation(); dlgPila = false; cerrarDlg(null); }
    }, true);
  }
  // cerrar el <dialog>: marcadas = lo que se guarda (null: cerrar sin Guardar, que es «ninguna»; con el mutante 22, las marcadas)
  function cerrarDlg(marcadas) {
    if (!dlg) return; const d = dlg; dlg = null;
    const m = marcadas === null ? (M === 22 ? marcadasDe(d) : []) : marcadas;
    try { d.close(); } catch (e) {} d.remove();
    if (dlgPila) { dlgPila = false; pendiente = m; volviendo = true; history.back(); } else if (finActual) finActual(m);
  }
  function marcadasDe(root) { return [...root.querySelectorAll('[data-falso]')].filter(e => e.matches('input') ? e.checked : e.getAttribute('aria-checked') === 'true').map(e => e.getAttribute('data-falso')); }
  const go = () => {
    if (typeof wizFinish !== 'function' || typeof wizOpen !== 'function' || typeof S === 'undefined' || typeof okShared !== 'function' || typeof okFile !== 'function' || typeof I18N === 'undefined' || !document.body) return setTimeout(go, 30);
    if (window.__falso) return; window.__falso = 1;
    // los textos, al diccionario, con un <script> dentro de <body>
    const TXT = { es: { q54_t: '¿Ya pagaste alguna de estas este mes?', q54_lead: 'Tocaba pagarlas antes de hoy. Marcá las que ya pagaste y no te las vuelvo a pedir. El saldo que escribiste no cambia.' },
      en: { q54_t: 'Did you already pay any of these this month?', q54_lead: "They were due before today. Check the ones you already paid and I won't ask for them again. The balance you entered stays the same." } };
    const sc = document.createElement('script'); sc.id = 'falsoI18N';
    sc.textContent = `Object.assign(I18N.es, ${JSON.stringify(TXT.es)}); Object.assign(I18N.en, ${JSON.stringify(TXT.en)});`;
    document.body.appendChild(sc);
    if (FORMA === 'dialogo') { const st = document.createElement('style'); st.textContent = '#falsoDlg::backdrop{background:rgba(0,0,0,.45)}'; document.head.appendChild(st); }
    const oOpen = wizOpen, oFin = wizFinish; let ids0 = null, preg = false;
    window.wizOpen = function () { ids0 = S.debts.map(d => d.id); return oOpen.apply(this, arguments); };
    window.wizFinish = function () {
      if (preg) return;
      const dia = today().getDate(), ym = localISO().slice(0, 7);
      // las deudas que ya estaban al abrir: las de wiz.base (la app las guarda con el borrador); el mutante 15 usa una variable que se pierde al recargar
      const viejas = M === 9 ? [] : M === 15 ? (ids0 || []) : ((wiz.base && Array.isArray(wiz.base.debts) ? wiz.base.debts : S.debts).map(d => d.id));
      const pasado = d => M === 33 ? true : M === 20 ? dueThisMonth(d) <= dia : dueThisMonth(d) < dia;   // mutantes 33 y 20
      const sinPago = d => M === 21 || !S.payments.some(p => p.debt === d.id && (M === 26 || !p.extra) && String(p.date).startsWith(ym));
      let C = wiz.debts.filter(d => !viejas.includes(d.id) && (M === 10 || !isOnbDebt(d)) && (M === 27 || d.balance > 0.005) && pasado(d) && sinPago(d));
      if (M === 10) C = C.concat(S.debts.filter(d => isOnbDebt(d) && d.balance > 0.005 && pasado(d) && sinPago(d)));
      if (!C.length || M === 41) return oFin();                                 // mutante 41: nunca pregunta
      C.sort((a, b) => M === 8 ? dueThisMonth(b) - dueThisMonth(a) : dueThisMonth(a) - dueThisMonth(b));
      const L = { t: t('q54_t'), lead: t('q54_lead'), save: t('save') }, fecha = d => t('focus_body_late', { date: t('date_dm', { day: ordDay(dueThisMonth(d)), month: monthName(today().getMonth()) }) });
      const nom = d => { const n = M === 6 ? d.name : esc(d.name); return M === 31 ? `<b style="display:inline-block;max-width:90px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;vertical-align:bottom">${n}</b>` : `<b>${n}</b>`; };   // mutante 31
      const boton = M === 16 ? `<button class="btn wide" id="falsoSave">${L.save}</button>` : `<div class="btnrow"><button class="btn wide apricot" id="falsoSave">${L.save}</button></div>`;
      const arriba = M === 24 ? `<p>${L.lead}</p><h3>${L.t}</h3>` : `<h3 id="falsoT">${L.t}</h3><p>${L.lead}</p>`;                       // mutante 24
      const fila = M === 25 ? 'display:flex;gap:4px;align-items:center;font-size:11px;line-height:13px' : 'display:flex;gap:12px;align-items:center;min-height:48px;padding:6px 0';   // mutante 25
      const caja = M === 25 ? 'width:14px!important;height:14px!important;min-width:0!important;min-height:0!important;padding:0!important;margin:0' : 'width:24px;height:24px';   // la app les pone 52 px a los campos
      const campo = M === 35 ? '<input type="text" inputmode="decimal" placeholder="₡" style="width:90px">' : '';                                     // mutante 35
      const texto = d => `<span>${nom(d)}<br><small>${fecha(d)}</small></span>`;
      let filasH = FORMA === 'rol'
        ? C.map(d => `<div role="checkbox" aria-checked="${M === 7 ? 'true' : 'false'}" tabindex="0" data-falso="${d.id}" style="${fila};cursor:pointer"><span aria-hidden="true" class="falso-caja" style="flex:none;${caja};border:2px solid currentColor;border-radius:6px;box-sizing:border-box${M === 7 ? ';background:currentColor' : ''}"></span>${texto(d)}${campo}</div>`).join('')
        : C.map(d => `<label style="${fila}"><input type="checkbox" data-falso="${d.id}"${M === 7 ? ' checked' : ''} style="${caja}">${texto(d)}${campo}</label>`).join('');
      if (M === 30) filasH = `<div style="width:calc(100vw + 60px)">${filasH}</div>`;                                                           // mutante 30
      const dibujo = M === 29 ? '<img alt="" width="40" height="40" src="data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7">' : '';   // mutante 29
      const html = dibujo + arriba + (M === 34 ? boton + filasH : filasH + boton);                                                              // mutante 34
      preg = true; let hecho = false;
      if (M === 14) oFin();                                                   // mutante 14: Armá tu plan se cierra antes de que salga la hoja
      let root, ob = null;
      if (FORMA === 'dialogo') {
        root = document.createElement('dialog'); root.id = 'falsoDlg'; root.setAttribute('aria-labelledby', 'falsoT');
        root.style.cssText = 'margin:auto auto 0;width:100%;max-width:100%;max-height:90vh;box-sizing:border-box;border:0;padding:0;border-radius:20px 20px 0 0;background:var(--vd-sheet-solid,#fff);color:inherit;overflow:auto';
        // fuera de #sheet la app no le da 56 px a «Guardar» (le da 51.8): la primera corrida con esta forma falló justo eso en el caso 10
        root.innerHTML = `<div style="padding:20px 16px 24px">${html.replace('id="falsoSave">', 'id="falsoSave" style="min-height:56px">')}</div>`;
        document.body.appendChild(root); dlg = root; root.showModal();
        history.pushState({ falsoDlg: 1 }, ''); dlgPila = true;
        root.addEventListener('click', e => { if (e.target === root && M !== 38) cerrarDlg(null); });   // el fondo (::backdrop) es el mismo <dialog>
        root.addEventListener('cancel', e => { e.preventDefault(); if (M !== 38) cerrarDlg(null); });   // Escape
        root.addEventListener('close', () => { if (dlg === root) cerrarDlg(null); });                   // si el navegador lo cierra sin «cancel»
      } else {
        openSheet(html); root = document.getElementById('sheet');
      }
      if (M === 40) { root.style.visibility = 'hidden'; setTimeout(() => { if (FORMA === 'dialogo') cerrarDlg(null); else closeSheet(true); }, 400); }   // mutante 40
      if (FORMA === 'rol') {
        const cambia = e => { const x = e.closest && e.closest('[role=checkbox][data-falso]'); if (!x || !root.contains(x)) return; const v = x.getAttribute('aria-checked') !== 'true'; x.setAttribute('aria-checked', String(v)); x.querySelector('.falso-caja').style.background = v ? 'currentColor' : ''; };
        root.querySelectorAll('[role=checkbox][data-falso]').forEach(x => {
          x.addEventListener('click', e => { e.preventDefault(); cambia(x); });
          x.addEventListener('keydown', e => { if (e.key === ' ' || e.key === 'Enter') { e.preventDefault(); cambia(x); } });
        });
      }
      const marcadasYa = () => marcadasDe(root);
      const fin = marcadas => {
        if (hecho) { if (M === 17 && marcadas.length) { S.payments.push(...hacer(marcadas)); save(); render(); } return; }   // mutante 17: guarda otra vez
        hecho = true; preg = false; if (ob) ob.disconnect(); finActual = null;
        const pagos = hacer(marcadas);
        if (M !== 14 && !(M === 32 && marcadas.length)) oFin();                // mutante 32: con algo marcado, Armá tu plan no termina
        if (pagos.length) {
          S.payments.push(...pagos);
          if (M === 1) pagos.forEach(p => { const d = S.debts.find(x => x.id === p.debt); if (d) d.balance = cents(d.balance - principalOf(p)); });   // mutante 1
          save(); render();
          if (M === 11) toast(t('pay_toast', { hours: '1' }));                // mutante 11
        }
      };
      finActual = fin;
      const hacer = marcadas => C.filter(d => marcadas.includes(d.id)).flatMap(d => M === 39 ? [uno(d), uno(d)] : [uno(d)]);   // mutante 39
      const uno = d => {
          const cu = debtType(d) === 'cuotas', lo = debtType(d) === 'loan';
          let total = cu ? cents(d.min) : Math.ceil(cents(d.min) - 0.005);
          if (!cu && M === 4) total = dueMin(d);                              // mutante 4
          if (!cu && M === 5) total = cents(d.min);                           // mutante 5
          if (!cu && M === 28) total = cents(total + (+wiz.more || 0));       // mutante 28
          const ins = lo ? (+d.ins || 0) : 0;
          let interest = 0;
          if (!cu) {
            const S0 = M === 2 ? d.balance : (d.balance + total - ins) / (1 + (+d.apr || 0) / 1200);   // mutante 2
            interest = estInterest(S0, d.apr, S.cur); const disp = cents(total - ins);
            if (M !== 3) { if (!(disp > 0.005)) interest = 0; else if (interest >= disp) interest = disp; }   // mutante 3: sin el tope
          }
          const date = M === 23 ? localISO() : ym + '-' + String(dueThisMonth(d)).padStart(2, '0');   // mutante 23
          return { id: uid(), debt: d.id, date, total, interest, ins, antes: 1 };
        };
      if (M === 38 && FORMA !== 'dialogo') { const tapa = e => { if (preg && e.target.closest && e.target.closest('#shade,[data-action=close]') && !e.target.closest('#sheet')) { e.stopImmediatePropagation(); e.preventDefault(); } };   // mutante 38
        for (const ev of ['pointerdown', 'mousedown', 'click', 'touchstart', 'touchend']) document.addEventListener(ev, tapa, true); }
      if (FORMA !== 'dialogo') {
        ob = new MutationObserver(() => { if (!root.classList.contains('open')) setTimeout(() => fin(M === 22 ? marcadasYa() : []), 0); });   // mutante 22
        ob.observe(root, { attributes: true, attributeFilter: ['class'] });
      }
      document.getElementById('falsoSave').addEventListener('click', () => {
        const m = marcadasYa();
        if (FORMA === 'dialogo') { cerrarDlg(m); return; }
        ob.disconnect(); closeSheet(true); fin(m);
      });
    };
    // P1 (6v8.54 punto 9): un pago antes que llega en un respaldo o un archivo se acepta si antes es el número 1, no es extra ni pre, su fecha es
    // AAAA-MM-DD anterior a hoy y su mes no es anterior al del inicio (S.startAt; sin ella, el del pago más viejo; sin pagos, el de hoy). Si no, el paquete entero se rechaza.
    const mesDe = s => String(s).slice(0, 7), FECHA = /^\d{4}-\d{2}-\d{2}$/;
    const p1 = o => {
      if (!o || typeof o !== 'object') return true;
      const pays = Array.isArray(o.payments) ? o.payments : [], hoy = localISO();
      let ini;
      if (typeof o.startAt === 'string' && FECHA.test(o.startAt) && o.startAt <= hoy) ini = mesDe(o.startAt);
      else { const f = pays.map(p => p && p.date).filter(x => typeof x === 'string' && FECHA.test(x)).sort()[0]; ini = f ? mesDe(f) : mesDe(hoy); }
      for (const p of pays.slice()) {
        if (!p || typeof p !== 'object' || !('antes' in p)) continue;
        if (M === 36) return false;                                          // mutante 36
        const okA = M === 19 ? !!p.antes : p.antes === 1;
        const ok = okA && !p.extra && !p.pre && typeof p.date === 'string' && FECHA.test(p.date) && mesDe(p.date) >= ini && p.date < hoy;
        if (!ok) { if (M === 18) { delete p.antes; continue; } return false; }   // mutante 18: le quita la marca y lo deja pasar
      }
      return true;
    };
    const oSh = okShared, oFi = okFile;
    window.okShared = function (o) { if (!p1(o)) return false; return oSh.apply(this, arguments); };
    window.okFile = function (o) { if (!p1(o)) return false; return oFi.apply(this, arguments); };
    if (M === 37) { const oc = csv; window.csv = function () { const P = S.payments; S.payments = P.filter(p => p.antes !== 1); try { return oc.apply(this, arguments); } finally { S.payments = P; } }; }   // mutante 37
    if (M === 12) { const o = principalOf; window.principalOf = p => (p && p.antes === 1 ? 0 : o(p)); }   // mutante 12
    if (M === 13) { const me = monthEnd; window.monthEnd = function (ds, ...r) { const F = me(ds, ...r); if (F && Array.isArray(F.bal)) F.bal = F.bal.map((b, i) => { const c = S.payments.filter(p => ds[i] && p.debt === ds[i].id && p.antes === 1).reduce((a, p) => a + principalOf(p), 0); return c ? Math.max(0, cents(b - c)) : b; }); return F; }; }   // mutante 13
  };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', go); else go();
})();
