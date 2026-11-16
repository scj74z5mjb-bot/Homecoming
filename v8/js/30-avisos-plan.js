/* Dos avisos en Deudas › «Tu plan» (spec 6v8.24; Wil, por la directora, 16 nov 08:06Z, «si me parece»; huecos 2 y 3 de la revisión de Kimi).
   Textos de Wil (tarjetas del 16 nov: aviso 1 «Con el porqué» 20:44:23Z, aviso 2 «Según el caso» 20:44:20Z; los pasó Diseño). El español es final.
   El inglés también es final (Wil 16 nov 21:31:36Z, «Sí, con installment»): ninguna línea lleva data-provisional.
   Sin matemática nueva: solo lee plan(), monthCost(), mins() y los datos de cada deuda. Ninguna cifra cambia.
    · plan_poliza: un préstamo con saldo y la póliza mayor que su cuota, cuando el plan no termina (no llega a cubrir intereses y pólizas, o plan().ok falso).
      Armá tu plan y la hoja de la deuda no lo dejan guardar (6v8.25, 6bu.16); este dato llega de un archivo, de otro teléfono o de datos viejos.
    · plan_tope / plan_tope_min: el pago cubre mínimos, intereses y pólizas y aun así plan().ok es falso: el tope de 1200 meses del motor.
      Sin lo de más la frase de arriba es plan_budget_min (vDebts: pago − mínimos === 0 y no solo compras a cuotas), que ya dice «Si algún mes podés
      pagar más, vas a terminar antes.»: entonces va plan_tope_min, sin repetirlo. Con solo compras a cuotas también va plan_tope_min (Wil 16 nov
      21:31:54Z, «Sí, siempre la corta»): lo de más nunca va a una compra a cuotas (6l S 8 / P2 b), así que «Si pagás más, termina antes.» sería falso.
      Dos frases enteras en el diccionario, ninguna armada por pedazos.
   window.__v8AvisosPlan = false la apaga (solo pruebas). */
(function(){
  if (typeof vDebts !== 'function') return;
  Object.assign(I18N.es, { plan_poliza:'En {name}, la póliza ({ins}) es más que la cuota ({min}). La póliza viene dentro de la cuota. Revisá esos dos datos.',
    plan_tope:'Con este pago, tu plan tarda más de 100 años. Si pagás más, termina antes.',
    plan_tope_min:'Con este pago, tu plan tarda más de 100 años.' });
  // INGLÉS: aprobado por Wil (16 nov 21:31:36Z)
  Object.assign(I18N.en, { plan_poliza:'On {name}, the insurance ({ins}) is more than the installment ({min}). Insurance is included in the installment. Check those two amounts.',
    plan_tope:'With this payment, your plan takes more than 100 years. If you pay more, it ends sooner.',
    plan_tope_min:'With this payment, your plan takes more than 100 years.' });
  const linea = (k, txt) => { const p = document.createElement('p'); p.className = 'body plan-prov'; p.dataset.prov = k; p.innerHTML = txt; return p; };
  function avisos(){
    if (window.__v8AvisosPlan === false) return;
    const h = document.querySelector('#view #planHead'); if (!h || h.dataset.provHecho) return; h.dataset.provHecho = '1';
    const live = S.debts.filter(d => d.balance > .005); if (!live.length) return;
    const ok = plan().ok, mi = monthCost(), cubre = S.budget > mi;
    if (!ok || !cubre) live.filter(d => debtType(d) === 'loan' && (d.ins || 0) > (d.min || 0))
      .forEach(d => h.appendChild(linea('poliza', t('plan_poliza', { name: esc(d.name), ins: money(d.ins), min: money(d.min) }))));
    if (!ok && cubre && S.budget >= mins()) {
      // la misma cuenta que vDebts usa para elegir plan_budget_min (la frase de arriba)
      const cuoSolo = S.debts.some(d => d.balance > .005) && S.debts.every(d => d.balance <= .005 || d.type === 'cuotas');
      h.appendChild(linea('tope', t(S.budget - mins() === 0 || cuoSolo ? 'plan_tope_min' : 'plan_tope')));
    }
  }
  (window.__v8runs = window.__v8runs || []).push(avisos);   // 06-render-al-momento.js lo corre al terminar render()
  avisos();
})();
