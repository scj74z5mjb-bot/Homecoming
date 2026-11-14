// Prueba de la propuesta de encuesta. Uso:
//   git show origin/beta-prueba:app/encuesta.html > /tmp/encuesta-actual.html
//   git show origin/claude/project-thread-lni42k:app/index.html | grep -v 'const WEBP=' > /tmp/v8.html
//   node prueba-encuesta.js encuesta-beta.html /tmp/encuesta-actual.html [/tmp/v8.html]
// Falla (código 1) si: vuelve una de las 3 preguntas de plata o un banco;
// un campo no llega al mensaje; algo se sale de la pantalla; hay errores de consola;
// una pregunta vieja cambió sin estar marcada.
const { chromium } = require('playwright');
const fs = require('fs');
const [,, propPath, oldPath, v8Path] = process.argv;
const page_src = '<!doctype html><html lang="es-CR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"></head><body>' + fs.readFileSync(propPath, 'utf8') + '</body></html>';
const tmp = require('path').join(require('os').tmpdir(), 'enc-prueba.html');
fs.writeFileSync(tmp, page_src);
let fails = 0, passes = 0;
const ok = (c, m) => { if (c) { passes++; console.log('  ok   ' + m); } else { fails++; console.log('  FALLA ' + m); } };

(async () => {
  const b = await chromium.launch();
  const errs = [];
  const p = await b.newPage({ viewport: { width: 390, height: 900 } });
  p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  p.on('pageerror', e => errs.push(String(e)));
  await p.goto('file://' + tmp);

  const info = await p.evaluate(() => ({ MAIN: window.HC_ENC.MAIN }));
  const all = info.MAIN.flatMap(s => s.qs);

  console.log('1. Las 3 preguntas de plata no están (voto de Wil, 14 nov)');
  const QUITAR = { pago: '¿Cada cuánto te pagan?', rebajo: '¿Te rebajan algún préstamo', bancos: '¿Con qué banco te llegan' };
  for (const [k, t] of Object.entries(QUITAR)) {
    ok(!all.some(q => q.k === k || q.t.startsWith(t)), `«${t}» no está en la encuesta`);
    ok((await p.locator(`[name="${k}"]`).count()) === 0, `no hay campo «${k}» en la página`);
  }
  const BANCOS = ['BAC', 'BN', 'BCR', 'Banco Popular', 'cooperativa', 'SINPE'];
  const surveyText = await p.evaluate(() => { const ph = [...document.querySelectorAll('[placeholder]')].map(e => e.placeholder).join(' '); return document.querySelector('.phone').innerText + ' ' + ph; });
  const hitB = BANCOS.filter(b => new RegExp('\\b' + b + '\\b').test(surveyText));
  ok(hitB.length === 0, 'la encuesta (aviso, preguntas y ejemplos) no nombra bancos' + (hitB.length ? ': ' + hitB.join(', ') : ''));
  const PLATA = /cada cuánto te pagan|te rebajan|qué banco|salario/i;
  ok(!all.some(q => PLATA.test(q.t)), 'ninguna pregunta habla de salario, rebajos o bancos con otras palabras');

  console.log('1b. El aviso tiene lo del art. 5.1 (a–g; h es el enlace)');
  const aviso = await p.locator('#aviso').innerText();
  const LEY = { 'a base': 'Quedan guardadas', 'b fin': 'para mejorar la app', 'c quién': 'Las leemos solo', 'd facultativo': 'Nada es obligatorio', 'e tratamiento': 'Las borramos cuando termine la beta', 'f negativa': 'la app funciona igual', 'g derechos': 'ver, corregir o borrar', 'servidor': 'no guarda nada en ningún servidor', 'montos': 'No escribás montos' };
  for (const [k, f] of Object.entries(LEY)) ok(aviso.includes(f), `aviso ${k}: «${f}»`);
  ok((await p.getAttribute('#politica', 'href')) === 'privacidad.html', 'h: enlace a privacidad.html');

  console.log('2. Cada campo llega al mensaje (ninguno se pierde sin aviso)');
  await p.reload();
  const names = await p.evaluate(() => [...new Set([...document.getElementById('f').elements].map(e => e.name).filter(n => n))]);
  let lost = [];
  for (const n of names) {
    await p.reload();
    const t = await p.evaluate((n) => { const el = document.querySelector(`[name="${n}"]`); if (el.type === 'radio' || el.type === 'checkbox') el.checked = true; else el.value = '5'; return window.HC_ENC.collect(); }, n);
    if (t.split('\n').length < 2) lost.push(n);
  }
  ok(lost.length === 0, `${names.length - lost.length} de ${names.length} campos llegan` + (lost.length ? ' (se pierden: ' + lost.join(', ') + ')' : ''));
  const dataKeys = all.map(q => q.k);
  const notShown = dataKeys.filter(k => !names.includes(k));
  ok(notShown.length === 0, `${dataKeys.length - notShown.length} de ${dataKeys.length} preguntas se ven en la página` + (notShown.length ? ' (no se ven: ' + notShown.join(', ') + ')' : ''));

  console.log('3. Nada se sale de la pantalla');
  for (const w of [320, 390, 440]) for (const scheme of ['light', 'dark']) {
    const q = await b.newPage({ viewport: { width: w, height: 900 }, colorScheme: scheme });
    q.on('pageerror', e => errs.push(String(e)));
    await q.goto('file://' + tmp);
    await q.evaluate(() => document.querySelectorAll('details').forEach(d => d.open = true));
    const r = await q.evaluate(() => ({ sw: document.documentElement.scrollWidth, iw: innerWidth }));
    ok(r.sw <= r.iw, `${w} px ${scheme}: ancho ${r.sw} ≤ ${r.iw}`);
    await q.close();
  }
  ok(errs.length === 0, 'sin errores de consola' + (errs.length ? ': ' + errs.join(' | ') : ''));

  console.log('4. Contra la encuesta actual');
  const old = fs.readFileSync(oldPath, 'utf8');
  const oldQ = [...old.matchAll(/<div class="q"><span>([\s\S]*?)<\/span>/g)].map(m => m[1].replace(/<[^>]+>/g, '').trim());
  const newT = all.map(q => q.t);
  const same = oldQ.filter(t => newT.includes(t));
  const gone = oldQ.filter(t => !newT.includes(t));
  const added = all.filter(q => !oldQ.includes(q.t));
  console.log(`  preguntas viejas: ${oldQ.length}; con el mismo texto: ${same.length}; nuevas: ${added.length}`);
  const goneOk = gone.length === 3 && Object.values(QUITAR).every(t => gone.some(g => g.startsWith(t)));
  ok(goneOk, 'solo salen las 3 de plata; ninguna otra vieja se borró ni cambió de texto' + (goneOk ? '' : ': ' + gone.join(' / ')));
  const unmarked = added.filter(q => q.m !== 'nuevo');
  ok(unmarked.length === 0, 'toda pregunta nueva va marcada «nuevo»' + (unmarked.length ? ': ' + unmarked.map(q => q.k).join(', ') : ''));
  const phChanged = all.filter(q => q.mph).length;
  const n = same.length - phChanged;
  const pageSays = (page_src.match(/las otras (\d+) preguntas/) || [])[1];
  ok(String(n) === pageSays, `la página dice «las otras ${pageSays}» y el conteo da ${n}`);

  if (v8Path) {
    console.log('5. Nombres de la lista «¿Qué usaste?» en la v8 (informa, no falla)');
    const v8 = fs.readFileSync(v8Path, 'utf8');
    const uso = all.find(q => q.k === 'uso').o;
    const key = o => o.replace(/ \(en Tu plata\)/, '').replace(/^Registré pagos$/, 'Ya pagué');
    const v8l = v8.toLowerCase(); const missing = uso.filter(o => !v8l.includes(key(o).toLowerCase()));
    console.log(`  ${uso.length - missing.length} de ${uso.length} están en la v8` + (missing.length ? '; no están: ' + missing.join(', ') : ''));
  }
  await b.close();
  console.log(`\n${passes} de ${passes + fails} comprobaciones pasan`);
  process.exit(fails ? 1 : 0);
})();
