import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const aqui = path.dirname(fileURLToPath(import.meta.url));
const fuentes = process.env.FUENTES || path.resolve(aqui, '../../fuentes');
const v8 = fs.readFileSync(path.join(fuentes, 'spec-v8.md'), 'utf8');
const viejo = fs.readFileSync(path.join(fuentes, 'spec-v7115-v7116.md'), 'utf8');
const leer = (nombre) => JSON.parse(fs.readFileSync(path.join(aqui, nombre), 'utf8'));
const ajustes = leer('ajustes-6v8-40.json');
const pasos = leer('paso-v7116-v8.json');
const ingles = leer('ingles.json');

function contar(nombre, resultados) {
  const buenos = resultados.filter(Boolean).length;
  console.log(`${buenos} de ${resultados.length} ${nombre}`);
  return buenos === resultados.length;
}

function probarAjustes() {
  if (process.env.SEMBRAR === 'ajustes') ajustes[0].cita = 'cita sembrada que no existe';
  const r = [];
  r.push(new Set(ajustes.map((x) => x.id)).size === ajustes.length);
  for (const punto of [1, 2, 3, 4, 5, 6, 7]) r.push(ajustes.some((x) => x.punto === punto));
  for (const x of ajustes) {
    r.push(['id', 'punto', 'cita', 'que_se_mira', 'esperado', 'anchos'].every((k) => k in x));
    r.push(v8.includes(x.cita));
    r.push(Array.isArray(x.anchos) && x.anchos.length > 0 && x.anchos.every((a) => [440, 390, 360, 320].includes(a)));
  }
  return contar('comprobaciones de Ajustes', r);
}

function probarPasos() {
  const datos = process.env.SEMBRAR === 'paso' ? pasos.filter((x) => x.seccion !== '6cc') : pasos;
  const r = [];
  r.push(new Set(datos.map((x) => x.id)).size === datos.length);
  for (const seccion of ['6cc', '6ca', '6bz', '6by', '6bx', '6bw', '6bv', '6bu', '6bt', '6br']) {
    r.push(datos.some((x) => x.seccion === seccion));
  }
  for (const x of datos) {
    r.push(['id', 'seccion', 'cita', 'que_se_ve', 'toca_matematica', 'choque_con'].every((k) => k in x));
    r.push(viejo.includes(x.cita));
    r.push(typeof x.toca_matematica === 'boolean');
    r.push(x.choque_con === null || v8.includes(`### ${x.choque_con} ·`));
  }
  return contar('comprobaciones del paso a v8', r);
}

function probarIngles() {
  if (process.env.SEMBRAR === 'ingles') ingles[0].en_propuesto = 'x'.repeat(1000);
  const r = [];
  r.push(new Set(ingles.map((x) => x.clave)).size === ingles.length);
  for (const x of ingles) {
    r.push(['clave', 'es', 'en_hoy', 'en_propuesto', 'por_que', 'tipo'].every((k) => k in x));
    if (x.tipo === 'arreglo') {
      r.push(v8.includes(x.clave));
      r.push(v8.includes(x.es));
    } else {
      r.push(x.tipo === 'propuesta' && x.por_que.includes('PROPUESTA, sin aprobar'));
    }
    const corto = x.en_propuesto.length <= x.es.length * 1.5;
    const explicado = /supera 1,5|necesita las dos palabras/i.test(x.por_que);
    r.push(corto || explicado);
  }
  return contar('comprobaciones de inglés', r);
}

const resultados = [probarAjustes(), probarPasos(), probarIngles()];
const suites = resultados.filter(Boolean).length;
console.log(`${suites} de ${resultados.length} suites estructurales`);
process.exitCode = suites === resultados.length ? 0 : 1;
