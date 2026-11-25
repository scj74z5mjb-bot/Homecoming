// Galería de estados de la v8 · la prueba: dice si la galería está completa y es de esta app. Sale con 1 si algo falta.
//  A. Cobertura contra el código (salvaguarda 3, «todo se prueba»): cada hoja (function sh…), cada pantalla (PANT), cada pestaña de la barra,
//     cada recorrido (TIPS), cada campo de Ajustes (SET_F), «Anotar» y Armá tu plan tienen una vista en catalogo.cjs, o están en FUERA con su razón.
//  B. Estados: están los 9 que pidió la directora (14 nov 07:50Z), cada uno con su archivo de datos, y los datos dicen lo que el estado promete
//     (por ejemplo «No alcanza»: lo de las deudas al mes es menos que los mínimos).
//  C. Datos sin marcas (P130): ningún nombre de banco ni de tienda en datos/.
//  D. Fotos (salida/resultado.json): de esta misma app, scripts y datos (huella por estado), corrida completa, cada estado × vista × tema con foto o con su razón de «no aplica»,
//     ninguna falla, ningún error de consola, cada foto existe, mide 440 × 956 (por la escala), se llama como su fila y es la que se sacó (sha), ninguna foto suelta;
//     cada foto muestra lo que su vista promete (idEs del catálogo; para las hojas, el id de esperado.json), cada vista sale en los mismos estados que en esperado.json,
//     y dos vistas distintas no tienen las mismas fotos en un estado (salvo IGUALES). Cada vista de datos tiene foto en al menos un estado.
//     esperado.json se reescribe con ACTUALIZAR=1 (después de mirar la galería) y su diff se revisa en git.
//  E. Barrido (salida/barrido.json): todo lo que se abre tocando algo de una pestaña tiene foto en la galería de ese estado.
// Uso (desde pruebas/galeria-v8/): node comprobar.cjs   (SALIDA=carpeta · SOLO=A,B,C para algunas partes)
// Para verla fallar: FALLA=1 saca una vista del catálogo (A falla), FALLA=2 pone una marca en los datos (C falla), FALLA=3 cambia la huella (D falla).
// Y CAMBIAR=1 cambia en memoria lo mismo que cambió la revisión del 14 nov (fotos de otra vista, «no aplica» falsos, otra foto): D tiene que fallar.
const fs = require('fs'), path = require('path');
const C = require('./comun.cjs'); const cat = require('./catalogo.cjs');
const SALIDA = path.resolve(process.env.SALIDA || path.join(__dirname, 'salida'));
const SOLO = (process.env.SOLO || 'A,B,C,D,E').split(','), FALLA = process.env.FALLA || '';
const malas = [], bien = [];
const mal = (p, m) => malas.push(`${p}. ${m}`), ok = (p, m) => bien.push(`${p}. ${m}`);

let VISTAS = cat.VISTAS.slice();
if (FALLA === '1') VISTAS = VISTAS.filter(v => v.id !== 'month');
const cubre = new Set(VISTAS.flatMap(v => v.cubre || []));
const codigo = C.codigoApp();

if (SOLO.includes('A')) {
  const pide = [];
  for (const m of codigo.matchAll(/function (sh[A-Z]\w*)\(/g)) pide.push(m[1]);
  const pm = codigo.match(/PANT=\[([^\]]*)\]/); if (!pm) mal('A', 'no hallé PANT=[…] en la app');
  const pant = pm ? pm[1].split(',').map(s => s.replace(/['"\s]/g, '')).filter(Boolean) : [];
  for (const m of codigo.matchAll(/\[([^\]]*)\]\.forEach\(x=>\{ ?if\(!PANT\.includes\(x\)\)/g)) pant.push(...m[1].split(',').map(s => s.replace(/['"\s]/g, '')).filter(Boolean));
  pide.push(...pant.map(p => 'pant:' + p));
  const sf = codigo.match(/const SET_F=\{(.*?)\};/); if (!sf) mal('A', 'no hallé SET_F en la app');
  if (sf) for (const m of sf[1].matchAll(/(\w+):\[/g)) pide.push('set:' + m[1]);
  const ti = codigo.indexOf('const TIPS={'); if (ti < 0) mal('A', 'no hallé TIPS en la app');
  else { const fin = codigo.indexOf('\n};', ti); for (const m of codigo.slice(ti, fin).matchAll(/^\s+(\w+):\(\)=>/gm)) pide.push('tour:' + m[1]); }
  let barra = null; try { barra = JSON.parse(fs.readFileSync(path.join(SALIDA, 'resultado.json'), 'utf8')).barra; } catch (e) {}
  if (barra) { pide.push(...barra.pestanas.map(t => 'tab:' + t)); if (barra.anotar) pide.push('anotar'); } else { pide.push('tab:today', 'tab:debts', 'tab:savings', 'tab:progress'); if (codigo.includes('data-lg-anotar')) pide.push('anotar'); }
  if (/function wizOpen\(/.test(codigo)) pide.push('wizOpen');
  pide.push('bienvenida');
  const faltan = [...new Set(pide)].filter(k => !cubre.has(k) && !cat.FUERA[k]);
  const fueraSinRazon = Object.entries(cat.FUERA).filter(([k, r]) => !r || r.length < 10).map(([k]) => k);
  const fueraQueNoEsta = Object.keys(cat.FUERA).filter(k => !pide.includes(k));
  if (cat.FUERA.shPaste && !/SW_PEGAR=window\.HC_PEGAR===true/.test(codigo)) mal('A', '«Pegar lo del banco» ya no depende de HC_PEGAR: sacar shPaste de FUERA y darle vista');
  if (faltan.length) mal('A', `sin vista en la galería: ${faltan.join(', ')}`);
  if (fueraSinRazon.length) mal('A', `fuera sin razón: ${fueraSinRazon.join(', ')}`);
  if (fueraQueNoEsta.length) mal('A', `en FUERA pero ya no están en la app (sacarlos): ${fueraQueNoEsta.join(', ')}`);
  if (!faltan.length) ok('A', `${new Set(pide).size} cosas del código (hojas, pantallas, pestañas, recorridos, campos de Ajustes, Anotar, Armá tu plan, bienvenida): ${new Set(pide).size - Object.keys(cat.FUERA).length} con vista y ${Object.keys(cat.FUERA).length} fuera con razón`);
}

const datos = id => { const f = path.join(__dirname, 'datos', id + '.json'); return fs.existsSync(f) ? JSON.parse(fs.readFileSync(f, 'utf8')) : null; };
if (SOLO.includes('B')) {
  const PEDIDOS = ['no alcanza', 'con grupos', 'sin grupos guardados', 'sin datos', 'error', 'primer uso', 'con cuotas', 'con ahorro en 0', 'fila mayor que el ingreso'];
  const hay = new Set(cat.ESTADOS.map(e => e.pedido).filter(Boolean));
  const sinEstado = PEDIDOS.filter(p => !hay.has(p)); if (sinEstado.length) mal('B', `pedidos sin estado: ${sinEstado.join(', ')}`);
  const vivas = S => S.debts.filter(d => d.balance > .005);
  const PROMESA = {
    'primer-uso': d => d.nada === true,
    'faltan-de-anotar': d => d.S.debts.length === 1 && d.S.debts[0].onb === true,
    'sin-datos': d => d.S.debts.length === 0 && d.S.onboarded === true && d.S.fund.balance === 0,
    base: d => d.S.debts.length === 3 && !d.S.pro,
    pro: d => d.S.pro && d.S.pro.on === true && d.S.pro.grp.length === 5 && d.S.pro.g.length > 0,
    'mas-tarde': d => d.S.salary === 1250000 && d.S.budget === 712500 && d.S.debts.length === 3,
    'pro-apagado': d => d.S.pro && d.S.pro.on === false && d.S.pro.grp.length === 5,
    // lo que dice la app: «No alcanza por {monto}» cuando lo que te llega no cubre lo básico más lo de las deudas (y el ahorro al mes)
    'no-alcanza': d => d.S.salary < d.S.essentials + d.S.budget + (d.S.fund.monthly || 0) && d.S.essentials < d.S.salary,
    cuotas: d => d.S.debts.some(x => x.type === 'cuotas'),
    'ahorro-0': d => d.S.fund.balance === 0 && d.S.fund.monthly === 0,
    'fila-mayor': d => d.S.essentials > d.S.salary,
    terminadas: d => d.S.debts.length > 0 && vivas(d.S).length === 0,
    ingles: d => d.S.lang === 'en', dolares: d => d.S.cur === '$',
    hipoteca: d => d.S.debts.some(x => x.balance > 30e6), 'muchas-deudas': d => d.S.debts.length === 5, 'cuatro-deudas': d => d.S.debts.length === 4 && d.S.debts.some(x => x.apr === 0),
    'dos-caminos': d => d.S.debts.length === 3, 'error-no-guarda': d => !!d.S, 'error-datos-rotos': d => { try { JSON.parse(d.crudo); return false; } catch (e) { return true; } },
  };
  // y que se vea: la foto de esa pestaña dice lo que el estado promete (con la galería en disco; si no hay, lo dice D)
  const corto = process.env.IDIOMA === 'en' ? 'Short by' : 'No alcanza por';
  const VE = { 'no-alcanza': [['pest-savings', corto], ['pest-today', corto]], 'fila-mayor': [['pest-savings', corto]] }; // «Error: el teléfono no guarda» lo revisa la vista misma (el aviso tiene que ser save_fail)
  let resB = null; try { resB = JSON.parse(fs.readFileSync(path.join(SALIDA, 'resultado.json'), 'utf8')); } catch (e) {}
  if (resB) for (const [e, lista] of Object.entries(VE)) for (const [v, frase] of lista) for (const t of C.TEMAS) {
    const f = resB.filas.find(f => f.estado === e && f.vista === v && f.tema === t);
    if (f && f.resultado === 'ok' && !(f.texto || '').toLowerCase().includes(frase.toLowerCase())) mal('B', `${e} · ${v} · ${C.NOMBRE_TEMA[t]}: la pantalla no dice «${frase}»`);
  }
  let n = 0;
  for (const e of cat.ESTADOS) {
    const d = datos(e.id); if (!d) { mal('B', `${e.id}: falta datos/${e.id}.json`); continue; }
    if (!PROMESA[e.id]) { mal('B', `${e.id}: no tiene comprobación de lo que promete`); continue; }
    let r = false; try { r = PROMESA[e.id](d); } catch (x) { r = false; }
    if (!r) mal('B', `${e.id}: los datos no cumplen lo que el estado promete («${e.que}»)`); else n++;
    if (d.reloj && d.reloj !== C.RELOJ) mal('B', `${e.id}: hecho con otro reloj (${d.reloj})`);
  }
  if (n === cat.ESTADOS.length && !sinEstado.length) ok('B', `${n} estados con datos que cumplen lo que prometen; los 9 pedidos están`);
}

if (SOLO.includes('C')) {
  const MARCAS = ['popular', 'credix', 'gollo', 'bcr', 'bac', 'banco nacional', 'davivienda', 'promerica', 'scotiabank', 'lafise', 'coopenae', 'coopeservidores', 'mucap', 'mutual',
    'pali', 'palí', 'walmart', 'maxi pali', 'masxmenos', 'automercado', 'monge', 'el verdugo', 'ekono', 'kolbi', 'kölbi', 'liberty', 'movistar', 'ice ', 'uber', 'netflix', 'spotify', 'amazon', 'starbucks', 'mcdonald', 'riteve', 'dekra'];
  const PERMITIDAS = []; // «Riteve» de los ejemplos de la app es una empresa: en los datos va «Revisión técnica» (revisión del 14 nov)
  let n = 0;
  for (const f of fs.readdirSync(path.join(__dirname, 'datos')).filter(f => f.endsWith('.json'))) {
    let txt = fs.readFileSync(path.join(__dirname, 'datos', f), 'utf8').toLowerCase(); if (FALLA === '2' && f === 'base.json') txt += ' tarjeta credix';
    const hall = MARCAS.filter(m => !PERMITIDAS.includes(m) && new RegExp('(^|[^a-záéíóúñ])' + m.trim() + '($|[^a-záéíóúñ])').test(txt));
    if (hall.length) mal('C', `${f}: ${hall.join(', ')}`); else n++;
  }
  if (!malas.some(m => m.startsWith('C.'))) ok('C', `${n} archivos de datos sin marcas`);
}

let res = null;
if (SOLO.includes('D') || SOLO.includes('E')) {
  try { res = JSON.parse(fs.readFileSync(path.join(SALIDA, 'resultado.json'), 'utf8')); } catch (e) { mal('D', `no hay ${path.relative(process.cwd(), SALIDA)}/resultado.json: correr galeria.cjs`); }
}
// CAMBIAR=a,b,c,d,e: lo que hizo la revisión del 14 nov a una copia de resultado.json, en memoria (cada letra tiene que hacer fallar D)
//  a: «Color de una deuda» con las fotos del Historial · b: «Una deuda con póliza» en «Ejemplo» como «no aplica» · c: una foto cambiada en disco
//  d: una fila de una vista que ya no existe · e: una fila de otros datos (huella vieja)
if (res && process.env.CAMBIAR) {
  const L = process.env.CAMBIAR.split(','); const fila = (e, v, t = 'light') => res.filas.find(f => f.estado === e && f.vista === v && f.tema === t);
  if (L.includes('a')) { const d = fila('base', 'dcol'), h = fila('base', 'hist'); Object.assign(d, { fotos: h.fotos.slice(), sha: h.sha.slice(), id: h.id, clave: h.clave, titulo: h.titulo }); }
  if (L.includes('b')) for (const t of C.TEMAS) Object.assign(fila('base', 'debt-poliza', t), { resultado: 'no-aplica', razon: 'x', fotos: [], sha: [] });
  if (L.includes('c')) fila('base', 'way').sha[0] = '0'.repeat(16);
  if (L.includes('d')) res.filas.push(Object.assign({}, fila('base', 'wiz-5'), { vista: 'wiz-7' }));
  if (L.includes('e')) fila('no-alcanza', 'pest-today').h = 'datos-de-antes';
}
if (res && SOLO.includes('D')) {
  const h = C.huellaApp(); const hr = FALLA === '3' ? 'x' + res.huella : res.huella;
  if (hr !== h) mal('D', `las fotos son de otra app (huella ${hr}; la de ahora es ${h}): correr galeria.cjs otra vez`);
  if (!res.completa) mal('D', 'la corrida fue parcial (ESTADOS, VISTAS o TEMAS): la galería entera se saca sin filtros');
  const VID = Object.fromEntries(VISTAS.map(v => [v.id, v]));
  const vistasDe = e => e.vistas === 'datos' ? cat.VISTAS_DE_DATOS : e.vistas === 'bienvenida' ? cat.VISTAS_BIENVENIDA : e.vistas;
  const idx = new Map(res.filas.map(f => [f.estado + '|' + f.vista + '|' + f.tema, f]));
  let faltan = 0, fotos = 0, fallas = 0, consola = 0, medidas = 0, raras = 0;
  const conFoto = new Set();
  for (const e of cat.ESTADOS) for (const vid of vistasDe(e)) {
    if (!VID[vid]) continue;
    const porTema = {};
    for (const t of C.TEMAS) {
      const f = idx.get(e.id + '|' + vid + '|' + t); porTema[t] = f;
      if (!f) { faltan++; if (faltan <= 8) mal('D', `sin fila: ${e.id} · ${vid} · ${t}`); continue; }
      if (f.resultado === 'falla') { fallas++; if (fallas <= 12) mal('D', `falla: ${e.id} · ${vid} · ${C.NOMBRE_TEMA[t]}: ${f.razon}`); }
      if (f.resultado === 'no-aplica' && !f.razon) mal('D', `no aplica sin razón: ${e.id} · ${vid} · ${t}`);
      if (f.consola && f.consola.length) { consola++; if (consola <= 8) mal('D', `error de consola: ${e.id} · ${vid} · ${C.NOMBRE_TEMA[t]}: ${f.consola[0]}`); }
      if (f.resultado === 'ok') {
        conFoto.add(vid);
        if (/\bPRO\b/.test(f.texto || '')) mal('D', `texto visible con la palabra PRO: ${e.id} · ${vid} · ${t}`);
        if (!f.fotos.length) mal('D', `ok sin fotos: ${e.id} · ${vid} · ${t}`);
        for (const p of f.fotos) {
          const ruta = path.join(SALIDA, p); if (!fs.existsSync(ruta)) { mal('D', `falta el archivo ${p}`); continue; }
          const b = fs.readFileSync(ruta); const w = b.readUInt32BE(16), hh = b.readUInt32BE(20); fotos++;
          if (w !== C.ANCHO * res.escala || hh !== C.ALTO * res.escala) { medidas++; if (medidas <= 4) mal('D', `${p} mide ${w} × ${hh}`); }
        }
      }
    }
    if (porTema.light && porTema.dark && (porTema.light.resultado === 'ok') !== (porTema.dark.resultado === 'ok')) { raras++; mal('D', `${e.id} · ${vid}: de día ${porTema.light.resultado} y de noche ${porTema.dark.resultado}`); }
  }
  // cada fila es de la app, los scripts y los datos de ahora (huella por estado), y de una vista que el catálogo tiene en ese estado
  const hAhora = Object.fromEntries(cat.ESTADOS.map(e => [e.id, C.huellaEstado(e.id)]));
  const valen = new Set(cat.ESTADOS.flatMap(e => vistasDe(e).map(v => e.id + '|' + v)));
  const viejas = res.filas.filter(f => f.h !== hAhora[f.estado]);
  if (viejas.length) mal('D', `${viejas.length} filas son de otra versión de la app, de los scripts o de los datos (por ejemplo ${viejas[0].estado} · ${viejas[0].vista}): correr galeria.cjs entera`);
  const sobran = res.filas.filter(f => !valen.has(f.estado + '|' + f.vista));
  if (sobran.length) mal('D', `${sobran.length} filas de vistas que el catálogo ya no tiene (por ejemplo ${sobran[0].estado} · ${sobran[0].vista})`);
  // cada foto se llama como su fila y es la misma que se sacó (sha); ninguna foto de más en fotos/
  const nombradas = new Set(); let malNombre = 0, cambiada = 0;
  for (const f of res.filas) (f.fotos || []).forEach((p, i) => { nombradas.add(p);
    if (p !== path.join('fotos', f.estado, f.tema, `${f.vista}-${i + 1}.png`)) { malNombre++; if (malNombre <= 4) mal('D', `${f.estado} · ${f.vista} · ${f.tema} apunta a otra foto: ${p}`); }
    const r = path.join(SALIDA, p); if (fs.existsSync(r) && (!f.sha || C.sha(r) !== f.sha[i])) { cambiada++; if (cambiada <= 4) mal('D', `${p} no es la foto que se sacó (sha distinto)`); } });
  const sueltas = []; const dirF = path.join(SALIDA, 'fotos');
  if (fs.existsSync(dirF)) for (const e of fs.readdirSync(dirF)) for (const t of fs.readdirSync(path.join(dirF, e))) for (const x of fs.readdirSync(path.join(dirF, e, t))) { const p = path.join('fotos', e, t, x); if (!nombradas.has(p)) sueltas.push(p); }
  if (sueltas.length) mal('D', `${sueltas.length} fotos en disco sin fila (por ejemplo ${sueltas[0]}): de una corrida anterior`);
  // lo que se ve es lo que la vista promete: el id fijo del catálogo (idEs), y el de esperado.json para las hojas (de la corrida revisada)
  const ESP_F = path.join(__dirname, 'esperado.json'); let esp = {}; try { esp = JSON.parse(fs.readFileSync(ESP_F, 'utf8')); } catch (e) {}
  const nuevo = {}; let otraCosa = 0, aplicaDistinto = 0;
  for (const v of VISTAS) {
    const ok = res.filas.filter(f => f.vista === v.id && f.resultado === 'ok');
    const ids = [...new Set(ok.map(f => f.id))].sort();
    nuevo[v.id] = { id: ids, aplica: [...new Set(ok.map(f => f.estado))].sort() };
    for (const f of ok) if (v.idEs && !(v.idEs instanceof RegExp ? v.idEs.test(f.id) : f.id === v.idEs)) { otraCosa++; if (otraCosa <= 6) mal('D', `${f.estado} · ${v.id} · ${C.NOMBRE_TEMA[f.tema]} muestra ${f.id}, no ${v.idEs}`); }
    if (ids.some(i => !i || i.includes(':?'))) mal('D', `${v.id}: no se sabe qué muestra (${ids.join(', ')}): agregar su clave a QUE_SE_VE`);
    const e0 = esp[v.id]; if (!e0) continue;
    if (JSON.stringify(e0.id) !== JSON.stringify(ids)) { otraCosa++; mal('D', `${v.id} muestra ${ids.join(', ') || 'nada'}; en esperado.json: ${e0.id.join(', ')}`); }
    if (JSON.stringify(e0.aplica) !== JSON.stringify(nuevo[v.id].aplica)) { aplicaDistinto++;
      const de = e0.aplica.filter(x => !nuevo[v.id].aplica.includes(x)), mas = nuevo[v.id].aplica.filter(x => !e0.aplica.includes(x));
      mal('D', `${v.id}: ${de.length ? 'ya no sale en ' + de.join(', ') : ''}${de.length && mas.length ? ' y ' : ''}${mas.length ? 'ahora sale en ' + mas.join(', ') : ''} (esperado.json)`); }
  }
  const sinEsp = VISTAS.filter(v => !esp[v.id]).map(v => v.id);
  if (process.env.ACTUALIZAR === '1') { fs.writeFileSync(ESP_F, JSON.stringify(nuevo, null, 1) + '\n'); console.log('esperado.json reescrito: revisar el diff con git antes de subir'); }
  else if (sinEsp.length) mal('D', `vistas sin línea en esperado.json: ${sinEsp.join(', ')} (ACTUALIZAR=1 node comprobar.cjs, y revisar el diff)`);
  // dos vistas distintas con las mismas fotos en un estado: alguna no abrió lo suyo (salvo las de IGUALES)
  const grupo = {}; (cat.IGUALES || []).forEach((g, i) => g.forEach(v => { grupo[v] = i; }));
  const porFoto = new Map();
  for (const f of res.filas) if (f.resultado === 'ok' && f.sha && f.sha.length) { const k = f.estado + '|' + f.tema + '|' + f.sha.join(','); if (!porFoto.has(k)) porFoto.set(k, []); porFoto.get(k).push(f.vista); }
  let dobles = 0;
  for (const [k, vs] of porFoto) if (vs.length > 1 && new Set(vs.map(v => v in grupo ? 'g' + grupo[v] : v)).size > 1) { dobles++; if (dobles <= 6) mal('D', `${k.split('|').slice(0, 2).join(' · ')}: ${vs.join(', ')} tienen las mismas fotos`); }
  const nunca = cat.VISTAS_DE_DATOS.filter(v => VID[v] && !VID[v].centinela && !conFoto.has(v));
  const centinelas = VISTAS.filter(v => v.centinela && conFoto.has(v.id)).map(v => v.id);
  if (centinelas.length) mal('D', `hay más pasos que los del catálogo (salió un centinela): ${centinelas.join(', ')}; agregar el paso y mover el centinela`);
  if (nunca.length) mal('D', `vistas que no salen en ningún estado (revisar el catálogo o los datos): ${nunca.join(', ')}`);
  if (faltan > 8) mal('D', `… y ${faltan - 8} filas más sin hacer`);
  if (fallas > 12) mal('D', `… y ${fallas - 12} fallas más`);
  const n = k => res.filas.filter(f => f.resultado === k).length;
  if (!malas.some(m => m.startsWith('D.'))) ok('D', `${n('ok')} vistas con foto y ${n('no-aplica')} que no aplican (con razón), ${fotos} fotos de ${C.ANCHO} × ${C.ALTO} a escala ${res.escala}, 0 fallas, 0 errores de consola, huella ${res.huella}`);
}

if (res && SOLO.includes('E')) {
  let barr = null; try { barr = JSON.parse(fs.readFileSync(path.join(SALIDA, 'barrido.json'), 'utf8')); } catch (e) { mal('E', 'no hay barrido.json (galeria.cjs sin BARRIDO=0)'); }
  if (barr) {
    if (barr.huella !== res.huella) mal('E', 'el barrido es de otra app');
    const hE = {}; const viejos = barr.toques.filter(t => t.h !== (hE[t.estado] = hE[t.estado] || C.huellaEstado(t.estado)));
    if (viejos.length) mal('E', `${viejos.length} toques son de otra versión (app, scripts o datos): correr galeria.cjs entera`);
    const claves = new Map(); // estado → lo que muestran las fotos (id de QUE_SE_VE)
    for (const f of res.filas) if (f.resultado === 'ok') { if (!claves.has(f.estado)) claves.set(f.estado, new Set()); claves.get(f.estado).add(f.id); }
    const sin = []; let n = 0;
    for (const tq of barr.toques) {
      if (tq.recorrido || tq.tipo === 'pestaña' || tq.tipo === 'bienvenida') continue; // los recorridos y las pestañas tienen sus vistas
      n++; if (!(claves.get(tq.estado) || new Set()).has(tq.id)) sin.push(`${tq.estado} · ${tq.tab} · «${tq.texto || tq.accion}» abre ${tq.id}`);
    }
    if (sin.length) { mal('E', `${sin.length} toques abren algo sin foto en ese estado:`); sin.slice(0, 30).forEach(s => malas.push('   ' + s)); if (sin.length > 30) malas.push(`   … y ${sin.length - 30} más`); }
    else ok('E', `${n} toques de las 4 pestañas en ${new Set(barr.toques.map(t => t.estado)).size} estados: todo lo que abren tiene foto`);
  }
}

for (const b of bien) console.log('ok   ' + b);
for (const m of malas) console.log('MAL  ' + m);
console.log(malas.length ? `\nLa galería NO está completa (${malas.filter(m => !m.startsWith(' ')).length} problemas).` : '\nLa galería está completa.');
process.exit(malas.length ? 1 : 0);
