const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');

const APP = process.env.APP || path.join(__dirname, '../../../app/index.html');

function servidor() {
  const p = spawn(process.execPath, [path.join(__dirname, '../../../servidor/local.mjs'), '8793'], { stdio: ['ignore', 'pipe', 'inherit'] });
  const listo = new Promise((resolve, reject) => {
    p.stdout.once('data', resolve);
    p.once('error', reject);
  });
  process.on('exit', () => p.kill());
  return listo.then(() => p);
}

function copiaMutante(nombre, script) {
  if (!process.env.MUTANTE) return { app: APP, limpiar() {} };
  const app = path.join(path.dirname(APP), `mutante-respaldo49-${nombre}-${process.pid}.html`);
  fs.writeFileSync(app, fs.readFileSync(APP, 'utf8') + `\n<script>${script}</script>\n`);
  return { app, limpiar() { fs.rmSync(app, { force: true }); } };
}

async function cargar(pg, app, { lang = 'es', theme = 'light', demo = true } = {}) {
  await pg.goto('file://' + app);
  await pg.waitForFunction(() => typeof loadDemo === 'function');
  if (demo) {
    await pg.evaluate(([lang, theme]) => {
      loadDemo('base');
      S.lang = lang;
      S.theme = theme;
      S.toured = true;
      save(true);
      applyTheme();
      tab = 'today';
      render();
    }, [lang, theme]);
  } else {
    await pg.evaluate(lang => { S.lang = lang; save(true); render(); }, lang);
  }
  await pg.waitForTimeout(150);
}

async function ajustes(pg) {
  await pg.evaluate(() => { closeSheet(true); setScr = null; tab = 'today'; render(); shSettings(); });
  await pg.waitForTimeout(150);
}

async function abrirRespaldo(pg) {
  await ajustes(pg);
  const entrada = pg.locator('#view [data-action=sync-sheet]:visible');
  if (await entrada.count()) await entrada.click();
  else if (await pg.evaluate(() => typeof shSync === 'function')) await pg.evaluate(() => shSync());
  else throw new Error('no construido: no hay entrada ni pantalla de respaldo');
  await pg.waitForTimeout(150);
}

async function activar(pg) {
  await abrirRespaldo(pg);
  await pg.locator('[data-action=sync-on]:visible').click();
  await pg.waitForTimeout(100);
  const clave = (await pg.locator('#syncKey').innerText()).trim();
  await pg.locator('[data-action=sync-saved]:visible').click();
  await pg.locator('#syConf').fill(clave.slice(-4));
  await pg.locator('[data-action=sync-confirm]:visible').click();
  await pg.waitForFunction(() => typeof SY !== 'undefined' && !!SY, null, { timeout: 5000 });
  await pg.waitForTimeout(300);
  return clave;
}

function resultado(bien, total, nombre, malos, prefijo = 'no construido') {
  malos.forEach(x => console.log(`${prefijo}: ${typeof x === 'string' ? x : JSON.stringify(x)}`));
  console.log(`${nombre}: ${bien} de ${total}`);
  process.exitCode = bien === total ? 0 : 1;
}

module.exports = { APP, servidor, copiaMutante, cargar, ajustes, abrirRespaldo, activar, resultado };
