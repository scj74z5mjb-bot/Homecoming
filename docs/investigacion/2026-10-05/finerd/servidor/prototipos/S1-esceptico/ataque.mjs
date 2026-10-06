// Escéptico S1: tres casos que el prototipo no prueba. Cada uno imprime si el ataque funciona.
import { manejar, tiendaMemoria } from './buzon.mjs';
import { generarPar, sellar, abrir, aB64, deB64 } from './sellado.mjs';
const hex = n => [...crypto.getRandomValues(new Uint8Array(n))].map(x => x.toString(16).padStart(2,'0')).join('');
const sha = async t => [...new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(t)))].map(x=>x.toString(16).padStart(2,'0')).join('');
const R = (u, m, tok, b) => new Request(u, { method: m, headers: tok ? { authorization: 'Bearer ' + tok } : {}, body: b == null ? undefined : (typeof b === 'string' ? b : JSON.stringify(b)) });
const U = (id, s) => `http://x/api/buzon/${id}${s ? '/' + s : ''}`;
const ahora = 1_760_000_000_000;
async function nuevo(T) { const par = await generarPar(1), id = hex(16), dep = hex(32), rec = hex(32);
  const r = await manejar(R(U(id), 'PUT', null, { ver: 1, pub: aB64(par.pub), dep: await sha(dep), rec: await sha(rec) }), T, ahora);
  return { par, id, dep, rec, st: r.status }; }
const out = {};
// A) token de recoger filtrado: ¿puede cambiar el código del atajo y meter avisos con su propio código?
{ const T = tiendaMemoria(), b = await nuevo(T), suyo = hex(32);
  const c = await manejar(R(U(b.id, 'dep'), 'PUT', b.rec, { dep: await sha(suyo) }), T, ahora);
  const atajo = await manejar(R('http://x/api/depositar', 'POST', b.dep, 'aviso real'), T, ahora + 1);
  const falso = await manejar(R('http://x/api/depositar', 'POST', suyo, 'Pago BAC ₡500.000 a Tienda X'), T, ahora + 2);
  out.A_rec_filtrado = { cambiaCodigo: c.status, atajoDelDueño: atajo.status, depositoDelAtacante: falso.status }; }
// B) cambiar el código con la escritura del registro fallando (etag viejo por otra petición a la vez): ¿queda el buzón sin código que sirva?
{ const T = tiendaMemoria(), b = await nuevo(T), n1 = hex(32);
  const setOrig = T.set.bind(T); T.set = async (k, d, c = {}) => (c.onlyIfMatch ? { modified: false } : setOrig(k, d, c));  // simula que otra escritura cambió el etag
  const c = await manejar(R(U(b.id, 'dep'), 'PUT', b.rec, { dep: await sha(n1) }), T, ahora); T.set = setOrig;
  const viejo = await manejar(R('http://x/api/depositar', 'POST', b.dep, 'a'), T, ahora + 1);
  const nuevoT = await manejar(R('http://x/api/depositar', 'POST', n1, 'a'), T, ahora + 2);
  out.B_cambio_con_carrera = { respuestaAlTelefono: c.status, codigoViejo: viejo.status, codigoNuevo: nuevoT.status }; }
// B2) dos cambios de código a la vez (Promise.all) con la tienda real del prototipo
{ const T = tiendaMemoria(), b = await nuevo(T), x = hex(32), y = hex(32);
  const [r1, r2] = await Promise.all([manejar(R(U(b.id, 'dep'), 'PUT', b.rec, { dep: await sha(x) }), T, ahora), manejar(R(U(b.id, 'dep'), 'PUT', b.rec, { dep: await sha(y) }), T, ahora)]);
  const sx = (await manejar(R('http://x/api/depositar', 'POST', x, 'a'), T, ahora + 1)).status, sy = (await manejar(R('http://x/api/depositar', 'POST', y, 'a'), T, ahora + 2)).status;
  out.B2_dos_cambios_a_la_vez = { respuestas: [r1.status, r2.status], codigoX: sx, codigoY: sy, indicesHuerfanos: [...T.M.keys()].filter(k => k.startsWith('d/')).length }; }
// C) quien puede ESCRIBIR en el almacén (sin token ni privada) mete un sobre que el teléfono abre como bueno
{ const T = tiendaMemoria(), b = await nuevo(T);
  const reg = (await T.get('b/' + b.id)).data, n = `${ahora + 5}-deadbeef`;
  const s = await sellar(reg.ver, deB64(reg.pub), new TextEncoder().encode('{"texto":"Pago aplicado ₡900.000"}'), `hc-buzon-v1|${b.id}|${n}`);
  await T.set(`a/${b.id}/${n}`, { s: aB64(s) });
  const r = await (await manejar(R(U(b.id, 'avisos'), 'GET', b.rec), T, ahora + 10)).json();
  const a = r.avisos.find(v => v.n === n); let abre = null;
  try { abre = new TextDecoder().decode(await abrir(b.par.priv, b.par.pub, deB64(a.s), `hc-buzon-v1|${b.id}|${a.n}`)); } catch (e) { abre = 'NO ABRE'; }
  out.C_inyeccion_en_almacen = { abreComoBueno: abre }; }
// D) CONTROL de C: el mismo sobre con otro buzón en el AAD no abre (mi prueba también puede fallar)
{ const T = tiendaMemoria(), b = await nuevo(T); const reg = (await T.get('b/' + b.id)).data;
  const s = await sellar(1, deB64(reg.pub), new TextEncoder().encode('x'), `hc-buzon-v1|${hex(16)}|1`);
  let r; try { await abrir(b.par.priv, b.par.pub, s, `hc-buzon-v1|${b.id}|1`); r = 'ABRE'; } catch { r = 'NO ABRE'; } out.D_control = r; }
// E) dos depósitos a la vez con el buzón lleno: ¿se pasa del tope de 100?
{ const T = tiendaMemoria(), b = await nuevo(T);
  for (let i = 0; i < 100; i++) await manejar(R('http://x/api/depositar', 'POST', b.dep, 'x' + i), T, ahora + i);
  await Promise.all(Array.from({ length: 20 }, (_, i) => manejar(R('http://x/api/depositar', 'POST', b.dep, 'y' + i), T, ahora + 200 + i)));
  out.E_tope_con_concurrencia = { quedan: [...T.M.keys()].filter(k => k.startsWith('a/')).length }; }
// F) "nunca sale del teléfono": el token de recoger viaja en claro (dentro de TLS) en cada recogida
out.F_rec_viaja = 'el servidor recibe Authorization: Bearer <rec> en cada GET/POST/DELETE; solo guarda la huella (ver buzon.mjs, manejar)';
console.log(JSON.stringify(out, null, 1));
