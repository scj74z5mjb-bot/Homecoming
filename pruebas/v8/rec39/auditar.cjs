// auditar.cjs · spec 6v8.29 (fila 39), copiado de la maqueta de Diseño (auditar.js): corre los recorridos de la app paso por paso (con «Siguiente» de verdad)
// y le pasa las reglas de lib.cjs a cada paso. Uso: node auditar.cjs   (MUTANTE=1: sin las capas de la fila 39; tiene que fallar)
//      ESTADOS=faltan-de-anotar,base,pro  ANCHOS=440,390,320  TEMAS=dark,light  TOURS=…  FOTOS=carpeta  SAB=<sabotaje>  SALIDA=archivo.json
//      BARRAS=env | cuerpo | raiz  (arreglo del 17 nov): con la barra de estado del iPhone simulada (lib.cjs, simBarra). El marco tiene que quedar a 8 px o más de ella
//      y la tarjeta fuera de ella. SAB=iphone apaga la regla 9 de la capa 59 (solo falla con BARRAS=); SAB=parte apaga la regla 10 (lo que no se puede cortar).
// Sale con 1 si hay algún defecto (o un error de consola, o un texto fuera de la tabla de nombra.js).
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'), os = require('os'); const L = require('./lib.cjs'); const { NOMBRA, TITULOS } = require('./nombra.cjs');
const capa = process.env.MUTANTE === '1' ? 'mutante' : 'app', ESTADOS = (process.env.ESTADOS || 'faltan-de-anotar,base,pro').split(','), ANCHOS = (process.env.ANCHOS || '440,390,320').split(',').map(Number), TEMAS = (process.env.TEMAS || 'dark,light').split(',');
const BARRAS = process.env.BARRAS || '';
const FOTOS = process.env.FOTOS || '', SALIDA = process.env.SALIDA || path.join(os.tmpdir(), 'rec39-auditoria-' + capa + (BARRAS ? '-barras-' + BARRAS : '') + (process.env.SAB ? '-sab-' + process.env.SAB : '') + '.json');
// sabotajes: cada uno apaga UN arreglo de la capa 59 (data-rec39off) o rompe algo con CSS, para ver fallar su regla
const SAB = { borde: { off: 'borde' }, globo: { off: 'globo' }, corte: { off: 'corte' }, barra: { off: 'barra' }, asoma: { off: 'asoma' }, iphone: { off: 'iphone' }, parte: { off: 'parte' },
  pegada: { css: '#tour{margin-top:-6px!important}' }, fuera: { css: '#tour{left:-20px!important;right:40px!important}' }, tapa: { css: '#tour{margin-top:-60px!important}' }, pestana: { js: "document.querySelectorAll('.tabs .tab').forEach(b=>b.classList.remove('on'))", cadaPaso: true } ,
  // la frase cambia y ya no está en la tabla · un paso apunta a otra cosa que la que su frase nombra · se destapa lo que la v8 esconde
  texto: { antes: "I18N.es.ct_today1_b='Aquí ves todo.'" }, apunta: { antes: "(()=>{const o=TIPS.today;TIPS.today=function(){const L=o.apply(this,arguments);L[0]=Object.assign({},L[0],{sel:'#untilCard'});return L}})()" },
  escondido: { css: 'html body #view #mnTot.tp-fuera{display:flex!important}html body #view #bgCard.tp-fuera{display:block!important}' } };
const toursDe = estado => (process.env.TOURS ? process.env.TOURS.split(',') : ['today', 'debts', 'savings', 'progress'].concat(estado === 'pro' ? ['pro'] : []).concat(estado === 'faltan-de-anotar' ? ['entrar'] : []));
(async () => {
  fs.mkdirSync(path.dirname(SALIDA), { recursive: true }); if (FOTOS) fs.mkdirSync(FOTOS, { recursive: true });
  const br = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : {}); const P = [], ERR = []; const sab = process.env.SAB ? SAB[process.env.SAB] : null; if (process.env.SAB && !sab) throw new Error('sabotaje desconocido');
  for (const estado of ESTADOS) for (const tema of TEMAS) for (const w of ANCHOS) {
    const [ctx, pg] = await L.abrirCapa(br, { estado, tema, w, h: L.ALTO[w], capa, sabotaje: sab && sab.css ? { css: sab.css } : null });
    const barra = BARRAS ? await L.simBarra(pg, w, BARRAS) : 0;
    if (sab && sab.off) await pg.evaluate(o => { document.documentElement.dataset.rec39off = o; }, sab.off);
    if (sab && sab.antes) await pg.evaluate(sab.antes);
    for (const tb of toursDe(estado)) {
      let ok = await L.iniciar(pg, tb), antes = '';
      for (let k = 0; ok && k < 10; k++) {
        if (sab && sab.js) await pg.evaluate(sab.js);
        const m = await pg.evaluate(L.medirEnPagina); if (!m) break; const id = m.tb + ':' + m.i; if (id === antes) break; antes = id; m.barra = barra;
        const tabla = NOMBRA[m.texto], nb = tabla ? await pg.evaluate(L.nombradoEnPagina, tabla) : null;
        const D = L.reglas(m, nb);
        if (!tabla) D.push({ regla: 'texto', que: 'la frase no está en la tabla de frases aprobadas o listadas: «' + m.texto + '»' });
        if (m.mnTot || m.bgCard) D.push({ regla: 'escondido', que: 'el recorrido enseña algo que la pantalla normal de la v8 no tiene: ' + [m.mnTot ? 'la fila «Lo que te queda» de «Tu mes»' : '', m.bgCard ? 'el bloque de los grupos' : ''].filter(Boolean).join(' y ') });
        if (!TITULOS.includes(m.titulo)) D.push({ regla: 'texto', que: 'el título no está en la tabla: «' + m.titulo + '»' });
        const f = `${capa || 'app'}-${estado}-${tb}-${m.tb === tb || tb === 'entrar' ? '' : m.tb + '-'}${m.i + 1}-${w}-${tema === 'dark' ? 'noche' : 'dia'}.png`;
        if (FOTOS) await pg.screenshot({ path: path.join(FOTOS, f) });
        P.push({ capa: capa || 'app', estado, tema, w, h: L.ALTO[w], pedido: tb, f, D, m, nb });   // nb: dónde quedó lo que la frase nombra (para revisar los pasos que pasan por poco)
        if (m.i + 1 >= m.n) { // el último: «Listo» cierra; si encadena otro recorrido (el del PRO después del de Tu plata), se sigue midiendo
          await pg.locator('#tourNext').click(); await pg.waitForTimeout(1500); ok = await L.quieto(pg, 2500); if (!ok) break; continue; }
        ok = await L.siguiente(pg);
      }
      await L.cerrar(pg);
    }
    if (pg._err.length) ERR.push({ estado, tema, w, err: pg._err });
    await ctx.close();
  }
  await br.close();
  const malos = P.filter(p => p.D.length), porRegla = {}; L.REGLAS.concat(['texto', 'escondido']).forEach(r => porRegla[r] = P.filter(p => p.D.some(d => d.regla === r)).length);
  fs.writeFileSync(SALIDA, JSON.stringify({ capa: capa || 'app', cuando: new Date().toISOString(), pasos: P.length, conDefecto: malos.length, porRegla, errores: ERR, P }, null, 1));
  console.log(`${capa || 'la app como está'}${BARRAS ? ' [barra de estado simulada: ' + BARRAS + ']' : ''}${process.env.SAB ? ' [sabotaje ' + process.env.SAB + ']' : ''}: ${P.length - malos.length} de ${P.length} pasos sin defecto · por regla (pasos que la rompen): ` + Object.entries(porRegla).map(([k, v]) => k + ' ' + v).join(' · ') + ` · errores de consola: ${ERR.length}`);
  if (process.env.VER) malos.forEach(p => console.log(`  ${p.estado} ${p.w} ${p.tema} ${p.pedido} ${p.m.i + 1}/${p.m.n} «${p.m.titulo}»: ` + p.D.map(d => d.regla + ' (' + d.que + ')').join(' | ')));
  process.exit(malos.length || ERR.length ? 1 : 0);
})();
