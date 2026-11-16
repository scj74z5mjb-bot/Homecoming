/* spec 6v8.25 (16 nov; Wil 19:31:58Z, «A. No guardar y avisar»): trae a la v8 la regla 6bu.16 de la App (rama proto/v7116, 3b191c7a).
   En un préstamo, si la póliza que se va a guardar no es menor que la cuota (póliza ≥ cuota), no se guarda nada de esa deuda y sale ins_bad
   («La póliza tiene que ser menos que la cuota.», aprobado por Wil en 6bu.11) en la línea de error: #wErr en Armá tu plan (wizRead) y #dErr en la
   hoja de la deuda (debtSave). El foco va al campo de la póliza. Se quitan los dos recortes (wizRead: d.ins=Math.min(d.ins,d.min); debtSave:
   Math.min(o.min, …)). Reemplaza el aviso gris del recorte (K108, prov_recorte), que se fue.
   · Vale cuando la persona cambió la póliza o la cuota (o el tipo, en la hoja): bajar la cuota por debajo de la póliza guardada también avisa.
   · Póliza 0 o vacía: como siempre. En Armá tu plan los errores que ya existen salen primero; en la hoja de la deuda la capa revisa la póliza antes
     que la base, pero la base de la v8 solo tiene ahí errores de compras a cuotas, así que el resultado es el de la v7.116 (Revisión, 16 nov).
   · Lo guardado no se toca (6bu.10): guardar sin tocar la póliza ni la cuota deja la póliza que ya estaba, aunque sea ≥ cuota.
   · Sin cifra nueva: «Ya pagué» (pIns) y el motor no cambian.
   Inglés: «Insurance must be less than the installment.» (Wil 16 nov 21:31:36Z, «Sí, con installment»; 6bu.11 decía «payment»).
   Con la base unida a la v7.116 (que ya trae ins_bad) la capa no cambia cómo se guarda: solo deja ese inglés. window.__v8PolizaCuota = false la apaga (solo pruebas). */
(function () {
  if (typeof wizRead !== 'function' || typeof debtSave !== 'function' || typeof wizErr !== 'function' || typeof edited !== 'function' || typeof save !== 'function') return;
  const EN_INS = 'Insurance must be less than the installment.';
  try { if (I18N.es.ins_bad) { I18N.en.ins_bad = EN_INS; return; } } catch (e) { return; }
  Object.assign(I18N.es, { ins_bad: 'La póliza tiene que ser menos que la cuota.' });
  Object.assign(I18N.en, { ins_bad: EN_INS });
  const on = () => window.__v8PolizaCuota !== false;
  const el = id => document.getElementById(id);
  // como chg() de la v7.116: lo cambió la persona (un dato que wizFill puso con keepV y sigue igual no cuenta)
  const chg = id => { const e = el(id); return !!e && edited(id) && !(e.dataset.nt != null && e.value === e.dataset.nt); };
  const tipo = (sel, def) => (document.querySelector(sel + ' .on') || { dataset: { v: def } }).dataset.v;
  const foco = id => { const f = el(id); if (f && document.activeElement !== f) { try { f.focus(); } catch (e) {} } };

  // ---- Armá tu plan: sin recorte, y el error después de los que ya existen ----
  const leer = wizRead;
  wizRead = function () {
    const r = leer.apply(this, arguments);
    if (!on() || !r || !r.d || tipo('#wType', 'card') !== 'loan' || !el('wIns')) return r;
    r.d.ins = typeof numK === 'function' ? numK('wIns') : num('wIns');   // lo que dice el campo, sin bajarlo a la cuota
    if (!r.empty && !r.err && r.d.ins > 0 && r.d.ins >= r.d.min && (chg('wIns') || chg('wMin'))) r.err = t('ins_bad');
    return r;
  };
  const errW = wizErr;
  wizErr = function (m) { const r = errW.apply(this, arguments); if (on() && m === t('ins_bad')) foco('wIns'); return r; };

  // ---- la hoja de la deuda ----
  const guardarDeuda = debtSave;
  debtSave = function (id) {
    if (!on() || tipo('#dType', 'loan') !== 'loan') return guardarDeuda.apply(this, arguments);
    const o = id ? S.debts.find(z => z.id === id) : null;
    if (edited('dIns') || edited('dMin') || edited('dType')) {
      const i = o && !edited('dIns') ? (o.ins || 0) : num('dIns'), m = o && !edited('dMin') ? o.min : num('dMin');
      if (i > 0 && i >= m) {
        const e = el('dErr'); if (e) { e.textContent = t('ins_bad'); e.style.display = ''; e.scrollIntoView({ block: 'center' }); }
        foco('dIns'); return;
      }
    }
    // sin tocar la póliza: se queda la guardada (la base la bajaría a la cuota justo antes de guardar)
    if (!o || edited('dIns') || typeof o.ins !== 'number') return guardarDeuda.apply(this, arguments);
    const antes = o.ins, guardar = save;
    save = function () { if (S.debts.includes(o) && debtType(o) === 'loan') o.ins = antes; return guardar.apply(this, arguments); };
    try { return guardarDeuda.apply(this, arguments); } finally { save = guardar; }
  };
})();
