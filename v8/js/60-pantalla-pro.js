/* spec 6v8.30 (fila 40, P147; Wil 16 nov, tarjetas de 23:31:29Z, 23:31:56Z y 23:32:12Z): la pantalla «Presupuesto PRO», «Con «Lo que viene»».
   Sale de la maqueta de Diseño (semana-16nov/pro/pro-capa.js, la propuesta «Lo de hoy y lo que viene», con una línea). Reemplaza lo que pinta shPro():
   sin el sello de 72 ni pp_ex_n; el ejemplo con los cinco grupos (fijo, no lee los datos de la persona, 6ag); «Lo que viene» (pp_next_t) con la línea
   pp_next_ysi, como texto; el precio y los dos botones de antes. Cada texto lleva data-k (su clave) y cada cifra data-num, para que la prueba los compare
   con el diccionario (pruebas/v8/pro40/probar.cjs). window.__v8Pro40Apagada = true deja la pantalla de antes (pruebas: MUTANTE=1). */
(function(){
  if (typeof shPro !== 'function' || typeof openSheet !== 'function' || typeof bgB !== 'function' || typeof pfSigned !== 'function' || typeof BG_DEF !== 'object') return;
  const NUEVAS = {
    es: { pp_next_t: 'Lo que viene', pp_next_ysi: 'Guardar más de dos planes de «¿Y si…?»: un viaje, un carro.' },
    en: { pp_next_t: 'Coming later', pp_next_ysi: 'Save more than two “What if…?” plans: a trip, a car.' }
  };
  try { Object.assign(I18N.es, NUEVAS.es); Object.assign(I18N.en, NUEVAS.en); } catch (e) {}
  // las líneas de «Lo que viene», en orden (más líneas, solo con voto de Wil)
  const LINEAS = ['pp_next_ysi'];
  // el ejemplo: [en colones, en otra moneda (los mismos entre 500, 6ag)]. a = lo repartido al grupo; r = lo que le queda. Suman ₡800,000.
  // Casa y Gustitos traen las cifras aprobadas el 1 nov (₡100,000 de ₡300,000 y −₡8,900)
  const EJ = [
    { id: 'casa',    a: [300000, 600], r: [100000, 200] },
    { id: 'comida',  a: [250000, 500], r: [165000, 330] },
    { id: 'pasajes', a: [100000, 200], r: [91000, 182] },
    { id: 'familia', a: [60000, 120],  r: [52000, 104] },
    { id: 'gustos',  a: [90000, 180],  r: [-8900, -18] }
  ];
  const col = () => ((S.cur || '₡') === '₡' ? 0 : 1);
  const T = (k, v, tag, cls) => `<${tag || 'span'}${cls ? ` class="${cls}"` : ''} data-k="${k}"${v ? ` data-v="${esc(JSON.stringify(v))}"` : ''}>${t(k, v)}</${tag || 'span'}>`;
  // la barrita es lo gastado: (repartido − queda) ÷ repartido; pasarse la llena y la raya
  const pct = (a, r) => Math.max(0, Math.min(100, (a - r) / a * 100));
  function fila(g){
    const i = col(), a = g.a[i], r = g.r[i], over = r < 0;
    const de = over ? `<b data-k="bg_over">${t('bg_over')}</b>` : T('bg_de', { amount: money(a) });
    return `<div class="pm-g" role="listitem"><span class="pm-gn"><span class="bg-dot" style="--c:var(--g-${BG_DEF[g.id]})" aria-hidden="true"></span>${T(BG_NK[g.id])}</span>` +
      `<span class="pm-amt" data-num="${r}">${pfSigned(r)}</span><span class="pm-riel">${bgB(BG_DEF[g.id], pct(a, r), over)}</span><span class="pm-de">${de}</span></div>`;
  }
  function pinta(){
    const on = proOn();
    return `${T('pp_off_t', null, 'h3')}<div class="pm pm-hoy">${T('pp_off_1', null, 'p', 'pm-lead')}` +
      `<div class="pm-cab">${T('pp_ex_t', null, 'div', 'pm-rot')}</div><div class="pm-filas" role="list">${EJ.map(fila).join('')}</div>` +
      `<div class="pm-viene"><div class="pm-cab">${T('pp_next_t', null, 'div', 'pm-rot')}</div>${LINEAS.map(k => T(k, null, 'p', 'pm-next')).join('')}</div>` +
      `${T('pp_off_price', null, 'p', 'pf-price')}` +
      `<div class="pf-two"><button class="btn soft" data-action="pf-toggle" data-k="${on ? 'pf_off' : 'pf_on'}">${t(on ? 'pf_off' : 'pf_on')}</button>` +
      `<button class="btn soft" data-action="sheet-back" data-k="pp_off_no">${t('pp_off_no')}</button></div></div>`;
  }
  const base = shPro;
  shPro = function(){
    if (window.__v8Pro40Apagada) return base.apply(this, arguments);
    openSheet(pinta(), { k: 'pro', f: shPro });
  };
  window.__v8Pro40 = { NUEVAS, EJ, LINEAS };
})();
