// Puente: recibe pedidos JSON por stdin (uno por línea) y los corre en Chromium de Node. Solo para correr pruebas/mathcheck.py sin playwright de Python.
const { chromium } = require('playwright'); const rl = require('readline').createInterface({ input: process.stdin });
let br, pg; const enc = v => JSON.stringify(v, (k, x) => typeof x === 'number' && !isFinite(x) ? { __num: String(x) } : x === undefined ? null : x);
rl.on('line', async l => { const q = JSON.parse(l); let r;
  try { if (q.op === 'launch') { br = await chromium.launch(); r = 1; }
    else if (q.op === 'page') { pg = await br.newPage(); r = 1; }
    else if (q.op === 'goto') { await pg.goto(q.url); r = 1; }
    else if (q.op === 'wait') { await pg.waitForTimeout(q.ms); r = 1; }
    else if (q.op === 'eval') { r = await pg.evaluate(async ([src, arg, has]) => { const enc = v => JSON.stringify(v, (k, x) => typeof x === 'number' && !isFinite(x) ? { __num: String(x) } : x === undefined ? null : x);
        let f; try { f = (0, eval)('(' + src + ')'); } catch (e) { f = undefined; }
        const v = typeof f === 'function' ? await f(arg) : await (0, eval)(src); return enc(v === undefined ? null : v); }, [q.src, q.arg === undefined ? null : q.arg, 'arg' in q]); r = { __raw: r }; }
    else if (q.op === 'close') { await br.close(); r = 1; }
    process.stdout.write(JSON.stringify({ ok: 1, r }) + '\n'); if (q.op === 'close') process.exit(0);
  } catch (e) { process.stdout.write(JSON.stringify({ ok: 0, e: String(e && e.message || e) }) + '\n'); } });
