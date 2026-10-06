import { readFileSync } from 'node:fs';
const src = readFileSync('/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad/servidor-proto/S4/sw.js', 'utf8');
const avisos = [];
for (const espejo of [null, { verMonto: false, deudas: [{ id: 3, nombre: 'la tarjeta BAC', dia: new Date(Date.now() - 6 * 3600e3).getUTCDate(), pagado: false, monto: 45000 }] }]) {
  const self = { listeners: {}, addEventListener(n, f) { this.listeners[n] = f; }, registration: { showNotification: async (t, o) => avisos.push(t + ' | ' + o.body) } };
  const indexedDB = { open() { const q = {}; setTimeout(() => { if (!espejo) { q.transaction = { abort() {} }; q.onupgradeneeded(); return; } q.result = { close() {}, transaction: () => ({ objectStore: () => ({ get: () => { const g = {}; setTimeout(() => { g.result = espejo; g.onsuccess(); }); return g; } }) }) }; q.onsuccess(); }); return q; } };
  new Function('self', 'indexedDB', src)(self, indexedDB);
  let p; self.listeners.push({ data: null, waitUntil: (x) => (p = x) });   // push vacío: así llega «Llegó un pago» con la forma (i)
  await p;
}
console.log(avisos.join('\n'));
