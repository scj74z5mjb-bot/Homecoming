// Sobre sellado: ECDH P-256 efímero + HKDF-SHA256 + AES-256-GCM. Solo WebCrypto (igual en Node 22, Chromium y Safari).
// El servidor solo conoce la llave PÚBLICA del teléfono: sella y no puede abrir lo que selló.
const enc = new TextEncoder(), dec = new TextDecoder();
const b64 = (u8) => btoa(String.fromCharCode(...u8)).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
const unb64 = (s) => Uint8Array.from(atob(s.replace(/-/g, '+').replace(/_/g, '/')), c => c.charCodeAt(0));
const INFO = enc.encode('homecoming-correo-v1');
const S = globalThis.crypto.subtle;

export async function nuevoPar() {
  const k = await S.generateKey({ name: 'ECDH', namedCurve: 'P-256' }, true, ['deriveBits']);
  return { pub: await S.exportKey('jwk', k.publicKey), priv: await S.exportKey('jwk', k.privateKey) };
}

async function llave(privada, publica, sal) {
  const bits = await S.deriveBits({ name: 'ECDH', public: publica }, privada, 256);
  const base = await S.importKey('raw', bits, 'HKDF', false, ['deriveKey']);
  return S.deriveKey({ name: 'HKDF', hash: 'SHA-256', salt: sal, info: INFO }, base, { name: 'AES-GCM', length: 256 }, false, ['encrypt', 'decrypt']);
}

export async function sellar(pubJwk, texto, aad) {
  const pub = await S.importKey('jwk', pubJwk, { name: 'ECDH', namedCurve: 'P-256' }, false, []);
  const e = await S.generateKey({ name: 'ECDH', namedCurve: 'P-256' }, true, ['deriveBits']);
  const epk = await S.exportKey('jwk', e.publicKey);
  const sal = globalThis.crypto.getRandomValues(new Uint8Array(16));
  const k = await llave(e.privateKey, pub, sal);
  const iv = globalThis.crypto.getRandomValues(new Uint8Array(12));
  const ct = new Uint8Array(await S.encrypt({ name: 'AES-GCM', iv, additionalData: enc.encode(aad) }, k, enc.encode(texto)));
  return { epk: { x: epk.x, y: epk.y }, sal: b64(sal), iv: b64(iv), ct: b64(ct) };
}

export async function abrir(privJwk, sobre, aad) {
  const priv = await S.importKey('jwk', privJwk, { name: 'ECDH', namedCurve: 'P-256' }, false, ['deriveBits']);
  const epk = await S.importKey('jwk', { kty: 'EC', crv: 'P-256', x: sobre.epk.x, y: sobre.epk.y, ext: true }, { name: 'ECDH', namedCurve: 'P-256' }, false, []);
  const k = await llave(priv, epk, unb64(sobre.sal));
  const pt = await S.decrypt({ name: 'AES-GCM', iv: unb64(sobre.iv), additionalData: enc.encode(aad) }, k, unb64(sobre.ct));
  return dec.decode(pt);
}
