import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { centimos, milSimas } from './horas_ref.js';

const nombres = [
  'mayor_que_2', 'trunca_cociente', 'medio_hacia_abajo', 'cuotas_nunca',
  'cuotas_siempre', 'cuotas_sin_exigir_tasa', 'trunca_cada_saldo',
  'redondea_saldos_a_colones', 'redondea_suma', 'suma_flotante',
  'salario_sin_redondear', 'sin_guarda_salario', 'sin_guarda_horas', 'regla_vieja_173',
];

function truncCentimos(monto) {
  return milSimas(monto) / 10n;
}

function colonesCentimos(monto) {
  return BigInt(Math.round(Number(monto))) * 100n;
}

function sumaAlFinal(entrada, flotante) {
  let ordinarias = [];
  let positivas = [];
  let cuotas = [];
  for (const d of entrada.deudas) {
    if (d.tipo === 'cuotas') cuotas.push(Number(d.cuota) * d.cuotasFaltan);
    else {
      ordinarias.push(Number(d.saldo));
      if (Number(d.saldo) > 0 && d.tasa > 0) positivas.push(Number(d.saldo));
    }
  }
  const valores = positivas.length ? ordinarias : ordinarias.concat(cuotas);
  if (flotante) return BigInt(Math.round(valores.reduce((a, b) => a + b, 0) * 100));
  const milesimas = valores.reduce((a, b) => a + milSimas(b), 0n);
  return (milesimas + 5n) / 10n;
}

function crearFuncion(id) {
  return function mutante({ salario, horasSemana, deudas }) {
    const sueldo = id === 11 ? BigInt(Math.trunc(Number(salario) * 100)) : centimos(salario);
    let deuda;
    if (id === 9 || id === 10) {
      deuda = sumaAlFinal({ salario, horasSemana, deudas }, id === 10);
    } else {
      let ordinarias = 0n;
      let conTasa = 0n;
      let cuotas = 0n;
      for (const d of deudas) {
        if (d.tipo === 'cuotas') {
          const convertir = id === 7 ? truncCentimos : id === 8 ? colonesCentimos : centimos;
          cuotas += convertir(d.cuota) * BigInt(d.cuotasFaltan);
        } else {
          const convertir = id === 7 ? truncCentimos : id === 8 ? colonesCentimos : centimos;
          const saldo = convertir(d.saldo);
          if (saldo > 0n) {
            ordinarias += saldo;
            if (d.tasa > 0) conTasa += saldo;
          }
        }
      }
      if (id === 4) deuda = ordinarias;
      else if (id === 5) deuda = ordinarias + cuotas;
      else if (id === 6) deuda = ordinarias > 0n ? ordinarias : cuotas;
      else deuda = conTasa > 0n ? ordinarias : ordinarias + cuotas;
    }

    let m;
    if (id === 12) {
      m = Math.round(Number(deuda) / Number(sueldo));
    } else if (id === 14) {
      const horasMes = Math.round(Math.round(horasSemana) * 52 / 12);
      m = Math.round((Number(deuda) / Number(sueldo)) * horasMes / 173);
    } else if (sueldo === 0n) {
      m = null;
    } else if (id === 2) {
      m = deuda / sueldo;
    } else if (id === 3) {
      m = (2n * deuda + sueldo - 1n) / (2n * sueldo);
    } else {
      m = (2n * deuda + sueldo) / (2n * sueldo);
    }
    const conHoras = id === 13 || (horasSemana !== null && horasSemana !== undefined
      && horasSemana !== '' && Number(horasSemana) > 0);
    const umbral = id === 1 ? m > 2 : m >= 2;
    const sale = (id === 12 || sueldo > 0n) && deuda > 0n && conHoras && umbral;
    const numero = m === null ? null : Number(m);
    return {
      deudaCajita: Number(deuda) / 100,
      m: numero,
      sale,
      es: sale ? `unos ${numero} meses de trabajo` : null,
      en: sale ? `about ${numero} months of work` : null,
    };
  };
}

function contarMutantes(casos) {
  return nombres.map((nombre, indice) => {
    const fn = crearFuncion(indice + 1);
    let atrapan = 0;
    for (const caso of casos) {
      let obtenido;
      try {
        obtenido = fn(caso.entrada);
      } catch {
        atrapan += 1;
        continue;
      }
      const igual = ['deudaCajita', 'm', 'sale', 'es', 'en'].every(
        (clave) => obtenido[clave] === caso.esperado[clave],
      );
      if (!igual) atrapan += 1;
    }
    return { id: indice + 1, nombre, atrapan, total: casos.length };
  });
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const ruta = process.argv[2] || path.join(path.dirname(fileURLToPath(import.meta.url)), 'casos-horas-v2.json');
  const casos = JSON.parse(fs.readFileSync(ruta, 'utf8'));
  const resultados = contarMutantes(casos);
  for (const r of resultados) console.log(`mutante ${r.id} ${r.nombre}: ${r.atrapan} de ${r.total} casos lo atrapan`);
  const buenos = resultados.filter((r) => r.atrapan > 0).length;
  console.log(`${buenos} de ${resultados.length} mutantes atrapados`);
  process.exitCode = buenos === resultados.length ? 0 : 1;
}

export { contarMutantes };
