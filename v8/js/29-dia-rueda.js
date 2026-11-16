/* spec 6v8.23 (Wil, tarjeta G «Sí, en los cuatro lugares», 14 nov 16:37:28Z): el día del mes (día de pago y día de cobro de
   cada deuda) es una lista del 1 al 31; en el iPhone, al tocarla, sale la rueda del sistema. Cuatro lugares: la bienvenida
   (#onbDay), Ajustes (#sPay), la hoja de una deuda (#dDue) y Armá tu plan (#wDue). Se cambia el <input> por un <select>
   con el mismo id, nombre y atributos data-*: lo que lee la app (value, num(), edited()) no cambia.
   En las deudas la lista empieza con una fila vacía (sin día). En la bienvenida, mientras no hay día, también, como el campo
   vacío de antes (si no, se guardaría un 1 sin que la persona lo eligiera). En Ajustes siempre hay un día.
   Sin texto nuevo; ninguna cifra cambia. window.__v8Rueda = false lo apaga (MUTANTE de la prueba). */
(function () {
  window.__v8Rueda = true;
  const LUGARES = { onbDay: false, sPay: false, dDue: true, wDue: true };   // true: siempre con la fila vacía
  const FUERA = new Set(['type', 'inputmode', 'value', 'autocomplete', 'enterkeyhint', 'maxlength', 'placeholder', 'pattern']);
  function rueda(id, vacio) {
    const i = document.getElementById(id); if (!i || i.tagName !== 'INPUT') return;
    let v = String(i.value || '').trim(); if (!/^\d{1,2}$/.test(v) || +v < 1 || +v > 31) v = '';
    const s = document.createElement('select');
    for (const a of [...i.attributes]) if (!FUERA.has(a.name)) s.setAttribute(a.name, a.value);
    s.classList.add('v8-rueda');
    let html = (vacio || v === '') ? '<option value=""></option>' : '';
    for (let d = 1; d <= 31; d++) html += `<option value="${d}"${String(d) === v ? ' selected' : ''}>${d}</option>`;
    s.innerHTML = html;
    const foco = document.activeElement === i;
    i.replaceWith(s); if (foco) s.focus({ preventScroll: true });
    // openSheet guarda el campo y le da el foco a los 300 ms («Cambiar» al campo exacto): el campo viejo se lo pasa a la lista
    i.focus = o => s.focus(o); i.scrollIntoView = o => s.scrollIntoView(o);
  }
  function todas() { if (!window.__v8Rueda) return; for (const id in LUGARES) rueda(id, LUGARES[id]); }
  window.__v8RuedaPoner = todas;
  /* keepView (cambiar el tema, el tema automático) guarda solo los <input> de #view: sin esto, el día elegido en la
     bienvenida o en Armá tu plan se perdía al redibujar. shTyped («¿Salir sin guardar?») mira solo input y textarea. */
  if (typeof keepView === 'function') {
    const kv = keepView;
    keepView = function (go) {
      const sel = {}; document.querySelectorAll('#view select.v8-rueda[id]').forEach(x => { sel[x.id] = x.value; });
      return kv.call(this, function () { const r = go.apply(this, arguments); todas(); for (const id in sel) { const el = document.getElementById(id); if (el && el.tagName === 'SELECT' && window.__v8Rueda) el.value = sel[id]; } return r; });
    };
  }
  if (typeof shTyped === 'function') {
    const st = shTyped;
    shTyped = function () {
      const o = st.apply(this, arguments); if (!window.__v8Rueda) return o;
      const b = document.getElementById('sheetBody');
      if (b) b.querySelectorAll('select.v8-rueda[id]').forEach(x => { const d = [...x.options].find(z => z.defaultSelected); const dv = d ? d.value : (x.options[0] ? x.options[0].value : ''); if (x.value !== dv) o[x.id] = [dv, x.value]; });
      return o;
    };
  }
  const mirar = () => { new MutationObserver(todas).observe(document.body, { childList: true, subtree: true }); todas(); };
  (window.__v8runs = window.__v8runs || []).push(todas);   // 06-render-al-momento.js lo corre al terminar render()
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', mirar); else mirar();
})();
