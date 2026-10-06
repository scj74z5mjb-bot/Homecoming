// Pruebas del lado Node 22. Uso: node prueba-node.mjs   (sale con código 1 si algo falla)
import assert from 'node:assert/strict';
import nodeCrypto from 'node:crypto';
import { generarPar, sellar, abrir, aB64, deB64, exportarPar, cargarPar } from './sellado.mjs';
import { manejar, tiendaMemoria, LIMITES } from './buzon.mjs';
import { correoBAC } from './muestra.mjs';

let ok = 0, fallos = 0; const sal = {};
const SAL = (x) => process.stdout.write(x + '\n');
async function t(nombre, f) { try { await f(); ok++; SAL('  ok  ' + nombre); } catch (e) { fallos++; SAL('  MAL ' + nombre + ' → ' + e.message.split('\n')[0]); } }
async function falla(promesa, msg) { let e = null; try { await promesa; } catch (x) { e = x; } assert.ok(e, msg || 'tenía que fallar y no falló'); return e; }
const TD = new TextDecoder(), TE = new TextEncoder();
const AAD = 'hc-buzon-v1|' + '0'.repeat(32) + '|1760000000000-abcd1234';

// ---- opener independiente con node:crypto (no WebCrypto): comprueba que el formato no es un espejo de sí mismo
async function abrirIndependiente(par, sobre, aad) {
  const ver = sobre[0], largo = ver === 1 ? 65 : 32, ef = Buffer.from(sobre.slice(1, 1 + largo)), ct = Buffer.from(sobre.slice(1 + largo));
  const jwk = await crypto.subtle.exportKey('jwk', par.priv); let secreto;
  if (ver === 1) { const e = nodeCrypto.createECDH('prime256v1'); e.setPrivateKey(Buffer.from(jwk.d, 'base64url')); secreto = e.computeSecret(ef); }
  else {
    const priv = nodeCrypto.createPrivateKey({ key: jwk, format: 'jwk' });
    const pubEf = nodeCrypto.createPublicKey({ key: { kty: 'OKP', crv: 'X25519', x: ef.toString('base64url') }, format: 'jwk' });
    secreto = nodeCrypto.diffieHellman({ privateKey: priv, publicKey: pubEf });
  }
  const bits = Buffer.from(nodeCrypto.hkdfSync('sha256', secreto, Buffer.concat([ef, Buffer.from(par.pub)]), Buffer.from('homecoming-buzon-v1|' + (ver === 1 ? 'P-256' : 'X25519')), 44));
  const d = nodeCrypto.createDecipheriv('aes-256-gcm', bits.subarray(0, 32), bits.subarray(32), { authTagLength: 16 });
  d.setAAD(Buffer.from(aad)); d.setAuthTag(ct.subarray(ct.length - 16));
  return Buffer.concat([d.update(ct.subarray(0, ct.length - 16)), d.final()]);
}

console.log('== 1. Sellar y abrir (Node ↔ Node), P-256 y X25519');
const correo = TE.encode(correoBAC());
for (const ver of [1, 2]) {
  const nom = ver === 1 ? 'P-256' : 'X25519';
  const par = await generarPar(ver, true), otro = await generarPar(ver, true);
  const sobre = await sellar(ver, par.pub, correo, AAD);
  await t(`${nom}: abre con la llave correcta`, async () => assert.deepEqual(await abrir(par.priv, par.pub, sobre, AAD), correo));
  await t(`${nom}: abre con un lector hecho con node:crypto (independiente de WebCrypto)`, async () => assert.deepEqual(new Uint8Array(await abrirIndependiente(par, sobre, AAD)), correo));
  await t(`${nom}: la llave guardada como texto (JWK) y cargada sin permiso de exportar abre igual; y esa copia ya no se exporta`, async () => {
    const guardada = JSON.parse(JSON.stringify(await exportarPar(par))), cargada = await cargarPar(guardada);
    assert.deepEqual(await abrir(cargada.priv, cargada.pub, sobre, AAD), correo); await falla(crypto.subtle.exportKey('jwk', cargada.priv));
  });
  await t(`${nom}: FALLA con la llave equivocada`, async () => { await falla(abrir(otro.priv, otro.pub, sobre, AAD)); await falla(abrir(otro.priv, par.pub, sobre, AAD)); });
  await t(`${nom}: FALLA con otro AAD (otro buzón u otro aviso)`, async () => { await falla(abrir(par.priv, par.pub, sobre, AAD.replace('abcd', 'abce'))); });
  await t(`${nom}: FALLA si se cambia UN byte, en cada una de las ${sobre.length} posiciones`, async () => {
    let abiertos = 0;
    for (let i = 0; i < sobre.length; i++) { const x = sobre.slice(); x[i] ^= 1; try { await abrir(par.priv, par.pub, x, AAD); abiertos++; } catch {} }
    assert.equal(abiertos, 0, abiertos + ' alteraciones se abrieron');
  });
  await t(`${nom}: FALLA si se corta el final`, async () => falla(abrir(par.priv, par.pub, sobre.slice(0, sobre.length - 1), AAD)));
  await t(`${nom}: dos sellados del mismo texto son distintos (llave efímera nueva)`, async () => { const b = await sellar(ver, par.pub, correo, AAD); assert.notDeepEqual(b, sobre); });
  await t(`${nom}: una pública inventada (punto fuera de la curva / largo malo) no sirve para sellar`, async () => {
    const mala = par.pub.slice(); mala[mala.length - 1] ^= 0xff; mala[mala.length - 2] ^= 0x55;
    if (ver === 1) await falla(sellar(ver, mala, correo, AAD)); // X25519 acepta cualquier 32 bytes por diseño; el largo sí se revisa
    await falla(sellar(ver, par.pub.slice(0, 20), correo, AAD));
  });
}

console.log('== 2. Medidas (Node 22)');
{
  const par = await generarPar(1, true), par2 = await generarPar(2, true);
  const cuerpoJSON = TE.encode(JSON.stringify({ de: 'notificacion@baccredomatic.com', asunto: 'Notificación de transacción', texto: correoBAC(), recibido: '2026-10-05T19:04:11-06:00' }));
  sal.bytesCorreo = cuerpoJSON.length;
  for (const [nom, ver, p] of [['P-256', 1, par], ['X25519', 2, par2]]) {
    const sobre = await sellar(ver, p.pub, cuerpoJSON, AAD);
    const N = 300; let t0 = performance.now(); for (let i = 0; i < N; i++) await sellar(ver, p.pub, cuerpoJSON, AAD); const ms = (performance.now() - t0) / N;
    t0 = performance.now(); for (let i = 0; i < N; i++) await abrir(p.priv, p.pub, sobre, AAD); const msA = (performance.now() - t0) / N;
    const b64 = aB64(sobre);
    sal[nom] = { entrada: cuerpoJSON.length, sobre: sobre.length, sobreB64: b64.length, extra: sobre.length - cuerpoJSON.length, msSellarNode: +ms.toFixed(3), msAbrirNode: +msA.toFixed(3) };
  }
  console.log(JSON.stringify(sal));
}

console.log('== 3. Servidor (manejar) con tienda en memoria');
const logs = []; const orig = { log: console.log, warn: console.warn, error: console.error, info: console.info };
const capturar = () => { for (const k of Object.keys(orig)) console[k] = (...a) => logs.push(a.join(' ')); };
const soltar = () => Object.assign(console, orig);
const U = (id, sub = '') => `http://x/api/buzon/${id}${sub ? '/' + sub : ''}`;
const hex = (n) => [...crypto.getRandomValues(new Uint8Array(n))].map(x => x.toString(16).padStart(2, '0')).join('');
const sha = async (s) => [...new Uint8Array(await crypto.subtle.digest('SHA-256', TE.encode(s)))].map(x => x.toString(16).padStart(2, '0')).join('');
const R = (url, metodo, tok, cuerpo) => new Request(url, { method: metodo, headers: { ...(tok ? { authorization: 'Bearer ' + tok } : {}), 'content-type': 'application/json' }, body: cuerpo === undefined ? undefined : (typeof cuerpo === 'string' || cuerpo instanceof Uint8Array ? cuerpo : JSON.stringify(cuerpo)) });
{
  const T = tiendaMemoria(), id = hex(16), dep = hex(32), rec = hex(32), ahora = 1_760_000_000_000;
  const par = await generarPar(1, true);
  const M = (req, a = ahora) => manejar(req, T, a);
  capturar();
  await t('registrar: 201; repetir el mismo id: 409', async () => {
    const cuerpo = { ver: 1, pub: aB64(par.pub), dep: await sha(dep), rec: await sha(rec) };
    assert.equal((await M(R(U(id), 'PUT', null, cuerpo))).status, 201);
    assert.equal((await M(R(U(id), 'PUT', null, cuerpo))).status, 409);
  });
  await t('registrar: pública que no es de la curva → 400; sin huellas → 400; dep = rec → 400', async () => {
    const mala = par.pub.slice(); mala[40] ^= 0xff;
    assert.equal((await M(R(U(hex(16)), 'PUT', null, { ver: 1, pub: aB64(mala), dep: await sha('a'), rec: await sha('b') }))).status, 400);
    assert.equal((await M(R(U(hex(16)), 'PUT', null, { ver: 1, pub: aB64(par.pub) }))).status, 400);
    assert.equal((await M(R(U(hex(16)), 'PUT', null, { ver: 1, pub: aB64(par.pub), dep: await sha('a'), rec: await sha('a') }))).status, 400);
  });
  let nuevoTok = null; const aviso = correoBAC();
  const depositar = (tok, cuerpo = aviso, a = ahora) => M(R('http://x/api/depositar', 'POST', tok, cuerpo), a);
  await t('depositar con token de depósito: 202', async () => assert.equal((await depositar(dep)).status, 202));
  await t('depositar SIN token, con token malo o con el token de recoger: 401', async () => {
    assert.equal((await depositar(null)).status, 401); assert.equal((await depositar(hex(32))).status, 401); assert.equal((await depositar(rec)).status, 401);
  });
  await t('lo guardado NO contiene el texto del aviso (ni «Monto», ni el comercio, ni el nombre del banco)', async () => {
    const todo = [...T.M.values()].map(v => v.d).join('\n');
    for (const palabra of ['Monto', 'SUPER MERCADO', 'BAC', 'Notificaci', '1234']) assert.ok(!todo.includes(palabra), 'aparece «' + palabra + '» en lo guardado');
  });
  await t('CONTROL: el mismo detector SÍ ve el texto si guardáramos en claro (opción c), o sea que la prueba anterior puede fallar', async () => {
    const claro = tiendaMemoria(); await claro.set('a/x/1', { s: aviso });
    const todo = [...claro.M.values()].map(v => v.d).join('\n'); assert.ok(todo.includes('Monto') && todo.includes('SUPER MERCADO'));
  });
  await t('recoger con token de recoger: el sobre abre y es el aviso; con token de depósito o malo: 401', async () => {
    assert.equal((await M(R(U(id, 'avisos'), 'GET', dep))).status, 401); assert.equal((await M(R(U(id, 'avisos'), 'GET', hex(32)))).status, 401); assert.equal((await M(R(U(id, 'avisos'), 'GET', null))).status, 401);
    const r = await (await M(R(U(id, 'avisos'), 'GET', rec))).json();
    assert.equal(r.avisos.length, 1); const a = r.avisos[0];
    assert.equal(TD.decode(await abrir(par.priv, par.pub, deB64(a.s), `hc-buzon-v1|${id}|${a.n}`)), aviso);
    sal.avisoNId = a.n;
  });
  await t('un sobre movido a OTRO buzón o a otro número de aviso no abre (AAD)', async () => {
    const r = await (await M(R(U(id, 'avisos'), 'GET', rec))).json(), a = r.avisos[0];
    await falla(abrir(par.priv, par.pub, deB64(a.s), `hc-buzon-v1|${hex(16)}|${a.n}`)); await falla(abrir(par.priv, par.pub, deB64(a.s), `hc-buzon-v1|${id}|${a.n.slice(0, -1) + (a.n.endsWith('0') ? '1' : '0')}`));
  });
  await t('recoger dos veces da lo mismo hasta que el teléfono borra; borrar se puede repetir', async () => {
    const r1 = await (await M(R(U(id, 'avisos'), 'GET', rec))).json(), r2 = await (await M(R(U(id, 'avisos'), 'GET', rec))).json();
    assert.deepEqual(r1, r2);
    assert.equal((await M(R(U(id, 'borrar'), 'POST', rec, { n: [r1.avisos[0].n] }))).status, 200);
    assert.equal((await M(R(U(id, 'borrar'), 'POST', rec, { n: [r1.avisos[0].n] }))).status, 200);
    assert.equal((await (await M(R(U(id, 'avisos'), 'GET', rec))).json()).avisos.length, 0);
    assert.equal((await M(R(U(id, 'borrar'), 'POST', dep, { n: [r1.avisos[0].n] }))).status, 401);
    assert.equal((await M(R(U(id, 'borrar'), 'POST', rec, { n: ['../b/' + id] }))).status, 400);
  });
  await t('tope de tamaño: 64 KiB entra, 64 KiB + 1 → 413; cuerpo vacío → 413', async () => {
    assert.equal((await depositar(dep, new Uint8Array(LIMITES.CUERPO))).status, 202);
    assert.equal((await depositar(dep, new Uint8Array(LIMITES.CUERPO + 1))).status, 413);
    assert.equal((await depositar(dep, new Uint8Array(0))).status, 413);
    const lim = await (await M(R(U(id, 'avisos'), 'GET', rec))).json(); await M(R(U(id, 'borrar'), 'POST', rec, { n: lim.avisos.map(a => a.n) }));
  });
  await t('tope de cantidad: entran 103 y quedan 100 (el más viejo sale); el 101 no da error', async () => {
    let estados = []; for (let i = 0; i < LIMITES.AVISOS + 3; i++) estados.push((await depositar(dep, 'x' + i, ahora + i)).status);
    assert.ok(estados.every(s => s === 202));
    const claves = [...T.M.keys()].filter(k => k.startsWith('a/' + id + '/')).sort();
    assert.equal(claves.length, LIMITES.AVISOS); assert.ok(claves[0].startsWith('a/' + id + '/' + String(ahora + 3).padStart(13, '0')), 'se fueron los 3 más viejos');
    const p1 = await (await M(R(U(id, 'avisos'), 'GET', rec, undefined), ahora + 100)).json();
    assert.equal(p1.avisos.length, LIMITES.PAGINA); assert.equal(p1.mas, true);
    assert.equal((await M(R(U(id, 'borrar'), 'POST', rec, { n: new Array(LIMITES.PAGINA + 1).fill('1760000000000-abcdef12') }), ahora + 100)).status, 400);
    await M(R(U(id, 'borrar'), 'POST', rec, { n: p1.avisos.map(a => a.n) }), ahora + 100);
    assert.equal((await (await M(R(U(id, 'avisos'), 'GET', rec), ahora + 100)).json()).avisos.length, LIMITES.PAGINA);
  });
  await t('vencimiento: a los 14 días el aviso ya no sale y se borra del almacén; a 14 días menos 1 ms todavía sale', async () => {
    const antes = await (await M(R(U(id, 'avisos'), 'GET', rec), ahora + LIMITES.VIDA - 1000)).json(); assert.ok(antes.avisos.length > 0);
    const despues = await (await M(R(U(id, 'avisos'), 'GET', rec), ahora + LIMITES.VIDA + 400)).json(); assert.equal(despues.avisos.length, 0);
    assert.equal([...T.M.keys()].filter(k => k.startsWith('a/' + id)).length, 0, 'quedaron vencidos en el almacén');
  });
  await t('cambiar el token de depósito: el viejo deja de servir, el nuevo sirve; con token de depósito no se puede cambiar', async () => {
    const nuevo = hex(32); nuevoTok = nuevo;
    assert.equal((await M(R(U(id, 'dep'), 'PUT', dep, { dep: await sha(nuevo) }))).status, 401);
    assert.equal((await M(R(U(id, 'dep'), 'PUT', rec, { dep: await sha(nuevo) }))).status, 200);
    assert.equal((await depositar(dep, 'viejo', ahora + 1e9)).status, 401); assert.equal((await depositar(nuevo, 'nuevo', ahora + 1e9)).status, 202);
    assert.equal([...T.M.keys()].filter(k => k.startsWith('d/')).length, 1, 'el índice viejo no se borró');
  });
  await t('estado: GET del buzón con token de recoger da pública y cuántos esperan; DELETE lo borra todo', async () => {
    const e = await (await M(R(U(id), 'GET', rec), ahora + 1e9)).json(); assert.equal(e.pub, aB64(par.pub)); assert.equal(e.avisos, 1);
    assert.equal((await M(R(U(id), 'DELETE', dep))).status, 401);
    assert.equal((await M(R(U(id), 'DELETE', rec))).status, 204); assert.equal([...T.M.keys()].filter(k => k.includes(id)).length, 0); assert.equal([...T.M.keys()].filter(k => k.startsWith('d/')).length, 0, 'quedó un índice de depósito');
    assert.equal((await depositar(nuevoTok, 'x', ahora + 1e9)).status, 401, 'un token de un buzón borrado no sirve');
    assert.equal((await M(R(U(id), 'GET', rec))).status, 401);
  });
  await t('ruta rara o id con mayúsculas / largo malo → 404', async () => { assert.equal((await M(R('http://x/api/buzon/ABC', 'GET', rec))).status, 404); assert.equal((await M(R(U(id) + '/../x', 'GET', rec))).status, 404); });
  soltar();
  await t('el servidor no escribió NADA en console durante todas las pruebas', async () => assert.equal(logs.length, 0, logs.slice(0, 3).join(' | ')));
}
console.log(`\n${ok} bien, ${fallos} mal`); console.log('SALIDA ' + JSON.stringify(sal)); process.exit(fallos ? 1 : 0);
