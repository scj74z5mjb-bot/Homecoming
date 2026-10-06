// S4 · service worker de avisos (prototipo). Regla de oro: SIEMPRE muestra algo (iOS y Chrome castigan el aviso silencioso; Apple revoca el permiso).
const GENERICO = { t: 'Homecoming', b: 'Hoy puede vencer algo. ¿Ya pagaste?', url: './?avisos=1' };
function leerEspejo() {
  return new Promise((ok) => {
    let q; try { q = indexedDB.open('hc-avisos', 1); } catch { return ok(null); }
    q.onupgradeneeded = () => { q.transaction.abort(); ok(null); };       // no existe: no se crea desde aquí
    q.onerror = () => ok(null);
    q.onsuccess = () => { try { const g = q.result.transaction('espejo').objectStore('espejo').get('actual'); g.onsuccess = () => { q.result.close(); ok(g.result || null); }; g.onerror = () => ok(null); } catch { ok(null); } };
  });
}
const miles = (n) => String(Math.round(n)).replace(/\B(?=(\d{3})+(?!\d))/g, ' ');
async function armar(d) {
  // 1) forma (iii) o aviso declarativo: el teléfono ya dejó el texto cerrado en el aviso
  if (d && d.notification && typeof d.notification.title === 'string') return { t: d.notification.title, b: d.notification.body || '', url: d.notification.navigate || GENERICO.url };
  // 2) forma (ii): el texto sale de lo guardado en el teléfono
  const e = await leerEspejo(), hoyCR = new Date(Date.now() - 6 * 3600e3).getUTCDate();
  const toca = e && Array.isArray(e.deudas) ? e.deudas.filter(x => x.dia === hoyCR && !x.pagado) : [];
  if (toca.length === 1) return { t: 'Hoy vence ' + toca[0].nombre, b: '¿Ya pagaste? ' + (e.verMonto ? '₡' + miles(toca[0].monto) : 'Abrí Homecoming y confirmalo.'), url: './?pagar=' + toca[0].id };
  if (toca.length > 1) return { t: 'Hoy vencen ' + toca.length + ' pagos', b: '¿Ya pagaste? Abrí Homecoming y confirmalos.', url: './?avisos=1' };
  // 3) forma (i): nada que decir con lo guardado → aviso sin datos
  return GENERICO;
}
self.addEventListener('push', (ev) => {
  ev.waitUntil((async () => {
    let d = null; try { d = ev.data ? ev.data.json() : null; } catch { d = null; }
    let a; try { a = await armar(d); } catch { a = GENERICO; }                 // si algo falla, el genérico
    await self.registration.showNotification(a.t, { body: a.b, data: { url: a.url, ls: typeof localStorage }, tag: 'hc-aviso' });
  })());
});
self.addEventListener('notificationclick', (ev) => {
  ev.notification.close();
  const url = new URL((ev.notification.data && ev.notification.data.url) || './', self.registration.scope).href;
  ev.waitUntil(self.clients.matchAll({ type: 'window', includeUncontrolled: true }).then(cs => cs.length ? cs[0].focus().then(c => c.navigate ? c.navigate(url) : null) : self.clients.openWindow(url)));
});
