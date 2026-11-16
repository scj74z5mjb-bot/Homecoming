/* Dos avisos en Deudas › «Tu plan» (spec 6v8.24; Wil, por la directora, 16 nov 08:06Z, «si me parece»; huecos 2 y 3 de la revisión de Kimi).
   TEXTOS PROVISIONALES (claves prov_*, data-provisional="1"): Diseño escribe los finales y Wil los aprueba; no van a la beta sin ese sí.
   Sin matemática nueva: solo lee plan(), monthCost(), mins() y los datos de cada deuda. Ninguna cifra cambia.
    · prov_poliza: un préstamo con saldo y la póliza mayor que su cuota, cuando el plan no termina (no llega a cubrir intereses y pólizas, o plan().ok falso).
      Armá tu plan y la hoja de la deuda recortan la póliza a la cuota; este dato llega de un archivo, de otro teléfono o de datos viejos.
    · prov_tope: el pago cubre mínimos, intereses y pólizas y aun así plan().ok es falso: el tope de 1200 meses del motor.
   window.__v8AvisosPlan = false la apaga (solo pruebas). */
(function(){
  if (typeof vDebts !== 'function') return;
  Object.assign(I18N.es, { prov_poliza:'La póliza de {name} ({ins}) es más que su cuota ({min}). Revisá esos dos datos.',
    prov_tope:'Con este pago, tu plan tarda más de 100 años. Si pagás más, termina antes.' });
  Object.assign(I18N.en, { prov_poliza:'The insurance on {name} ({ins}) is more than its installment ({min}). Check those two amounts.',
    prov_tope:'With this payment, your plan takes more than 100 years. If you pay more, it ends sooner.' });
  const linea = (k, txt) => { const p = document.createElement('p'); p.className = 'body plan-prov'; p.dataset.prov = k; p.dataset.provisional = '1'; p.innerHTML = txt; return p; };
  function avisos(){
    if (window.__v8AvisosPlan === false) return;
    const h = document.querySelector('#view #planHead'); if (!h || h.dataset.provHecho) return; h.dataset.provHecho = '1';
    const live = S.debts.filter(d => d.balance > .005); if (!live.length) return;
    const ok = plan().ok, mi = monthCost(), cubre = S.budget > mi;
    if (!ok || !cubre) live.filter(d => debtType(d) === 'loan' && (d.ins || 0) > (d.min || 0))
      .forEach(d => h.appendChild(linea('poliza', t('prov_poliza', { name: esc(d.name), ins: money(d.ins), min: money(d.min) }))));
    if (!ok && cubre && S.budget >= mins()) h.appendChild(linea('tope', t('prov_tope')));
  }
  (window.__v8runs = window.__v8runs || []).push(avisos);   // 06-render-al-momento.js lo corre al terminar render()
  avisos();
})();
