/* spec 6v8.25 (K108; Wil, por la directora 16 nov 14:05Z, «Si dele»): Armá tu plan y la hoja de la deuda avisan cuando bajan la póliza a la cuota.
   TEXTO PROVISIONAL (clave prov_recorte, data-provisional="1"): Diseño escribe el final y Wil lo aprueba; no va a la beta sin ese sí.
   Sin matemática nueva: el recorte ya existe (wizRead: d.ins=Math.min(d.ins,d.min); debtSave: Math.min(o.min, …)) y no cambia. El aviso lee los
   campos con las mismas funciones que guardan (numK en Armá tu plan, num en la hoja) y dice el número que se va a guardar.
   Sale debajo del campo de pólizas de un préstamo cuando póliza > cuota > 0; se va sola al corregir. window.__v8AvisoRecorte = false la apaga (solo pruebas). */
(function(){
  if (typeof num !== 'function' || typeof money !== 'function') return;
  try {
    Object.assign(I18N.es, { prov_recorte: 'Las pólizas no pueden ser más que la cuota. Al guardar quedan en {min}.' });
    Object.assign(I18N.en, { prov_recorte: "Insurance can't be more than the installment. When you save, it stays at {min}." });
  } catch (e) {}
  const PARES = [   // [póliza, cuota, cómo lee el número lo que guarda]
    ['wIns', 'wMin', id => (typeof numK === 'function' ? numK(id) : num(id))],
    ['dIns', 'dMin', id => num(id)] ];
  function uno(insId, minId, leer){
    const i = document.getElementById(insId), m = document.getElementById(minId);
    const id = 'v8Rec_' + insId; let p = document.getElementById(id);
    if (!i || !m) { if (p) p.remove(); return; }
    const visible = !!(i.offsetParent || i.getClientRects().length);
    const ins = visible ? leer(insId) : 0, min = visible ? leer(minId) : 0;
    const on = window.__v8AvisoRecorte !== false && visible && min > 0 && ins > min;
    if (!on) { if (p) p.remove(); const db = (i.getAttribute('aria-describedby') || '').split(/\s+/).filter(x => x && x !== id); if (db.length) i.setAttribute('aria-describedby', db.join(' ')); else i.removeAttribute('aria-describedby'); return; }
    if (!p) { p = document.createElement('p'); p.id = id; p.className = 'hint v8-recorte'; p.dataset.prov = 'recorte'; p.dataset.provisional = '1'; p.setAttribute('aria-live', 'polite'); }
    if (p.previousElementSibling !== i) i.after(p);
    const txt = t('prov_recorte', { min: money(min) }); if (p.textContent !== txt) p.textContent = txt;
    const db = (i.getAttribute('aria-describedby') || '').split(/\s+/).filter(Boolean); if (!db.includes(id)) { db.push(id); i.setAttribute('aria-describedby', db.join(' ')); }
  }
  let cola = false;
  function todos(){ cola = false; PARES.forEach(([a, b, f]) => { try { uno(a, b, f); } catch (e) {} }); }
  const luego = () => { if (!cola) { cola = true; setTimeout(todos, 0); } };
  // escribir, elegir el tipo (tarjeta, préstamo, cuotas) y abrir el formulario
  document.addEventListener('input', luego, true); document.addEventListener('change', luego, true); document.addEventListener('click', luego, true);
  // wizFill pone los datos guardados sin eventos (editar en Armá tu plan): se mira después
  if (typeof wizFill === 'function') { const wf = wizFill; wizFill = function(){ const r = wf.apply(this, arguments); todos(); return r; }; }
  const mirar = () => { new MutationObserver(m => { if (m.some(x => x.addedNodes.length)) luego(); }).observe(document.body, { childList: true, subtree: true }); todos(); };
  (window.__v8runs = window.__v8runs || []).push(todos);   // 06-render-al-momento.js lo corre al terminar render()
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', mirar); else mirar();
})();
