// Atacante E · ¿el calendario que ARMA la app de verdad pasa el validador del servidor, en los dos ejemplos y tipos?
// Si NO pasara, la suscripción quedaría en silencio sin actualizarse (el usuario cree que sus recordatorios se actualizan y no).
// Abre la app, para cada ejemplo arma remindersICS(true) y lo sube al servidor local; además prueba un nombre de 40 (tope del input) con cada caracter raro.
// Uso: NODE_PATH=$(npm root -g) node e4-app-valida.cjs
const { chromium } = require('playwright');
const APP = 'file:///home/user/Homecoming/app/index.html';
const API = process.env.API || 'http://localhost:8605';
(async () => {
  const br = await chromium.launch();
  const pg = await (await br.newContext({ viewport: { width: 390, height: 844 } })).newPage();
  pg.on('dialog', d => d.dismiss().catch(() => {}));
  await pg.addInitScript(a => { window.HC_API = a; }, API);
  await pg.goto(APP);
  await pg.waitForFunction(() => typeof remindersICS === 'function' && typeof loadDemo === 'function', null, { timeout: 30000 });
  const sube = async (etq) => pg.evaluate(async ([etq, API]) => {
    const ics = remindersICS(true);
    const id = [...crypto.getRandomValues(new Uint8Array(16))].map(x => x.toString(16).padStart(2, '0')).join('');
    const k = [...crypto.getRandomValues(new Uint8Array(32))].map(x => x.toString(16).padStart(2, '0')).join('');
    const r = await fetch(API + '/api/cal/' + id + '?nuevo=1', { method: 'PUT', headers: { authorization: 'Bearer ' + k, 'content-type': 'text/calendar' }, body: ics });
    return { etq, bytes: new TextEncoder().encode(ics).length, st: r.status };
  }, [etq, API]);
  const res = [];
  for (const demo of ['base', 'cuotas']) {
    res.push(await pg.evaluate(d => { loadDemo(d); }, demo) || await sube('ejemplo ' + demo));
  }
  // nombre de 40 caracteres (tope del input) con cada caracter raro, UI-realista
  const raros40 = {
    'coma×': 'Tarjeta,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,',
    'punto y coma×': 'Tarjeta;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;',
    'backslash×': 'Tarjeta\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\',
    'emoji×': 'Tarjeta💳💳💳💳💳💳💳💳💳💳💳💳💳💳💳💳',
    'árabe RTL': 'بطاقة بطاقة بطاقة بطاقة بطاقة بطاقة بطاقة',
  };
  for (const [etq, nombre] of Object.entries(raros40)) {
    await pg.evaluate(n => { loadDemo('base'); S.debts = [{ id: 'dx', name: n, type: 'loan', balance: 500000, apr: 30, min: 25000, ins: 0, due: 20 }]; }, nombre);
    res.push(await sube('nombre40 ' + etq));
  }
  for (const r of res) console.log((r.st === 200 ? 'OK   ' : 'BLOQUEA ') + (r.etq || '').padEnd(24), '→', r.st, 'bytes', r.bytes);
  await br.close();
})();
