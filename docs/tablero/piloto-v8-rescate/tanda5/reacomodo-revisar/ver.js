// Captura «Revisar mi plan paso a paso» con una propuesta. Uso: PROP=plan-primero W=440 TH=light ST=base node ver.js
// Servidor propio: h.js de esta carpeta (puertos 8191 y 8192).
// Salida: capturas/<prop>-<pantalla>-<w>-<dia|noche>.png   Pantallas: abre (lo primero que sale al tocar «Revisar mi plan paso a paso») y, según la propuesta, las que siguen.
const { chromium } = require('playwright'); const path = require('path'), fs = require('fs');
const h = require(path.join(__dirname, 'h'));
(async () => { await h.servir(); const br = await chromium.launch(); const th = process.env.TH || 'light', w = +(process.env.W || 440), prop = process.env.PROP || 'plan-primero', alto = w <= 320 ? 568 : w <= 390 ? 844 : 956;
  const [ctx, pg] = await h.nuevo(br, w, alto, 'v8', { hasTouch: true }); const ST = process.env.ST || 'base'; await h.estado(pg, ST === 'dos' ? 'base' : ST, th); await h.capa(pg, null);
  if (ST === 'dos') await pg.evaluate(th => { loadDemo('split'); S.theme = th; S.toured = true; S.tips = { today: true, debts: true, savings: true, progress: true }; S.swHint = true; save(true); applyTheme(); render(); }, th); // ST=dos: «Dos caminos distintos», ejemplo de la app (el paso 4 trae dos botones). Usar con SUF=dos-
  await pg.evaluate(() => { S.debts.forEach(d => { if (/Popular/.test(d.name)) d.name = 'Préstamo personal'; }); save(true); render(); }); // sin marcas en las capturas (el ejemplo de la app trae un nombre de banco)
  await pg.evaluate(p => document.documentElement.setAttribute('data-reac', p), prop);
  await pg.addStyleTag({ content: fs.readFileSync(path.join(__dirname, 'reac.css'), 'utf8') }); await pg.addScriptTag({ content: fs.readFileSync(process.env.CAPA || path.join(__dirname, 'reac.js'), 'utf8') }); // CAPA=<ruta>: otra versión de la capa (para el «antes» de una corrección; usar con SUF=antes-)
  await pg.evaluate(() => { tab = 'debts'; render(); scrollTo(0, 0); }); await pg.waitForTimeout(500);
  const foto = async n => { const H = await pg.evaluate(() => document.documentElement.scrollHeight); await pg.setViewportSize({ width: w, height: Math.max(alto, H) }); await pg.waitForTimeout(300);
    await pg.screenshot({ path: path.join(__dirname, 'capturas', `${process.env.SUF || ''}${prop}-${n}-${w}-${th === 'light' ? 'dia' : 'noche'}.png`), animations: 'disabled' }); await pg.setViewportSize({ width: w, height: alto });
    console.log(n, 'paso', await pg.evaluate(() => wiz ? wiz.step : null), 'alto', H, '|', (await pg.evaluate(() => (document.querySelector('#view>section.wiz') || document.body).innerText.replace(/\n+/g, ' | ').slice(0, 260)))); };
  const toca = async sel => { await pg.evaluate(s => { const b = document.querySelector(s); if (!b) throw new Error('no hay ' + s); b.click(); }, sel); await pg.waitForTimeout(1000); };
  await pg.evaluate(() => { const b = [...document.querySelectorAll('#view [data-action=wiz-open]')].pop(); b.click(); }); await pg.waitForTimeout(1100);
  await foto('abre');
  if (prop === 'deudas-primero') { await toca('#view [data-action=wiz-next]'); await foto('deudas'); await toca('#view .rv-add'); await foto('agrega'); }
  if (prop === 'plan-primero') { await toca('#view .wz-fund .rv-cambiar'); await foto('ahorro'); await toca('#view [data-action=wiz-next]'); await foto('vuelve');
    if (await pg.evaluate(() => !!document.querySelector('#view .wz-starts .rv-cambiar'))) { await toca('#view .wz-starts .rv-cambiar'); await foto('orden'); await toca('#view .onb-back'); }
    await toca('#view .wz-rows + .rv-add'); await foto('agrega'); await toca('#view [data-action=wiz-next]'); await foto('vuelve2');
    await toca('#view .wz-rows [data-action=wiz-edit5]'); await foto('deuda'); await toca('#view [data-action=wiz-cancel-edit]'); /* una deuda abierta desde el resumen: el botón dice «Volver a tu plan» */ await toca('#view .wz-fund .rv-cambiar'); await pg.fill('#wFund', '80000'); await toca('#view [data-action=wiz-next]'); await foto('cambiado'); await pg.evaluate(() => scrollTo(0, 0)); await pg.locator('#view .onb-back').tap(); await pg.waitForTimeout(1400); // toque de verdad (hasTouch): con b.click() el botón «Seguir aquí» salía con el borde de foco del teclado, que en el teléfono no sale
    await pg.screenshot({ path: path.join(__dirname, 'capturas', `${process.env.SUF || ''}${prop}-pregunta-${w}-${th === 'light' ? 'dia' : 'noche'}.png`), animations: 'disabled' }); console.log('pregunta', await pg.evaluate(() => document.getElementById('confirm').innerText.replace(/\n+/g, ' | ')));
    await toca('#confirmYes'); await foto('sale'); }
  console.log('errores', pg._err.length, JSON.stringify(pg._err.slice(0, 3))); await br.close(); process.exit(0); })();
