import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

function partesDecimales(monto) {
  const texto = String(monto);
  const match = /^(\d+)(?:\.(\d{1,3}))?$/.exec(texto);
  if (!match) throw new TypeError(`Monto fuera del contrato: ${texto}`);
  return {
    entero: BigInt(match[1]),
    fraccion: BigInt((match[2] || '').padEnd(3, '0')),
  };
}

function centimos(monto) {
  const { entero, fraccion } = partesDecimales(monto);
  return entero * 100n + (fraccion + 5n) / 10n;
}

function milSimas(monto) {
  const { entero, fraccion } = partesDecimales(monto);
  return entero * 1000n + fraccion;
}

function enteroValido(valor, nombre) {
  if (!Number.isSafeInteger(valor) || valor < 0) {
    throw new TypeError(`${nombre} debe ser un entero no negativo seguro`);
  }
  return BigInt(valor);
}

function lineaMeses({ salario, horasSemana, deudas }) {
  const sueldo = centimos(salario);
  if (!Array.isArray(deudas)) throw new TypeError('deudas debe ser una lista');
  let ordinarias = 0n;
  let conTasaPositiva = 0n;
  let cuotas = 0n;
  for (const deuda of deudas) {
    if (deuda.tipo === 'cuotas') {
      const cuota = centimos(deuda.cuota);
      const faltan = enteroValido(deuda.cuotasFaltan, 'cuotasFaltan');
      cuotas += cuota * faltan;
    } else if (deuda.tipo === 'tarjeta' || deuda.tipo === 'prestamo') {
      const saldo = centimos(deuda.saldo);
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
    // floor((2d+s)/(2s)) = floor(d/s + 1/2): entero más cercano y medio hacia arriba.
    m = (2n * deuda + sueldo) / (2n * sueldo);
  }
  const conHoras = horasSemana !== null && horasSemana !== undefined
    && horasSemana !== '' && Number(horasSemana) > 0;
  const sale = sueldo > 0n && deuda > 0n && conHoras && m >= 2n;
  const numero = m === null ? null : Number(m);
  return {
    deudaCajita: Number(deuda) / 100,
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
  function monto(milSimas) {
    return Number((milSimas / 1000).toFixed(3));
  }
  function conPrecision(valor, precision) {
    if (precision === 0) return Math.round(valor / 1000) * 1000;
    if (precision === 2) return Math.round(valor / 10) * 10;
    return valor;
  }

  const entradas = [];
  for (let i = 0; i < n; i += 1) {
    const horasSemana = i % 17 === 0 ? null : i % 19 === 0 ? 0 : entre(1, 112);
    const precision = [0, 2, 3][i % 3];
    if (i % 5 === 0) {
      const salarioCents = 2 * entre(5000000, 250000000);
      const k = entre(1, 10);
      const deudaCents = ((2 * k + 1) * salarioCents) / 2;
      entradas.push({
        salario: Number((salarioCents / 100).toFixed(2)),
        horasSemana,
        deudas: [{ tipo: 'tarjeta', saldo: Number((deudaCents / 100).toFixed(2)), tasa: 24 }],
      });
      continue;
    }

    const salarioMilesimas = conPrecision(entre(100000000, 5000000000), precision);
    const salario = monto(salarioMilesimas);
    const deudas = [];
    let restante = salarioMilesimas * 200;
    const cantidad = entre(1, 5);
    for (let j = 0; j < cantidad; j += 1) {
      const tipo = ['tarjeta', 'prestamo', 'cuotas'][entre(0, 2)];
      if (tipo === 'cuotas') {
        const cuotasFaltan = entre(1, 200);
        const cuotaMilesimas = conPrecision(entre(0, Math.floor(restante / cuotasFaltan)), precision);
        deudas.push({ tipo, cuota: monto(cuotaMilesimas), cuotasFaltan });
        restante -= cuotaMilesimas * cuotasFaltan;
      } else {
        const saldoMilesimas = conPrecision(entre(0, restante), precision);
        deudas.push({ tipo, saldo: monto(saldoMilesimas), tasa: entre(0, 36) });
        restante -= saldoMilesimas;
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
    const igual = ['deudaCajita', 'm', 'sale', 'es', 'en'].every(
      (clave) => obtenido[clave] === caso.esperado[clave],
    );
    if (igual) pasan += 1;
    else console.error(`FALLA ${caso.nombre}`, { esperado: caso.esperado, obtenido });
  }
  console.log(`${pasan} de ${casos.length} casos de horas`);
  return pasan === casos.length ? 0 : 1;
}

export { lineaMeses, azar, centimos, milSimas };

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const ruta = process.argv[2] || path.join(path.dirname(fileURLToPath(import.meta.url)), 'casos-horas-v2.json');
  process.exitCode = verificar(ruta);
}
