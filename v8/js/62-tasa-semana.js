/* spec 6v8.33 reglas 2 y 3 (PASE fila 43; Wil 17 nov 05:44:55Z y 06:22:25Z; botón votado en la tarjeta de 06:22:23Z): la tarea «Revisá una tasa»
   se puede quitar y vuelve cada semana. Debajo de la tarea va el mismo botón pequeño que «No tengo» de «Gastos del año» (.step-no), con
   st_rate_no («Recordame la otra semana»). Al tocarlo la tarea sale y vuelve el lunes siguiente (el día del teléfono); se puede quitar otra vez,
   sin tope. Vuelve antes si otra deuda pasa a «No la sé» (una que no estaba ese día): un solo recordatorio para todas. Deja de salir cuando se
   guarda la tasa real (la base ya lo hace). No vuelve la tarjeta de 6v8.28, solo la tarea. La marca: S.tasaSemana = { d: AAAA-MM-DD, ids: [...] }.
   window.__v8TasaSemana = false la apaga (pruebas: pruebas/v8/tasasemana.cjs con MUTANTE=1). */
(function () {
  if (typeof stepsList !== 'function' || typeof render !== 'function' || typeof localISO !== 'function' || typeof save !== 'function') return;
  const NUEVAS = { es: { st_rate_no: 'Recordame la otra semana' }, en: { st_rate_no: 'Remind me next week' } };
  try { Object.assign(I18N.es, NUEVAS.es); Object.assign(I18N.en, NUEVAS.en); } catch (e) {}
  const on = () => window.__v8TasaSemana !== false;
  const sinTasa = () => S.debts.filter(d => d.aprUnknown && d.balance > .005).map(d => String(d.id));
  // la marca, leída con cuidado (un dato roto cuenta como «no hay»)
  const M = () => { const m = S.tasaSemana; if (!m || typeof m !== 'object' || Array.isArray(m) || typeof m.d !== 'string' || !/^\d{4}-\d{2}-\d{2}$/.test(m.d)) return null;
    return { d: m.d, ids: Array.isArray(m.ids) ? m.ids.map(String) : [] }; };
  // el lunes siguiente a un día (AAAA-MM-DD): la semana empieza el lunes (Wil, 06:22:25Z)
  const lunes = iso => { const [y, m, d] = iso.split('-').map(Number), f = new Date(y, m - 1, d, 12), dow = (f.getDay() + 6) % 7;
    f.setDate(f.getDate() + (7 - dow)); const p = n => String(n).padStart(2, '0'); return f.getFullYear() + '-' + p(f.getMonth() + 1) + '-' + p(f.getDate()); };
  const quitada = () => { const m = M(); if (!m) return false;
    const vuelve = window.__v8TasaSemanaMal === 'dia' ? (() => { const [y, mm, d] = m.d.split('-').map(Number), f = new Date(y, mm - 1, d + 1, 12), p = n => String(n).padStart(2, '0'); return f.getFullYear() + '-' + p(f.getMonth() + 1) + '-' + p(f.getDate()); })() : lunes(m.d);
    if (localISO() >= vuelve) return false;                                                          // ya es el lunes siguiente (o después)
    if (window.__v8TasaSemanaMal !== 'nueva' && sinTasa().some(id => !m.ids.includes(id))) return false;   // otra deuda pasó a «No la sé»
    return true; };

  const base = stepsList;
  stepsList = function () {
    const L = base.apply(this, arguments);
    if (!on() || !Array.isArray(L) || !quitada()) return L;
    const i = L.findIndex(x => x && x.k === 'rate'); if (i >= 0) L.splice(i, 1);
    return L;
  };
  // el botón, debajo de la tarea (la forma de «No tengo»: .step-no)
  function run() {
    if (!on()) return;
    const fila = document.querySelector('#view #stepsCard .step-row[data-step="rate"]');
    if (!fila || fila.querySelector('.step-no')) return;
    const b = document.createElement('button'); b.className = 'step-no'; b.dataset.action = 'tasa-semana'; b.textContent = t('st_rate_no');
    fila.appendChild(b);
  }
  (window.__v8runs = window.__v8runs || []).push(run);
  document.addEventListener('click', e => {
    const b = e.target.closest && e.target.closest('[data-action="tasa-semana"]'); if (!b || !on()) return;
    e.stopPropagation(); S.tasaSemana = { d: localISO(), ids: sinTasa() }; save();
    if (typeof transition === 'function') transition(() => render(true)); else render(true);
  }, true);
  window.__v8TasaSemanaInfo = { lunes, quitada, NUEVAS };
})();
