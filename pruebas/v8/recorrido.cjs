// Recorrido sin selectores frágiles (pedido 12 nov, para el reskin v8 y para el reacomodo P045).
// La app arma cada recorrido con TIPS[pestaña]() y BORRA en silencio el paso cuyo selector no encuentra nada (startTour filtra
// por el elemento; tourStep salta al siguiente si tourEl() da null). Si un cambio de pantalla mueve o cambia de nombre lo que
// un paso ilumina, el recorrido pierde ese paso sin error. Esta prueba lo hace visible:
//   1. en cada estado de ejemplo, cada pestaña y cada ancho: qué pasos de TIPS existen y cuáles encuentran su elemento;
//   2. corre el recorrido de verdad (startTour y «Siguiente» con tourStep(1)) y anota, por paso, el título, si el elemento
//      se ve (tamaño, visible, dentro de la pantalla después del viaje) y si el hueco iluminado lo cubre;
//   3. compara con la v7.114 (V7=): lo que la v7 ilumina en cada paso (sus renglones de texto) tiene que estar en lo iluminado nuevo; un paso que la v7 muestra y la versión nueva no, o un paso que la versión nueva muestra
//      sin elemento visible o fuera del hueco, es una falla. Sale con 1 si hay alguna.
// Uso (desde pruebas/): V7=/ruta/v7.114/app/index.html node v8/recorrido.cjs
//   V8= otra app (por defecto ../app/index.html) · ANCHOS=320,390,440 · TEMAS=light,dark · ESTADOS=base,cards,... · SALIDA=archivo.json (por defecto recorrido.json en la carpeta temporal, K346)
// No imprime el contenido de index.html.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const AQUI = path.dirname(__dirname), APP = path.join(AQUI, '..', 'app', 'index.html');
const V7 = process.env.V7 || '', V8 = process.env.V8 || APP;
if (!V7 || !fs.existsSync(V7)) { console.error('Falta V7=ruta a la app v7.114 (por ejemplo un git worktree de b7c29897)'); process.exit(2); }
if (path.resolve(V7) === path.resolve(V8)) { console.error('V7 y V8 son el mismo archivo'); process.exit(2); }
const ANCHOS = (process.env.ANCHOS || '320,390,440').split(',').map(Number);
const TEMAS = (process.env.TEMAS || 'light,dark').split(',');
const ESTADOS = (process.env.ESTADOS || 'base,cards,small,house,tight,split,cuotas,pro').split(',');
const PESTANAS = ['today', 'debts', 'savings', 'progress', 'pro'];

async function abrir(br, file, w, th) {
  const ctx = await br.newContext({ viewport: { width: w, height: 900 }, serviceWorkers: 'block', reducedMotion: 'reduce' });
  const pg = await ctx.newPage(); const errores = [];
  pg.on('pageerror', e => errores.push(String(e.message).slice(0, 160)));
  await pg.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));
  await pg.goto('file://' + file); await pg.waitForTimeout(900);
  pg.__err = errores; pg.__th = th; return pg;
}

// lee los pasos que TIPS define y cuáles encuentran su elemento, sin abrir el recorrido
const ESTATICO = tb => {
  if (!TIPS[tb]) return null;
  return TIPS[tb]().map(x => (x && x.t === 'ct_mn1f_t' ? Object.assign({}, x, { t: 'ct_mn1_t' }) : x)).map(x => { // 6v8.89 (t4, Wil 25 y 29 nov): con «No alcanza por» el paso 1 de Tu plata cambia solo de clave y de texto
    const el = document.querySelector(x.sel) || (x.alt ? document.querySelector(x.alt) : null);
    return { t: x.t, sel: x.sel, alt: x.alt || '', hay: !!el }; });
};
// corre el recorrido y anota cada paso que de verdad sale
const CORRER = async tb => {
  const espera = ms => new Promise(r => setTimeout(r, ms));
  startTour(tb); await espera(900);
  const pasos = []; let guard = 0;
  while (typeof tourI === 'number' && tourI >= 0 && tourI < tourL.length && guard++ < 20) {
    const x = tourL[tourI], el = tourEl(); const p = { i: tourI, t: x.t === 'ct_mn1f_t' ? 'ct_mn1_t' : x.t, sel: x.sel }; // 6v8.89: la misma clave que en la v7
    // fila 39 (6v8.29): lo que la v7 trae en el globo «Esto pagás / al mes» y en la fila «Lo que te queda» (#mnTot), para perdonar solo eso
    p.tag = [...document.querySelectorAll('.tour-tag')].flatMap(g => g.innerText.toLowerCase().split('\n').map(s => s.replace(/\s+/g, ' ').trim())).filter(Boolean);
    if (x.t === 'ct_mn2_t') { const tot = document.getElementById('mnTot'); p.tot = tot ? tot.innerText.toLowerCase().split('\n').map(s => s.replace(/\s+/g, ' ').trim()).filter(Boolean) : []; p.totVe = !!(tot && tot.getClientRects().length); }
    if (x.t === 'pro_t1_t') p.proSel = x.sel;
    if (p.t === 'ct_mn1_t' && x.sel !== '#mnTop') { const mn = document.getElementById('mnTop'); p.mn = mn ? mn.innerText.toLowerCase().replace(/\s+/g, ' ') : ''; } // ver abajo
    p.txt = el ? [...new Set(el.innerText.toLowerCase().split('\n').map(s => s.replace(/\s+/g, ' ').trim()).filter(s => s.length > 1 && s !== '›'))] : [];
    if (!el) p.problema = 'sin elemento';
    else {
      const r = el.getBoundingClientRect(); const vis = el.checkVisibility ? el.checkVisibility({ opacityProperty: true, visibilityProperty: true }) : true;
      if (!vis || r.width < 1 || r.height < 1) p.problema = 'no se ve';
      else if (r.bottom < 0 || r.top > innerHeight) p.problema = 'fuera de la pantalla';
      const h = document.getElementById('tourHole'); if (!p.problema && h) { const q = h.getBoundingClientRect();
        if (q.width > 0 && q.height > 0) { const ix = Math.max(0, Math.min(r.right, q.right) - Math.max(r.left, q.left)), iy = Math.max(0, Math.min(r.bottom, q.bottom) - Math.max(r.top, q.top));
          const vis2 = Math.max(0, Math.min(r.bottom, innerHeight) - Math.max(r.top, 0)) * r.width; // la parte del elemento que está en pantalla
          if (vis2 > 0 && ix * iy < 0.6 * vis2) p.problema = 'el hueco no lo cubre (' + Math.round(100 * ix * iy / vis2) + '%)'; } }
    }
    pasos.push(p);
    tourStep(1); await espera(950);
  }
  try { if (typeof endTour === 'function' && tourI >= 0) endTour(false); } catch (e) {}
  const ac = document.querySelector('#view .cr-accesos'); // 6v8.1 fila 4: lo que pasó a los accesos redondos de Hoy no cuenta como perdido
  // 6v8.1 fila 38 a («Hoy ordenado», Wil 16 nov 21:33:40Z): «Ver los N pagos del mes» deja el acceso redondo y es la primera fila del bloque de las horas
  // (#hoyCajitas .h38-mes): su texto se perdona igual que el de los accesos, y solo si la fila está ahí
  const mes = document.querySelector('#view #hoyCajitas > .h38-mes');
  const acT = ((ac ? ac.innerText : '') + ' ' + (mes ? mes.innerText : '')).toLowerCase().replace(/\s+/g, ' ').trim(); const rc = !!document.querySelector('#view .rc-ruta'); pasos.forEach(p => { p.ac = acT; p.rc = rc; });
  return pasos;
};

// 6v8.1 fila 31 («El camino a casa», Wil 14 nov 02:15:37Z): en Deudas salen «Al mes, en total», el párrafo «Pagás…», la frase
// «Lo de más va a …» y la tasa de cada deuda en la lista. Solo se perdonan esos, solo en su paso, solo si el camino está, y en la
// lista el renglón tiene que seguir entero sin la tasa (si falta otra cosa, falla).
// 6v8.1 fila 38 b («Tocaba pagar», Wil 16 nov 21:33:54Z): con el día ya pasado, «Toca pagar el {date}.» pasa a «Tocaba pagar el {date}.» (EN «It was due on {date}.»);
// se perdona solo en el paso de «Ya pagué» y solo si la misma fecha está con la frase nueva
const TOCABA = (tb, t, s, txt) => { if (tb !== 'today' || t !== 'ct_today2_t') return false;
  let m = /^toca pagar el (.+)$/.exec(s); if (m) return txt.includes('tocaba pagar el ' + m[1]);
  m = /^due on (.+)$/.exec(s); return !!m && txt.includes('it was due on ' + m[1]); };
// 6v8.36 (fila 46, Wil 17 nov): solo la línea chica de «Por día» cambia al texto nuevo aprobado.
const POR_DIA_OK = (tb, t, s, txt) => tb === 'savings' && t === 'ct_mn1_t'
  && ((s === 'del mes, parejo' && txt.includes('repartido en todo el mes'))
    || (s === 'of the month, evenly' && txt.includes('spread over the whole month')));
// 6v8.1 fila 39 (6v8.29, Wil 16 nov 23:06:29Z, 23:07:26Z y 23:08:06Z): el recorrido «con Anotar». Se perdona, y solo así:
//  · el paso nuevo an_door («Anotar» de la barra): en Hoy justo antes de ct_today4_t, en Tu plata de último; en ningún otro recorrido;
//  · el del PRO: un solo paso, pro_t1_t, sobre la fila «Lo básico» de «Tu mes»; sin pro_t2_t, pro_t3_t ni pro_t4_t;
//  · en «Tu plan» (ct_debts1_t) lo que la v7 decía en el globo, si aquí no hay globo;
//  · en «Tu mes» (ct_mn2_t) lo que la v7 decía en la fila «Lo que te queda», si aquí esa fila no se ve.
const ANOTAR_OK = (tb, t8) => { const n = t8.filter(t => t === 'an_door').length; if (!n) return true; if (n !== 1) return false;
  if (tb === 'today') return t8[t8.indexOf('an_door') + 1] === 'ct_today4_t'; if (tb === 'savings') return t8[t8.length - 1] === 'an_door'; return false; };
const PRO_UN_PASO = (tb, c8) => tb === 'pro' && c8.length === 1 && c8[0].t === 'pro_t1_t' && c8[0].proSel === '#view #payOrder .row-btn[data-action="ess"]'
  && c8[0].txt.some(s => /^lo básico|^essentials/.test(s));
// (en la v7 a 390 el número y el globo salían en un renglón, «₡520,000esto pagás»: vale si aquí está el número solo y lo de después es el globo)
const FILA39 = (tb, p, q, s) => (tb === 'debts' && p.t === 'ct_debts1_t' && !p.tag.length && (q.tag.includes(s) || q.tag.some(g => s.endsWith(g) && p.txt.includes(s.slice(0, -g.length)))))
  || (tb === 'savings' && p.t === 'ct_mn2_t' && !p.totVe && (q.tot || []).includes(s)) || (p.t === 'pro_t1_t' && PRO_UN_PASO(tb, [p]));
const CAMINO_SALE = (tb, t, s, todo, rc, txt, txt7) => { if (tb !== 'debts' || !rc) return false;
  // la etiqueta «Esto pagás / al mes» (6l J) sigue a la derecha del número; con la tarjeta del camino el texto sale en otro renglón: el mismo texto, partido distinto
  if (t === 'ct_debts1_t' && txt.some((a, i) => i + 1 < txt.length && a + txt[i + 1] === s)) return true;
  if (t === 'ct_debts1_t') return s === 'al mes, en total' || /^pagás /.test(s);
  if (t === 'ct_debts2_t') return /^lo de más va a /.test(s);
  // la línea chica de la fila (con la tasa) sale y en su lugar va la de «Cuánto va a cada deuda» con «Este mes» delante (MEDIDAS-reacomodo-deudas.md):
  // vale si la misma deuda (el renglón de arriba en la v7) está en la parada con su «este mes …»
  if (t === 'ct_debts3_t') { if (!/ · [\d.,]+% ·/.test(s)) return false; const nom = txt7[txt7.indexOf(s) - 1], j = txt.indexOf(nom); return !!nom && j >= 0 && /^este mes ₡/.test(txt[j + 1] || ''); }
  return false; };
// K344 (2 dic): dos votos que la v7.114 no tiene y que esta prueba no perdonaba:
//  · P130 (spec 6bx.2; Wil 13 nov 02:21:36Z, confirmado el 14 nov 09:37:07Z): tres nombres de los ejemplos cambian; lo que la v7 ilumina se lee con el nombre nuevo;
//  · 6v8.85 punto 3 (Wil 25 nov 14:50:17Z, «Quitarlos de la beta»): con los logros apagados (window.__v8Logros !== true) Progreso pierde el paso «Tu álbum»
//    (ct_prog2b_t, sobre #stkCard). Solo ese paso, solo en Progreso y solo con los logros apagados
const P130 = [['préstamo popular', 'préstamo del banco'], ['tarjeta credix', 'tarjeta de crédito'], ['celular en gollo', 'celular']];
const MUT = +(process.env.MUTANTE || 0);   // MUTANTE=1 sin los nombres de P130, MUTANTE=2 sin la excepción del álbum: cada uno tiene que fallar
const nombreP130 = s => MUT === 1 ? s : P130.reduce((a, [v, n]) => a.split(v).join(n), s);
const SIN_ALBUM = (tb, t, logros) => MUT !== 2 && tb === 'progress' && t === 'ct_prog2b_t' && !logros;
(async () => {
  const br = await chromium.launch();
  const inf = { v7: V7, v8: V8, casos: 0, fallas: [], pasosV7: 0, pasosV8: 0 };
  for (const w of ANCHOS) for (const th of TEMAS) {
    const [p7, p8] = await Promise.all([abrir(br, V7, w, th), abrir(br, V8, w, th)]);
    for (const est of ESTADOS) for (const tb of PESTANAS) {
      const prep = async pg => { await pg.evaluate(([est, th]) => { try { endTour(false); } catch (e) {} closeSheet && closeSheet(); setScr = null; wiz = null;
        loadDemo(est); S.toured = true; S.theme = th; save(true); applyTheme(); tab = 'today'; render(); scrollTo(0, 0); }, [est, pg.__th]); await pg.waitForTimeout(350); };
      await Promise.all([prep(p7), prep(p8)]);
      const tabDe = tb === 'pro' ? 'savings' : tb;
      await Promise.all([p7, p8].map(pg => pg.evaluate(t => { tab = t; render(); scrollTo(0, 0); }, tabDe)));
      await p7.waitForTimeout(300);
      const [e7, e8] = await Promise.all([p7.evaluate(ESTATICO, tb), p8.evaluate(ESTATICO, tb)]);
      const [c7, c8] = await Promise.all([p7.evaluate(CORRER, tb), p8.evaluate(CORRER, tb)]);
      const logros8 = await p8.evaluate(() => window.__v8Logros === true);
      for (const q of c7) q.txt = q.txt.map(nombreP130);   // P130: los nombres de la v7 con los votados
      inf.casos++; inf.pasosV7 += c7.length; inf.pasosV8 += c8.length;
      const caso = `${w} ${th} ${est} ${tb}`, f = [];
      const t7 = c7.map(p => p.t), t8 = c8.map(p => p.t);
      const pro1 = PRO_UN_PASO(tb, c8);
      for (const t of t7) if (!t8.includes(t) && !(pro1 && /^pro_t[234]_t$/.test(t)) && !SIN_ALBUM(tb, t, logros8)) f.push('paso que la v7 muestra y aquí no: ' + t + (e8 && e8.find(x => x.t === t && !x.hay) ? ' (su selector no encuentra nada)' : ''));
      for (const t of t8) if (!t7.includes(t) && !(t === 'an_door' && ANOTAR_OK(tb, t8))) f.push('paso nuevo: ' + t);
      if (!ANOTAR_OK(tb, t8)) f.push('«Anotar» en un lugar que la fila 39 no pide: ' + t8.join(' > '));
      if (t7.join() === t8.join() || !f.length) { if (t7.filter(t => t8.includes(t)).join() !== t8.filter(t => t7.includes(t)).join()) f.push('otro orden: ' + t8.join(' > ')); }
      // lo que la v7 ilumina en un paso tiene que estar dentro de lo que la versión nueva ilumina en ese paso (sin mayúsculas)
      for (const p of c8) { const q = c7.find(x => x.t === p.t); if (!q) continue; const todo = p.txt.join(' '); const falta = q.txt.filter(s => !p.txt.includes(s) && !todo.includes(s) && !(p.ac && p.ac.includes(s)) && !(p.mn && p.mn.includes(s)) && !CAMINO_SALE(tb, p.t, s, todo, p.rc, p.txt, q.txt) && !TOCABA(tb, p.t, s, p.txt) && !POR_DIA_OK(tb, p.t, s, todo + ' ' + (p.mn || '')) && !FILA39(tb, p, q, s));
        // p.mn: Tu plata, paso «Lo que te queda» (diseño, 13 nov 00:30Z, opción a): ilumina la franja con el monto; «Por día» y «Hasta tu
        // día de pago» siguen en #mnTop, justo debajo, sin iluminar. Es una diferencia anotada para que Wilmer la vea con la familia del recorrido.
        if (falta.length) f.push(`paso ${p.t}: ilumina sin ${falta.slice(0, 4).map(s => '«' + s.slice(0, 40) + '»').join(', ')}`); }
      for (const p of c8) if (p.problema) { const q = c7.find(x => x.t === p.t); if (!q || q.problema !== p.problema) f.push(`paso ${p.t}: ${p.problema}` + (q && q.problema ? ` (v7: ${q.problema})` : '')); }
      { const k7 = e7 && e7.map(x => x.t).filter(t => !SIN_ALBUM(tb, t, logros8)), k8 = e8 && e8.filter(x => !(x.t === 'an_door' && ANOTAR_OK(tb, e8.map(y => y.t)))).map(x => x.t);
        const proOk = tb === 'pro' && pro1 && k8 && k8.join() === 'pro_t1_t' && k7 && k7[0] === 'pro_t1_t';
        if (!proOk && JSON.stringify(k7) !== JSON.stringify(k8)) f.push('TIPS distinto'); }
      if (f.length) inf.fallas.push({ caso, fallas: f, v7: c7, v8: c8 });
    }
    for (const pg of [p7, p8]) if (pg.__err.length) inf.fallas.push({ caso: `${w} ${th} errores ${pg === p7 ? 'v7' : 'v8'}`, fallas: pg.__err.slice(0, 5) });
    await Promise.all([p7.context().close(), p8.context().close()]);
  }
  await br.close();
  const sal = process.env.SALIDA || path.join(require('os').tmpdir(), 'recorrido.json') /* K346: fuera del repo, así git status queda vacío para el último paso */; fs.writeFileSync(sal, JSON.stringify(inf, null, 1));
  console.log(`${inf.casos - new Set(inf.fallas.map(f => f.caso)).size} de ${inf.casos} recorridos iguales a la v7 y con cada paso visible · pasos v7 ${inf.pasosV7}, nuevos ${inf.pasosV8}`);
  for (const f of inf.fallas.slice(0, 12)) console.log(' ✗ ' + f.caso + ': ' + f.fallas.join(' · '));
  console.log('detalle: ' + sal);
  process.exit(inf.fallas.length ? 1 : 0);
})();
