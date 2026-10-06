import assert from 'node:assert/strict';
import { manejar, tiendaMemoria, VIDA, revisar } from './buzon.mjs';
import { nuevoPar, abrir } from './sobre.mjs';
import { cfg, ID, direccion, bancoFirmado, reenviar, falso, conCodigo, confirmacionGmail } from './cfg-demo.mjs';
const T = tiendaMemoria();
const tok = 'a'.repeat(64), tok2 = 'b'.repeat(64);
const H = 'http://x';
const call = (m, p, o = {}, ahora) => manejar(new Request(H + p, { method: m, headers: o.h || {}, body: o.b }), T, cfg, ahora);
const Auth = (t) => ({ authorization: 'Bearer ' + t });
const entrada = (raw, to = direccion, sec = cfg.secretoEntrada) => call('POST', '/api/correo/entrada', { h: { 'x-entrada': sec, 'x-to': to }, b: raw });

const par = await nuevoPar();
let r = await call('PUT', `/api/correo/m/${ID}`, { h: Auth(tok), b: JSON.stringify({ pub: par.pub }) }); assert.equal(r.status, 201);

// 1. Reenviado sin tocar: se guarda.
r = await entrada(reenviar(await bancoFirmado())); assert.equal(r.status, 201, 'banco reenviado sin tocar debe guardarse');
// 2. Nada legible en lo guardado.
const guardado = JSON.stringify([...T.M.entries()]);
for (const s of ['COMERCIO DEMO', '22,000', 'Notificación', 'persona@gmail']) assert.ok(!guardado.includes(s), 'se coló en claro: ' + s);
// 3. La app lo abre con SU llave.
r = await call('GET', `/api/correo/c/${ID}`, { h: Auth(tok) }); const lista = (await r.json()).correos; assert.equal(lista.length, 1);
const abierto = JSON.parse(await abrir(par.priv, lista[0].sobre, `${ID}/${lista[0].clave}`));
assert.equal(abierto.clase, 'banco'); assert.ok(abierto.texto.includes('Monto: CRC 22,000.00')); assert.equal(abierto.verificado.dmarc, 'pass');
// 4. Llave equivocada no abre.
await assert.rejects(abrir((await nuevoPar()).priv, lista[0].sobre, `${ID}/${lista[0].clave}`));
// 5. Falso (firmado por otro dominio): se descarta. Y el chequeo ingenuo «dkim=pass» lo habría dejado pasar.
const f = await falso();
const v = await revisar(f, cfg); assert.equal(v.dkim, 'pass'); assert.equal(v.alineado, false);
r = await entrada(f); assert.equal(r.status, 202); assert.equal((await r.json()).motivo, 'no-verificado');
// 6. Reenviado con el asunto cambiado (tipo «Fwd:»), como hace «Reenviar» de Outlook: se descarta.
r = await entrada(reenviar(await bancoFirmado()).replace('Subject: Notificación', 'Subject: Fwd: Notificación')); assert.equal((await r.json()).motivo, 'no-verificado');
// 7. Sin firma: se descarta.
r = await entrada((await import('./muestras.mjs')).crudo()); assert.equal((await r.json()).motivo, 'no-verificado');
// 8. Código de seguridad del banco: verdadero pero se descarta SIN guardar.
r = await entrada(reenviar(await conCodigo())); assert.equal((await r.json()).motivo, 'codigo');
// 9. Aviso de Gmail: se guarda como «confirmacion» y el teléfono saca el código.
r = await entrada(await confirmacionGmail()); assert.equal(r.status, 201); assert.equal((await r.json()).clase, 'confirmacion');
r = await call('GET', `/api/correo/c/${ID}`, { h: Auth(tok) }); const l2 = (await r.json()).correos; assert.equal(l2.length, 2);
const conf = JSON.parse(await abrir(par.priv, l2[1].sobre, `${ID}/${l2[1].clave}`)); assert.match(conf.texto, /Código de confirmación: 123456789/);
// 9b. Lo descartado se cuenta por buzón, sin contenido; el mismo Message-ID no entra dos veces.
r = await call('GET', `/api/correo/c/${ID}`, { h: Auth(tok) }); const dsc = (await r.json()).descartados;
assert.equal(dsc.noverificado, 3); assert.equal(dsc.codigo, 1);
r = await entrada(reenviar(await bancoFirmado())); assert.equal((await r.json()).motivo, 'repetido');
// 10. Accesos que deben fallar.
assert.equal((await entrada(reenviar(await bancoFirmado()), direccion, 'otro-secreto')).status, 401);
assert.equal((await entrada(reenviar(await bancoFirmado()), 'zzzzzzzzzzzzzzzzzzzz@entrada.homecoming.example')).status, 404);
assert.equal((await call('GET', `/api/correo/c/${ID}`, { h: Auth(tok2) })).status, 401);
assert.equal((await call('PUT', `/api/correo/m/${ID}`, { h: Auth(tok2), b: JSON.stringify({ pub: par.pub }) })).status, 401);
assert.equal((await call('GET', `/api/correo/c/${ID}`)).status, 401);
assert.equal((await entrada(Buffer.alloc(300 * 1024, 65))).status, 413);
// 11. Subdirección con + (correo+algo@) funciona igual.
r = await entrada(reenviar(await bancoFirmado({ id: '<otro@banco-demo.example>' })), `${ID}+x@entrada.homecoming.example`); assert.equal(r.status, 201);
// 12. La app borra lo leído; lo no leído vence a los 7 días.
r = await call('DELETE', `/api/correo/c/${ID}/${l2[0].clave}`, { h: Auth(tok) }); assert.equal(r.status, 204);
r = await call('GET', `/api/correo/c/${ID}`, { h: Auth(tok) }, Date.now() + VIDA + 1000); assert.equal((await r.json()).correos.length, 0);
// 13. Contadores sin contenido.
const cont = [...T.M.keys()].filter(k => k.startsWith('n/')).map(k => k.split('/')[2] + '=' + JSON.parse(T.M.get(k)).n).sort();
// 14. Borrar el buzón borra todo.
r = await call('DELETE', `/api/correo/m/${ID}`, { h: Auth(tok) }); assert.equal(r.status, 204);
assert.deepEqual([...T.M.keys()].filter(k => !k.startsWith('n/')), []);
console.log('OK test-buzon. contadores:', cont.join(' '));
