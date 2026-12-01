// Funciones comunes para correr un recorrido con clics reales y medir cada paso. Las usan sondeo.js, armar.js, cuadros.js y medir.js.
const QUIETA = () => { // la tarjeta terminó de aparecer y nada viaja
  const c = document.getElementById('tour'); if (!c || c.hidden) return false;
  return !tourVjOn && !tourScB && c.style.opacity !== '0' && getComputedStyle(c).opacity === '1' && !document.querySelector('#view.rv-sale,#view.rv-entra');
};
async function espera(pg, ms, corto) {
  // hasta 4 s a que la tarjeta quede quieta; después un respiro para que la página deje de moverse
  const t0 = Date.now(); let ok = false;
  while (Date.now() - t0 < (ms || 4000)) { ok = await pg.evaluate(QUIETA).catch(() => false); if (ok) break; await pg.waitForTimeout(80); }
  await pg.waitForTimeout(corto ? 90 : 260);
  return ok;
}
// lo que se ve en un paso
const PASO = () => {
  const R = e => { if (!e) return null; const r = e.getBoundingClientRect(); return { x: +r.left.toFixed(1), y: +r.top.toFixed(1), w: +r.width.toFixed(1), h: +r.height.toFixed(1) }; };
  const x = tourL[tourI], el = tourEl(), c = document.getElementById('tour'), h = document.getElementById('tourHole'), n = document.getElementById('tourNext'), s = document.getElementById('tourSkip');
  const vis = e => !!e && (e.checkVisibility ? e.checkVisibility({ opacityProperty: true, visibilityProperty: true }) : true);
  const linea = document.querySelector('#tour .rec-linea');
  return { i: tourI, n: tourL.length, tourTab, tab, sel: x.sel, alt: x.alt || '', usaAlt: !!el && !document.querySelector(x.sel), kt: x.t, kb: x.b, parada: x.parada || '',
    titulo: document.getElementById('tourT').textContent, texto: document.getElementById('tourB').textContent, cuenta: document.getElementById('tourN').textContent,
    cuentaVisible: (e => vis(e) && e.getBoundingClientRect().height > 2 && getComputedStyle(e).clip === 'auto')(document.getElementById('tourN')),
    puntos: document.querySelectorAll('#tourDots i').length, puntosVisibles: vis(document.getElementById('tourDots')) && document.getElementById('tourDots').getBoundingClientRect().height > 0,
    linea: linea ? { r: R(linea), llenas: linea.querySelectorAll('.rec-p.vista').length, ahora: [...linea.querySelectorAll('.rec-p')].findIndex(p => p.classList.contains('ahora')), total: linea.querySelectorAll('.rec-p').length, dice: linea.getAttribute('aria-label') || '' } : null,
    siguiente: n.textContent, saltar: s.textContent, elVisible: vis(el), el: R(el), hueco: h.hidden ? null : R(h), tarjeta: R(c), btnSig: R(n), btnSal: R(s),
    vw: innerWidth, vh: innerHeight, sy: Math.round(scrollY), marca: x.mark || '', elTxt: el ? el.innerText.replace(/\s+/g, ' ').trim().slice(0, 160) : '' };
};
// corre un recorrido completo: abre(pg) lo abre; cada paso se mide y, si hay «foto», se captura; «Siguiente» es un clic real en #tourNext
// cadena: al terminar el de Tu plata con el PRO encendido, la app abre sola el del PRO (proChain): se espera y se sigue
// corto: con «reducir movimiento» nada viaja y las esperas se acortan
async function correr(pg, abre, foto, max, cadena, corto) {
  await abre(pg); await espera(pg);
  const pasos = []; let guard = 0;
  while (guard++ < (max || 12)) {
    const abierto = await pg.evaluate(() => typeof tourI === 'number' && tourI >= 0 && !document.getElementById('tour').hidden);
    if (!abierto) { if (cadena) { cadena = false; await pg.waitForTimeout(1500); if (await pg.evaluate(() => typeof tourI === 'number' && tourI >= 0 && !document.getElementById('tour').hidden)) continue; } break; }
    const quieta = await espera(pg, 2500, corto);
    const p = await pg.evaluate(PASO); p.quieta = quieta; pasos.push(p);
    if (foto) await foto(p, pasos.length);
    await pg.click('#tourNext'); await pg.waitForTimeout(corto ? 160 : 350);
  }
  await pg.waitForTimeout(400);
  return pasos;
}
// huella del estado: S sin lo que el recorrido tiene permiso de cambiar (se compara aparte)
const HUELLA = () => { const c = JSON.parse(JSON.stringify(S)); const m = {}; ['toured', 'tips', 'tourStep', 'proStep', 'proTour', 'swDay', 'swHint'].forEach(k => { m[k] = c[k]; delete c[k]; }); return { datos: JSON.stringify(c), marcas: m, tab, sheet: sheetOpen(), touring: document.body.classList.contains('touring'), capa: !document.getElementById('tourLayer').hidden, sy: Math.round(scrollY) }; };
module.exports = { espera, correr, PASO, HUELLA, QUIETA };
