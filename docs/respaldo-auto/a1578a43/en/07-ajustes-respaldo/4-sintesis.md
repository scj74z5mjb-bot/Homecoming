# 07 · Ajustes y respaldo (app en inglés) — síntesis y verificación

Reproducido por el sintetizador con `sint/s1.py` (resultado en `sint/s1.json`, capturas `sint/T1-settings-off.png` y `sint/C1-usd.png`). Reloj fijo: 2026-09-30 10:00 (America/Costa_Rica). Chromium 1194, 390 px, datos de ejemplo «base», servidor `servidor/local.mjs` en un puerto al azar (apagado al final). Sin errores de consola en ninguna corrida. No toqué el repo.

## Lo que quedó

### C1 · media · CONFIRMADO — Cambiar la moneda deja la tasa «I don't know» con el tope de la otra moneda
Deuda con «I don't know» en ₡ (36.48) → Settings → «$»: la hoja de la deuda dice «36.48% (the legal maximum)» con `capRate()`=30.11. Al revés, de $ a ₡, dice «30.11% (the legal maximum)» cuando el tope en colones es 36.48: el plan queda **corto** (usa menos interés que el peor caso que pide el spec 6j:600). Pasa igual en español. Arreglo: al cambiar de moneda, a las deudas con `aprUnknown` ponerles `capRate()` de la moneda nueva. Cambia comportamiento → Wilmer.

### C2 · baja · PLAUSIBLE — Con €, £ o MX$, «I don't know» usa 36.48 y lo llama el máximo legal de Costa Rica
Medido: `capRate()` da 36.48 para las tres (la app las ofrece: `['₡','$','€','£','MX$']`). Si eso está mal es una pregunta legal que no puedo verificar. Decide Wilmer (o el abogado): un tope para cada una, o no ofrecer «I don't know» fuera de ₡ y $.

### T1 · baja (no media) · CONFIRMADO — Respaldo apagado: «Your numbers are stored locked on our server» y abajo «Stored only on this phone»
Reproducido. Pero `sy_off_hint` es el texto aprobado del spec (6j:650) y en español pasa igual. Es una mejora de texto, no un error de datos: bajo a baja. Arreglo propuesto: ponerlo en condicional («If you turn it on, your numbers are stored…»). Texto → Wilmer.

### T3 · baja · CONFIRMADO — Servidor caído con internet: «Connect another phone» dice «Offline»
Reproducido: `navigator.onLine`=true y el aviso es «Offline. Try again when you have internet.». También en español y en «Delete my copy» (lo midió el adversario con un 500). Arreglo: elegir el mensaje según `navigator.onLine` usando textos que ya existen (`sy_err_net` / `sy_st_err`). No necesita texto nuevo si se usa `sy_st_err`; igual cambia lo que se ve, así que lo marco para Wilmer solo si prefiere un texto propio. needs_wilmer=false.

### C3 · baja · CONFIRMADO — «Remove the other phones» a medias: cerrar la hoja de la clave nueva no hace nada y no avisa
Reproducido: después de «Create new key» y cerrar la hoja, la clave sigue siendo la misma (últimos 4 iguales), queda `syncPend` vivo y no sale ningún aviso. La persona que cree haber sacado a su ex del plan no lo sacó. El crítico mostró que el otro teléfono sigue recibiendo cambios. No está en R4 (R4-02 es otro caso: borrar la bóveda vieja sin traer lo último). Arreglo: al cerrar sin confirmar, avisar «Nothing changed: the other phones are still connected.» (texto nuevo ES/EN) → Wilmer. Absorbe lo útil de T2.

### T5 · baja · CONFIRMADO — «Export payments (CSV)» en 3 líneas a 360 px, texto partido pegado a la izquierda
Medí `text-align:left` en los dos botones y 75 px de alto a 390 px; el adversario midió 3 líneas y 97 px a 360 px (solo en inglés; en español 2 líneas). Arreglo: `text-align:center` en esos botones o un texto más corto en inglés. Diseño/texto → Wilmer.

### C4 · baja · CONFIRMADO — Exportar pagos sin pagos baja un CSV con solo el encabezado
`csv()` con `S.payments=[]` devuelve solo la fila de títulos. Arreglo: no descargar y avisar, como el .ics con `rem_none`. Comportamiento → Wilmer.

### C5 · baja · CONFIRMADO — Cargar datos de ejemplo cambia la moneda a ₡ sin decirlo
Con `S.cur='$'`, `loadDemo('base')` deja `₡`. Distinto de R6-03 (nombres en español). Arreglo: guardar `cur` o decirlo en la confirmación → Wilmer.

## Descartados

- **T2 (clave nueva con el mismo texto que la primera):** reproducido que la hoja es idéntica, pero el spec 6j:657 pide eso («se muestra la clave nueva y se confirma igual que al activar») y la confirmación ya dice «A new key is created». No es defecto; lo que sí falla es C3.
- **T4 (restaurar cambia idioma y tema):** reproducido (confirmación en inglés, después «Respaldo restaurado.», lang es, tema oscuro). Es lo que hace el spec (`Object.assign(sample(), respaldo)`, línea 524): un respaldo propio trae tus preferencias. Si Wilmer quiere conservar idioma y tema del teléfono, es una decisión, no un error. R5-03 ya cubre que restaurar no revisa esos campos.
- **T6 (nota de iPhone en cualquier navegador):** reproducido que sale en Chromium y con el respaldo encendido, pero el spec 6j:647 dice «La hoja lo dice cuando no está instalada», sin condición, y la frase empieza con «To work well on iPhone». No es defecto.

## Tabla final

| id | título | sev. | estado | lo corrí | Wilmer |
|---|---|---|---|---|---|
| C1 | Cambiar moneda deja la tasa «I don't know» con el tope de la otra | media | CONFIRMADO | sí | sí |
| C2 | €, £, MX$ usan el tope de colones | baja | PLAUSIBLE | sí (valor) | sí |
| T1 | Apagado dice «stored on our server» y «only on this phone» | baja | CONFIRMADO | sí | sí |
| T3 | Servidor caído dice «Offline» | baja | CONFIRMADO | sí | no |
| C3 | Cerrar la clave nueva no saca a nadie ni avisa | baja | CONFIRMADO | sí | sí |
| T5 | Botón CSV en 3 líneas y texto a la izquierda | baja | CONFIRMADO | sí (390) | sí |
| C4 | CSV vacío con «File ready» | baja | CONFIRMADO | sí | sí |
| C5 | Ejemplo cambia la moneda a ₡ | baja | CONFIRMADO | sí | sí |
| T2 | Clave nueva con el texto de la primera | baja | DESCARTADO | sí | no |
| T4 | Restaurar cambia idioma y tema | baja | DESCARTADO | sí | no |
| T6 | Nota de iPhone siempre | baja | DESCARTADO | sí | no |

## Cómo llegué aquí
- Supuse que el spec aprobado manda: por eso descarté T2, T4 y T6 aunque los reproduje; son decisiones de producto, no errores.
- Pesé más lo que toca la plata: C1 es lo único media, porque de $ a ₡ el plan calcula con menos interés que el peor caso.
- Dudas: C2 depende de qué tope legal aplica a otras monedas en Costa Rica; no lo verifiqué, queda PLAUSIBLE. T5 a 360 px lo tomo del adversario (yo medí a 390).
- Sesgo posible: me apoyé en los scripts de los otros agentes como plantilla; los valores los medí de nuevo yo.
