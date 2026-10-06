// Sobre sellado del buzón (S1). Mismo archivo en Node 22 (globalThis.crypto) y en el navegador.
// Idea de «caja sellada»: quien sella solo necesita la llave PÚBLICA del teléfono; solo el teléfono abre.
// Formato del sobre (bytes):  [1 byte versión][llave efímera pública][texto cifrado + etiqueta GCM de 16]
//   versión 1 = ECDH P-256 (efímera: 65 bytes crudos) · versión 2 = X25519 (efímera: 32 bytes)
// Llave y nonce salen de HKDF-SHA256(secreto ECDH, sal = efímera || pública del teléfono, info = 'homecoming-buzon-v1|alg').
// Cada sobre usa una llave efímera nueva, así que llave y nonce nunca se repiten. AAD = «id del buzón|id del aviso|hora».
const TE = new TextEncoder();
const ALG = {
  1: { nombre: 'P-256', gen: { name: 'ECDH', namedCurve: 'P-256' }, imp: { name: 'ECDH', namedCurve: 'P-256' }, largo: 65 },
  2: { nombre: 'X25519', gen: { name: 'X25519' }, imp: { name: 'X25519' }, largo: 32 },
};
const S = () => globalThis.crypto.subtle;
export const aB64 = (u8) => { let s = ''; for (const b of u8) s += String.fromCharCode(b); return btoa(s); };
export const deB64 = (t) => Uint8Array.from(atob(t), c => c.charCodeAt(0));

export async function generarPar(ver = 1, extraible = false) {
  const par = await S().generateKey(ALG[ver].gen, extraible, ['deriveBits']);
  const pub = new Uint8Array(await S().exportKey('raw', par.publicKey));
  return { priv: par.privateKey, pubKey: par.publicKey, pub, ver };
}
// Servidor y cualquier otro: importar una pública cruda (esto también la valida: un punto que no está en la curva lanza error).
export async function importarPub(ver, pubCrudo) {
  if (!ALG[ver] || pubCrudo.length !== ALG[ver].largo) throw new Error('pública con largo malo');
  return S().importKey('raw', pubCrudo, ALG[ver].imp, true, []);
}
async function llaveYNonce(secreto, efimera, pub, ver) {
  const sal = new Uint8Array(efimera.length + pub.length); sal.set(efimera); sal.set(pub, efimera.length);
  const k = await S().importKey('raw', secreto, 'HKDF', false, ['deriveBits']);
  const bits = new Uint8Array(await S().deriveBits({ name: 'HKDF', hash: 'SHA-256', salt: sal, info: TE.encode('homecoming-buzon-v1|' + ALG[ver].nombre) }, k, 44 * 8));
  return { llave: await S().importKey('raw', bits.slice(0, 32), 'AES-GCM', false, ['encrypt', 'decrypt']), nonce: bits.slice(32) };
}
export async function sellar(ver, pubCrudo, datos, aad) {
  const pubKey = await importarPub(ver, pubCrudo);
  const ef = await S().generateKey(ALG[ver].gen, true, ['deriveBits']);
  const efCrudo = new Uint8Array(await S().exportKey('raw', ef.publicKey));
  const secreto = new Uint8Array(await S().deriveBits({ name: ALG[ver].gen.name, public: pubKey }, ef.privateKey, 256));
  const { llave, nonce } = await llaveYNonce(secreto, efCrudo, pubCrudo, ver);
  const ct = new Uint8Array(await S().encrypt({ name: 'AES-GCM', iv: nonce, additionalData: TE.encode(aad) }, llave, datos));
  const out = new Uint8Array(1 + efCrudo.length + ct.length);
  out[0] = ver; out.set(efCrudo, 1); out.set(ct, 1 + efCrudo.length);
  return out;
}
export async function abrir(priv, pubCrudo, sobre, aad) {
  const ver = sobre[0], a = ALG[ver];
  if (!a || sobre.length < 1 + a.largo + 16) throw new Error('sobre malo');
  const efCrudo = sobre.slice(1, 1 + a.largo);
  const ef = await importarPub(ver, efCrudo);
  const secreto = new Uint8Array(await S().deriveBits({ name: a.gen.name, public: ef }, priv, 256));
  const { llave, nonce } = await llaveYNonce(secreto, efCrudo, pubCrudo, ver);
  return new Uint8Array(await S().decrypt({ name: 'AES-GCM', iv: nonce, additionalData: TE.encode(aad) }, llave, sobre.slice(1 + a.largo)));
}
// El teléfono guarda su llave como JWK (texto) junto a la clave de rescate y la vuelve a cargar así; la privada se importa sin permiso de exportar.
export async function exportarPar(par) { return { ver: par.ver, jwk: await S().exportKey('jwk', par.priv), pub: aB64(par.pub) }; }
export async function cargarPar(g) {
  const priv = await S().importKey('jwk', g.jwk, ALG[g.ver].imp, false, ['deriveBits']);
  return { priv, pub: deB64(g.pub), ver: g.ver };
}
