/* spec 6v8.74 (P200 punto 3; Wil 24 nov 17:10:20Z, «Como en Armá tu plan», decisión cmsg_0133ZathTTJuAGqCPyYETvPG8Kcv7wMuqpifaynHSErhhF del hilo de Diseño;
   página https://claude.ai/artifact/4155XCaLXChxGjX8w13F9E, maqueta en /mnt/project-files/diseno/v8-piloto/semana-16nov/nombres/):
   la hoja de una deuda (shDebt: «Nueva deuda» y «Cambiar») usa los nombres de Armá tu plan, paso 1: wz_bal_l, wz_rate_l, wz_min_card_l y wz_min_loan_l
   en lugar de f_balance, f_apr, f_min_card y f_min_loan; y «Tipo» va antes de «Nombre», como en Armá tu plan. Sin texto nuevo.
   No toca «Sus datos» (dv_*), f_min_onb (la deuda de la bienvenida), la compra a cuotas (wz_cuo_*) ni el día de pago.
   window.__v8RotulosDeuda = false la apaga. */
(function () {
  if (window.__v8RotulosDeuda === false || typeof shDebt !== 'function' || typeof t !== 'function') return;
  const PAR = { f_balance: 'wz_bal_l', f_apr: 'wz_rate_l', f_min_card: 'wz_min_card_l', f_min_loan: 'wz_min_loan_l' };
  // el texto propio del rótulo (sin tocar lo que otra capa le cuelgue adentro, como la moneda para el lector)
  function poner(lab, txt) { if (!lab) return; const tn = [...lab.childNodes].find(n => n.nodeType === 3 && n.nodeValue.trim()); if (tn) tn.nodeValue = txt; else lab.prepend(txt); }
  function texto(lab) { const tn = lab && [...lab.childNodes].find(n => n.nodeType === 3 && n.nodeValue.trim()); return tn ? tn.nodeValue.trim() : (lab ? lab.textContent.trim() : ''); }
  function ajustar() {
    const sh = document.getElementById('sheet'); if (!sh || !document.getElementById('dName')) return;
    [['dBal'], ['dApr'], ['dMin']].forEach(([id]) => { const lab = id === 'dMin' ? document.getElementById('dMinL') : sh.querySelector(`label[for="${id}"]`); if (!lab) return;
      const k = Object.keys(PAR).find(k => texto(lab) === t(k)); if (k) poner(lab, t(PAR[k])); });
    // «Tipo» antes de «Nombre»
    const nom = document.getElementById('dName').closest('div'), tip = document.getElementById('dType') && document.getElementById('dType').parentElement;
    if (nom && tip && nom.parentElement === tip.parentElement && nom.nextElementSibling === tip) nom.before(tip);
  }
  const orig = shDebt;
  shDebt = function () { const r = orig.apply(this, arguments); try { ajustar(); } catch (e) {} return r; };
  // al tocar otro tipo la app vuelve a poner f_min_card o f_min_loan: se cambia otra vez (este oyente va después del de la app)
  document.addEventListener('click', e => { if (e.target.closest && e.target.closest('#sheet [data-action=dtype]')) try { ajustar(); } catch (er) {} });
})();
