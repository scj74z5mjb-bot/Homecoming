import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

'use strict';

function enteroValido(valor, nombre) {
  if (!Number.isSafeInteger(valor) || valor < 0) {
    throw new TypeError(`${nombre} debe ser un entero no negativo seguro`);
  }
  return BigInt(valor);
}

function lineaMeses({ salario, horasSemana, deudas }) {
  void horasSemana;
  const sueldo = enteroValido(salario, 'salario');
  if (!Array.isArray(deudas)) throw new TypeError('deudas debe ser una lista');

  let ordinarias = 0n;
  let conTasaPositiva = 0n;
  let cuotas = 0n;
  for (const deuda of deudas) {
    if (deuda.tipo === 'cuotas') {
      const cuota = enteroValido(deuda.cuota, 'cuota');
      const faltan = enteroValido(deuda.cuotasFaltan, 'cuotasFaltan');
      cuotas += cuota * faltan;
    } else if (deuda.tipo === 'tarjeta' || deuda.tipo === 'prestamo') {
      const saldo = enteroValido(deuda.saldo, 'saldo');
      if (saldo > 0n) {
        ordinarias += saldo;
        if (deuda.tasa > 0) conTasaPositiva += saldo;
      }
    } else {
      throw new TypeError(`tipo desconocido: ${deuda.tipo}`);
    }
  }

  const deuda = conTasaPositiva > 0n ? ordinarias : ordinarias + cuotas;
  let m = null;
  if (sueldo > 0n) {
    // floor((2d+s)/(2s)) = floor(d/s + 1/2): redondeo al entero más cercano, .5 sube.
    m = (2n * deuda + sueldo) / (2n * sueldo);
  }
  const sale = sueldo > 0n && deuda > 0n && m >= 2n;
  const numero = m === null ? null : Number(m);
  return {
    deudaCajita: Number(deuda),
    m: numero,
    sale,
    es: sale ? `unos ${numero} meses de trabajo` : null,
    en: sale ? `about ${numero} months of work` : null,
  };
}

function azar(semilla, n) {
  if (!Number.isSafeInteger(n) || n < 0) throw new TypeError('n debe ser un entero no negativo');
  let estado = Number(semilla) >>> 0;
  function uint32() {
    estado = (estado + 0x6d2b79f5) >>> 0;
    let z = estado;
    z = Math.imul(z ^ (z >>> 15), z | 1);
    z ^= z + Math.imul(z ^ (z >>> 7), z | 61);
    return (z ^ (z >>> 14)) >>> 0;
  }
  function entre(minimo, maximo) {
    return minimo + Math.floor((uint32() / 4294967296) * (maximo - minimo + 1));
  }

  const entradas = [];
  for (let i = 0; i < n; i += 1) {
    const horasSemana = entre(1, 112);
    if (i % 5 === 0) {
      const salario = 2 * entre(50000, 2500000);
      const k = entre(1, 10);
      entradas.push({
        salario,
        horasSemana,
        deudas: [{ tipo: 'tarjeta', saldo: ((2 * k + 1) * salario) / 2, tasa: 24 }],
      });
      continue;
    }

    const salario = entre(100000, 5000000);
    const deudas = [];
    let restante = salario * 200;
    const cantidad = entre(1, 5);
    for (let j = 0; j < cantidad; j += 1) {
      const tipo = ['tarjeta', 'prestamo', 'cuotas'][entre(0, 2)];
      if (tipo === 'cuotas') {
        const cuotasFaltan = entre(1, 200);
        const cuota = entre(0, Math.floor(restante / cuotasFaltan));
        deudas.push({ tipo, cuota, cuotasFaltan });
        restante -= cuota * cuotasFaltan;
      } else {
        const saldo = entre(0, restante);
        deudas.push({ tipo, saldo, tasa: entre(0, 36) });
        restante -= saldo;
      }
    }
    entradas.push({ salario, horasSemana, deudas });
  }
  return entradas;
}

function verificar(ruta) {
  const casos = JSON.parse(fs.readFileSync(ruta, 'utf8'));
  let pasan = 0;
  for (const caso of casos) {
    const obtenido = lineaMeses(caso.entrada);
    const esperado = caso.esperado;
    const igual = ['deudaCajita', 'm', 'sale', 'es', 'en'].every(
      (clave) => obtenido[clave] === esperado[clave],
    );
    if (igual) {
      pasan += 1;
    } else {
      console.error(`FALLA ${caso.nombre}`, { esperado, obtenido });
    }
  }
  console.log(`${pasan} de ${casos.length} pasan`);
  return pasan === casos.length ? 0 : 1;
}

export { lineaMeses, azar };

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const ruta = process.argv[2] || path.join(path.dirname(fileURLToPath(import.meta.url)), 'casos-horas.json');
  process.exitCode = verificar(ruta);
}
