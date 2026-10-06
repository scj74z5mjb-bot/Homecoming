// Email Worker de Cloudflare: delgado a propósito. No lee el correo ni lo guarda: lo pasa tal cual a nuestra función.
// (Plan gratis: 10 ms de CPU por correo; esperar el fetch no cuenta como CPU. Sin parsear MIME aquí.)
const MAX = 256 * 1024;
export default {
  async email(message, env, ctx) {
    if (message.rawSize > MAX) { message.setReject('Mensaje demasiado grande'); return; }
    const cuerpo = await new Response(message.raw).arrayBuffer();
    const r = await fetch(env.INGEST_URL, {
      method: 'POST',
      headers: { 'x-entrada': env.SECRETO, 'x-to': message.to, 'content-type': 'message/rfc822' },
      body: cuerpo,
    });
    if (r.status === 404) { message.setReject('550 5.1.1 Direccion desconocida'); return; }   // el remitente se entera de que no existe
    if (r.status >= 500 || r.status === 401) throw new Error('entrada ' + r.status);          // error nuestro: que Cloudflare lo trate como fallo temporal [NV cómo reintenta]
    // 201 guardado · 202 descartado (no verificado, código de seguridad, buzón lleno) · 413 grande: se acepta y se olvida
  },
};
