// Graba «El plan primero» de «Revisar mi plan paso a paso» (capa de ../reacomodo-revisar encima de la v8 real) a 440×956.
// Pasos: Deudas, toque en «Revisar mi plan paso a paso», se abre el resumen; «Cambiar» del ahorro, se escribe otro monto, «Volver a tu plan» vuelve al resumen; toque en una deuda (su botón dice «Volver a tu plan») y «Cancelar»; «‹ Atrás» pregunta y «Seguir aquí». El aro del toque solo existe en el video.
// Uso: node grabar.js   Salida: video/plan-primero.mp4, plan-primero.jpg (portada) y video/cuadro-*.jpg
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs'); const { execFileSync } = require('child_process');
const R = path.join(__dirname, '..', 'reacomodo-revisar'); const h = require(path.join(R, 'h')); /* servidor propio de la maqueta (puertos 8191 y 8192) */ const OUT = path.join(__dirname, 'video');
(async () => { await h.servir(); const nav = await chromium.launch(); fs.mkdirSync(OUT, { recursive: true });
  const o = 'plan-primero', rot = 'El plan primero';
  const tmp = fs.mkdtempSync('/tmp/reac-'); const t0 = Date.now();
  const ctx = await nav.newContext({ viewport: { width: 440, height: 956 }, deviceScaleFactor: 1, locale: 'es-CR', timezoneId: 'America/Costa_Rica', serviceWorkers: 'block', recordVideo: { dir: tmp, size: { width: 440, height: 956 } } });
  const p = await ctx.newPage(); const err = []; p.on('pageerror', e => err.push(e.message));
  await p.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));
  await p.goto('http://127.0.0.1:' + h.PUERTOS.v8 + '/index.html'); await p.waitForTimeout(2200);
  await h.estado(p, 'base', 'light'); await h.capa(p, null);
  // el ejemplo de la app trae una deuda con nombre de banco; en el video va sin marca (regla de Wil: maquetas sin marcas)
  await p.evaluate(() => { S.debts.forEach(d => { if (/Popular/.test(d.name)) d.name = 'Préstamo personal'; }); save(true); render(); });
  await p.evaluate(x => document.documentElement.setAttribute('data-reac', x), o);
  await p.addStyleTag({ content: fs.readFileSync(path.join(R, 'reac.css'), 'utf8') }); await p.addScriptTag({ content: fs.readFileSync(path.join(R, 'reac.js'), 'utf8') });
  await p.evaluate(() => { tab = 'debts'; render(); const b = [...document.querySelectorAll('#view [data-action=wiz-open]')].filter(x => x.getClientRects().length).pop(); if (b) { b.id = 'rvAbrir'; b.scrollIntoView({ block: 'center' }); } }); await p.waitForTimeout(1200);
  const corte = ((Date.now() - t0) / 1000).toFixed(2); const t1 = Date.now();
  await p.waitForTimeout(700);
  const aro = async (x, y) => { await p.evaluate(({ x, y }) => { const d = document.createElement('div'); d.style.cssText = `position:fixed;left:${x - 26}px;top:${y - 26}px;width:52px;height:52px;border-radius:50%;border:4px solid #F6F1E7;background:rgba(246,241,231,.25);z-index:99999;pointer-events:none;transition:transform .5s ease-out,opacity .5s ease-out`; document.body.appendChild(d); requestAnimationFrame(() => requestAnimationFrame(() => { d.style.transform = 'scale(1.5)'; d.style.opacity = '0'; })); setTimeout(() => d.remove(), 700); }, { x, y }); await p.waitForTimeout(250); };
  const centro = async sel => p.$eval(sel, e => { const q = e.getBoundingClientRect(); return { x: q.left + q.width / 2, y: q.top + q.height / 2 }; });
  const toque = async (sel, espera = 1300) => { await p.$eval(sel, e => e.scrollIntoView({ block: 'center' })); await p.waitForTimeout(350); const c = await centro(sel); await aro(c.x, c.y); await p.mouse.click(c.x, c.y); await p.waitForTimeout(espera); };
  await toque('#rvAbrir', 1900);                         // Deudas → «Revisar mi plan paso a paso»: se abre el resumen
  await p.mouse.wheel(0, 420); await p.waitForTimeout(1100); await p.mouse.wheel(0, -420); await p.waitForTimeout(700);
  await toque('#view .wz-fund .rv-cambiar', 1500);                           // «Cambiar» del ahorro
  await p.fill('#wFund', '80000'); await p.waitForTimeout(900);
  await toque('#view [data-action=wiz-next]', 1700);                         // «Volver a tu plan» vuelve al resumen
  await p.mouse.wheel(0, 420); await p.waitForTimeout(1500); await p.mouse.wheel(0, -420); await p.waitForTimeout(700); // se ve «Ahorro al mes» con el monto nuevo
  await toque('#view .wz-rows [data-action=wiz-edit5]', 1300);               // una deuda
  await p.mouse.wheel(0, 500); await p.waitForTimeout(1500);                 // se baja hasta los botones del formulario: «Volver a tu plan» y «Cancelar»
  await toque('#view [data-action=wiz-cancel-edit]', 1500);                  // «Cancelar» vuelve al resumen
  await toque('#view .onb-back', 1900);                                      // «‹ Atrás» con un cambio sin guardar: pregunta «¿Salir sin guardar?»
  await toque('#confirmNo', 1300);                                           // «Seguir aquí»
  await p.waitForTimeout(600);
  const dur = (Date.now() - t1) / 1000;
  const v = p.video(); await ctx.close(); const webm = await v.path(); const sal = path.join(OUT, `${o}.mp4`);
  const vf = `fps=25,pad=440:1012:0:56:color=0x252B3A,drawtext=fontfile=/usr/share/fonts/opentype/inter/Inter-Bold.otf:text='${rot}':fontcolor=0xF6F1E7:fontsize=26:x=(w-text_w)/2:y=(56-text_h)/2`;
  execFileSync('/usr/bin/ffmpeg', ['-y', '-loglevel', 'error', '-ss', corte, '-t', dur.toFixed(2), '-i', webm, '-vf', vf, '-c:v', 'libx264', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-preset', 'slow', '-crf', '20', '-an', '-movflags', '+faststart', sal]);
  execFileSync('/usr/bin/ffmpeg', ['-y', '-loglevel', 'error', '-ss', '3.0', '-i', sal, '-frames:v', '1', '-q:v', '4', path.join(__dirname, `${o}.jpg`)]);
  for (const f of fs.readdirSync(OUT)) if (/^cuadro-.*\.jpg$/.test(f)) fs.unlinkSync(path.join(OUT, f)); // los cuadros de la grabación anterior no se mezclan con los de esta
  for (const t of Array.from({ length: Math.floor(dur) }, (x, i) => (i + 1).toFixed(2))) { try { execFileSync('/usr/bin/ffmpeg', ['-y', '-loglevel', 'error', '-ss', t, '-i', sal, '-frames:v', '1', '-q:v', '3', path.join(OUT, `cuadro-${t}.jpg`)]); } catch (e) {} }
  console.log(sal, fs.statSync(sal).size, 'dur', dur.toFixed(1), 'errores', err.length, JSON.stringify(err.slice(0, 2))); fs.rmSync(tmp, { recursive: true, force: true });
  await nav.close(); h.cerrar && h.cerrar(); process.exit(0); })();
