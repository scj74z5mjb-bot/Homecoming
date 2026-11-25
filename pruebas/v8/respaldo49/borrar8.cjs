// spec 6v8.49 punto 2 g · Borrar todo deja ocho días para recuperar la copia.
const { chromium } = require('playwright');
const { servidor, copiaMutante, cargar, ajustes, activar, resultado } = require('./comun.cjs');

const API = 'http://127.0.0.1:8793';
const NOTA = {
  es: 'También se borra la copia cerrada del servidor dentro de 8 días. Mientras tanto la podés recuperar con tu clave de rescate.',
  en: 'The locked copy on the server is also deleted in 8 days. Until then you can get it back with your rescue key.'
};

function diaBorrado() {
  const d = new Date();
  return new Date(Date.UTC(d.getUTCFullYear(), d.getUTCMonth(), d.getUTCDate() + 9)).toISOString().slice(0, 10);
}

async function abrirBorrar(pg) {
  await ajustes(pg);
  await pg.locator('.aj-grupo[data-g=datos] .reac-ir').click();
  await pg.waitForTimeout(100);
  await pg.locator('#sheet.open [data-action=reset]').click();
  await pg.waitForTimeout(100);
  return pg.locator('#confirmText').innerText();
}

(async () => {
  const srv = await servidor();
  const mut = copiaMutante('borrar8', `
    I18N.es.sy_reset_note = 'También se borra la copia cerrada del servidor dentro de 8 días. Mientras tanto la podés recuperar con tu clave de rescate.';
    I18N.en.sy_reset_note = 'The locked copy on the server is also deleted in 8 days. Until then you can get it back with your rescue key.';
    document.addEventListener('click', () => setTimeout(() => {
      const c = document.getElementById('confirmText');
      if (c && !c.textContent.includes(I18N[S.lang].sy_reset_note)) c.textContent += ' ' + I18N[S.lang].sy_reset_note;
    }, 0));
  `);
  const br = await chromium.launch({ executablePath: process.env.CHROME });
  let bien = 0, total = 0;
  const mal = [];
  const vistos = new Set();
  const ok = (cond, nombre, detalle = '') => { vistos.add(nombre); total++; if (cond) bien++; else mal.push(`${nombre}: ${detalle}`); };
  const nuevo = async (lang, encendido) => {
    const ctx = await br.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block', locale: lang === 'es' ? 'es-CR' : 'en-US' });
    if (encendido) await ctx.addInitScript(api => { window.HC_RESPALDO = true; window.HC_API = api; }, API);
    const pg = await ctx.newPage();
    const pedidos = [];
    pg.on('request', r => {
      if (r.url().startsWith(API)) pedidos.push({ metodo: r.method(), url: r.url(), auth: r.headers().authorization || '' });
    });
    return { ctx, pg, pedidos };
  };
  try {
    if (process.env.CONTROL === 'apagado') {
      for (const lang of ['es', 'en']) {
        const x = await nuevo(lang, false);
        await cargar(x.pg, mut.app, { lang });
        try {
          const texto = await abrirBorrar(x.pg);
          ok(!texto.includes(NOTA[lang]) && x.pedidos.length === 0, `${lang} control apagado`, JSON.stringify({ texto, pedidos: x.pedidos }));
        } catch (e) { ok(false, `${lang} control apagado`, e.message.split('\n')[0]); }
        await x.ctx.close();
      }
    } else {
      for (const lang of ['es', 'en']) {
        const x = await nuevo(lang, true);
        let clave, auth, urlCopia;
        try {
          await cargar(x.pg, mut.app, { lang });
          clave = await activar(x.pg);
          const ultimo = [...x.pedidos].reverse().find(p => p.url.includes('/v/') && p.auth);
          auth = ultimo?.auth;
          urlCopia = ultimo?.url;
          let texto = await abrirBorrar(x.pg);
          ok(texto.includes(NOTA[lang]), `${lang} aviso de ocho días`, texto);
          await x.pg.locator('#confirmNo').click();
          await x.ctx.setOffline(true);
          texto = await abrirBorrar(x.pg);
          ok(!texto.includes(NOTA[lang]), `${lang} sin internet no promete ocho días`, texto);
          await x.pg.locator('#confirmNo').click();
          await x.ctx.setOffline(false);
          await abrirBorrar(x.pg);
          // el cuerpo del POST se lee al pasar: después del POST la app borra el teléfono y recarga, y Chromium
          // ya no da el cuerpo con resp.json() («No data found for resource»; Constructor, al unir, 25 nov)
          let cuerpoPost = null;
          await x.pg.route(API + '/**', async route => {
            if (route.request().method() !== 'POST') return route.continue();
            const r = await route.fetch();
            try { cuerpoPost = JSON.parse(await r.text()); } catch (e) { cuerpoPost = { error: String(e) }; }
            await route.fulfill({ response: r });
          });
          const respuestaPost = x.pg.waitForResponse(r => r.url().startsWith(API) && r.url().includes('/v/') && r.request().method() === 'POST', { timeout: 15000 });
          const antes = x.pedidos.length;
          await x.pg.locator('#confirmYes').click();
          const resp = await respuestaPost;
          const cuerpo = cuerpoPost || {};
          ok(resp.status() === 200 && cuerpo.b === diaBorrado(), `${lang} POST marca el día de borrado`, JSON.stringify({ estado: resp.status(), cuerpo, esperado: diaBorrado() }));
          await x.pg.waitForTimeout(600);
          // la bienvenida trae en memoria sus deudas de ejemplo (Tarjeta, Préstamo del banco, Carro) sin guardarlas,
          // igual con el respaldo apagado: lo borrado se mide en lo guardado (KEY y su respaldo), no en S.debts (Constructor, al unir, 25 nov)
          const local = await x.pg.evaluate(() => ({ bienvenida: onb(), respaldo: typeof SY !== 'undefined' && !!SY,
            guardado: localStorage.getItem(KEY) !== null, sy: Object.keys(localStorage).filter(k => /sync|\.sy/i.test(k)) }));
          const despues = x.pedidos.slice(antes + 1);
          ok(local.bienvenida && !local.respaldo && !local.guardado && local.sy.length === 0 && despues.length === 0, `${lang} teléfono borrado después del POST`, JSON.stringify({ local, despues }));
          const getMarcada = await fetch(urlCopia, { headers: { authorization: auth } });
          const marcada = await getMarcada.json();
          ok(getMarcada.status === 200 && marcada.b === cuerpo.b, `${lang} copia recuperable con marca`, JSON.stringify({ estado: getMarcada.status, marcada }));

          const otro = await nuevo(lang, true);
          await cargar(otro.pg, mut.app, { lang, demo: false });
          await otro.pg.locator('.linkbtn[data-action=sync-join]:visible').click();
          await otro.pg.locator('#syIn').fill(clave);
          await otro.pg.locator('[data-action=sync-join-go]').click();
          await otro.pg.waitForFunction(() => typeof SY !== 'undefined' && !!SY, null, { timeout: 5000 });
          await otro.pg.waitForTimeout(1200);
          const subidas = otro.pedidos.filter(p => p.metodo === 'PUT' && p.url.includes('/v/'));
          const getLimpia = await fetch(urlCopia, { headers: { authorization: auth } });
          const limpia = await getLimpia.json();
          ok(subidas.length > 0 && getLimpia.status === 200 && !('b' in limpia), `${lang} recuperar quita la marca`, JSON.stringify({ subidas, estado: getLimpia.status, limpia }));
          await otro.ctx.close();
        } catch (e) {
          const detalle = e.message.split('\n')[0];
          for (const nombre of ['aviso de ocho días', 'sin internet no promete ocho días', 'POST marca el día de borrado', 'teléfono borrado después del POST', 'copia recuperable con marca', 'recuperar quita la marca']) {
            if (!vistos.has(`${lang} ${nombre}`)) ok(false, `${lang} ${nombre}`, detalle);
          }
        }
        await x.ctx.close();
      }
    }
  } finally {
    await br.close();
    srv.kill();
    mut.limpiar();
  }
  resultado(bien, total, 'Respaldo49 borrar8', mal);
})().catch(e => { console.error(e); process.exit(1); });
