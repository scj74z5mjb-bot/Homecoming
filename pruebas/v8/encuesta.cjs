// spec 6v8.10 puntos 6 y 6 b · la encuesta de la beta (app/encuesta.html), aprobada por Wil el 14 nov.
// Es la prueba-encuesta.js del hilo de la encuesta (claude/narrativa 73a86b8b, escrita por quien hizo la propuesta, no por quien
// construye), cambiada para leer la app/encuesta.html real en vez de la página de la propuesta, más lo que la real tiene y la
// propuesta no: ?v= (E1), el plan B para copiar y el número igual al de la app (U4, prueba 9).
// Uso, desde pruebas/:  NODE_PATH=$(npm root -g) node v8/encuesta.cjs [vieja.html]
//   vieja.html = la encuesta de antes (por defecto la de beta-prueba: git show origin/beta-prueba:app/encuesta.html).
// Sale con 1 si: vuelve una de las 3 preguntas de plata o un banco; el aviso no tiene a–h; un campo no llega al mensaje o no está
// en LABELS; algo se sale a 320/390/440 de día o de noche; hay errores de consola; una pregunta vieja cambió o una nueva no es de la
// lista aprobada; se pierde ?v= o el plan B; el número difiere del de la app.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'), { execSync } = require('child_process');
const APP = path.join(__dirname, '..', '..', 'app');
const ENC = process.env.ENCUESTA || path.join(APP, 'encuesta.html');   // ENCUESTA=otra.html para ver fallar la prueba
let oldSrc = process.argv[2] ? fs.readFileSync(process.argv[2], 'utf8') : execSync('git show origin/beta-prueba:app/encuesta.html', { cwd: APP, encoding: 'utf8', maxBuffer: 1 << 24 });
let fails = 0, passes = 0;
const ok = (c, m) => { if (c) { passes++; console.log('  ok   ' + m); } else { fails++; console.log('  FALLA ' + m); } };
const CHROME = process.env.CHROME; const lanzar = () => chromium.launch(CHROME ? { executablePath: CHROME } : {});

// lo nuevo que Wil aprobó (6v8.10 punto 6 b); cualquier otra pregunta nueva falla
const NUEVAS = ['¿Sabés qué quiere decir «Homecoming»?', 'Con tus palabras, ¿qué te hace pensar ese nombre?', '¿Te cuesta decir «Homecoming»?', '¿Llevan la plata en pareja?', '¿Podemos citar algo de lo que escribiste, por ejemplo en redes?'];

(async () => {
  const b = await lanzar();
  const errs = [];
  const url = 'file://' + ENC;
  const p = await b.newPage({ viewport: { width: 390, height: 900 } });
  p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  p.on('pageerror', e => errs.push(String(e)));
  await p.goto(url);
  const preguntas = () => p.evaluate(() => [...document.querySelectorAll('#f .q')].map(q => {
    const inp = q.querySelector('[name]');
    return { k: inp ? inp.name : '', t: q.querySelector(':scope>span').textContent.trim(), o: [...q.querySelectorAll('label')].map(l => l.textContent.trim()), ph: (q.querySelector('[placeholder]') || {}).placeholder || '' };
  }));
  const all = await preguntas();

  console.log('1. Las 3 preguntas de plata no están (voto de Wil, 14 nov 07:55:42Z)');
  const QUITAR = { pago: '¿Cada cuánto te pagan?', rebajo: '¿Te rebajan algún préstamo', bancos: '¿Con qué banco te llegan' };
  for (const [k, t] of Object.entries(QUITAR)) {
    ok(!all.some(q => q.k === k || q.t.startsWith(t)), `«${t}» no está en la encuesta`);
    ok((await p.locator(`[name="${k}"]`).count()) === 0, `no hay campo «${k}» en la página`);
  }
  const src = fs.readFileSync(ENC, 'utf8');
  ok(!/\b(pago|rebajo|bancos):'/.test(src), 'LABELS no tiene pago, rebajo ni bancos');
  const BANCOS = ['BAC', 'BN', 'BCR', 'Banco Popular', 'cooperativa', 'SINPE'];
  const surveyText = await p.evaluate(() => document.querySelector('main').innerText + ' ' + [...document.querySelectorAll('[placeholder]')].map(e => e.placeholder).join(' '));
  const hitB = BANCOS.filter(x => new RegExp('\\b' + x + '\\b').test(surveyText));
  ok(hitB.length === 0, 'la encuesta (aviso, preguntas y ejemplos) no nombra bancos' + (hitB.length ? ': ' + hitB.join(', ') : ''));
  const PLATA = /cada cuánto te pagan|te rebajan|qué banco|salario/i;
  ok(!all.some(q => PLATA.test(q.t)), 'ninguna pregunta habla de salario, rebajos o bancos con otras palabras');

  console.log('1b. El aviso tiene lo del art. 5.1 (a–g; h es el enlace)');
  const aviso = (await p.locator('#aviso').count()) ? await p.locator('#aviso').innerText() : '';
  const LEY = { 'a base': 'Quedan guardadas', 'b fin': 'para mejorar la app', 'c quién': 'Las leemos solo', 'd facultativo': 'Nada es obligatorio', 'e tratamiento': 'Las borramos cuando termine la beta', 'f negativa': 'la app funciona igual', 'g derechos': 'ver, corregir o borrar', 'servidor': 'no guarda nada en ningún servidor', 'montos': 'No escribás montos' };
  for (const [k, f] of Object.entries(LEY)) ok(aviso.includes(f), `aviso ${k}: «${f}»`);
  ok((await p.getAttribute('#politica', 'href').catch(() => null)) === 'privacidad.html', 'h: enlace a privacidad.html');
  ok(fs.existsSync(path.join(APP, 'privacidad.html')), 'app/privacidad.html existe (el enlace no da 404)');
  const avisoArriba = await p.evaluate(() => { const a = document.getElementById('aviso'), f = document.getElementById('f'); return !!(a && f && (a.compareDocumentPosition(f) & Node.DOCUMENT_POSITION_FOLLOWING)); });
  ok(avisoArriba, 'el aviso va antes de las preguntas');
  ok(!/herramientas de IA|inteligencia artificial/i.test(surveyText), 'el aviso no nombra herramientas de IA (Wil, 08:05Z)');

  console.log('2. Cada campo llega al mensaje y está en LABELS (E7)');
  const names = await p.evaluate(() => [...new Set([...document.getElementById('f').elements].map(e => e.name).filter(n => n))]);
  const labels = await p.evaluate(() => { const m = document.documentElement.innerHTML.match(/var LABELS=\{([^}]*)\}/); return m ? [...m[1].matchAll(/([a-z0-9]+):'/g)].map(x => x[1]) : []; });
  const sinLabel = names.filter(n => !labels.includes(n));
  ok(sinLabel.length === 0, `${names.length - sinLabel.length} de ${names.length} campos están en LABELS` + (sinLabel.length ? ' (faltan: ' + sinLabel.join(', ') + ')' : ''));
  // collect() es privada: se lee el mensaje de WhatsApp que arma el botón, sin salir de la página
  await p.evaluate(() => { window.__href = null; const d = Object.getOwnPropertyDescriptor(Location.prototype, 'href'); });
  const mensaje = async (n) => {
    const q = await b.newPage(); q.on('pageerror', e => errs.push(String(e)));
    await q.route('https://wa.me/**', r => r.fulfill({ status: 200, body: 'ok' }));
    await q.goto(url);
    await q.evaluate(n => { const el = document.querySelector(`[name="${n}"]`); if (el.type === 'radio' || el.type === 'checkbox') el.checked = true; else el.value = '5'; }, n);
    const [req] = await Promise.all([q.waitForRequest(r => r.url().startsWith('https://wa.me/'), { timeout: 5000 }).catch(() => null), q.click('#send')]);
    const t = req ? decodeURIComponent(new URL(req.url()).searchParams.get('text') || '') : '';
    await q.close(); return t;
  };
  let lost = [];
  for (const n of names) { const t = await mensaje(n); if (t.split('\n').length < 2) lost.push(n); }
  ok(lost.length === 0, `${names.length - lost.length} de ${names.length} campos llegan al mensaje` + (lost.length ? ' (se pierden: ' + lost.join(', ') + ')' : ''));
  const dataKeys = all.map(q => q.k).filter(Boolean);
  ok(dataKeys.length === all.length, `${dataKeys.length} de ${all.length} preguntas tienen campo`);

  console.log('3. Nada se sale de la pantalla');
  for (const w of [320, 390, 440]) for (const scheme of ['light', 'dark']) {
    const q = await b.newPage({ viewport: { width: w, height: 900 }, colorScheme: scheme });
    q.on('pageerror', e => errs.push(String(e)));
    await q.goto(url);
    const r = await q.evaluate(() => ({ sw: document.documentElement.scrollWidth, iw: innerWidth, fuera: [...document.querySelectorAll('main *')].filter(e => { const r = e.getBoundingClientRect(); return r.width && (r.right > innerWidth + 0.5 || r.left < -0.5); }).length }));
    ok(r.sw <= r.iw && r.fuera === 0, `${w} px ${scheme}: ancho ${r.sw} ≤ ${r.iw}, ${r.fuera} cosas fuera`);
    await q.close();
  }

  console.log('4. Contra la encuesta de antes');
  const oldQ = [...oldSrc.matchAll(/<div class="q"><span>([\s\S]*?)<\/span>/g)].map(m => m[1].replace(/<[^>]+>/g, '').trim());
  const oldPh = Object.fromEntries([...oldSrc.matchAll(/name="([a-z0-9]+)"[^>]*placeholder="([^"]*)"/g)].map(m => [m[1], m[2]]));
  const newT = all.map(q => q.t);
  const same = oldQ.filter(t => newT.includes(t));
  const gone = oldQ.filter(t => !newT.includes(t));
  const added = all.filter(q => !oldQ.includes(q.t));
  console.log(`  preguntas viejas: ${oldQ.length}; con el mismo texto: ${same.length}; nuevas: ${added.length}`);
  const goneOk = gone.length === 3 && Object.values(QUITAR).every(t => gone.some(g => g.startsWith(t)));
  ok(goneOk, 'solo salen las 3 de plata; ninguna otra vieja se borró ni cambió de texto' + (goneOk ? '' : ': ' + gone.join(' / ')));
  const fuera = added.filter(q => !NUEVAS.includes(q.t));
  ok(fuera.length === 0 && added.length === NUEVAS.length, `las nuevas son las ${NUEVAS.length} aprobadas` + (fuera.length ? '; sin aprobar: ' + fuera.map(q => q.t).join(' / ') : '') + (added.length !== NUEVAS.length ? `; hay ${added.length}` : ''));
  const phCambia = all.filter(q => q.ph && oldPh[q.k] !== undefined && oldPh[q.k] !== q.ph).map(q => q.k);
  ok(phCambia.length === 1 && phCambia[0] === 'numeros' && all.find(q => q.k === 'numeros').ph === 'No pongás el monto. Decinos cuál número y en qué pantalla.', 'solo cambia el ejemplo de «numeros», al texto aprobado' + (phCambia.length ? ' (cambian: ' + phCambia.join(', ') + ')' : ''));
  ok(same.length - phCambia.length === 20, `las otras ${same.length - phCambia.length} preguntas no cambian ni de ejemplo (la propuesta dice «las otras 20»)`);
  // los dos nombres de «¿Qué usaste?» que cambian (Wil, 14 nov 08:14:31Z); cualquier otra opción que cambie falla.
  // spec 6v8.109 (P119; 6v8.85, Wil 25 nov 14:50:17Z «Quitarlos de la beta»): «Álbum de stickers» ya no se renombra a «Tus logros (en Progreso)»: se quita (null)
  const RENOMBRA = { '¿Te alcanza?': 'Hasta tu día de pago (en Hoy)', 'Álbum de stickers': null };
  const opcionesIguales = all.filter(q => same.includes(q.t)).every(q => { const m = oldSrc.split(`<span>${q.t}</span>`)[1]; if (!m) return false; const bloque = m.split('<div class="q">')[0]; const vo = [...bloque.matchAll(/<label>[\s\S]*?<\/label>/g)].map(x => x[0].replace(/<[^>]+>/g, '').trim()); return JSON.stringify(vo.map(x => x in RENOMBRA ? RENOMBRA[x] : x).filter(x => x !== null)) === JSON.stringify(q.o); });
  ok(opcionesIguales, 'las opciones de las preguntas que se quedan no cambian, salvo «¿Te alcanza?» renombrada y «Álbum de stickers» quitada (6v8.109)');
  const usoV = await p.evaluate(() => [...document.querySelectorAll('[name="uso"]')].map(e => e.value));
  ok(usoV.includes('hasta tu día de pago (en Hoy)') && !usoV.includes('tus logros (en Progreso)') && !usoV.some(v => /te alcanza|álbum|logros/i.test(v)), 'lo que llega por WhatsApp usa «hasta tu día de pago (en Hoy)» y no trae logros ni álbum (6v8.109)');

  console.log('5. Lo que la encuesta real tiene y la propuesta no');
  const conV = await b.newPage(); await conV.route('https://wa.me/**', r => r.fulfill({ status: 200, body: 'ok' }));
  await conV.goto(url + '?v=8.0'); await conV.check('[name="tel"][value="iPhone"]');
  const [rq] = await Promise.all([conV.waitForRequest(r => r.url().startsWith('https://wa.me/'), { timeout: 5000 }).catch(() => null), conV.click('#send')]);
  const tv = rq ? decodeURIComponent(new URL(rq.url()).searchParams.get('text') || '') : '';
  ok(tv.startsWith('Encuesta Homecoming (8.0)'), '?v=8.0 llega al mensaje (E1): «' + tv.split('\n')[0] + '»');
  await conV.close();
  const sinCb = await b.newPage(); sinCb.on('pageerror', e => errs.push(String(e)));
  await sinCb.addInitScript(() => { Object.defineProperty(navigator, 'clipboard', { value: undefined }); document.execCommand = () => true; });
  await sinCb.goto(url); await sinCb.check('[name="tel"][value="Android"]'); await sinCb.click('#copy');
  ok((await sinCb.textContent('#status')).startsWith('Copiado'), 'sin navigator.clipboard copia con el plan B');
  await sinCb.close();
  const idx = fs.readFileSync(path.join(APP, 'index.html'), 'utf8');
  const ph = (src.match(/var PHONE='(\d+)'/) || [])[1], fb = (idx.match(/FB_PHONE\s*=\s*['"](\d+)['"]/) || [])[1];
  ok(ph && ph === fb, 'el número de la encuesta es el de la app (U4, prueba 9)' + (ph === fb ? '' : `: ${ph} / ${fb}`));
  ok(!/alpha|US\$2\.99|se mandan solas/.test(src), 'no aparecen «alpha», «US$2.99» ni «se mandan solas» (U4, prueba 9)');

  ok(errs.length === 0, 'sin errores de consola' + (errs.length ? ': ' + errs.join(' | ') : ''));
  await b.close();
  console.log(`\n${passes} de ${passes + fails} comprobaciones pasan`);
  process.exit(fails ? 1 : 0);
})();
