/* spec 6v8.32 (fila 42, P147; Wil 17 nov 04:31:03Z, «ejemplo corto pero quita el texto de un ejemplo»): la pantalla del PRO «en viñetas»,
   «Viñetas con ejemplo corto», sin el rótulo «Un ejemplo». Reemplaza la forma de la fila 40 (6v8.30 a y b). Sale de la maqueta de Diseño
   (semana-16nov/pro/maqueta-vinetas/sin-rotulo/pro-capa.js, PRO_MAQUETA='vinetas-corto-sin'). Reemplaza lo que pinta shPro():
   el título pp_all_t; el rótulo pp_now_t con una viñeta (pp_off_1); sin rótulo, el ejemplo con dos grupos (Casa y Gustitos, fijo, no lee los datos
   de la persona, 6ag); «Lo que viene» (pp_next_t) con cuatro viñetas; el precio y los dos botones de antes. Cada texto lleva data-k (su clave)
   y cada cifra data-num, para que la prueba los compare con el diccionario (pruebas/v8/pro40/probar.cjs).
   window.__v8Pro40Apagada = true deja la pantalla de antes de la v8 (pruebas: MUTANTE=1). */
(function(){
  if (typeof shPro !== 'function' || typeof openSheet !== 'function' || typeof bgB !== 'function' || typeof pfSigned !== 'function' || typeof BG_DEF !== 'object') return;
  const NUEVAS = {
    es: { pp_all_t: 'Homecoming PRO', pp_now_t: 'Ya está', pp_next_t: 'Lo que viene',
          pp_v_resp: 'Respaldo automático, por si perdés el teléfono.',
          pp_v_tel: 'El mismo plan en más de un teléfono.',
          pp_v_par: 'Las cuentas en pareja: los dos ven y cambian el mismo plan.',
          pp_v_ysi: 'Un «¿Y si…?» más profundo, a tu medida: más planes guardados y más detalle.' },
    en: { pp_all_t: 'Homecoming PRO', pp_now_t: 'Ready now', pp_next_t: 'Coming later',
          pp_v_resp: 'Automatic backup, in case you lose your phone.',
          pp_v_tel: 'The same plan on more than one phone.',
          pp_v_par: 'Shared with your partner: you both see and change the same plan.',
          pp_v_ysi: 'A deeper “What if…?”, tailored to you: more saved plans and more detail.' }
  };
  try { Object.assign(I18N.es, NUEVAS.es); Object.assign(I18N.en, NUEVAS.en); } catch (e) {}
  // las viñetas de «Lo que viene», en orden (más, solo con voto de Wil)
  const VIENE = ['pp_v_resp', 'pp_v_tel', 'pp_v_par', 'pp_v_ysi'];
  // el ejemplo: [en colones, en otra moneda (los mismos entre 500, 6ag)]. a = lo repartido al grupo; r = lo que le queda.
  // Las cifras aprobadas el 1 nov: Casa ₡100,000 de ₡300,000 y Gustitos −₡8,900 (te pasaste)
  const EJ = [
    { id: 'casa',    a: [300000, 600], r: [100000, 200] },
    { id: 'gustos',  a: [90000, 180],  r: [-8900, -18] }
  ];
  const col = () => ((S.cur || '₡') === '₡' ? 0 : 1);
  const T = (k, v, tag, cls) => `<${tag || 'span'}${cls ? ` class="${cls}"` : ''} data-k="${k}"${v ? ` data-v="${esc(JSON.stringify(v))}"` : ''}>${t(k, v)}</${tag || 'span'}>`;
  // spec 6v8.62 (P196, «Con lo que queda»): la barrita es lo que queda, queda ÷ repartido; pasarse la deja vacía con el borde fino.
  // Con window.__v8Barras196 = false, como antes: lo gastado, (repartido − queda) ÷ repartido, y pasarse la llena y la raya.
  const pct = (a, r) => window.__v8Barras196 === false ? Math.max(0, Math.min(100, (a - r) / a * 100)) : (r < 0 ? 0 : Math.max(0, Math.min(100, r / a * 100)));
  function fila(g){
    const i = col(), a = g.a[i], r = g.r[i], over = r < 0;
    const de = over ? `<b data-k="bg_over">${t('bg_over')}</b>` : T('bg_de', { amount: money(a) });
    return `<div class="pm-g" role="listitem"><span class="pm-gn"><span class="bg-dot" style="--c:var(--g-${BG_DEF[g.id]})" aria-hidden="true"></span>${T(BG_NK[g.id])}</span>` +
      `<span class="pm-amt" data-num="${r}">${pfSigned(r)}</span><span class="pm-riel">${bgB(BG_DEF[g.id], pct(a, r), over)}</span><span class="pm-de">${de}</span></div>`;
  }
  function pinta(){
    const on = proOn();
    return `${T('pp_all_t', null, 'h3')}<div class="pm pm-hoy pm-vin">` +
      `<div class="pm-cab">${T('pp_now_t', null, 'div', 'pm-rot')}</div><ul class="pm-ul pm-ya pm-ya-ej"><li>${T('pp_off_1')}</li></ul>` +
      `<div class="pm-filas" role="list">${EJ.map(fila).join('')}</div>` +
      `<div class="pm-viene"><div class="pm-cab">${T('pp_next_t', null, 'div', 'pm-rot')}</div><ul class="pm-ul pm-va">${VIENE.map(k => `<li>${T(k)}</li>`).join('')}</ul></div>` +
      `${T('pp_off_price', null, 'p', 'pf-price')}` +
      `<div class="pf-two"><button class="btn soft" data-action="pf-toggle" data-k="${on ? 'pf_off' : 'pf_on'}">${t(on ? 'pf_off' : 'pf_on')}</button>` +
      `<button class="btn soft" data-action="sheet-back" data-k="pp_off_no">${t('pp_off_no')}</button></div></div>`;
  }
  const base = shPro;
  shPro = function(){
    if (window.__v8Pro40Apagada) return base.apply(this, arguments);
    openSheet(pinta(), { k: 'pro', f: shPro });
  };
  window.__v8Pro40 = { NUEVAS, EJ, VIENE };
})();
