// spec 6v8.49 punto 4 (Wil 20 nov 06:47:52Z) y la línea de Estados Unidos (07:23Z): los ocho textos del respaldo de un solo teléfono en ES y EN,
// sin «código», «pareja» ni «otros teléfonos»; las claves siguen con su par en el otro idioma. MUTANTE=1 (window.__v8Textos49 = false) falla.
// Uso (desde pruebas/): NODE_PATH=$(npm root -g) node v8/textos49.cjs · APP= otra index.html
const { chromium } = require('playwright');
const path = require('path');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const CHROME = process.env.CHROME || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome';
const ES = {
  sy_off_hint: 'Tus números se guardan cerrados en nuestro servidor, con una llave que solo tiene tu teléfono. Nosotros no la podemos abrir. Sirve si perdés o cambiás el teléfono. El servidor está en Estados Unidos.',
  sy_join_btn: 'Tengo una clave de rescate', sy_join_l: 'Clave de rescate', sy_err_fmt: 'Eso no parece una clave. La clave tiene 32 caracteres.',
  sy_rot_btn: 'Crear una clave nueva',
  sy_rot_confirm: 'Se crea una clave nueva. Si tu respaldo está abierto en otro teléfono (por ejemplo, uno que perdiste), ese deja de recibir cambios. Lo que ya tiene se queda en ese teléfono.',
  sy_del_confirm: 'Se borra la copia cerrada del servidor y se apaga el respaldo. Tus datos siguen en este teléfono.',
  sy_key_b: 'Anotala en papel o guardala fuera de este teléfono. Es la única forma de recuperar tus datos si perdés este teléfono. Nosotros no la tenemos y no la podemos recuperar.',
};
const EN = {
  sy_off_hint: 'Your numbers are stored locked on our server, with a key that only your phone has. We cannot open it. It helps if you lose or change your phone. The server is in the United States.',
  sy_join_btn: 'I have a rescue key', sy_join_l: 'Rescue key', sy_err_fmt: 'That does not look like a key. The key has 32 characters.',
  sy_rot_btn: 'Create a new key',
  sy_rot_confirm: 'A new key is created. If your backup is open on another phone (for example, one you lost), that phone stops getting changes. What it already has stays on that phone.',
  sy_del_confirm: 'The locked copy is deleted from the server and backup is turned off. Your data stays on this phone.',
  sy_key_b: 'Write it on paper or keep it somewhere other than this phone. It is the only way to get your data back if you lose this phone. We do not have it and cannot recover it.',
};
(async () => {
  const br = await chromium.launch({ executablePath: CHROME });
  const pg = await (await br.newContext({ serviceWorkers: 'block' })).newPage();
  const err = []; pg.on('pageerror', e => err.push(e.message));
  if (process.env.MUTANTE === '1') await pg.addInitScript(() => { window.__v8Textos49 = false; });
  await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof I18N === 'object' && typeof t === 'function');
  const r = await pg.evaluate(() => ({ es: I18N.es, en: I18N.en }));
  const fallas = []; let n = 0;
  for (const [L, M] of [['es', ES], ['en', EN]]) for (const [k, v] of Object.entries(M)) { n++; if (r[L][k] !== v) fallas.push(`${L}.${k}: ${JSON.stringify(r[L][k])}`); }
  for (const k of Object.keys(ES)) { n++; const v = (r.es[k] || '') + ' ' + (r.en[k] || ''); if (/código|pareja|otros teléfonos|\bcode\b|couple|other phones/i.test(v)) fallas.push(k + ' habla de códigos, pareja u otros teléfonos'); }
  n++; const es = Object.keys(r.es).filter(k => !(k in r.en)), en = Object.keys(r.en).filter(k => !(k in r.es)); if (es.length || en.length) fallas.push('sin par: ' + es.concat(en).join(','));
  n++; if (err.length) fallas.push('errores: ' + err.join(' | '));
  await br.close();
  console.log(JSON.stringify({ total: `${n - fallas.length} de ${n}`, fallas, mutante: process.env.MUTANTE || null }, null, 1));
  process.exit(fallas.length ? 1 : 0);
})();
