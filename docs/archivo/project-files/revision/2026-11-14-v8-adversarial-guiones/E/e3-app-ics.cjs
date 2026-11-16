// Atacante E · lado de la app: ¿un nombre de deuda malicioso produce un .ics roto o con propiedades inyectadas?
// Abre la app desde file:// con window.HC_API=localhost:8605, siembra deudas con nombres raros, llama a remindersICS(true)
// (el que sube al servidor) y a remindersICS() (el archivo de Android), y comprueba cada línea del .ics resultante.
// Además: sube el calendario de verdad al servidor local y mira si lo acepta; mide qué pasa con nombres de 10 000 caracteres.
// Uso: NODE_PATH=$(npm root -g) node e3-app-ics.cjs   (con servidor/local.mjs 8605 ya levantado)
const { chromium } = require('playwright');
const APP = 'file:///home/user/Homecoming/app/index.html';
const API = process.env.API || 'http://localhost:8605';
const NOMBRES = {
  'CRLF': 'Visa\r\nATTACH:http://ejemplo.invalid/x',
  'LF solo': 'Visa\nORGANIZER:mailto:a@ejemplo.invalid',
  'CR solo': 'Visa\rURL:http://ejemplo.invalid',
  'punto y coma': 'Visa; TRIGGER:PT0M',
  'coma': 'Visa, pago, urgente',
  'backslash': 'Visa\\n pago \\, urgente',
  'U+2028': 'Visa ATTACH:http://ejemplo.invalid',
  'U+0085 NEL': 'Visa\u0085ATTACH:http://ejemplo.invalid',
  'emoji': 'Tarjeta 💳🔥😀',
  'comillas y <>': 'Visa"><img src=x>',
  '10000 chars': 'A'.repeat(10000),
  'solo espacios raros': '  ',
  'inyecta END': 'Visa\r\nEND:VEVENT\r\nBEGIN:VEVENT\r\nSUMMARY:FALSO',
};
(async () => {
  const br = await chromium.launch();
  const ctx = await br.newContext({ viewport: { width: 390, height: 844 } });
  const pg = await ctx.newPage();
  const errs = [];
  pg.on('pageerror', e => errs.push(String(e.message).slice(0, 160)));
  pg.on('dialog', d => d.dismiss().catch(() => {}));
  await pg.addInitScript(a => { window.HC_API = a; }, API);
  await pg.goto(APP);
  await pg.waitForFunction(() => typeof render === 'function' && typeof remindersICS === 'function' && typeof loadDemo === 'function', null, { timeout: 30000 });

  const r = await pg.evaluate(async ([NOMBRES, API]) => {
    const salida = {};
    const analiza = (ics) => {
      if (ics === '') return { vacio: true };
      // desplegar líneas dobladas (continuación empieza con espacio)
      const crudas = ics.split('\r\n');
      const props = [];
      let eventos = 0, alarmas = 0;
      for (const L of crudas) {
        if (L.startsWith(' ')) continue;         // continuación
        const m = L.match(/^([A-Za-z0-9-]+)[;:]/);
        if (m) props.push(m[1].toUpperCase());
        if (L === 'BEGIN:VEVENT') eventos++;
        if (L === 'BEGIN:VALARM') alarmas++;
      }
      const PERM = new Set(['BEGIN', 'END', 'VERSION', 'PRODID', 'CALSCALE', 'METHOD', 'X-WR-CALNAME', 'REFRESH-INTERVAL', 'X-PUBLISHED-TTL', 'UID', 'DTSTAMP', 'DTSTART', 'DURATION', 'RRULE', 'SUMMARY', 'DESCRIPTION', 'ACTION', 'TRIGGER']);
      const fuera = [...new Set(props.filter(p => !PERM.has(p)))];
      const crLfSuelto = /[^\r]\n|\r[^\n]/.test(ics.replace(/\r\n/g, ''));  // tras quitar los CRLF buenos, ¿queda CR o LF?
      return { bytes: new TextEncoder().encode(ics).length, eventos, alarmas, propsFuera: fuera, crLfSuelto, primeras: crudas.slice(0, 2) };
    };
    for (const [etq, nombre] of Object.entries(NOMBRES)) {
      loadDemo('base');
      // una sola deuda con el nombre malicioso
      S.debts = [{ id: 'dx', name: nombre, type: 'loan', balance: 500000, apr: 30, min: 25000, ins: 0, due: 20 }];
      S.payday = 15;
      const sub = remindersICS(true);   // lo que sube al servidor
      const file = remindersICS(false); // el archivo de Android
      let subido = null;
      try {
        const id = [...crypto.getRandomValues(new Uint8Array(16))].map(x => x.toString(16).padStart(2, '0')).join('');
        const k = [...crypto.getRandomValues(new Uint8Array(32))].map(x => x.toString(16).padStart(2, '0')).join('');
        const resp = await fetch(API + '/api/cal/' + id + '?nuevo=1', { method: 'PUT', headers: { authorization: 'Bearer ' + k, 'content-type': 'text/calendar' }, body: sub });
        subido = resp.status;
      } catch (e) { subido = 'ERR ' + e.message; }
      salida[etq] = { nombreGuardado: S.debts[0].name.slice(0, 40), sub: analiza(sub), file: analiza(file), subido };
    }
    return salida;
  }, [NOMBRES, API]);

  for (const [etq, v] of Object.entries(r)) {
    const s = v.sub, f = v.file;
    const bandera = (s.propsFuera.length || s.crLfSuelto || s.eventos > 1) ? ' ⚠️' : '';
    console.log(`\n== ${etq} ==${bandera}`);
    console.log('  nombre guardado:', JSON.stringify(v.nombreGuardado));
    console.log('  sub  → bytes', s.bytes, 'eventos', s.eventos, 'alarmas', s.alarmas, 'propsFuera', JSON.stringify(s.propsFuera), 'crLfSuelto', s.crLfSuelto);
    console.log('  file → bytes', f.bytes, 'eventos', f.eventos, 'propsFuera', JSON.stringify(f.propsFuera), 'crLfSuelto', f.crLfSuelto);
    console.log('  servidor aceptó la subida con:', v.subido, v.subido === 200 ? '← el servidor lo guardó' : '');
  }
  console.log('\nerrores de página:', JSON.stringify(errs));
  await br.close();
})();
