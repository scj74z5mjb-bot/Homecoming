// Los casos y los retoques de ver-lecturas.js. Cada retoque corre DENTRO de la página, después de «como está». Solo para la captura.
const { POST, CASOS0, MEDIR, FOCO, MIDE, ANCLA, ANTES, PREP } = module.parent.exports;
// [caso, estado de h.js, preparación (PREP), pantalla (IR), variantes]. La variante «esta» no retoca nada.
CASOS0.push(
  ['l1', 'base', null, 'plata', ['esta', 'sin', 'dias']],
  ['l2', 'negativo', null, 'plata', ['esta']],   // solo «como está»: la franja no se toca (el consejo se queda)
  ['l2p', 'base', null, 'deudas', ['esta']],
  ['l2h', 'negativo', null, 'move', ['esta', 'cambiar']],
  ['l3', 'base', 'pago6', 'month', ['esta', 'pagado']],
  ['l3d', 'base', 'pago6', 'deudas', ['esta', 'pagado']],
  ['l4', 'base', null, 'budget', ['esta', 'suma']],
  ['l4p', 'base', null, 'paso5', ['esta']],
  ['l5', 'base', null, 'plata', ['esta', 'sin']],
  ['l5t', 'base', 'sinbasico', 'tour2', ['esta']],
  ['l5c', 'base', null, 'tour2', ['esta']],
  ['l6', 'base', 'partida', 'plata', ['esta', 'una', 'tonos', 'tonos42', 'hueca']],   // tonos = el claro al 55 %; tonos42 = el primer boceto (42 %), solo para medir; hueca = lo por pagar en contorno
  ['l6a', 'base', 'medioahorro', 'plata', ['esta', 'tonos', 'hueca']],   // el mismo trato para «Ahorro de emergencia» a medias
  ['l6p', 'base', 'todapagada', 'plata', ['esta']],              // el mes pagado del todo: una sola parte (la fila de hoy)
  ['l6n', 'base', 'partida', 'plata', ['esta', 'tonos', 'hueca'], 'dark'],        // de noche
  ['l6an', 'base', 'medioahorro', 'plata', ['tonos'], 'dark'],
  ['l6w', 'base', 'partida', 'plata', ['tonos', 'siete'], 'light', 320],  // 320 px con montos de siete cifras escritos en la leyenda
  ['l6aw', 'base', 'medioahorro', 'plata', ['siete'], 'light', 320],
  ['l7', 'base', null, 'plata', ['esta', 'parte']],
  ['l8', 'sin-ahorro', null, 'ajustes', ['esta', 'nada']]);
// 1 · sin la cajita «Por día»: la de los días queda sola (la clase «uno» es de la app: así sale hoy cuando no hay lo básico o la cuenta da 0)
POST['l1-sin'] = () => { const d = document.getElementById('mnDay'); if (!d) return 'falta #mnDay'; const c = d.parentElement; d.remove(); c.classList.add('uno'); const q = document.getElementById('mnDays'), cs = getComputedStyle(q); return 'ok ' + cs.borderTopWidth + ' ' + getComputedStyle(q, '::before').content; };
// 1 (otro camino) · la línea chica dice entre cuántos días se reparte: day_days, la frase de la hoja «Por día»
POST['l1-dias'] = () => { const s = document.querySelector('#mnDay .sub'); if (!s) return 'falta'; s.textContent = t('day_days', { n: paydays().days }); return s.textContent; };
// 2 (en la hoja «Qué podés mover») · la puerta dice «Cambiar mi pago» (change_budget), como la de Deudas › Tu plan que abre la misma hoja
POST['l2h-cambiar'] = () => { const s = document.querySelector('.mv-doors .door[data-action="budget"] .dl'); if (!s) return 'falta'; const x = s.textContent; s.textContent = t('change_budget'); return x; };
// 3 · en la hoja «Pagos de este mes», la deuda pagada dice «Pagado ✓» (yv_row_paid) donde las otras dicen «Por pagar»; sale «pagado el 6» (paid_on)
POST['l3-pagado'] = () => { const out = []; document.querySelectorAll('#payList .mp-row.done').forEach(f => { const l = f.querySelector('.mp-l small'), r = f.querySelector('.mp-r small'), ok = r.querySelector('.ok'); if (!l || !r) return;
    out.push(l.textContent); const verde = ok ? getComputedStyle(ok).color : ''; l.remove(); r.removeAttribute('data-pt'); r.textContent = t('yv_row_paid'); if (verde) r.style.color = verde; f.querySelector('.mp-l').style.alignSelf = 'center'; }); return out; };
// 3 (en Deudas › «Cuánto va a cada deuda este mes») · la misma frase
POST['l3d-pagado'] = () => { const sm = document.querySelector('#splitCard .wz-row small.hint'); if (!sm) return 'falta'; const x = sm.textContent; sm.removeAttribute('data-pt'); sm.textContent = t('yv_row_paid'); return x; };
// 4 · la hoja «Cuánto pago al mes» como una sola suma: el recibo de Tu plan (brkRow, la función de la app) con el campo en la fila de en medio, como el paso 5
POST['l4-suma'] = () => { const b = document.getElementById('sheetBody'), caj = b.querySelectorAll(':scope > .cajitas'), inp = document.getElementById('bAmt'); if (caj.length !== 2 || !inp) return 'falta';
  const campo = inp.parentElement, q = b.querySelector('.b-q'), rec = document.createElement('div'); rec.className = 'brk receipt'; rec.id = 'lecSum';
  rec.innerHTML = brkRow(t('wz5_row_mins'), money(mins())) + '<div class="brk-row rc-row"><span><label for="bAmt">' + t('row_more') + '</label></span></div>' + brkRow(t('wz5_row_total'), money(S.budget), 'tot');
  caj[0].replaceWith(rec); rec.before(q); inp.classList.add('rc-in'); rec.children[1].appendChild(inp); campo.remove(); caj[1].remove();
  // el aire y las rayas del recibo de Deudas › Tu plan (en la hoja el recibo no trae rayas entre filas): solo para el boceto
  q.style.margin = '6px 0 10px'; [...rec.children].forEach((f, i) => { f.style.cssText += ';display:flex;align-items:center;justify-content:space-between;gap:12px;padding:14px 0;margin:0;font-size:17px;' + (i < 2 ? 'border-bottom:1px solid rgba(246,241,231,.2);' : 'border-top:2px solid rgba(246,241,231,.85);font-weight:700;'); });
  rec.children[1].style.borderBottom = '0'; rec.children[1].style.padding = '10px 0'; const lb = rec.querySelector('label'); lb.style.cssText = 'font:inherit;margin:0;color:inherit'; inp.style.width = '10.5em'; inp.style.height = '48px';
  return rec.innerText.replace(/\s*\n+\s*/g, ' | '); };
// 5 · sin la nota del ✓ debajo de la lista
POST['l5-sin'] = () => { const p = document.getElementById('pfOkHint'); if (!p) return 'falta #pfOkHint'; const x = p.textContent; p.remove(); return x; };
// 6 · una sola fila «Tus deudas», con «Pagadas {n} de {m}» (mn_paid_nm), el pago del mes entero y un solo porcentaje (la cuenta del porcentaje es la de la capa)
POST['l6-una'] = () => { const po = document.getElementById('payOrder'), rows = [...po.querySelectorAll(':scope > button.row-btn[data-action="month"]')]; if (rows.length !== 2) return 'filas ' + rows.length;
  const p = monthParts(), mp = monthPayments(), n = mp.filter(x => x.paid).length, [a, b] = rows; a.remove(); b.classList.remove('ok');
  const sm = b.querySelector('.name small'); sm.removeAttribute('data-pt'); sm.textContent = t('mn_paid_nm', { n, m: mp.length }); b.querySelector('.amt .nw').textContent = '−' + money(p.debt);
  b.querySelector('.reac-q-r').style.width = (p.debt / p.inc * 100).toFixed(3) + '%'; b.querySelector('.reac-pct').textContent = Math.floor((200 * Math.round(p.debt) + p.inc) / (2 * p.inc)) + ' %';
  return [sm.textContent, money(p.debt), b.querySelector('.reac-pct').textContent]; };
// 6 (la idea arriesgada, la recomendada) · una fila, una barrita de dos tonos, un porcentaje y debajo dos datos separados, cada uno con su punto.
// Sirve para «Tus deudas» («Pagado ✓» / «Por pagar») y para «Ahorro de emergencia» («Apartado ✓» / «Por apartar»). Los dos montos son los de las dos filas de hoy (se leen de ellas);
// el porcentaje es la cuenta de la capa con la suma. cfg.escritos = [a, b] cambia SOLO los montos escritos (prueba de ancho con siete cifras): la barrita y el porcentaje no cambian.
const TONOS = cfg => { const po = document.getElementById('payOrder'), rows = [...po.querySelectorAll(':scope > ' + cfg.sel)]; if (rows.length !== 2) return 'filas ' + rows.length;
  const dig = x => +((x.querySelector('.amt').textContent || '').replace(/[^\d]/g, '') || 0), inc = monthParts().inc, [a, b] = rows, va = dig(a), vb = dig(b), tot = va + vb, ea = cfg.escritos ? cfg.escritos[0] : va, eb = cfg.escritos ? cfg.escritos[1] : vb;
  a.remove(); b.classList.remove('ok'); b.classList.add('lec-tonos'); b.querySelector('.name small').remove(); b.querySelector('.amt .nw').textContent = '−' + money(ea + eb);
  const q = b.querySelector('.reac-q'), r1 = q.querySelector('.reac-q-r'), r2 = r1.cloneNode(true), pct = b.querySelector('.reac-pct');
  const CLARO = 'color-mix(in srgb, var(--accent) ' + (cfg.claro || 55) + '%, var(--cr-track))', HUECA = 'background:transparent;box-sizing:border-box;border:1.5px solid var(--accent)';
  r1.style.left = '0'; r1.style.width = (va / inc * 100).toFixed(3) + '%'; r1.style.borderRadius = '999px 0 0 999px'; r1.classList.add('lec-t1');
  r2.style.left = 'calc(' + (va / inc * 100).toFixed(3) + '% + 2px)'; r2.style.width = 'calc(' + (vb / inc * 100).toFixed(3) + '% - 2px)'; r2.style.background = CLARO; if (cfg.hueca) r2.style.cssText += ';' + HUECA; r2.style.borderRadius = '0 999px 999px 0'; r2.classList.add('lec-t2'); q.appendChild(r2);
  pct.textContent = Math.floor((200 * tot + inc) / (2 * inc)) + ' %';
  const leg = document.createElement('span'); leg.className = 'lec-leg'; leg.style.cssText = 'position:absolute;left:0;right:0;bottom:0;display:flex;gap:0 20px;align-items:center;flex-wrap:wrap;min-height:20px;font:400 13px/20px var(--cr-ui,var(--ui));color:var(--muted)';
  const dato = (color, rot, val) => '<span class="lec-dato" style="display:inline-flex;align-items:center;gap:6px;white-space:nowrap"><i style="flex:none;width:8px;height:8px;border-radius:50%;' + color + '"></i><span>' + rot + '</span><b style="font-weight:600;color:var(--cr-ink,var(--text));font-variant-numeric:tabular-nums">' + val + '</b></span>';
  leg.innerHTML = dato('background:var(--accent)', t(cfg.rotA), money(ea)) + dato(cfg.hueca ? HUECA : 'background:' + CLARO, t(cfg.rotB), money(eb)); b.appendChild(leg);
  // la leyenda va en un renglón si cabe; si no (320 px), cada dato en su renglón: la fila crece lo que mida la leyenda
  const hl = leg.offsetHeight; b.style.paddingBottom = (22 + hl) + 'px'; q.style.bottom = (10 + hl) + 'px'; pct.style.bottom = (4 + hl) + 'px';
  return [t(cfg.rotA), money(ea), t(cfg.rotB), money(eb), pct.textContent, 'barrita ' + va + '+' + vb + ' de ' + inc, 'leyenda ' + hl + ' px']; };
const DEU = { sel: 'button.row-btn[data-action="month"]', rotA: 'yv_row_paid', rotB: 'mp_to_pay' }, AHO = { sel: 'button.row-btn[data-scroll="fundProg"]', rotA: 'mn_o_fund_done', rotB: 'mn_o_fund_to' };
const tonos = cfg => '() => (' + TONOS.toString() + ')(' + JSON.stringify(cfg) + ')'; // el corredor hace POST[k].toString(): una cadena con la función y su configuración
const con = (o, base) => Object.assign({}, base, o);
POST['l6-tonos'] = tonos(DEU); POST['l6a-tonos'] = tonos(AHO); POST['l6n-tonos'] = tonos(DEU); POST['l6an-tonos'] = tonos(AHO); POST['l6w-tonos'] = tonos(DEU);
POST['l6-tonos42'] = tonos(con({ claro: 42 }, DEU)); POST['l6-hueca'] = tonos(con({ hueca: 1 }, DEU)); POST['l6a-hueca'] = tonos(con({ hueca: 1 }, AHO)); POST['l6n-hueca'] = tonos(con({ hueca: 1 }, DEU));
POST['l6w-siete'] = tonos(Object.assign({ escritos: [1210000, 1310000] }, DEU)); POST['l6aw-siete'] = tonos(Object.assign({ escritos: [1210000, 1310000] }, AHO));
// lo que se mide de la fila de dos tonos: colores calculados, ancho de la leyenda contra el ancho de la fila, y los puntos (px de CSS) donde tomar el color en la captura
const MED = () => { const b = document.querySelector('#payOrder .lec-tonos'); if (!b) return null; const R = e => { const r = e.getBoundingClientRect(); return [+r.left.toFixed(1), +r.top.toFixed(1), +r.right.toFixed(1), +r.bottom.toFixed(1)]; };
  const q = b.querySelector('.reac-q'), r1 = b.querySelector('.lec-t1'), r2 = b.querySelector('.lec-t2'), leg = b.querySelector('.lec-leg'), ds = [...leg.querySelectorAll('.lec-dato')], pct = b.querySelector('.reac-pct'), po = document.getElementById('payOrder');
  const fondo = e => { const o = []; for (let x = e; x && x !== document.documentElement; x = x.parentElement) { const c = getComputedStyle(x); if (c.backgroundColor !== 'rgba(0, 0, 0, 0)' || c.backgroundImage !== 'none') o.push([x.id || x.className.toString().slice(0, 30) || x.tagName, c.backgroundColor, c.backgroundImage.slice(0, 90)]); } return o; };
  return { ancho: innerWidth, fila: R(b), riel: R(q), t1: R(r1), t2: R(r2), pct: R(pct), leyenda: R(leg), datos: ds.map(R), leyendaScroll: [leg.scrollWidth, leg.clientWidth], enUnRenglon: Math.round(ds[0].getBoundingClientRect().width + ds[1].getBoundingClientRect().width + parseFloat(getComputedStyle(leg).columnGap)), renglones: Math.round(leg.offsetHeight / 20), sobra: +(leg.getBoundingClientRect().right - Math.max(...ds.map(x => x.getBoundingClientRect().right))).toFixed(1),
    color: { t1: getComputedStyle(r1).backgroundColor, t2: getComputedStyle(r2).backgroundColor, riel: getComputedStyle(q).backgroundColor, punto2: getComputedStyle(ds[1].querySelector('i')).backgroundColor, letra: getComputedStyle(leg).color, monto: getComputedStyle(ds[0].querySelector('b')).color }, fondos: fondo(b), monto: R(b.querySelector('.amt')), nombre: R(b.querySelector('.name')), tarjeta: R(po) }; };
['l6-tonos', 'l6-tonos42', 'l6-hueca', 'l6a-tonos', 'l6a-hueca', 'l6n-tonos', 'l6n-hueca', 'l6an-tonos', 'l6w-tonos', 'l6w-siete', 'l6aw-siete'].forEach(k => { MEDIR[k] = MED; });
// 7 · la fila «Gastos del año» con la línea chica «Una parte cada mes» (mn_o_year_s: la frase que el diccionario tiene para esta fila; salió de la pantalla en la v7.70, 23 A)
POST['l7-parte'] = () => { const b = document.querySelector('#payOrder > button.row-btn[data-scroll="yearlyCard"]'); if (!b) return 'falta'; const sm = document.createElement('small'); sm.textContent = t('mn_o_year_s'); b.querySelector('.name').appendChild(sm); return sm.textContent; };
// 8 · en Ajustes, «Nada por ahora» (wz2_none) en vez de «₡0»
POST['l8-nada'] = () => { const v = document.querySelector('[data-action="set-f"][data-k="fund"] .val'); if (!v) return 'falta'; const x = v.textContent; v.textContent = t('wz2_none'); return x; };

// =====================================================================================================================================
// SEGUNDA VUELTA (14 nov, después de la revisión independiente). Casos «n…»; el ancho va en el nombre («n1_375»); sin sufijo, 440.
// Los TEXTOS NUEVOS (sin aprobar) de las lecturas 1 y 2 se ponen en el diccionario de la página antes de pintar (ANTES): así cada pantalla los pinta con su propio diseño.
// =====================================================================================================================================
const NUEVOS = {
  // lectura 1 · la línea chica de «Por día» (day_sub; hoy «del mes, parejo» / "of the month, evenly")
  r: { es: { day_sub: 'repartido en todo el mes' }, en: { day_sub: 'spread over the whole month' } },
  p: { es: { day_sub: 'de un día de pago al otro' }, en: { day_sub: 'from one payday to the next' } },
  t: { es: { day_sub: 'para todo el mes, parejo' }, en: { day_sub: 'for the whole month, evenly' } },
  // lectura 2 · el término «lo de más» en sus cinco claves (el inglés no cambia)
  A: { es: { row_more: 'Lo que ponés de más', mv_budget: 'Bajar lo que ponés de más', f_budget: 'Lo que ponés de más, a tus deudas', plan_more_to: 'Lo que ponés de más va a <strong>{name}</strong>.',
    r_short_b: 'Podés bajar el ahorro o lo que ponés de más, o revisar lo básico. Si ni así alcanza, hablá con quien te prestó antes de atrasarte.' } },
  B: { es: { row_more: 'Lo que agregás', mv_budget: 'Bajar lo que agregás a tus pagos', f_budget: 'Lo que agregás, a tus deudas', plan_more_to: 'Lo que agregás va a <strong>{name}</strong>.',
    r_short_b: 'Podés bajar el ahorro o lo que agregás a tus pagos, o revisar lo básico. Si ni así alcanza, hablá con quien te prestó antes de atrasarte.' } },
  C: { es: { row_more: 'Lo adicional', mv_budget: 'Bajar lo adicional', f_budget: 'Lo adicional, a tus deudas', plan_more_to: 'Lo adicional va a <strong>{name}</strong>.',
    r_short_b: 'Podés bajar el ahorro o lo adicional, o revisar lo básico. Si ni así alcanza, hablá con quien te prestó antes de atrasarte.' } } };
module.parent.exports.NUEVOS = NUEVOS;
const pone = k => '() => { const N = ' + JSON.stringify(NUEVOS[k]) + '; Object.keys(N).forEach(l => Object.assign(I18N[l], N[l])); return Object.keys(N.es).join(","); }';
['n1'].forEach(c => ['r', 'p', 't'].forEach(k => { ANTES[c + '-' + k] = pone(k); }));
['n2p', 'n2b', 'n2m', 'n2f', 'n2w'].forEach(c => ['A', 'B', 'C'].forEach(k => { ANTES[c + '-' + k] = pone(k); }));
// lectura 1 · otro ejemplo: día de pago el 5 (con el reloj fijo en el 11 nov, el período va del 5 nov al 5 dic: 30 días, faltan 24). La cuenta no cambia: 41,292 ÷ 30 = 1,376 → ₡1,300.
PREP.dia5 = async pg => { await pg.evaluate(() => { S.payday = 5; save(true); render(); }); await pg.waitForTimeout(500); };
const W3 = c => [c, c + '_390', c + '_375'];
W3('n1').forEach(c => CASOS0.push([c, 'base', 'dia5', 'plata', ['esta', 'r', 'p', 't']]));
W3('n2p').forEach(c => CASOS0.push([c, 'base', null, 'deudas', ['esta', 'A', 'B', 'C']]));
W3('n2b').forEach(c => CASOS0.push([c, 'base', null, 'budget', ['esta', 'A', 'B', 'C']]));
W3('n2m').forEach(c => CASOS0.push([c, 'negativo', null, 'move', ['esta', 'A', 'B', 'C']]));
CASOS0.push(['n2f_375', 'negativo', null, 'plata', ['esta', 'A', 'B', 'C']], ['n2w_375', 'base', null, 'paso5', ['esta', 'A', 'B', 'C']]);   // solo para medir renglones: la franja y el paso 5 de Armá tu plan
CASOS0.push(['n3', 'base', 'pago6', 'month', ['esta', 'pagado']]);
['n4', 'n4_390', 'n4_375', 'n4_320'].forEach(c => CASOS0.push([c, 'base', null, 'budget', ['esta', 'suma']]));
CASOS0.push(['l6_375', 'base', 'partida', 'plata', ['esta', 'tonos']], ['l6_390', 'base', 'partida', 'plata', ['tonos']]);
Object.assign(FOCO, { n1: '#mnTop', n2p: '#planCard', n2b: '#sheet', n2m: '#sheet', n2f: '#moneyCard', n2w: '.wz-top', n3: '#sheet', n4: '#sheet' });
Object.assign(ANCLA, { n1: null, n2b: null, n2m: null, n2f: null, n2w: null, n3: null, n4: null });
Object.assign(MIDE, { n1: ['.cr-franja h1', '.cr-franja p.lead', '#moneyCard .big', '#mnTop .cajita', '#mnDay .sub', '#mnDay .num'], n2p: ['#planHead > .eyebrow', '#planSum .brk-row', '#planSum .brk-row span', '#planHead > p.body', '#planOrder'],
  n2b: ['#sheetBody > *', '#sheetBody label'], n2m: ['#sheetT', '.mv-doors .door', '.mv-doors .door .dl'], n2f: ['#mnShortTip'], n2w: ['.rc-row', '.rc-row > span'],
  n3: ['#mpHero .bg-b', '#payList .mp-row', '#payList .mp-row.done .mp-n > span', '#payList .mp-row.done .amt', '#payList .mp-row.done .mp-r small', '#payList .mp-row.sel .mp-n > span', '#payList .mp-row.sel .amt'],
  n4: ['#sheetBody > *', '#sheetBody .cajita .eyebrow', '#sheetBody .cajita .num', '#sheetBody .cajita .sub', '#sheetBody label', '#bAmt'] });
// 3 (corregido) · «Pagado ✓» donde las otras dicen «Por pagar»; el nombre se queda a la altura del monto (la línea de abajo sigue ocupando su lugar, vacía) y la fila mide lo mismo que antes
POST['n3-pagado'] = () => { const out = []; document.querySelectorAll('#payList .mp-row.done').forEach(f => { const l = f.querySelector('.mp-l small'), r = f.querySelector('.mp-r small'), ok = r.querySelector('.ok'); if (!l || !r) return;
    const h0 = f.getBoundingClientRect().height, verde = ok ? getComputedStyle(ok).color : ''; out.push(l.textContent, h0); l.style.visibility = 'hidden'; l.setAttribute('aria-hidden', 'true'); r.removeAttribute('data-pt'); r.textContent = t('yv_row_paid'); if (verde) r.style.color = verde; r.classList.add('lec-pagado');
    f.style.height = h0 + 'px'; out.push(f.getBoundingClientRect().height); }); return out; };
// el verde de «Pagado ✓» y el punto donde tomar el fondo en la captura (a la izquierda del texto, a media altura)
MEDIR['n3-pagado'] = () => { const r = document.querySelector('#payList .lec-pagado'); if (!r) return null; const b = r.getBoundingClientRect(), c = getComputedStyle(r); return { color: c.color, letra: c.fontSize + '/' + c.fontWeight, caja: [b.left, b.top, b.right, b.bottom].map(x => +x.toFixed(1)), fondoEn: [+(b.left - 12).toFixed(1), +((b.top + b.bottom) / 2).toFixed(1)] }; };
MEDIR['n3-esta'] = () => { const r = document.querySelector('#payList .mp-row.done .mp-r .ok'), s = document.querySelector('#payList .mp-row.sel .mp-r small'); if (!r) return null; const b = r.getBoundingClientRect(), c = getComputedStyle(r), b2 = s.getBoundingClientRect(), c2 = getComputedStyle(s);
  return { color: c.color, letra: c.fontSize + '/' + c.fontWeight, caja: [b.left, b.top, b.right, b.bottom].map(x => +x.toFixed(1)), fondoEn: [+(b.left - 12).toFixed(1), +((b.top + b.bottom) / 2).toFixed(1)], porPagar: { color: c2.color, fondoEn: [+(b2.left - 12).toFixed(1), +((b2.top + b2.bottom) / 2).toFixed(1)] } }; };
// 4 (redibujada) · las dos cajitas pasan a renglones; el campo, su rótulo (f_budget) y la pregunta se quedan como están (regla de hojas con campos: 52 px de borde a borde, rótulo 15/600 encima).
// Se cambia solo el estilo de los nodos que ya están: #bTot sigue siendo el que la app actualiza al escribir.
POST['n4-suma'] = () => { const b = document.getElementById('sheetBody'), caj = b.querySelectorAll(':scope > .cajitas'); if (caj.length !== 2) return 'falta'; const tinta = getComputedStyle(b.querySelector('label')).color;
  const fila = (c, tot) => { const k = c.querySelector('.cajita'), eb = k.querySelector('.eyebrow'), num = k.querySelector('.num'), sub = k.querySelector('.sub');
    c.style.cssText += ';display:block;margin-bottom:0'; k.style.cssText += ';display:grid;grid-template-columns:1fr auto;column-gap:12px;align-items:center;background:none;border:0;box-shadow:none;border-radius:0;min-height:0;backdrop-filter:none;-webkit-backdrop-filter:none;padding:' + (tot ? '14px 0 0;border-top:2px solid rgba(246,241,231,.85);margin-top:16px' : '2px 0 6px');
    eb.style.cssText += ';grid-column:1;grid-row:1;font-size:15px;line-height:22px;font-weight:' + (tot ? 700 : 400) + ';letter-spacing:0;text-transform:none;margin:0;color:' + tinta;
    num.style.cssText += ';grid-column:2;grid-row:1 / span ' + (sub ? 2 : 1) + ';font-size:17px;line-height:22px;margin:0;text-align:right;white-space:nowrap';
    if (sub) sub.style.cssText += ';grid-column:1;grid-row:2;margin:0'; };
  fila(caj[0], false); fila(caj[1], true);
  // ¿el total sigue vivo? se escribe otro monto en el campo, se lee el total y se devuelve el campo a como estaba
  const inp = document.getElementById('bAmt'), v0 = inp.value, t0 = document.querySelector('#bTot .num').textContent; inp.value = '100,000'; inp.dispatchEvent(new Event('input', { bubbles: true })); const t1 = document.querySelector('#bTot .num').textContent;
  inp.value = v0; inp.dispatchEvent(new Event('input', { bubbles: true })); const t2 = document.querySelector('#bTot .num').textContent;
  return { total: t0, con100mil: t1, deVuelta: t2, texto: b.innerText.replace(/\s*\n+\s*/g, ' | ') }; };
