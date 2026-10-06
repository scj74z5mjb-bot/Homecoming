// Lector del teléfono (prototipo): saca monto, moneda, tipo y comercio del TEXTO ya abierto. Sin lookbehind (regla 5 de CLAUDE.md).
// Formatos: A4-bancos-ticos.md §4 (marcadores en vez de datos reales). Si duda, devuelve ok:false y la app pregunta («Pegar»).
export function leerMonto(s) {
  const m = String(s).match(/(CRC|USD|₡|¢|\$)?\s*:?\s*(\d[\d.,]*\d|\d)\s*(CRC|USD|Colones|Dólares|Dolares)?/i);
  if (!m) return null;
  const mon = (m[1] || m[3] || '').toUpperCase();
  const moneda = /USD|\$|D[OÓ]LARES/.test(mon) ? 'USD' : /CRC|₡|¢|COLONES/.test(mon) ? 'CRC' : null;
  let n = m[2];
  const ult = Math.max(n.lastIndexOf('.'), n.lastIndexOf(','));
  let valor;
  if (ult < 0) valor = Number(n);
  else {
    const dec = n.length - ult - 1, otro = n.slice(0, ult).search(/[.,]/) >= 0;
    if (dec === 3 && !otro) return { moneda, ambiguo: true, texto: n };       // «1.234» o «3,525»: no se sabe si son miles; se pregunta
    const enteros = n.slice(0, ult).replace(/[.,]/g, '');
    valor = dec <= 2 ? Number(enteros + '.' + n.slice(ult + 1)) : Number(n.replace(/[.,]/g, ''));
  }
  return Number.isFinite(valor) ? { moneda, valor } : null;
}

export function leer({ banco, asunto = '', texto = '' }) {
  const t = asunto + '\n' + texto;
  let tipo = 'otro';
  if (/Comprobante de Pago de Tarjeta/i.test(t)) tipo = 'pago-tarjeta';
  else if (/Retiro sin tarjeta/i.test(t)) tipo = 'retiro';
  else if (/DEVOLUCI[OÓ]N/i.test(t)) tipo = 'devolucion';
  else if (/realiz[oó] una transferencia (electr[oó]nica )?a su cuenta|recibi[oó] una transferencia/i.test(t)) tipo = 'entrada';
  else if (/Tipo de Transacci[oó]n:\s*(COMPRA|QUASI_CASH)|Compra realizada en|comprobante de Compra/i.test(t)) tipo = 'compra';
  else if (/SINPE/i.test(t)) tipo = 'sinpe';
  // el monto es el número que sigue a una etiqueta, nunca «el último número» (A4 §0.1)
  const e = t.match(/(?:Monto|TOTAL|por un monto de|monto de)\s*:?\s*([^\n]{0,40})/i);
  const mon = e && leerMonto(e[1]);
  if (!mon || mon.ambiguo || !mon.moneda) return { ok: false, tipo, razon: !mon ? 'sin-monto' : mon.ambiguo ? 'ambiguo' : 'sin-moneda' };
  let comercio = null;
  const c1 = t.match(/Comercio:\s*(.+?)(?:\s{2,}|\n|Ciudad)/i) || t.match(/Compra realizada en\s+(.+?)\s+el\s+\d/i);
  if (c1) comercio = c1[1].trim();
  return { ok: true, banco, tipo, moneda: mon.moneda, monto: mon.valor, comercio };
}

// Aviso de Gmail al agregar la dirección de reenvío: saca el código y el enlace. El enlace solo se ofrece si es https y de un dominio de Google.
export function leerConfirmacion(texto, sufijos = ['google.com']) {
  const c = String(texto).match(/(?:C[oó]digo de confirmaci[oó]n|Confirmation code)\s*:?\s*(\d{6,12})/i);
  let enlace = null;
  for (const m of String(texto).matchAll(/https:\/\/[^\s<>"')]+/g)) {
    try { const h = new URL(m[0]).hostname.toLowerCase(); if (sufijos.some(s => h === s || h.endsWith('.' + s))) { enlace = m[0]; break; } } catch (e) { /* enlace roto: se ignora */ }
  }
  return { codigo: c ? c[1] : null, enlace };
}
