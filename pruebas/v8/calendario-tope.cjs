// spec 6v8.11 g (S2 de la revisión de seguridad, 14 nov): tope a los calendarios nuevos y borrado de los que no se usan en 90 días;
// la huella del IP con una sal secreta de cada día, borrada al día siguiente (caso 8).
// Corre la lógica de servidor/calendario.mjs con la tienda en memoria de servidor/boveda.mjs (la misma que usa servidor/local.mjs).
// Uso (desde pruebas/): node v8/calendario-tope.cjs   · BASE=ruta/a/calendario.mjs prueba otro archivo (el de antes tiene que fallar)
const path = require('path'), fs = require('fs');
const fallas = []; let casos = 0;
const ok = (c, m) => { casos++; if (!c) fallas.push(m); };
const ICS = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Homecoming//ES', 'BEGIN:VEVENT', 'UID:a@h', 'DTSTAMP:20261114T100000Z', 'DTSTART:20261120T150000Z',
  'SUMMARY:Tarjeta', 'END:VEVENT', 'END:VCALENDAR'].join('\r\n') + '\r\n';
const hex = n => [...Array(n)].map(() => '0123456789abcdef'[Math.floor(Math.random() * 16)]).join('');

(async () => {
  const CAL = process.env.BASE ? path.resolve(process.env.BASE) : path.join(__dirname, '..', '..', 'servidor', 'calendario.mjs');
  const M = await import('file://' + CAL), manejar = M.manejar;
  ok(typeof M.limpiar === 'function', 'calendario.mjs no tiene limpiar()');
  const limpiar = M.limpiar || (async () => 0);
  const { tiendaMemoria } = await import('file://' + path.join(__dirname, '..', '..', 'servidor', 'boveda.mjs'));
  const T = tiendaMemoria();
  const T0 = Date.parse('2026-11-14T10:05:00Z');
  const pedir = (met, id, k, { nuevo, ip, ahora, cuerpo } = {}) => manejar(new Request(`http://x/api/cal/${id}${met === 'GET' ? '.ics' : ''}${nuevo ? '?nuevo=1' : ''}`,
    { method: met, headers: k ? { authorization: 'Bearer ' + k } : {}, body: met === 'PUT' ? (cuerpo || ICS) : undefined }), T, { ip, ahora: ahora || T0 });
  const crear = async (ip, ahora) => { const id = hex(32), k = hex(64); const r = await pedir('PUT', id, k, { nuevo: 1, ip, ahora }); return { id, k, s: r.status, e: r.status === 429 ? (await r.json()).error : null }; };
  const calendarios = () => [...T.M.keys()].filter(x => x.startsWith('c/')).length;

  // 1 · 20 por hora desde el mismo IP; el 21 da 429 «tope» y no guarda nada
  const a = []; for (let i = 0; i < 20; i++) a.push(await crear('200.1.1.1'));
  ok(a.every(x => x.s === 200), `los 20 primeros del mismo IP: ${a.map(x => x.s).join(',')}`);
  const a21 = await crear('200.1.1.1');
  ok(a21.s === 429 && a21.e === 'tope', `el 21 del mismo IP dio ${a21.s} ${a21.e}, se esperaba 429 tope`);
  ok(calendarios() === 20, `hay ${calendarios()} calendarios, se esperaban 20`);
  ok(![...T.M.keys()].some(x => x.includes('200.1.1.1')), 'el IP quedó guardado en una clave');
  ok(![...T.M.values()].some(v => v.d.includes('200.1.1.1')), 'el IP quedó guardado en un dato');
  // 2 · otro IP sí crea; la hora siguiente el primero vuelve a crear
  ok((await crear('200.2.2.2')).s === 200, 'otro IP no pudo crear');
  ok((await crear('200.1.1.1', T0 + 3600e3)).s === 200, 'en la hora siguiente el mismo IP no pudo crear');
  // 3 · actualizar, leer y borrar uno que existe no cuentan contra el tope
  const u = a[0];
  for (let i = 0; i < 3; i++) ok((await pedir('PUT', u.id, u.k, { ip: '200.1.1.1' })).status === 200, 'actualizar uno que existe dio otro estado (lleno el tope)');
  ok((await pedir('GET', u.id, null, { ip: '200.1.1.1' })).status === 200, 'leer uno que existe no dio 200');
  ok((await pedir('DELETE', a[1].id, a[1].k, { ip: '200.1.1.1' })).status === 204, 'borrar uno que existe no dio 204');
  // 4 · el día lleno: 300 en todo el sitio, y el 301 da 429 a cualquiera
  const T1 = Date.parse('2026-11-15T03:00:00Z'); let n = 0;
  for (let i = 0; n < 300 && i < 400; i++) { const r = await crear('10.0.' + Math.floor(i / 20) + '.' + (i % 20), T1); if (r.s === 200) n++; }
  ok(n === 300, `el 15 de noviembre se crearon ${n}, se esperaban 300`);
  const lleno = await crear('172.16.0.1', T1);
  ok(lleno.s === 429 && lleno.e === 'tope', `con el día lleno un IP nuevo dio ${lleno.s}`);
  ok((await crear('172.16.0.1', Date.parse('2026-11-16T03:00:00Z'))).s === 200, 'al día siguiente no se pudo crear');
  // 5 · usar renueva el día: leer y cambiar guardan «u» (una vez por día)
  const v = await crear('9.9.9.9'), dato = id => { const x = T.M.get('c/' + id); return x ? JSON.parse(x.d) : {}; };
  ok(v.s === 200, `crear desde 9.9.9.9 dio ${v.s}`);
  ok(dato(v.id).u === '2026-11-14', `al crear, u = ${dato(v.id).u}`);
  await pedir('GET', v.id, null, { ahora: Date.parse('2027-01-10T12:00:00Z') });
  ok(dato(v.id).u === '2027-01-10', `leer el 10 ene no guardó el día (u = ${dato(v.id).u})`);
  await pedir('PUT', v.id, v.k, { ahora: Date.parse('2027-02-01T12:00:00Z') });
  ok(dato(v.id).u === '2027-02-01', `cambiarlo el 1 feb no guardó el día (u = ${dato(v.id).u})`);
  ok((await (await pedir('GET', v.id, null, { ahora: Date.parse('2027-02-01T13:00:00Z') })).text()).startsWith('BEGIN:VCALENDAR'), 'después de guardar el día el .ics ya no se lee');
  // 6 · limpiar: a los 90 días sin uso se queda, a los 91 se borra; uno sin «u» no se borra la primera vez; los contadores viejos se van
  const T2 = new Map(); const L = tiendaMemoria();
  const pon = (id, u) => L.set('c/' + id, u ? { h: 'x', ics: ICS, u } : { h: 'x', ics: ICS });
  await pon('a'.repeat(32), '2026-08-16'); await pon('b'.repeat(32), '2026-08-15'); await pon('c'.repeat(32), null);
  await L.set('n/d/2026-11-13', { n: 5 }); await L.set('n/d/2026-11-14', { n: 5 }); await L.set('n/h/2026-11-14T08/ab', { n: 1 }); await L.set('n/h/2026-11-14T10/ab', { n: 1 });
  const hoy = Date.parse('2026-11-14T10:30:00Z');   // 2026-08-16 + 90 días = 2026-11-14
  const b1 = await limpiar(L, hoy);
  ok(L.M.has('c/' + 'a'.repeat(32)), 'limpiar borró uno con 90 días sin uso');
  ok(!L.M.has('c/' + 'b'.repeat(32)), 'limpiar no borró uno con 91 días sin uso');
  ok(L.M.has('c/' + 'c'.repeat(32)) && JSON.parse(L.M.get('c/' + 'c'.repeat(32)).d).u === '2026-11-14', 'uno sin día guardado se borró o no tomó el día de hoy');
  ok(b1 === 1, `limpiar dijo ${b1} borrados, se esperaba 1`);
  ok(!L.M.has('n/d/2026-11-13') && L.M.has('n/d/2026-11-14'), 'los contadores del día no quedaron bien (el de ayer se va, el de hoy queda)');
  ok(!L.M.has('n/h/2026-11-14T08/ab') && L.M.has('n/h/2026-11-14T10/ab'), 'los contadores de la hora no quedaron bien');
  await limpiar(L, Date.parse('2027-02-13T10:00:00Z'));   // 91 días después del 14 nov
  ok(!L.M.has('c/' + 'c'.repeat(32)), 'el que no tenía día no se borró 91 días después');
  // 8 · la huella del IP (arreglo del 14 nov): HMAC con una sal al azar de cada día, guardada en la tienda y borrada al día siguiente.
  //     Un SHA-256 sin secreto se revierte probando todos los IP: con la huella de antes estos casos fallan.
  const crypto = require('crypto'), sha = t => crypto.createHash('sha256').update(t).digest('hex');
  const huellasDe = t => [...t.M.keys()].filter(x => x.startsWith('n/h/')).map(x => x.split('/')[3]);
  const H = tiendaMemoria(), H2 = tiendaMemoria(), D1 = Date.parse('2026-11-20T10:00:00Z'), D2 = Date.parse('2026-11-21T10:00:00Z');
  const ponerEn = async (t, ip, ahora) => (await manejar(new Request(`http://x/api/cal/${hex(32)}?nuevo=1`, { method: 'PUT', headers: { authorization: 'Bearer ' + hex(64) }, body: ICS }), t, { ip, ahora })).status;
  ok(await ponerEn(H, '201.5.5.5', D1) === 200 && await ponerEn(H2, '201.5.5.5', D1) === 200, 'crear para comparar huellas no dio 200');
  const h1 = huellasDe(H), h2 = huellasDe(H2), crudas = ['ip:201.5.5.5', '201.5.5.5'].map(x => sha(x).slice(0, 32));
  ok(h1.length === 1 && h2.length === 1, `se esperaba una huella en cada tienda (hay ${h1.length} y ${h2.length})`);
  ok(!h1.some(x => crudas.includes(x)), 'la huella del IP es su SHA-256 sin secreto: se revierte probando todos los IP');
  ok(h1[0] !== h2[0], 'el mismo IP el mismo día da la misma huella en dos servidores: la huella no lleva un secreto al azar');
  const sal1 = H.M.get('s/2026-11-20'); ok(sal1 && /^[0-9a-f]{64}$/.test(JSON.parse(sal1.d).s), 'la sal del 20 nov no está en la tienda (s/2026-11-20, 32 bytes)');
  const fuente = fs.readFileSync(CAL, 'utf8');
  ok(/getRandomValues/.test(fuente) && !/[0-9a-f]{64}/i.test(fuente.replace(/\{64\}/g, '')) && !/process\.env/.test(fuente), 'la sal no sale del azar en el servidor (o hay una fija o de una variable en el código)');
  ok(await ponerEn(H, '201.5.5.5', D1 + 1800e3) === 200 && new Set(huellasDe(H)).size === 1, 'el mismo IP el mismo día cambió de huella: el tope por hora no lo cuenta');
  ok(await ponerEn(H, '201.5.5.5', D2) === 200, 'crear al día siguiente no dio 200');
  const dia2 = [...H.M.keys()].filter(x => x.startsWith('n/h/2026-11-21')).map(x => x.split('/')[3]);
  ok(dia2.length === 1 && dia2[0] !== h1[0], 'el mismo IP al día siguiente tiene la misma huella: la sal no cambia cada día');
  // la primera huella del día borra la sal de ayer y las huellas de ayer, aunque no haya corrido la limpieza
  ok(!H.M.has('s/2026-11-20'), 'la sal del 20 nov sigue el 21 después de la primera huella del día');
  ok(!huellasDe(H).includes(h1[0]), 'la huella del 20 nov sigue el 21 después de la primera huella del día');
  // la limpieza diaria borra la huella a más tardar al día siguiente: huellas de las 23 h y la sal de ayer
  const Lh = tiendaMemoria();
  await Lh.set('s/2026-11-21', { s: hex(64) }); await Lh.set('s/2026-11-22', { s: hex(64) });
  await Lh.set('n/h/2026-11-21T23/' + hex(32), { n: 3 }); await Lh.set('n/h/2026-11-21T00/' + hex(32), { n: 1 }); await Lh.set('n/d/2026-11-21', { n: 4 });
  await limpiar(Lh, Date.parse('2026-11-22T00:05:00Z'));   // la corrida de @daily (medianoche UTC)
  ok(![...Lh.M.keys()].some(x => x.includes('2026-11-21')), `después de la limpieza del 22 quedan claves del 21: ${[...Lh.M.keys()].filter(x => x.includes('2026-11-21')).join(', ')}`);
  ok(Lh.M.has('s/2026-11-22'), 'la limpieza borró la sal de hoy');
  // 7 · la función de Netlify pasa el IP y tiene rateLimit; la limpieza está programada
  const fn = fs.readFileSync(path.join(__dirname, '..', '..', 'netlify', 'functions', 'cal.mjs'), 'utf8');
  ok(/context\s*&&\s*context\.ip/.test(fn), 'cal.mjs no le pasa context.ip a manejar');
  ok(/rateLimit:\s*\{\s*windowLimit:\s*60,\s*windowSize:\s*60,\s*aggregateBy:\s*\['ip',\s*'domain'\]/.test(fn), 'cal.mjs sin rateLimit de 60 por minuto por IP');
  const lp = path.join(__dirname, '..', '..', 'netlify', 'functions', 'cal-limpiar.mjs');
  ok(fs.existsSync(lp) && /schedule:\s*'@daily'/.test(fs.readFileSync(lp, 'utf8')) && /limpiar\(/.test(fs.readFileSync(lp, 'utf8')), 'falta cal-limpiar.mjs programada una vez al día');
  console.log(`${casos - fallas.length} de ${casos} · calendario: tope a los nuevos y borrado sin uso (spec 6v8.11 g)`);
  for (const f of fallas.slice(0, 20)) console.log(' ✗ ' + f);
  process.exit(fallas.length ? 1 : 0);
})().catch(e => { console.log('0 de 1 · se cayó: ' + String(e && e.message || e).slice(0, 200)); process.exit(1); });
