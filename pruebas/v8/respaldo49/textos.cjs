// spec 6v8.49 punto 4 · textos aprobados del respaldo, ES y EN.
const { chromium } = require('playwright');
const { copiaMutante, cargar, ajustes, resultado } = require('./comun.cjs');
const ESP = {
  sy_off_hint: 'Tus números se guardan cerrados en nuestro servidor, con una llave que solo tiene tu teléfono. Nosotros no la podemos abrir. Sirve si perdés o cambiás el teléfono.',
  sy_join_btn: 'Tengo una clave de rescate', sy_join_l: 'Clave de rescate',
  sy_err_fmt: 'Eso no parece una clave. La clave tiene 32 caracteres.',
  sy_rot_btn: 'Crear una clave nueva',
  sy_rot_confirm: 'Se crea una clave nueva. Si tu respaldo está abierto en otro teléfono (por ejemplo, uno que perdiste), ese deja de recibir cambios. Lo que ya tiene se queda en ese teléfono.',
  sy_del_confirm: 'Se borra la copia cerrada del servidor y se apaga el respaldo. Tus datos siguen en este teléfono.',
  sy_key_b: 'Anotala en papel o guardala fuera de este teléfono. Es la única forma de recuperar tus datos si perdés este teléfono. Nosotros no la tenemos y no la podemos recuperar.'
};
const ENG = {
  sy_off_hint: 'Your numbers are stored locked on our server, with a key that only your phone has. We cannot open it. It helps if you lose or change your phone.',
  sy_join_btn: 'I have a rescue key', sy_join_l: 'Rescue key',
  sy_err_fmt: 'That does not look like a key. The key has 32 characters.',
  sy_rot_btn: 'Create a new key',
  sy_rot_confirm: 'A new key is created. If your backup is open on another phone (for example, one you lost), that phone stops getting changes. What it already has stays on that phone.',
  sy_del_confirm: 'The locked copy is deleted from the server and backup is turned off. Your data stays on this phone.',
  sy_key_b: 'Write it on paper or keep it somewhere other than this phone. It is the only way to get your data back if you lose this phone. We do not have it and cannot recover it.'
};

(async () => {
  const mut = copiaMutante('textos', `
    I18N.es.sy_err_fmt = 'Eso no parece un código ni una clave.';
    I18N.en.sy_err_fmt = 'That does not look like a code or a key.';
  `);
  const br = await chromium.launch({ executablePath: process.env.CHROME });
  let bien = 0, total = 0;
  const mal = [];
  try {
    const pg = await br.newPage();
    if (process.env.CONTROL === 'apagado') {
      for (const lang of ['es', 'en']) {
        await cargar(pg, mut.app, { lang });
        await ajustes(pg);
        const n = await pg.locator('#view [data-action=sync-sheet]:visible').count();
        total++;
        if (n === 0) bien++; else mal.push(`${lang}: entrada visible con respaldo apagado`);
      }
    } else {
      await cargar(pg, mut.app);
      for (const [lang, D] of [['es', ESP], ['en', ENG]]) for (const [k, v] of Object.entries(D)) {
        const got = await pg.evaluate(([lang, k]) => I18N[lang][k], [lang, k]);
        total++;
        if (got === v) bien++; else mal.push(`${lang}.${k}: ${got}`);
      }
    }
  } finally {
    await br.close();
    mut.limpiar();
  }
  resultado(bien, total, 'Respaldo49 textos', mal);
})().catch(e => { console.error(e); process.exit(1); });
