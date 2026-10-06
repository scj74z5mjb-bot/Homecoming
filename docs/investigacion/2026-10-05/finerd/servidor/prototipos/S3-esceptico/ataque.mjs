// Escéptico de S3: usa copias SIN cambios de buzon.mjs, cfg-demo.mjs, muestras.mjs, lector.mjs (importadas desde ../S3/proto).
import { manejar, tiendaMemoria, VIDA } from '../S3/proto/buzon.mjs';
import { cfg, ID, bancoFirmado, reenviar } from '../S3/proto/cfg-demo.mjs';
import { cuerpoBAC, CRLF } from '../S3/proto/muestras.mjs';
import { leerConfirmacion } from '../S3/proto/lector.mjs';
import { nuevoPar } from '../S3/proto/sobre.mjs';
const out = {};
const T0 = Date.UTC(2026, 9, 6);
async function nuevo() {
  const t = tiendaMemoria(); const { pub } = await nuevoPar();
  const tok = 'a'.repeat(64);
  const r = await manejar(new Request(`https://x/api/correo/m/${ID}`, { method: 'PUT', headers: { authorization: 'Bearer ' + tok }, body: JSON.stringify({ pub }) }), t, cfg, T0);
  if (r.status !== 201) throw new Error('registro ' + r.status);
  return t;
}
const entrar = async (t, raw, ahora) => { const r = await manejar(new Request('https://x/api/correo/entrada', { method: 'POST', headers: { 'x-entrada': cfg.secretoEntrada, 'x-to': ID + '@e.example' }, body: raw }), t, cfg, ahora); return { st: r.status, ...(await r.json()) }; };
const guardados = (t) => [...t.M.keys()].filter(k => k.startsWith('c/')).length;

// A. Control: el aviso de BAC tal como está en el prototipo se guarda.
let t = await nuevo();
out.A_control = await entrar(t, reenviar(await bancoFirmado()), T0);
// B. Mismo aviso con un pie de página típico de banco (texto inventado por mí, NO de un banco real).
for (const [k, pie] of Object.entries({
  B1_pie_clave: 'Recuerde: nunca le solicitaremos su clave por correo.',
  B2_codigo_autorizacion: 'Código de autorización: 000000',
  B3_token_app: 'Consulte sus movimientos en la App o con su Token digital.',
})) {
  t = await nuevo();
  const raw = reenviar(await bancoFirmado({ id: `<${k}@banco-demo.example>`, cuerpo: cuerpoBAC() + CRLF(pie + '\n') }));
  out[k] = await entrar(t, raw, T0);
}
// C. Repetición: el mismo correo legítimo vuelve a entrar después de 7 días.
t = await nuevo();
const raw = reenviar(await bancoFirmado());
out.C_primera = await entrar(t, raw, T0);
out.C_mismo_dia = await entrar(t, raw, T0 + 1000);
out.C_a_los_8_dias = await entrar(t, raw, T0 + VIDA + 86400000);
// D. Buzón lleno: el aviso 51 se pierde y ningún contador lo registra.
t = await nuevo();
for (let i = 0; i < 50; i++) await entrar(t, reenviar(await bancoFirmado({ id: `<n${i}@banco-demo.example>` })), T0 + i);
out.D_aviso_51 = await entrar(t, reenviar(await bancoFirmado({ id: '<n50@banco-demo.example>' })), T0 + 60);
out.D_guardados = guardados(t);
out.D_contador_buzon = (await t.get('r/' + ID));
// E. Enlaces que pasan el filtro «solo dominios de Google» de leerConfirmacion.
const suf = ['google.com'];
out.E_redirect = leerConfirmacion('Código de confirmación: 123456\nhttps://www.google.com/url?q=https://evil.example/', suf).enlace;
out.E_sites = leerConfirmacion('Código de confirmación: 123456\nhttps://sites.google.com/view/pagina-de-cualquiera', suf).enlace;
out.E_forms = leerConfirmacion('Código de confirmación: 123456\nhttps://docs.google.com/forms/d/e/xyz/viewform', suf).enlace;
out.E_control_rechaza = leerConfirmacion('https://google.com.evil.example/x', suf).enlace;
console.log(JSON.stringify(out, null, 1));
