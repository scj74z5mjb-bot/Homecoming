// Graba la entrada a Deudas con cada propuesta del reacomodo (capa de ../reacomodo-deudas encima de la v8 real) a 440×956, de día.
// Pasos: Hoy, toque en la pestaña Deudas, espera, baja despacio hasta el final. El aro del toque solo existe en el video.
// Uso: node grabar.js   Salida: video/<propuesta>-dia.mp4 y <propuesta>-dia.jpg (portada)
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs'); const { execFileSync } = require('child_process');
const R = path.join(__dirname, '..', 'reacomodo-deudas'); const L = require(R + '/lib'), E = require(R + '/estados'); const OUT = path.join(__dirname, 'video');
const OPC = [['camino', 'El camino a casa'], ['orden', 'Una lista, un plan']];
(async () => { await L.servir(); const nav = await chromium.launch(); fs.mkdirSync(OUT, { recursive: true });
  for (const [o, rot] of OPC) {
    const tmp = fs.mkdtempSync('/tmp/reac-'); const t0 = Date.now();
    const ctx = await nav.newContext({ viewport: { width: 440, height: 956 }, deviceScaleFactor: 1, locale: 'es-CR', timezoneId: 'America/Costa_Rica', serviceWorkers: 'block', recordVideo: { dir: tmp, size: { width: 440, height: 956 } } });
    const p = await ctx.newPage(); const err = []; p.on('pageerror', e => err.push(e.message));
    await p.clock.setFixedTime(new Date('2026-11-11T10:00:00-06:00'));
    await p.goto('http://127.0.0.1:8143/index.html'); await p.waitForTimeout(2000);
    await E.capa(p); await E.poner(p, 'base', 'light');
    await p.evaluate(r => { document.documentElement.dataset.reac = r; tab = 'today'; render(); scrollTo(0, 0); }, o); await p.waitForTimeout(1200);
    const corte = ((Date.now() - t0) / 1000).toFixed(2); const t1 = Date.now();
    await p.waitForTimeout(900);
    const sel = 'nav [data-action=tab][data-tab=debts]';
    const r = await p.$eval(sel, e => { const q = e.getBoundingClientRect(); return { x: q.left + q.width / 2, y: q.top + q.height / 2 }; });
    await p.evaluate(({ x, y }) => { const d = document.createElement('div'); d.style.cssText = `position:fixed;left:${x - 26}px;top:${y - 26}px;width:52px;height:52px;border-radius:50%;border:4px solid #252B3A;background:rgba(37,43,58,.25);z-index:99999;pointer-events:none;transition:transform .5s ease-out,opacity .5s ease-out`; document.body.appendChild(d); requestAnimationFrame(() => requestAnimationFrame(() => { d.style.transform = 'scale(1.5)'; d.style.opacity = '0'; })); setTimeout(() => d.remove(), 700); }, r);
    await p.waitForTimeout(250); await p.click(sel);
    await p.waitForTimeout(2600);
    const max = await p.evaluate(() => document.documentElement.scrollHeight - innerHeight);
    for (let y = 0; y <= max; y += 6) { await p.evaluate(y => scrollTo(0, y), y); await p.waitForTimeout(16); }
    await p.waitForTimeout(1800);
    const dur = (Date.now() - t1) / 1000;
    const v = p.video(); await ctx.close(); const webm = await v.path(); const sal = path.join(OUT, `${o}-dia.mp4`);
    const vf = `fps=25,pad=440:1012:0:56:color=0x252B3A,drawtext=fontfile=/usr/share/fonts/opentype/inter/Inter-Bold.otf:text='${rot}':fontcolor=0xF6F1E7:fontsize=26:x=(w-text_w)/2:y=(56-text_h)/2`;
    execFileSync('/usr/bin/ffmpeg', ['-y', '-loglevel', 'error', '-ss', corte, '-t', dur.toFixed(2), '-i', webm, '-vf', vf, '-c:v', 'libx264', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-preset', 'slow', '-crf', '20', '-an', '-movflags', '+faststart', sal]);
    execFileSync('/usr/bin/ffmpeg', ['-y', '-loglevel', 'error', '-ss', '3.4', '-i', sal, '-frames:v', '1', '-q:v', '4', path.join(__dirname, `${o}-dia.jpg`)]);
    console.log(sal, fs.statSync(sal).size, 'dur', dur.toFixed(1), 'errores', err.length); fs.rmSync(tmp, { recursive: true, force: true });
  }
  await nav.close(); L.cerrar(); })();
