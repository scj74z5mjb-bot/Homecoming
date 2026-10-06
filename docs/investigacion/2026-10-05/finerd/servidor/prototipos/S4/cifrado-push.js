// S4 · (iii): el teléfono cifra el contenido de un aviso para SU PROPIA suscripción de Web Push (RFC 8291, aes128gcm).
// Solo WebCrypto, sin bibliotecas; el mismo archivo corre en Node 22, Chromium y WebKit. Prototipo: no está en app/.
// Entradas: p256dh (65 bytes, la llave pública de la suscripción) y auth (16 bytes), en base64url, tal como las da PushSubscription.getKey().
(function (g) {
  const te = new TextEncoder();
  const aB64u = (u8) => { let s = ''; for (const b of u8) s += String.fromCharCode(b); return btoa(s).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, ''); };
  const deB64u = (s) => { s = s.replace(/-/g, '+').replace(/_/g, '/'); while (s.length % 4) s += '='; const b = atob(s); const u = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) u[i] = b.charCodeAt(i); return u; };
  const cat = (...a) => { const n = a.reduce((x, y) => x + y.length, 0), o = new Uint8Array(n); let i = 0; for (const y of a) { o.set(y, i); i += y.length; } return o; };
  const MAX_TEXTO = 3993;   // 4096 (mínimo que debe aceptar un servicio de push) - 86 (cabecera) - 16 (etiqueta) - 1 (delimitador)

  async function hkdf(sal, ikm, info, largo) {
    const k = await crypto.subtle.importKey('raw', ikm, 'HKDF', false, ['deriveBits']);
    return new Uint8Array(await crypto.subtle.deriveBits({ name: 'HKDF', hash: 'SHA-256', salt: sal, info }, k, largo * 8));
  }
  // Clave de contenido y nonce a partir del secreto ECDH (misma derivación para cifrar y para abrir).
  async function derivar(ecdh, auth, uaPub, asPub, sal) {
    const ikm = await hkdf(auth, ecdh, cat(te.encode('WebPush: info\0'), uaPub, asPub), 32);
    return { cek: await hkdf(sal, ikm, te.encode('Content-Encoding: aes128gcm\0'), 16), nonce: await hkdf(sal, ikm, te.encode('Content-Encoding: nonce\0'), 12) };
  }
  async function cifrarPush(texto, p256dhB64u, authB64u, o = {}) {
    const dato = typeof texto === 'string' ? te.encode(texto) : texto;
    const relleno = o.relleno || 0;
    if (dato.length + relleno > MAX_TEXTO) throw new Error('largo');
    const uaPub = deB64u(p256dhB64u), auth = deB64u(authB64u);
    if (uaPub.length !== 65 || uaPub[0] !== 4 || auth.length !== 16) throw new Error('llaves');
    const ua = await crypto.subtle.importKey('raw', uaPub, { name: 'ECDH', namedCurve: 'P-256' }, false, []);   // lanza si el punto no está en la curva
    const par = await crypto.subtle.generateKey({ name: 'ECDH', namedCurve: 'P-256' }, true, ['deriveBits']);   // llave efímera, una por aviso
    const asPub = new Uint8Array(await crypto.subtle.exportKey('raw', par.publicKey));
    const ecdh = new Uint8Array(await crypto.subtle.deriveBits({ name: 'ECDH', public: ua }, par.privateKey, 256));
    const sal = o.sal || crypto.getRandomValues(new Uint8Array(16));
    const { cek, nonce } = await derivar(ecdh, auth, uaPub, asPub, sal);
    const registro = cat(dato, new Uint8Array([2]), new Uint8Array(relleno));   // 0x02 = último registro
    const k = await crypto.subtle.importKey('raw', cek, 'AES-GCM', false, ['encrypt']);
    const ct = new Uint8Array(await crypto.subtle.encrypt({ name: 'AES-GCM', iv: nonce }, k, registro));
    const rs = new Uint8Array([0, 0, 0x10, 0]);   // tamaño de registro 4096
    return cat(sal, rs, new Uint8Array([65]), asPub, ct);
  }
  // Lado del navegador (para probar el sentido contrario: lo que cifra una biblioteca de referencia, lo abre este código).
  async function abrirPush(cuerpo, privJwk, p256dhB64u, authB64u) {
    const uaPub = deB64u(p256dhB64u), auth = deB64u(authB64u);
    const sal = cuerpo.slice(0, 16), idlen = cuerpo[20], asPub = cuerpo.slice(21, 21 + idlen), ct = cuerpo.slice(21 + idlen);
    const priv = await crypto.subtle.importKey('jwk', privJwk, { name: 'ECDH', namedCurve: 'P-256' }, false, ['deriveBits']);
    const as = await crypto.subtle.importKey('raw', asPub, { name: 'ECDH', namedCurve: 'P-256' }, false, []);
    const ecdh = new Uint8Array(await crypto.subtle.deriveBits({ name: 'ECDH', public: as }, priv, 256));
    const { cek, nonce } = await derivar(ecdh, auth, uaPub, asPub, sal);
    const k = await crypto.subtle.importKey('raw', cek, 'AES-GCM', false, ['decrypt']);
    const reg = new Uint8Array(await crypto.subtle.decrypt({ name: 'AES-GCM', iv: nonce }, k, ct));
    let i = reg.length - 1; while (i >= 0 && reg[i] === 0) i--;
    if (reg[i] !== 2) throw new Error('delimitador');
    return reg.slice(0, i);
  }
  g.HCPush = { cifrarPush, abrirPush, aB64u, deB64u, MAX_TEXTO };
})(globalThis);
