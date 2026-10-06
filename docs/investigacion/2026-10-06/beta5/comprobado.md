# Comprobado: puntos 11, 13 y 14 de la crítica

Fecha: 2026-10-06. Nada del repo se tocó. Archivos de trabajo en `beta5/nl/` (paquetes de Netlify), `beta5/p13/` (prueba del respaldo) y `beta5/bccr/`.

## Resumen

| Punto | Resultado |
|---|---|
| 11 · `context.deploy.context` | **Mitad comprobado.** De dónde sale el valor: sí. Que en la nube diga `production`, `branch-deploy` o `deploy-preview`: **no comprobado** (las docs de Netlify están bloqueadas desde acá). Se comprueba con un GET en la rama de prueba, con el cambio de abajo. |
| 13 · respaldo de v7.16 en v7.56 | **Comprobado en Chromium.** Entra, y los números cuadran. No comprobado en iPhone. |
| 14 · tasa del BCCR | **No comprobado en la fuente oficial** (el cuadro del BCCR está bloqueado desde acá). Las fuentes secundarias coinciden: 36,48 % y 30,11 %. |

---

## 1. Punto 11: qué trae `context.deploy.context`

### Lo comprobado

1. **El tipo.** En `@netlify/types` 3.2.0, `dist/main.d.ts`, `interface Context`: `deploy: { context: string; id: string; published: boolean; skewProtectionToken?: string }`. Ahí solo dice `string`, sin la lista de valores.
2. **De dónde sale.** En `@netlify/serverless-functions-api` 2.24.0 (el código que corre las funciones en Netlify), en `dist/index.js` (minificado):
   ```js
   AT="x-nf-deploy-context", mT="x-nf-deploy-published", dT="x-nf-branch", as="x-nf-deploy-id"
   var Es=({headers:e,skewProtectionToken:t})=>({branch:e.get(dT)??"",context:e.get(AT)??"",id:e.get(as)??"",published:e.get(mT)==="1",...})
   ```
   O sea: el valor es el encabezado `x-nf-deploy-context` que pone el borde de Netlify. **Si falta, llega `""`** (texto vacío), no `undefined`.
3. **El vocabulario de Netlify.** `netlify-cli` 27.11.1, `dist/utils/env/index.js:7`: `SUPPORTED_CONTEXTS = ['all','production','deploy-preview','branch-deploy','dev','dev-server']`. Las ayudas de `netlify deploy`, `dev`, `build` y `env` repiten «"production", "deploy-preview", "branch-deploy", "dev"». Eso es para las variables de entorno, no para el encabezado.
4. **En la compu (netlify dev).** `netlify-cli`, `dist/lib/edge-functions/proxy.js:84`: `req.headers[headers.DeployContext] = 'dev'`. Ahí el valor es `dev`.
5. **El GET (solo lectura).**
   - `https://deploy-preview-1--nacatamal.netlify.app/api/sync/x` respondió `404` con `{"error":"ruta"}`, `cache-control: no-store` y `x-content-type-options: nosniff`. Ese texto es de `servidor/boveda.mjs`: **la función corre en la vista previa.** No dice qué bóveda usa (la ruta falla antes de abrirla).
   - `https://nacatamal.netlify.app/api/sync/x`: `404` con la página HTML de Netlify. **En producción no hay función todavía** (eso ya se sabía).

### Lo no comprobado

- Que en la nube el encabezado diga exactamente `production`, `branch-deploy` y `deploy-preview`. Es lo más probable (Netlify usa esas palabras en todo lo demás), pero no lo vi escrito ni lo medí. Las docs (`docs.netlify.com`) están bloqueadas por el proxy de esta máquina.
- Que una vista previa (PR) **no** llegue como `production`. Por eso el cambio de abajo pone el valor en un encabezado de la respuesta: un GET en cada enlace lo dice sin abrir nada.

### Cambio propuesto (solo diff, no aplicado)

Regla: solo `production` toca la bóveda real. La rama `beta` tiene la suya. Todo lo demás (vista previa, `dev`, vacío, algo nuevo) cae en `boveda-prueba`. Si algún día producción llega sin el encabezado, la gente no ve su respaldo, pero no se mezcla con pruebas: es el error menos malo.

```diff
--- a/netlify/functions/sync.mjs
+++ b/netlify/functions/sync.mjs
@@
-function tienda() {
-  const s = getStore({ name: 'boveda', consistency: 'strong' });
+// Solo producción usa la bóveda real. La rama beta tiene la suya. Lo demás
+// (vistas previas, netlify dev, valor vacío o desconocido) va a la de prueba.
+export function nombreBoveda(context) {
+  const c = context && context.deploy && context.deploy.context;
+  if (c === 'production') return 'boveda';
+  if (c === 'branch-deploy') return 'boveda-beta';
+  return 'boveda-prueba';
+}
+
+function tienda(nombre) {
+  const s = getStore({ name: nombre, consistency: 'strong' });
   return {
@@
-export default async (req) => manejar(req, tienda());
+export default async (req, context) => {
+  const nombre = nombreBoveda(context);
+  const r = await manejar(req, tienda(nombre));
+  r.headers.set('x-hc-boveda', nombre);   // para comprobar con un GET; no revela datos
+  return r;
+};
 export const config = { path: '/api/sync/*' };
```

Notas:
- `servidor/boveda.mjs` no cambia. Las pruebas usan `servidor/local.mjs`, que no pasa por `sync.mjs`.
- `boveda-beta` sirve si en el sitio hay una sola rama además de `main`. Si un día hay más ramas, todas comparten `boveda-beta`. Para separarlas haría falta `context.deploy.branch`, que existe en el código (`x-nf-branch`) pero **no** está en los tipos públicos: no lo usaría sin probarlo.
- Si se prefiere lo que dice la crítica (`boveda-beta` para todo lo que no es producción), las vistas previas de cualquier PR escriben en la bóveda de la beta. Yo no lo haría.
- `r.headers.set` funciona porque `manejar` arma `new Response(...)` (encabezados que se pueden cambiar). Comprobado solo leyendo el código, no en Netlify.

**Cómo se comprueba en la nube** (un minuto, sin escribir nada): `curl -sI https://beta--nacatamal.netlify.app/api/sync/x` tiene que decir `x-hc-boveda: boveda-beta`; `deploy-preview-N--…` → `boveda-prueba`; producción → `boveda`. Si cualquiera dice otra cosa, no se usa.

Con esto el paso 3 de `para-wilmer.md` (`HC_BOVEDA`) sobra.

---

## 2. Punto 13: respaldo de v7.16 restaurado en v7.56

**Qué se hizo.** Script: `beta5/p13/prueba.py` (Playwright + Chromium 1194, un solo navegador, cerrado al final; servidores `http.server` en puertos al azar, service worker bloqueado, 390 px, reloj real 2026-10-06).

- v7.16 = `git show main:app/index.html` (`sw.js` de `main` dice `homecoming-v7.16`), en `beta5/v716/index.html`.
- v7.56 servida desde `.claude/worktrees/l-cambiar/app/` (sin modificarla).
- En v7.16 se armaron dos casos y se exportaron con el botón «Respaldo» de Ajustes (descarga real):
  - **demo**: «Datos de ejemplo» → `p13/respaldo-v716-demo.json` (3 deudas, 5 pagos).
  - **onb**: la bienvenida con deuda ₡850 000, pago ₡60 000 y salario ₡600 000 → `p13/respaldo-v716-onb.json`.
- En v7.56 se abrió con los datos de ejemplo de v7.56, se restauró desde Ajustes («Restaurar», `#restoreFile`), se tocó «Restaurar» en la confirmación y se recargó.

**Resultado.**

| | demo | onb |
|---|---|---|
| Confirmación | «¿Restaurar este respaldo? Reemplaza los datos que tenés ahora.» | igual |
| Aviso | «Respaldo restaurado.» | igual |
| Datos de la app vs. archivo | idénticos (0 campos distintos) | idénticos (0 campos distintos) |
| Total que debés | ₡16 220 000 en las dos | ₡850 000 en las dos |
| Horas | 1 935 h, a ₡8 382 la hora, en las dos | 245 h, a ₡3 468 la hora, en las dos |
| Plan (`plan()`) | 41 meses; intereses 4 125 246,68; pólizas 738 000; caen en 5, 29 y 41: igual en las dos | 17 meses; intereses 127 759,39: igual en las dos |
| Después de recargar | igual | igual |
| Errores en v7.56 | ninguno | ninguno |

- El caso **onb** es el que puede fallar: v7.56 arrancó con ₡16 220 000 (ejemplo) y terminó con ₡850 000. Si la restauración no entrara, se vería.
- La deuda de la bienvenida de v7.16 se llama «Todas mis deudas»; en v7.56 entra con ese nombre y Hoy dice «Supuse un 20 % de interés al año».
- El único error de consola fue en v7.16: un 404 de un ícono que no copié (solo bajé `index.html`). No afecta.

**No comprobado:** en iPhone (Safari y la app instalada), y con un respaldo de una v7.16 usada por semanas (con pagos anotados a mano, gastos del año editados o ahorro movido). El caso demo trae 5 pagos y gastos del año; eso sí pasó.

---

## 3. Punto 14: tasa máxima del BCCR, segundo semestre 2026

**Oficial: no comprobado.** El cuadro del BCCR, `https://gee.bccr.fi.cr/indicadoreseconomicos/Cuadros/frmVerCatCuadro.aspx?idioma=1&CodCuadro=5508` («Tasas de interés anuales máximas»), está bloqueado desde esta máquina (curl y lector web). `www.bccr.fi.cr` sí abre, pero la lista de comunicados se arma con JavaScript y no trae el de las tasas. El buscador muestra ese cuadro solo con el primer semestre (36,27 % / 30,39 %): copia vieja del buscador, no sirve para confirmar.

**Secundarias:**

| Fuente | Qué dice | Cómo la evalúo |
|---|---|---|
| [Delfino.cr, julio 2026](https://delfino.cr/2026/07/topes-de-usura-tendran-ajustes-mixtos-para-el-segundo-semestre) (leída completa) | «la tasa máxima para créditos que no son microcréditos pasa de 36,27% a 36,48% en colones y baja de 30,39% a 30,11% en dólares»; microcréditos 51,51 % colones y 42,65 % dólares; otras monedas 7,27 %; «Las tarjetas de crédito no califican como microcréditos, por lo que les aplica el tope general» | Medio serio; dice «según los datos oficiales» sin enlace. |
| [El Observador CR](https://observador.cr/banco-central-fija-nuevos-topes-maximos-a-intereses-3648-en-colones-y-3011-en-dolares/) | Título: 36,48 % colones y 30,11 % dólares | Solo vi el título (bloqueado). |
| [Infobae, 7 jul 2026](https://www.infobae.com/costa-rica/2026/07/07/nuevas-tasas-maximas-de-interes-para-creditos-y-microcreditos-en-costa-rica/) y [Semanario Universidad](https://semanariouniversidad.com/pais/bccr-fija-nuevas-tasas-anuales-maximas-de-interes-para-creditos-y-microcreditos/) | Mismas cifras según el resumen del buscador; publicadas el viernes 3 de julio; promedio simple de julio 2025 a junio 2026; Ley 7472 art. 36 bis y Ley 9859 | Solo el resumen del buscador (bloqueados). |

Cuatro medios coinciden y la cifra anterior (36,27 % / 30,39 %) cuadra con lo que el buscador muestra del cuadro oficial. Es muy probable que esté bien, pero **no lo vi en el BCCR**.

El código de v7.56 ya trae esos números: `app/index.html` l. 2073, `const RATE_CAP={'₡':36.48,'$':30.11};`.

**Para cerrarlo:** abrir el cuadro 5508 del BCCR desde otro lado (el teléfono de Wilmer sirve) y mirar la fila «II semestre 2026». Un minuto.
