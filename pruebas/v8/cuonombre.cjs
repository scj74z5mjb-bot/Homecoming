// spec 6v8.72 (K133, arreglo de error; Wil 24 nov 17:12:42Z, tarjeta cmsg_0133ZathTTJuAGqCPyYETvPG7v5yP1x3fzKpnBK5D76xR7, «Los dos son errores»;
// hallazgo de Revisión en /mnt/project-files/revision/2026-11-24-k132/INFORME.md): en Deudas, con una sola compra a cuotas, su fila va en .cuo-blk
// sin punto del camino. El nombre caía en la columna de 28 px del punto y salía partido («Ref» / «ri»); la línea chica salía corrida a la derecha.
// Mide: el nombre en un renglón (con nombre corto) y entero, a la misma x que «TUS CUOTAS»; la línea chica debajo del nombre y a su misma x;
// el saldo y «›» a la derecha como en las paradas; nada fuera de la fila ni cortado; el texto de la fila igual con el arreglo apagado
// (window.__v8CuoNombre = false). Controles: las paradas y la fila «Tus cuotas ›» de varias compras miden lo mismo con el arreglo apagado.
// Estado como Revisión (loadDemo('cuotas') y solo Refri), Deudas por el toque de la pestaña. 440/390/360/320, día y noche, ES y EN,
// nombre corto («Refri») y largo (40 letras). Uso, desde pruebas/: CHROME=… NODE_PATH=$(npm root -g) node v8/cuonombre.cjs  (APP=otra/index.html)
// MUTANTE=1 el arreglo apagado: tiene que fallar. Sale con 1 si algo falla.
const { chromium } = require('playwright'); const path = require('path');
const APP = process.env.APP || path.join(__dirname, '..', '..', 'app', 'index.html');
const MUT = process.env.MUTANTE || '';
const LARGO = 'Refrigeradora Samsung de dos puertas 202';   // 40 letras: el tope de nombres (6bu.4)
const fallas = []; let casos = 0; const ok = (c, m) => { casos++; if (!c) fallas.push(m); };

async function abrir(br, { W, tema, lang, nombre, una, off }) {
  const ctx = await br.newContext({ viewport: { width: W, height: W === 320 ? 568 : 956 }, colorScheme: tema, serviceWorkers: 'block', reducedMotion: 'reduce', locale: 'es-CR', timezoneId: 'America/Costa_Rica' });
  await ctx.addInitScript(off => { if (off) window.__v8CuoNombre = false; }, !!off);
  const pg = await ctx.newPage(); pg._err = []; pg.on('pageerror', e => pg._err.push(String(e).slice(0, 200)));
  pg.on('console', m => { if (m.type() === 'error') pg._err.push(m.text().slice(0, 200)); });
  await pg.clock.setFixedTime(new Date('2026-11-18T09:00:00-06:00'));
  await pg.goto('file://' + APP); await pg.waitForFunction(() => typeof loadDemo === 'function', null, { timeout: 20000 });
  await pg.evaluate(([lang, tema, nombre, una]) => { S.lang = lang; S.theme = tema; try { onbData.name = 'Mari'; onbFinish(); } catch (e) {} loadDemo('cuotas');
    if (una) { const cu = S.debts.filter(d => d.type === 'cuotas'), r = cu.find(d => d.name === 'Refri' || d.name === 'Fridge') || cu[0]; S.debts = S.debts.filter(d => d.type !== 'cuotas' || d === r); if (r) r.name = nombre; }   // en inglés el ejemplo la llama «Fridge» (P130)
    S.budget = S.debts.reduce((a, d) => a + d.min, 0) + 30000; S.lang = lang; S.theme = tema; save(); }, [lang, tema, nombre, una]);
  await pg.reload(); await pg.waitForTimeout(1200); await pg.addStyleTag({ content: '#toast{display:none!important}' });
  const saltar = async () => { for (let i = 0; i < 4; i++) { const sk = pg.locator('[data-action="tour-skip"]').filter({ visible: true }); if (!(await sk.count())) break; await sk.first().click(); await pg.waitForTimeout(700); } };
  await saltar(); await pg.locator('nav [data-action=tab][data-tab=debts]').first().click(); await pg.waitForTimeout(900); await saltar();
  return pg;
}
// la fila de la compra (en .cuo-blk), las paradas y la puerta «Tus cuotas ›»
const LEER = () => {
  const R = r => { const b = r.getBoundingClientRect(); return { x: Math.round(b.left * 10) / 10, r: Math.round(b.right * 10) / 10, t: Math.round(b.top * 10) / 10, b: Math.round(b.bottom * 10) / 10, h: Math.round(b.height * 10) / 10 }; };
  const blk = document.querySelector('#view .rc-ruta .cuo-blk');
  const fila = blk && blk.querySelector('.row-btn'), eb = blk && blk.querySelector('.eyebrow'), door = blk && blk.querySelector('.door');
  let f = null;
  if (fila) { const d = S.debts.find(x => x.id === fila.dataset.id) || {}, nm = fila.querySelector('.name'), sm = nm && nm.querySelector('small'), am = fila.querySelector('.amt'), ch = fila.querySelector('.chev');
    // el nombre: la caja de su texto (sea .rc-nombre o el texto suelto de .name), medida con un Range
    const tn = nm ? [...nm.querySelectorAll('*'), nm].flatMap(e => [...e.childNodes]).filter(n => n.nodeType === 3 && n.nodeValue.trim() && !(sm && sm.contains(n))) : [];
    let rects = [], txt = '';
    tn.forEach(n => { const g = document.createRange(); g.selectNodeContents(n); rects.push(...g.getClientRects()); txt += n.nodeValue; });
    const tops = [...new Set(rects.map(c => Math.round(c.top)))];
    const izq = rects.length ? Math.min(...rects.map(c => c.left)) : null, der = rects.length ? Math.max(...rects.map(c => c.right)) : null, abajo = rects.length ? Math.max(...rects.map(c => c.bottom)) : null;
    const rn = nm && nm.querySelector('.rc-nombre');
    f = { nombre: d.name, txtNombre: txt.trim(), renglones: tops.length, nIzq: izq && Math.round(izq * 10) / 10, nDer: der && Math.round(der * 10) / 10, nAbajo: abajo && Math.round(abajo * 10) / 10,
      cortado: !!rn && (rn.scrollWidth > rn.clientWidth + 1), fila: R(fila), sm: sm && R(sm), smTxt: sm && sm.innerText.replace(/\s+/g, ' ').trim(), am: am && R(am), ch: ch && R(ch),
      texto: fila.innerText.replace(/\s+/g, ' ').trim(), aria: fila.getAttribute('aria-label') || '' }; }
  const paradas = [...document.querySelectorAll('#view .rc-ruta .dlist .row-btn')].filter(b => b.offsetParent).map(b => { const n = b.querySelector('.rc-nombre'), am = b.querySelector('.amt'), ch = b.querySelector('.chev'), sm = b.querySelector('small.rc-linea-chica');
    return { id: b.dataset.id, fila: R(b), n: n && R(n), am: am && R(am), ch: ch && R(ch), sm: sm && R(sm), texto: b.innerText.replace(/\s+/g, ' ').trim() }; });
  const kids = door ? [...door.children].map(R) : null;
  return { f, eb: eb && R(eb), door: door && R(door), doorKids: kids, doorTxt: door && door.innerText.replace(/\s+/g, ' ').trim(), paradas, W: innerWidth };
};

(async () => {
  const br = await chromium.launch({ executablePath: process.env.CHROME || undefined });
  for (const W of [440, 390, 360, 320]) for (const tema of ['light', 'dark']) for (const lang of ['es', 'en']) for (const nombre of ['Refri', LARGO]) {
    const k = `${W} ${tema} ${lang} «${nombre.slice(0, 12)}»`;
    const ref = await abrir(br, { W, tema, lang, nombre, una: true, off: true }), pg = await abrir(br, { W, tema, lang, nombre, una: true, off: MUT === '1' });
    const a = await ref.evaluate(LEER), b = await pg.evaluate(LEER), f = b.f, fa = a.f;
    ok(!!f && !!fa, `${k}: no está la fila de la compra a cuotas en .cuo-blk`);
    if (f && fa) {
      ok(f.txtNombre === nombre, `${k}: el nombre dice «${f.txtNombre}»`);
      if (nombre === 'Refri') ok(f.renglones === 1, `${k}: el nombre en ${f.renglones} renglones`);
      else ok(f.renglones >= 1 && f.renglones <= 3, `${k}: el nombre largo en ${f.renglones} renglones`);
      ok(!f.cortado, `${k}: el nombre cortado`);
      ok(!!b.eb && Math.abs(f.nIzq - b.eb.x) <= 1, `${k}: el nombre empieza en x ${f.nIzq}, «Tus cuotas» en ${b.eb && b.eb.x}`);
      ok(!!f.sm && Math.abs(f.sm.x - f.nIzq) <= 1, `${k}: la línea chica empieza en x ${f.sm && f.sm.x}, el nombre en ${f.nIzq}`);
      ok(!!f.sm && f.sm.t >= f.nAbajo - 1, `${k}: la línea chica (arriba ${f.sm && f.sm.t}) no queda debajo del nombre (abajo ${f.nAbajo})`);
      ok(!!f.am && f.nDer <= f.am.x + 0.5 || (!!f.am && f.am.t >= f.nAbajo - 1), `${k}: el nombre (der ${f.nDer}) pisa el saldo (izq ${f.am && f.am.x})`);
      // el saldo y «›» a la derecha, en la misma x que los de las paradas
      const p = b.paradas.find(x => x.am && x.ch);
      ok(!!p && !!f.ch && Math.abs(f.ch.r - p.ch.r) <= 1, `${k}: «›» de la compra a la derecha ${f.ch && f.ch.r}, el de las paradas ${p && p.ch && p.ch.r}`);
      ok(!!p && !!f.am && (Math.abs(f.am.r - p.am.r) <= 1 || f.am.t >= f.nAbajo - 1), `${k}: el saldo termina en ${f.am && f.am.r}, el de las paradas en ${p && p.am && p.am.r}`);
      ok([f.sm, f.am, f.ch].every(z => z && z.x >= f.fila.x - 0.5 && z.r <= f.fila.r + 0.5) && f.fila.r <= b.W + 0.5, `${k}: algo se sale de la fila`);
      ok(f.texto === fa.texto && f.aria === fa.aria && f.smTxt === fa.smTxt, `${k}: el texto de la fila cambió: «${f.texto}» contra «${fa.texto}»`);
    }
    // control: las paradas iguales con el arreglo prendido y apagado
    ok(JSON.stringify(b.paradas) === JSON.stringify(a.paradas), `${k}: las paradas cambiaron`);
    ok(pg._err.length === 0 && ref._err.length === 0, `${k}: consola ${pg._err.concat(ref._err).slice(0, 2).join(' / ')}`);
    await ref.context().close(); await pg.context().close();
  }
  // control: varias compras a cuotas, la fila «Tus cuotas ›» y las paradas iguales con el arreglo apagado
  for (const W of [440, 320]) for (const lang of ['es', 'en']) { const k = `${W} varias compras ${lang}`;
    const ref = await abrir(br, { W, tema: 'light', lang, nombre: 'Refri', una: false, off: true }), pg = await abrir(br, { W, tema: 'light', lang, nombre: 'Refri', una: false, off: MUT === '1' });
    const a = await ref.evaluate(LEER), b = await pg.evaluate(LEER);
    ok(!!b.door && !b.f, `${k}: con varias compras no está «Tus cuotas ›» sola`);
    ok(JSON.stringify([b.door, b.doorKids, b.doorTxt, b.paradas]) === JSON.stringify([a.door, a.doorKids, a.doorTxt, a.paradas]), `${k}: «Tus cuotas ›» o las paradas cambiaron`);
    ok(pg._err.length === 0 && ref._err.length === 0, `${k}: consola`);
    await ref.context().close(); await pg.context().close(); }
  await br.close();
  console.log(`${casos - fallas.length} de ${casos} comprobaciones pasan` + (MUT ? ` (MUTANTE=${MUT})` : ''));
  fallas.slice(0, 25).forEach(m => console.log('FALLA ' + m));
  process.exit(fallas.length ? 1 : 0);
})().catch(e => { console.log('ERROR', String(e).slice(0, 500)); process.exit(1); });
