// spec 6v8.49 punto 3 y 6j «Pantallas» · una clave de rescate, sin códigos ni pareja.
const { chromium } = require('playwright');
const { servidor, copiaMutante, cargar, abrirRespaldo, activar, resultado } = require('./comun.cjs');

const FORMATO = {
  es: 'Eso no parece una clave. La clave tiene 32 caracteres.',
  en: 'That does not look like a key. The key has 32 characters.'
};
const API = 'http://127.0.0.1:8793';

(async () => {
  const srv = await servidor();
  const mut = copiaMutante('pantallas', `
    I18N.es.sy_join_l = 'Código o clave de rescate';
    I18N.en.sy_join_l = 'Code or rescue key';
  `);
  const br = await chromium.launch({ executablePath: process.env.CHROME });
  let bien = 0, total = 0;
  const mal = [];
  const ok = (cond, nombre, detalle = '') => { total++; if (cond) bien++; else mal.push(`${nombre}: ${detalle}`); };
  const nuevo = async lang => {
    const ctx = await br.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block', locale: lang === 'es' ? 'es-CR' : 'en-US' });
    await ctx.addInitScript(api => { window.HC_RESPALDO = true; window.HC_API = api; }, API);
    const pg = await ctx.newPage();
    const pedidos = [];
    pg.on('request', r => { if (r.url().startsWith(API)) pedidos.push({ metodo: r.method(), url: r.url() }); });
    return { ctx, pg, pedidos };
  };
  const sinPareja = p => !p.some(x => /\/(pair|p)\//.test(x.url));
  const errorVisible = async pg => (await pg.locator('#syErr:visible').allTextContents()).join(' ');
  try {
    if (process.env.CONTROL === 'apagado') {
      for (const lang of ['es', 'en']) {
        let ctx = await br.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block' });
        let pg = await ctx.newPage();
        await cargar(pg, mut.app, { lang, demo: false });
        ok(await pg.locator('[data-action=sync-join]:visible').count() === 0, `${lang} bienvenida apagada`, 'enlace de respaldo visible');
        await cargar(pg, mut.app, { lang });
        const { ajustes } = require('./comun.cjs');
        await ajustes(pg);
        ok(await pg.locator('[data-action=sync-sheet]:visible').count() === 0, `${lang} Ajustes apagados`, 'entrada de respaldo visible');
        await ctx.close();
      }
    } else {
      for (const lang of ['es', 'en']) {
        let x = await nuevo(lang);
        await cargar(x.pg, mut.app, { lang, demo: false });
        const enlace = x.pg.locator('.linkbtn[data-action=sync-join]:visible');
        ok(await enlace.count() === 1, `${lang} enlace de bienvenida`, 'no hay un enlace visible');
        if (await enlace.count()) {
          await enlace.click();
          await x.pg.waitForTimeout(100);
          const etiqueta = await x.pg.locator('label:visible').allTextContents();
          ok(etiqueta.some(s => s.includes(lang === 'es' ? 'Clave de rescate' : 'Rescue key')) && await x.pg.locator('[data-action=sync-join-go]:visible').count() === 1, `${lang} bienvenida abre recuperación`, etiqueta.join(' | '));
          await x.pg.locator('#syIn').fill('ABCD1234EF');
          await x.pg.locator('[data-action=sync-join-go]').click();
          await x.pg.waitForTimeout(900);
          const error = await errorVisible(x.pg);
          ok(error === FORMATO[lang] && sinPareja(x.pedidos), `${lang} código de 10 rechazado`, JSON.stringify({ error, pedidos: x.pedidos }));
          x.pedidos.length = 0;
          await x.pg.locator('#syIn').fill('0'.repeat(32));
          await x.pg.locator('[data-action=sync-join-go]').click();
          await x.pg.waitForTimeout(900);
          const desconocida = await errorVisible(x.pg);
          ok(desconocida.length > 0 && desconocida !== FORMATO[lang] && sinPareja(x.pedidos), `${lang} clave desconocida sin códigos`, JSON.stringify({ desconocida, pedidos: x.pedidos }));
        } else {
          for (const nombre of ['bienvenida abre recuperación', 'código de 10 rechazado', 'clave desconocida sin códigos']) ok(false, `${lang} ${nombre}`, 'no se pudo abrir');
        }
        await x.ctx.close();

        x = await nuevo(lang);
        await cargar(x.pg, mut.app, { lang, demo: false });
        await x.pg.locator('.linkbtn[data-action=sync-join]:visible').click();
        await x.ctx.setOffline(true);
        await x.pg.locator('#syIn').fill('0'.repeat(32));
        await x.pg.locator('[data-action=sync-join-go]').click();
        await x.pg.waitForTimeout(250);
        const net = await x.pg.evaluate(() => ({ esperado: t('sy_err_net'), error: document.getElementById('syErr')?.textContent || '' }));
        ok(net.error === net.esperado && net.esperado.length > 0 && sinPareja(x.pedidos), `${lang} recuperación sin internet`, JSON.stringify(net));
        await x.ctx.close();

        x = await nuevo(lang);
        await cargar(x.pg, mut.app, { lang });
        try {
          await abrirRespaldo(x.pg);
          const cuerpo = await x.pg.locator('#sheet.open').innerText();
          ok(!/Conectar otro teléfono|Connect another phone/i.test(cuerpo) && await x.pg.locator('[data-action=sync-pair]:visible').count() === 0, `${lang} apagado sin Conectar otro teléfono`, cuerpo);
        } catch (e) { ok(false, `${lang} apagado sin Conectar otro teléfono`, e.message.split('\n')[0]); }
        let clave = null;
        try {
          clave = await activar(x.pg);
          await abrirRespaldo(x.pg);
          const cuerpo = await x.pg.locator('#sheet.open').innerText();
          ok(!/Conectar otro teléfono|Connect another phone/i.test(cuerpo) && await x.pg.locator('[data-action=sync-pair]:visible').count() === 0 && sinPareja(x.pedidos), `${lang} activado sin Conectar otro teléfono`, cuerpo);
          const estado = await x.pg.locator('#syncSt').innerText();
          ok(!estado.includes('::'), `${lang} estado sin doble punto`, estado);
        } catch (e) {
          ok(false, `${lang} activado sin Conectar otro teléfono`, e.message.split('\n')[0]);
          ok(false, `${lang} estado sin doble punto`, 'no se pudo activar');
        }
        await x.ctx.close();

        const otro = await nuevo(lang);
        await cargar(otro.pg, mut.app, { lang, demo: false });
        if (clave) {
          await otro.pg.locator('.linkbtn[data-action=sync-join]:visible').click();
          await otro.pg.locator('#syIn').fill(clave);
          await otro.pg.locator('[data-action=sync-join-go]').evaluate(b => { b.click(); b.click(); });
          await otro.pg.waitForTimeout(1500);
          const r = await otro.pg.evaluate(() => ({ error: document.getElementById('syErr')?.textContent || '', conectado: typeof SY !== 'undefined' && !!SY, datos: S.debts.length }));
          ok(r.conectado && r.datos > 0 && !r.error && sinPareja(otro.pedidos), `${lang} dos toques en Seguir`, JSON.stringify(r));
        } else ok(false, `${lang} dos toques en Seguir`, 'no hay clave activada');
        await otro.ctx.close();

        x = await nuevo(lang);
        await cargar(x.pg, mut.app, { lang });
        await x.ctx.setOffline(true);
        try {
          await abrirRespaldo(x.pg);
          await x.pg.locator('[data-action=sync-on]:visible').click();
          const k = (await x.pg.locator('#syncKey').innerText()).trim();
          await x.pg.locator('[data-action=sync-saved]:visible').click();
          await x.pg.locator('#syConf').fill(k.slice(-4));
          await x.pg.locator('[data-action=sync-confirm]:visible').click();
          await x.pg.waitForTimeout(400);
          const aviso = await x.pg.evaluate(() => ({ esperado: t('sy_st_off'), toast: document.getElementById('toast')?.textContent || '', error: document.getElementById('syErr')?.textContent || '' }));
          ok(aviso.esperado.length > 0 && (aviso.toast.includes(aviso.esperado) || aviso.error.includes(aviso.esperado)), `${lang} activación sin internet`, JSON.stringify(aviso));
        } catch (e) { ok(false, `${lang} activación sin internet`, e.message.split('\n')[0]); }
        await x.ctx.close();
      }
    }
  } finally {
    await br.close();
    srv.kill();
    mut.limpiar();
  }
  resultado(bien, total, 'Respaldo49 pantallas', mal);
})().catch(e => { console.error(e); process.exit(1); });
