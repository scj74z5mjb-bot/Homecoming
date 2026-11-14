/* Líneas con «·» (hilo de diseño, 13 nov 04:35Z, regla b): cada parte va entera y el «·» queda pegado al final de la primera.
   «39% de lo que debés ·» / «tasa 18% al año»; «Bajó ₡117,864 ·» / «intereses ₡22,136». Así un monto no se separa de su palabra.
   Solo en <small> de solo texto (los que traen <strong> u otra marca no se tocan). El texto no cambia: «a · b» sigue siendo «a · b».
   Cada parte es inline-block con max-width 100%: si una parte sola no cabe en su columna, esa parte sí se parte (30-partes-enteras.css). */
(function(){
  const SEP = ' · ';
  function partir(){
    // data-pt guarda el texto como quedó: si la app lo cambia después (el monto que se escribe en «Ya pagué», #ypSum), se vuelve a partir
    document.querySelectorAll('#view small, #sheet small').forEach(s => {
      const tx = s.textContent;
      if (s.dataset.pt === tx) return;
      s.dataset.pt = tx;
      if (!tx.includes(SEP) || [...s.childNodes].some(n => n.nodeType !== 3)) return;
      const partes = tx.split(SEP);
      s.textContent = '';
      partes.forEach((p, i) => {
        const e = document.createElement('span'); e.className = 'pt';
        e.textContent = p + (i < partes.length - 1 ? '\u00A0·' : '');   // espacio duro: si la parte se tiene que partir, el «·» no queda solo en un renglón
        s.appendChild(e); if (i < partes.length - 1) s.appendChild(document.createTextNode(' '));
      });
      s.dataset.pt = s.textContent;
    });
  }
  (window.__v8runs = window.__v8runs || []).push(partir);
  new MutationObserver(partir).observe(document.body, { childList:true, characterData:true, subtree:true });
  partir();
})();
