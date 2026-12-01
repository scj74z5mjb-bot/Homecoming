# MEDIDAS · el recorrido de la v8 (tanda 5, 14 nov 2026)

Cada número de este archivo sale de un script de esta carpeta (`sondeo.js`, `medir.js`, `cuadros.js`, `sale-solo.js`, `tablas.js`; lo arma `medidas.js`). Empezado el Sat Nov 14 07:33:13 UTC 2026; última medición completa de las dos primeras propuestas terminada el Sat Nov 14 09:34:50 UTC 2026 (reloj de la máquina, `date -u`).

## Qué se cargó

- Base: la v8 real (`wv8/app`, puerto 8181). «Antes»: la 7.114 (`w114/app`, puerto 8182).
- Capas con voto, encima: `../reacomodo-deudas/` (`data-reac="camino"`), `../reacomodo-tu-plata/` (`data-reac="barritas"` con `data-reac-pct="1"`) y `../reacomodo-y-si/` (cargada; ningún paso entra a la hoja «¿Y si…?», así que no cambia nada del recorrido: su valor `respuesta-arriba` no se pone en ninguna pestaña).
- Mi capa: `reac.css` y `reac.js`, inyectada ANTES que las otras. `data-reac` es un solo atributo: mi capa lee la propuesta una vez (`recorrido-al-dia` o `recorrido-por-paradas`), la deja en `<html data-rec="al-dia|paradas">` y después pone en `data-reac` el valor de la capa de cada pestaña (Deudas: `camino`; Tu plata: `barritas`; Hoy y Progreso: el nombre de la propuesta). Efecto de maqueta: la capa de Deudas vuelve a pintar la pantalla cuando el atributo cambia (un render de más por cambio de pestaña); en la app no existiría.
- Hoy y Progreso: la v8 de hoy, sin capa (se están rediseñando).
- Sin marcas en las capturas: en la página de la prueba se renombran «Préstamo Popular» → «Préstamo personal», «Tarjeta Credix» → «Tarjeta de la tienda», «Celular en Gollo» → «Celular» y «Riteve» → «Revisión técnica» (`h.js`). Los datos de ejemplo de la app no se tocan: eso lo decide Wil.

## Cuándo sale solo y qué pasa si se cierra (`sale-solo.js`, persona nueva, 440)

| | v8 de hoy | «al día» | «por paradas» |
|---|---|---|---|
| Al terminar Armá tu plan | sí (4 pasos, «Tu deuda, en horas de trabajo») | sí (5 pasos, «Tu deuda, en horas de trabajo») | sí (6 pasos, «Cuando pagués, tocá aquí») |
| Después de «Listo», la primera vez que se entra a cada pestaña | debts: sale (3) · savings: sale (2) · progress: sale (5) | debts: sale (3) · savings: sale (2) · progress: sale (5) | debts: no sale · savings: no sale · progress: no sale |
| La segunda vez que se entra | no sale | no sale | no sale |
| Toques para verlo todo la primera vez | 14 en «Siguiente»/«Listo» + 3 cambios de pestaña a mano | 15 + 3 | 6 + 0 (el viaje cambia de pestaña solo) |
| «Saltar» a la mitad | en el paso 3 («Hasta tu día de pago», pestaña today) → visto: true, queda en today; después, al entrar a las otras pestañas: debts sale, savings sale, progress sale | en el paso 3 («Hasta tu día de pago», pestaña today) → visto: true, queda en today; después, al entrar a las otras pestañas: debts sale, savings sale, progress sale | en el paso 3 («Anotar», pestaña debts) → visto: true, queda en today; después, al entrar a las otras pestañas: debts no sale, savings no sale, progress no sale |
| «Atrás» a la mitad | en el paso 2 (pestaña today) → se cierra, visto: false, paso guardado: 2; al volver a abrir la app sigue en el paso 2 (pestaña today) | en el paso 2 (pestaña today) → se cierra, visto: false, paso guardado: 2; al volver a abrir la app sigue en el paso 2 (pestaña today) | en el paso 2 (pestaña debts) → se cierra, visto: false, paso guardado: 2; al volver a abrir la app sigue en el paso 2 (pestaña debts) |
| Tocar «Ya pagué» iluminado y cerrar la hoja | hoja abierta: true; al cerrarla sigue en el paso 3 («Hasta tu día de pago», pestaña today) | hoja abierta: true; al cerrarla sigue en el paso 3 («Hasta tu día de pago», pestaña today) | hoja abierta: true; al cerrarla sigue en el paso 2 («A cuál le toca primero», pestaña debts) |
| El «?» de Hoy | 4 pasos, empieza en «Tu deuda, en horas de trabajo» | 5 pasos, empieza en «Tu deuda, en horas de trabajo» | 5 pasos, empieza en «Tu deuda, en horas de trabajo» (el detalle, no el viaje) |

Además, leído en el código (`idx-v8-leer.html`): el de Hoy también sale al cargar el ejemplo desde la bienvenida (acción `onb-demo`) y al abrir la app si quedó a medias (`S.tourStep`, línea 5741); el de cada pestaña espera 700 ms, a que no haya dedo en la pantalla y a que la página esté quieta (`tipsMaybe`); el del PRO sale la primera vez que se guardan los montos (`S.proTour===1`) o encadenado al terminar el de Tu plata con el PRO y grupos guardados (`proChain`); «Ver el recorrido otra vez» (Ajustes) abre el de Hoy desde el paso 1; el «?» de arriba abre el de la pestaña desde el paso 1. Cómo dice hoy en qué paso va: con las dos cosas, la cuenta «2 de 4» (`tour_count`) arriba y una fila de puntos debajo del texto.

Reglas de comportamiento de «por paradas» (`sale-solo.js` sale con 1 si una falla): **6 de 6** · ✓ sale-solo-en-la-persona-nueva · ✓ despues-de-listo-no-salen-los-de-pestana · ✓ saltar-a-la-mitad · ✓ atras-a-la-mitad-guarda-y-retoma · ✓ tocar-ya-pague-y-seguir · ✓ el-signo-abre-el-detalle

## Tablas: pasos, palabras y frases (`tablas.js`)

### Cuántos pasos salen en cada caso (440, de día)

| Caso | Recorrido | v8 de hoy | con las capas con voto, sin tocar el recorrido | «al día» | «por paradas» |
|---|---|---|---|---|---|
| nueva | Hoy | 4 | 4 | 5 | 5 (por el «?») |
| nueva | Deudas | 3 | 3 | 3 | igual que «al día» |
| nueva | Tu plata | 2 | 2 | 2 | igual que «al día» (por el «?») |
| nueva | Progreso | 5 | 5 | 5 | igual que «al día» (por el «?») |
| nueva | **El viaje (sale solo)** | no existe | no existe | no existe | 6 pasos en 5 paradas |
| base | Hoy | 4 | 4 | 5 | 5 (por el «?») |
| base | Deudas | 3 | 3 | 3 | 3 (por el «?») |
| base | Tu plata | 2 | 2 | 2 | igual que «al día» (por el «?») |
| base | Progreso | 5 | 5 | 5 | igual que «al día» (por el «?») |
| base | **El viaje (sale solo)** | no existe | no existe | no existe | 6 pasos en 5 paradas |
| una | Hoy | 4 | 4 | 5 | 5 (por el «?») |
| una | Deudas | 2 | 2 | 2 | 2 (por el «?») |
| una | Tu plata | 2 | 2 | 2 | igual que «al día» (por el «?») |
| una | Progreso | 5 | 5 | 5 | igual que «al día» (por el «?») |
| una | **El viaje (sale solo)** | no existe | no existe | no existe | 6 pasos en 5 paradas |
| cero | Hoy | 4 | 4 | 5 | 5 (por el «?») |
| cero | Deudas | 2 | 2 | 2 | igual que «al día» |
| cero | Tu plata | 2 | 2 | 2 | igual que «al día» (por el «?») |
| cero | Progreso | 5 | 5 | 5 | igual que «al día» (por el «?») |
| cero | **El viaje (sale solo)** | no existe | no existe | no existe | 6 pasos en 5 paradas |
| sin-deudas | Hoy | 3 | 3 | 4 | 4 (por el «?») |
| sin-deudas | Deudas | 2 | 2 | 2 | igual que «al día» |
| sin-deudas | Tu plata | 2 | 2 | 2 | igual que «al día» (por el «?») |
| sin-deudas | Progreso | 4 | 4 | 4 | igual que «al día» (por el «?») |
| sin-deudas | **El viaje (sale solo)** | no existe | no existe | no existe | 6 pasos en 5 paradas |
| cuotas | Hoy | 4 | 4 | 5 | 5 (por el «?») |
| cuotas | Deudas | 3 | 3 | 3 | 3 (por el «?») |
| cuotas | Tu plata | 2 | 2 | 2 | igual que «al día» (por el «?») |
| cuotas | Progreso | 5 | 5 | 5 | igual que «al día» (por el «?») |
| cuotas | **El viaje (sale solo)** | no existe | no existe | no existe | 6 pasos en 5 paradas |
| pro | Hoy | 4 | 4 | 5 | 5 (por el «?») |
| pro | Deudas | 3 | 3 | 3 | igual que «al día» |
| pro | Tu plata | 2 | 2 | 2 | igual que «al día» (por el «?») |
| pro | Progreso | 5 | 5 | 5 | igual que «al día» (por el «?») |
| pro | PRO (en Tu plata) | 3 | 3 (3 sin nada que iluminar) | 1 | igual que «al día» (por el «?») |
| pro | **El viaje (sale solo)** | no existe | no existe | no existe | 6 pasos en 5 paradas |

### Paso por paso, antes y después (ejemplo «base», 440, de día)

| Recorrido | Paso | v8 de hoy: ilumina | Título y texto de hoy | «al día»: ilumina | Título y texto «al día» | Qué cambia |
|---|---|---|---|---|---|---|
| Hoy | 1 | `#hoursCard` | **Tu deuda, en horas de trabajo** · Lo que debés, dividido entre lo que ganás por hora. Cada pago trae horas de vuelta a casa. | `#hoursCard` | **Tu deuda, en horas de trabajo** · Lo que debés, dividido entre lo que ganás por hora. Cada pago trae horas de vuelta a casa. | igual |
| Hoy | 2 | `#view .focus-card` | **Cuando pagués, tocá aquí** · La app no ve tu banco. Así baja tu deuda aquí. | `#view .focus-card` | **Cuando pagués, tocá aquí** · La app no ve tu banco. Así baja tu deuda aquí. | igual |
| Hoy | 3 | `#untilCard` | **Hasta tu día de pago** · Es un cálculo: lo que te queda hasta tu día de pago. | `#untilCard` | **Hasta tu día de pago** · Es un cálculo: lo que te queda hasta tu día de pago. | igual |
| Hoy | 4 | — | — | `#nav [data-lg-anotar]` | **Anotar** · Cuando pagués o ahorrés, anotalo aquí. Está en las cuatro pantallas. | **paso nuevo** |
| Hoy | 5 | `.tabs [data-tab=debts]` | **Tu plan está en Deudas** · Abajo están las 4 pantallas. En «Deudas» ves a cuál le toca primero y cuándo terminás. | `.tabs [data-tab=debts]` | **Tu plan está en Deudas** · Abajo están las 4 pantallas. En «Deudas» ves a cuál le toca primero y cuándo terminás. | igual |
| Deudas | 1 | `#planHead` | **Tu plan** · Cuánto pagás al mes, si seguís así. | `#planHead` | **Tu plan** · Cuánto pagás al mes, si seguís así. | igual |
| Deudas | 2 | `#planOrder` | **A cuál le toca primero** · Todas reciben sus pagos. Cuando una se termina, va a la siguiente. | `#view .rc-ruta` | **A cuál le toca primero** · Todas reciben sus pagos. Cuando una se termina, va a la siguiente. | ilumina otra cosa |
| Deudas | 3 | `#dList` | **Atajo para «Ya pagué»** · En la lista, deslizá una deuda a la izquierda y tocá «Ya pagué». Deslizar solo no anota nada. | `#dList` | **Atajo para «Ya pagué»** · Deslizá una deuda a la izquierda y tocá «Ya pagué». Deslizar solo no anota nada. | frase nueva |
| Tu plata | 1 | `#view .cr-franja` | **Lo que te queda** · Es lo que te queda del mes para lo que no está en lo básico, menos lo que anotaste en «Otros» y lo que te pasaste. Tu ahorro de emergencia está en Progreso. | `#view .cr-franja` | **Lo que te queda** · Es lo que te queda del mes para lo que no está en lo básico, menos lo que anotaste en «Otros» y lo que te pasaste. Tu ahorro de emergencia está en Progreso. | igual |
| Tu plata | 2 | `#payOrder` | **Tu mes** · Lo que te llega, menos lo que sale, es lo que te queda. | `#payOrder` | **Tu mes** · Lo que te llega, menos lo que sale, es lo que te queda. | igual |
| Progreso | 1 | `#jarHero` | **Tus horas** · Las horas que traés de vuelta a casa. Cada logro trae un sticker. | `#jarHero` | **Tus horas** · Las horas que traés de vuelta a casa. Cada logro trae un sticker. | igual |
| Progreso | 2 | `#intCard` | **Tus intereses** · Lo que te cobró el banco este año. Tocá para ver cuánto te ahorrás. | `#intCard` | **Tus intereses** · Lo que te cobró el banco este año. Tocá para ver cuánto te ahorrás. | igual |
| Progreso | 3 | `#tuLista` | **Tu lista** · Tus deudas en el orden de tu plan, y cuándo terminás cada una. | `#tuLista` | **Tu lista** · Tus deudas en el orden de tu plan, y cuándo terminás cada una. | igual |
| Progreso | 4 | `#fundTop` | **Tu ahorro de emergencia** · Cuando metás o saqués plata del ahorro, anotalo aquí. Las marcas son 1, 2 y 3 meses de lo básico. | `#fundTop` | **Tu ahorro de emergencia** · Cuando metás o saqués plata del ahorro, anotalo aquí. Las marcas son 1, 2 y 3 meses de lo básico. | igual |
| Progreso | 5 | `#stkCard` | **Tu álbum** · Tocá para abrir tu álbum y ver cómo se gana cada sticker. | `#stkCard` | **Tu álbum** · Tocá para abrir tu álbum y ver cómo se gana cada sticker. | igual |
| PRO (en Tu plata) | 1 | `#bgCard` | **Tus grupos** · Cada cajita con punto de color es un grupo. El número es lo que te queda hasta tu día de pago. | `#view #payOrder button.row-btn[data-action="ess"]` | **Tus grupos** · Tus grupos están en «Lo básico». Tocá para verlos y anotar un gasto. | ilumina otra cosa y frase nueva |
| PRO (en Tu plata) | 2 | `#view #bgC_comida` | **Anotá un gasto** · Tocá el grupo y escribí cuánto gastaste. Se resta solo. | — | — | ya no sale |
| PRO (en Tu plata) | 3 | `#view #bgEdit` | **Cambiá los montos** · Acá decidís cuánto va a cada grupo y de qué color. | — | — | ya no sale |

### «Por paradas»: el viaje, parada por parada

| Caso | Paso | Parada | Pestaña | Ilumina | Título y texto |
|---|---|---|---|---|---|
| nueva | 1 | 1 de 5 | Hoy | `#view .focus-card` | **Cuando pagués, tocá aquí** · La app no ve tu banco. Así baja tu deuda aquí. |
| nueva | 2 | 2 de 5 | Deudas | `#view .rc-ruta` | **A cuál le toca primero** · Todas reciben sus pagos. Cuando una se termina, va a la siguiente. |
| nueva | 3 | 3 de 5 | Deudas | `#nav [data-lg-anotar]` | **Anotar** · Cuando pagués o ahorrés, anotalo aquí. Está en las cuatro pantallas. |
| nueva | 4 | 4 de 5 | Tu plata | `#view .cr-franja` | **Lo que te queda** · Lo que te llega, menos lo que sale, es lo que te queda. |
| nueva | 5 | 5 de 5 | Progreso | `#jarHero` | **Tus horas** · Las horas que traés de vuelta a casa. Cada logro trae un sticker. |
| nueva | 6 | 5 de 5 | Progreso | `#intCard` | **Tus intereses** · Lo que te cobró el banco este año. Tocá para ver cuánto te ahorrás. |
| base | 1 | 1 de 5 | Hoy | `#view .focus-card` | **Cuando pagués, tocá aquí** · La app no ve tu banco. Así baja tu deuda aquí. |
| base | 2 | 2 de 5 | Deudas | `#view .rc-ruta` | **A cuál le toca primero** · Todas reciben sus pagos. Cuando una se termina, va a la siguiente. |
| base | 3 | 3 de 5 | Deudas | `#nav [data-lg-anotar]` | **Anotar** · Cuando pagués o ahorrés, anotalo aquí. Está en las cuatro pantallas. |
| base | 4 | 4 de 5 | Tu plata | `#view .cr-franja` | **Lo que te queda** · Lo que te llega, menos lo que sale, es lo que te queda. |
| base | 5 | 5 de 5 | Progreso | `#jarHero` | **Tus horas** · Las horas que traés de vuelta a casa. Cada logro trae un sticker. |
| base | 6 | 5 de 5 | Progreso | `#intCard` | **Tus intereses** · Lo que te cobró el banco este año. Tocá para ver cuánto te ahorrás. |
| una | 1 | 1 de 5 | Hoy | `#view .focus-card` | **Cuando pagués, tocá aquí** · La app no ve tu banco. Así baja tu deuda aquí. |
| una | 2 | 2 de 5 | Deudas | `#planHead` | **Tu plan** · Cuánto pagás al mes, si seguís así. |
| una | 3 | 3 de 5 | Deudas | `#nav [data-lg-anotar]` | **Anotar** · Cuando pagués o ahorrés, anotalo aquí. Está en las cuatro pantallas. |
| una | 4 | 4 de 5 | Tu plata | `#view .cr-franja` | **Lo que te queda** · Lo que te llega, menos lo que sale, es lo que te queda. |
| una | 5 | 5 de 5 | Progreso | `#jarHero` | **Tus horas** · Las horas que traés de vuelta a casa. Cada logro trae un sticker. |
| una | 6 | 5 de 5 | Progreso | `#intCard` | **Tus intereses** · Lo que te cobró el banco este año. Tocá para ver cuánto te ahorrás. |
| cero | 1 | 1 de 5 | Hoy | `#view .focus-card` | **Cuando pagués, tocá aquí** · La app no ve tu banco. Así baja tu deuda aquí. |
| cero | 2 | 2 de 5 | Deudas | `#planHead` | **Tu plan** · Cuánto pagás al mes, si seguís así. |
| cero | 3 | 3 de 5 | Deudas | `#nav [data-lg-anotar]` | **Anotar** · Cuando pagués o ahorrés, anotalo aquí. Está en las cuatro pantallas. |
| cero | 4 | 4 de 5 | Tu plata | `#view .cr-franja` | **Lo que te queda** · Lo que te llega, menos lo que sale, es lo que te queda. |
| cero | 5 | 5 de 5 | Progreso | `#jarHero` | **Tus horas** · Las horas que traés de vuelta a casa. Cada logro trae un sticker. |
| cero | 6 | 5 de 5 | Progreso | `#intCard` | **Tus intereses** · Lo que te cobró el banco este año. Tocá para ver cuánto te ahorrás. |
| sin-deudas | 1 | 1 de 5 | Hoy | `#hoursCard` | **Tu deuda, en horas de trabajo** · Lo que debés, dividido entre lo que ganás por hora. Cada pago trae horas de vuelta a casa. |
| sin-deudas | 2 | 2 de 5 | Deudas | `#planHead` | **Tu plan** · Cuánto pagás al mes, si seguís así. |
| sin-deudas | 3 | 3 de 5 | Deudas | `#nav [data-lg-anotar]` | **Anotar** · Cuando pagués o ahorrés, anotalo aquí. Está en las cuatro pantallas. |
| sin-deudas | 4 | 4 de 5 | Tu plata | `#view .cr-franja` | **Lo que te queda** · Lo que te llega, menos lo que sale, es lo que te queda. |
| sin-deudas | 5 | 5 de 5 | Progreso | `#jarHero` | **Tus horas** · Las horas que traés de vuelta a casa. Cada logro trae un sticker. |
| sin-deudas | 6 | 5 de 5 | Progreso | `#intCard` | **Tus intereses** · Lo que te cobró el banco este año. Tocá para ver más. |
| cuotas | 1 | 1 de 5 | Hoy | `#view .focus-card` | **Cuando pagués, tocá aquí** · La app no ve tu banco. Así baja tu deuda aquí. |
| cuotas | 2 | 2 de 5 | Deudas | `#view .rc-ruta` | **A cuál le toca primero** · Todas reciben sus pagos. Cuando una se termina, va a la siguiente. |
| cuotas | 3 | 3 de 5 | Deudas | `#nav [data-lg-anotar]` | **Anotar** · Cuando pagués o ahorrés, anotalo aquí. Está en las cuatro pantallas. |
| cuotas | 4 | 4 de 5 | Tu plata | `#view .cr-franja` | **Lo que te queda** · Lo que te llega, menos lo que sale, es lo que te queda. |
| cuotas | 5 | 5 de 5 | Progreso | `#jarHero` | **Tus horas** · Las horas que traés de vuelta a casa. Cada logro trae un sticker. |
| cuotas | 6 | 5 de 5 | Progreso | `#intCard` | **Tus intereses** · Lo que te cobró el banco este año. Tocá para ver cuánto te ahorrás. |
| pro | 1 | 1 de 5 | Hoy | `#view .focus-card` | **Cuando pagués, tocá aquí** · La app no ve tu banco. Así baja tu deuda aquí. |
| pro | 2 | 2 de 5 | Deudas | `#view .rc-ruta` | **A cuál le toca primero** · Todas reciben sus pagos. Cuando una se termina, va a la siguiente. |
| pro | 3 | 3 de 5 | Deudas | `#nav [data-lg-anotar]` | **Anotar** · Cuando pagués o ahorrés, anotalo aquí. Está en las cuatro pantallas. |
| pro | 4 | 4 de 5 | Tu plata | `#view .cr-franja` | **Lo que te queda** · Lo que te llega, menos lo que sale, es lo que te queda. |
| pro | 5 | 5 de 5 | Progreso | `#jarHero` | **Tus horas** · Las horas que traés de vuelta a casa. Cada logro trae un sticker. |
| pro | 6 | 5 de 5 | Progreso | `#intCard` | **Tus intereses** · Lo que te cobró el banco este año. Tocá para ver cuánto te ahorrás. |
| base (inglés) | 1 | 1 de 5 | Hoy | `#view .focus-card` | **When you pay, tap here** · The app can't see your bank. This is how your debt goes down here. |
| base (inglés) | 2 | 2 de 5 | Deudas | `#view .rc-ruta` | **Which one goes first** · Every debt gets its payment. When one is done, it moves to the next. |
| base (inglés) | 3 | 3 de 5 | Deudas | `#nav [data-lg-anotar]` | **Log** · When you pay or save, log it here. It is on all four screens. |
| base (inglés) | 4 | 4 de 5 | Tu plata | `#view .cr-franja` | **What you have left** · What comes in, minus what goes out, is what you have left. |
| base (inglés) | 5 | 5 de 5 | Progreso | `#jarHero` | **Your hours** · The hours you bring back home. Each milestone earns a sticker. |
| base (inglés) | 6 | 5 de 5 | Progreso | `#intCard` | **Your interest** · What the bank charged you this year. Tap to see what you save. |

### Palabras (título + texto de cada paso; ejemplo «base»; el del PRO, con el PRO encendido)

| Recorrido | v8 de hoy: pasos | palabras ES | palabras EN | «al día»: pasos | palabras ES | palabras EN |
|---|---|---|---|---|---|---|
| Hoy | 4 | 77 | 76 | 5 | 89 | 91 |
| Deudas | 3 | 48 | 51 | 3 | 45 | 48 |
| Tu plata | 2 | 52 | 50 | 2 | 52 | 50 |
| Progreso | 5 | 84 | 82 | 5 | 84 | 82 |
| PRO (en Tu plata) | 3 | 50 | 50 | 1 | 15 | 15 |
| **Los cuatro de las pestañas, sumados** | **14** | **261** | **259** | **15** | **270** | **271** |

| Lo que una persona nueva lee la primera vez | pasos | palabras ES | palabras EN |
|---|---|---|---|
| v8 de hoy: los cuatro recorridos (salen solos, uno por pestaña) | 14 | 261 | 259 |
| «al día»: los cuatro recorridos | 15 | 270 | 271 |
| «por paradas»: el viaje | 6 | 92 | 96 |

### Frases

| Clave | Español | Inglés | palabras ES | v8 de hoy | «al día» | viaje de «por paradas» | Qué es |
|---|---|---|---|---|---|---|---|
| `ct_today1_t` | Tu deuda, en horas de trabajo | Your debt, in hours of work | 6 | sí | sí | sí | se reusa |
| `ct_today1_b` | Lo que debés, dividido entre lo que ganás por hora. Cada pago trae horas de vuelta a casa. | What you owe, divided by what you earn per hour. Each payment brings hours back home. | 18 | sí | sí | sí | se reusa |
| `ct_today2_t` | Cuando pagués, tocá aquí | When you pay, tap here | 4 | sí | sí | sí | se reusa |
| `ct_today2_b` | La app no ve tu banco. Así baja tu deuda aquí. | The app can't see your bank. This is how your debt goes down here. | 11 | sí | sí | sí | se reusa |
| `ct_today3_t` | Hasta tu día de pago | Until payday | 5 | sí | sí | — | se reusa |
| `ct_today3_b` | Es un cálculo: lo que te queda hasta tu día de pago. | It is an estimate: what you have left until your payday. | 12 | sí | sí | — | se reusa |
| `ct_today4_t` | Tu plan está en Deudas | Your plan is in Debts | 5 | sí | sí | — | se reusa |
| `ct_today4_b` | Abajo están las 4 pantallas. En «Deudas» ves a cuál le toca primero y cuándo terminás. | The 4 screens are below. In “Debts” you see which debt goes first and when you finish. | 16 | sí | sí | — | se reusa |
| `ct_debts1_t` | Tu plan | Your plan | 2 | sí | sí | sí | se reusa |
| `ct_debts1_b` | Cuánto pagás al mes, si seguís así. | How much you pay each month, if you keep going. | 7 | sí | sí | sí | se reusa |
| `ct_debts2_t` | A cuál le toca primero | Which one goes first | 5 | sí | sí | sí | se reusa |
| `ct_debts2_b` | Todas reciben sus pagos. Cuando una se termina, va a la siguiente. | Every debt gets its payment. When one is done, it moves to the next. | 12 | sí | sí | sí | se reusa |
| `ct_debts3_t` | Atajo para «Ya pagué» | Shortcut for “I paid” | 4 | sí | sí | — | se reusa |
| `ct_debts3_b` | En la lista, deslizá una deuda a la izquierda y tocá «Ya pagué». Deslizar solo no anota nada. | In the list, swipe a debt to the left and tap “I paid”. Swiping alone records nothing. | 18 | sí | — | — | sale del recorrido |
| `ct_mn1_t` | Lo que te queda | What you have left | 4 | sí | sí | sí | se reusa |
| `pp_ct_mn1_b` | Es lo que te queda del mes para lo que no está en lo básico, menos lo que anotaste en «Otros» y lo que te pasaste. Tu ahorro de emergencia está en Progreso. | It is what is left of the month for what is not in your essentials, minus what you logged in Other and what you went over. Your emergency savings are in Progress. | 33 | sí | sí | — | se reusa |
| `ct_mn2_t` | Tu mes | Your month | 2 | sí | sí | — | se reusa |
| `ct_mn2p_b` | Lo que te llega, menos lo que sale, es lo que te queda. | What comes in, minus what goes out, is what you have left. | 13 | sí | sí | sí | se reusa |
| `ct_prog1_t` | Tus horas | Your hours | 2 | sí | sí | sí | se reusa |
| `ct_prog1_b` | Las horas que traés de vuelta a casa. Cada logro trae un sticker. | The hours you bring back home. Each milestone earns a sticker. | 13 | sí | sí | sí | se reusa |
| `ct_prog_int_t` | Tus intereses | Your interest | 2 | sí | sí | sí | se reusa |
| `ct_prog_int_b` | Lo que te cobró el banco este año. Tocá para ver cuánto te ahorrás. | What the bank charged you this year. Tap to see what you save. | 14 | sí | sí | sí | se reusa |
| `ct_prog_tl_t` | Tu lista | Your list | 2 | sí | sí | — | se reusa |
| `ct_prog_tl_b` | Tus deudas en el orden de tu plan, y cuándo terminás cada una. | Your debts in your plan's order, and when you finish each one. | 13 | sí | sí | — | se reusa |
| `ct_prog_fd_t` | Tu ahorro de emergencia | Your emergency savings | 4 | sí | sí | — | se reusa |
| `ct_prog_fd_b` | Cuando metás o saqués plata del ahorro, anotalo aquí. Las marcas son 1, 2 y 3 meses de lo básico. | When you add or take money from your savings, record it here. The marks are 1, 2 and 3 months of your essentials. | 20 | sí | sí | — | se reusa |
| `ct_prog2b_t` | Tu álbum | Your album | 2 | sí | sí | — | se reusa |
| `ct_prog2b_b` | Tocá para abrir tu álbum y ver cómo se gana cada sticker. | Tap to open your album and see how each sticker is earned. | 12 | sí | sí | — | se reusa |
| `ct_debts2one_t` | Probá sin miedo | Try it | 3 | sí | sí | — | se reusa |
| `ct_debts2one_b` | Mirá qué pasa si te entra más o tenés un gasto sorpresa. No se guarda nada. | See what happens if more comes in or you have a surprise expense. Nothing is saved. | 16 | sí | sí | — | se reusa |
| `ct_prog_int_b0` | Lo que te cobró el banco este año. Tocá para ver más. | What the bank charged you this year. Tap to see more. | 12 | sí | sí | sí | se reusa |
| `pro_t1_t` | Tus grupos | Your groups | 2 | sí | sí | — | se reusa |
| `pro_t1_b` | Cada cajita con punto de color es un grupo. El número es lo que te queda hasta tu día de pago. | Each box with a colored dot is a group. The number is what you have left until payday. | 21 | sí | — | — | sale del recorrido |
| `pro_t2_t` | Anotá un gasto | Log a purchase | 3 | sí | — | — | sale del recorrido |
| `pro_t2_b` | Tocá el grupo y escribí cuánto gastaste. Se resta solo. | Tap the group and type what you spent. It's subtracted for you. | 10 | sí | — | — | sale del recorrido |
| `pro_t3_t` | Cambiá los montos | Change the amounts | 3 | sí | — | — | sale del recorrido |
| `pro_t3_b` | Acá decidís cuánto va a cada grupo y de qué color. | Here you choose how much goes to each group and its color. | 11 | sí | — | — | sale del recorrido |
| `an_door` | Anotar | Log | 1 | — | sí | sí | ya existe en la app; aquí se usa en un paso nuevo |
| `rec_an_b` | Cuando pagués o ahorrés, anotalo aquí. Está en las cuatro pantallas. | When you pay or save, log it here. It is on all four screens. | 11 | — | sí | sí | **NUEVA, por votar** |
| `rec_debts3_b` | Deslizá una deuda a la izquierda y tocá «Ya pagué». Deslizar solo no anota nada. | Swipe a debt to the left and tap “I paid”. Swiping alone records nothing. | 15 | — | sí | — | **NUEVA, por votar** |
| `rec_pro_b` | Tus grupos están en «Lo básico». Tocá para verlos y anotar un gasto. | Your groups are in “Essentials”. Tap to see them and log a purchase. | 13 | — | sí | — | **NUEVA, por votar** |


## Largo: el alto de la tarjeta (ejemplo «base», de día; px)

La capa no cambia el alto de ninguna pantalla (lo comprueba «no-se-pierde»: cada pestaña dice lo mismo con la capa y sin ella). Lo que cambia es la tarjeta del recorrido:

| Ancho | v8 de hoy: pasos · alto medio · alto máximo | «al día» | «por paradas» (el viaje) |
|---|---|---|---|
| 440 × 900 (hoy) y 440 × 956 (propuestas) | 14 · 239 · 288 | 15 · 239 · 288 | 6 · 220 · 224 |
| 320 × 568 | 14 · 212 · 313 | 15 · 214 · 313 | 6 · 211 · 249 |

Bloques por pantalla y cifras repetidas: no cambian (la capa no mueve ni pinta nada en las pantallas; la tarjeta del recorrido no lleva cifras).

## Pruebas (`medir.js`, las dos propuestas, 80 combinaciones)

Matriz: «base» en los 9 anchos (320, 360, 375, 390, 393, 402, 414, 430, 440; alto de teléfono real: 568, 740, 667, 844, 852, 874, 896, 932, 956), de día y de noche; nueva, una, cero, sin-deudas, cuotas y pro a 320 y 440 de día y 440 de noche; inglés a 320 y 440; con movimiento a 440 y 320 (lo demás con «reducir movimiento», para que la corrida no dependa del tiempo). En «al día»: los cuatro recorridos por el «?», el del PRO y el que sale solo. En «por paradas»: el viaje («Ver el recorrido otra vez», o solo en la persona nueva), el «?» de Hoy y el «?» de Deudas.

| Regla | Pasan |
|---|---|
| iluminado-existe | 1124 de 1124 |
| iluminado-en-pantalla | 1124 de 1124 |
| ventana-cubre-60 | 1126 de 1126 |
| tarjeta-no-tapa | 1124 de 1124 |
| toque-44 | 1124 de 1124 |
| tarjeta-entera | 1124 de 1124 |
| espacio-8px | 1124 de 1124 |
| pasos | 1398 de 1398 |
| llega-al-final | 274 de 274 |
| no-se-pierde | 163 de 163 |
| contraste-texto | 16 de 16 |
| contraste-graficos | 102 de 102 |
| sin-errores | 80 de 80 |

Movimiento (`cuadros.js`, el viaje a 440 de día): **3 de 3** reglas (✓ capa-600 · ✓ encendido-1500 · ✓ reducir).

| «Siguiente» | Cambia de pestaña | Lo que agrega la capa (ms) | Encendido y quieto (ms) | ¿600 ms o menos? |
|---|---|---|---|---|
| 1 today «Cuando pagués, tocá aquí» → 2 debts «A cuál le toca primero» | sí, a los 230 ms | 454 | 807 | **no** |
| 2 debts «A cuál le toca primero» → 3 debts «Anotar» | no | 0 | 417 | sí |
| 3 debts «Anotar» → 4 savings «Lo que te queda» | sí, a los 217 ms | 458 | 1383 | **no** |
| 4 savings «Lo que te queda» → 5 progress «Tus horas» | sí, a los 191 ms | 433 | 826 | **no** |
| 5 progress «Tus horas» → 6 progress «Tus intereses» | no | 0 | 479 | sí |

La regla de la tanda (600 ms) la cumple lo que agrega la capa (apagar la ventana, 120 ms, y el fundido de pestaña de la app, 260 ms). El total no: después viene el viaje entre pasos de la app, que ya existe (apagar 120 ms, mover la página 550 ms si hace falta, encender 200 ms; spec 6l T5). Con «reducir movimiento»: 0 animaciones 50 ms después del toque; la pestaña y el paso cambian en el mismo toque.

### Sabotajes: cada regla se vio fallar (una combinación: «base», 440, de día, las dos propuestas)

| Sabotaje | Qué rompe | Qué imprimió |
|---|---|---|
| FALLA=existe | esconde el camino y el tarrito | ✗ iluminado-existe 22 de 29 · ✗ no-se-pierde 103 de 107 · p. ej. «al-dia base 440 día · debts paso 2 (ct_debts2_t): no se ve» · salida 1 |
| FALLA=pantalla | corre la capa del recorrido 70 px hacia arriba | ✗ iluminado-en-pantalla 0 de 29 · ✗ ventana-cubre-60 17 de 29 · ✗ tarjeta-no-tapa 13 de 29 · p. ej. «al-dia base 440 día · today paso 1 (ct_today1_t): ventana {"x":31,"y":473,"w":378,"h":100} en pantalla 440×956; elemento {"x":40,"y":552,"w":360,"h":8» · salida 1 |
| FALLA=cubre | vuelve el tarrito y «Tu plan» más altos que la pantalla | ✗ ventana-cubre-60 25 de 29 · p. ej. «al-dia base 440 día · debts paso 1 (ct_debts1_t): la ventana cubre 44 % de lo que se ve (440×956); elemento de 1500 px de alto, ventana de 425» · salida 1 |
| FALLA=tapa | sube la tarjeta 140 px | ✗ tarjeta-no-tapa 15 de 29 · p. ej. «al-dia base 440 día · today paso 2 (ct_today2_t): la tarjeta {"x":14,"y":287,"w":412,"h":211.8} pisa 53560 px² de la ventana {"x":11,"y":155,"w":418,"» · salida 1 |
| FALLA=toque | botones de 36 px de alto | ✗ toque-44 0 de 29 · p. ej. «al-dia base 440 día · today paso 1 (ct_today1_t): «Siguiente» 178×36, «Saltar» 178×36» · salida 1 |
| FALLA=cortado | título de 640 px en un renglón y la línea corrida 48 px | ✗ tarjeta-entera 0 de 29 · ✗ contraste-graficos 24 de 26 · p. ej. «al-dia base 440 día · today paso 1 (ct_today1_t): tourT fuera de la tarjeta» · salida 1 |
| FALLA=espacio | la línea pegada al título y los puntos pegados al texto | ✗ espacio-8px 0 de 29 · ✗ contraste-graficos 25 de 26 · p. ej. «al-dia base 440 día · today paso 1 (ct_today1_t): i.on ↔ button#tourSkip.btn.soft «Saltar» 4 px (pegado) / i ↔ button#tourSkip.btn.soft «Saltar» 4 px » · salida 1 |
| FALLA=pasos | quita el paso «Anotar» | ✗ pasos 28 de 33 · p. ej. «al-dia base 440 día · today: salen [ct_today1_t ct_today2_t ct_today3_t ct_today4_t] y se esperaban [ct_today1_t ct_today2_t ct_today3_t an_door ct_to» · salida 1 |
| FALLA=final | al cerrar, cambia S.budget y deja la app en Progreso | ✗ llega-al-final 0 de 7 · ✗ no-se-pierde 99 de 107 · p. ej. «al-dia base 440 día · today: S cambió · pestaña progress · marcas {"toured":true,"tips":{},"proTour":2}» · salida 1 |
| FALLA=perdido | esconde «Terminás todo en…» de Deudas | ✗ no-se-pierde 105 de 107 · p. ej. «al-dia base 440 día · pantalla debts: falta ["Terminás todo en unos 40 meses."] · sobra []» · salida 1 |
| FALLA=contraste | texto y línea en gris claro | ✗ no-se-pierde 106 de 107 · ✗ contraste-texto 0 de 4 · ✗ contraste-graficos 0 de 26 · p. ej. «por-paradas base 440 día · pantalla savings: falta ["TU MES","% DE LO QUE TE LLEGA"] · sobra ["TU MES% DE LO QUE TE LLEGA"]» · salida 1 |
| FALLA=error | errores en la consola | ✗ sin-errores 0 de 2 · p. ej. «al-dia base 440 día: sabotaje: error de consola / sabotaje: error de consola / sabotaje: error de consola» · salida 1 |
| sale-solo.js FALLA=otra | las reglas de «por paradas» aplicadas a «al día» | ✗ sale-solo-en-la-persona-nueva · ✗ despues-de-listo-no-salen-los-de-pestana · ✗ saltar-a-la-mitad · ✓ atras-a-la-mitad-guarda-y-retoma · ✗ tocar-ya-pague-y-seguir · ✓ el-signo-abre-el-detalle · salida 1 |
| cuadros.js FALLA=lento | cada paso espera 900 ms de más | ✗ capa-600 · ✗ encendido-1500 · ✗ reducir · 1→2: la capa agrega 1332 ms, encendido a los 1661 ms, 3→4: la capa agrega 1339 ms, encendido a los 2263 ms, 4→5: la capa agrega 1420 ms, encendido a los 1839 ms · salida 1 |
| cuadros.js FALLA=mueve | una animación de adorno en la tarjeta | ✓ capa-600 · ✓ encendido-1500 · ✗ reducir · 1 animaciones · salida 1 |

## Variante por votar de «por paradas»: la línea con el nombre del lugar (`nombre.js`)

La línea de paradas es un dibujo sin palabras. Con `<html data-rec-nombre="1">` lleva al lado el nombre del lugar, con las mismas palabras de la barra (`tab_today`, `tab_debts`, `an_door`, `tab_savings`, `tab_progress`: ninguna frase nueva) y la letra del contador de hoy; los tramos pasan de 20 a 12 px para que quepa a 320. Sin esa marca la capa es la que midió `medir.js`.

Matriz corta: «base» a 320 × 568 y 440 × 956, de día y de noche; inglés a 320; sin deudas a 320.

| Regla | Pasan |
|---|---|
| nombre-es-el-de-la-barra | 36 de 36 |
| nombre-cabe | 36 de 36 |
| linea-igual | 36 de 36 |
| tarjeta-entera | 36 de 36 |
| tarjeta-no-tapa | 36 de 36 |
| tarjeta-del-mismo-alto | 36 de 36 |
| pasos | 6 de 6 |
| sin-errores | 6 de 6 |

El nombre más ancho: «Progreso», 65.4 px (base 320 día). El menor espacio entre el dibujo y el nombre: 16.6 px («Progreso», base 320 día).

| Sabotaje | Qué rompe | Qué imprimió |
|---|---|---|
| nombre.js FALLA=largo | letras del nombre muy separadas | ✗ nombre-cabe 16 de 36 · salida 1 |
| nombre.js FALLA=mal | el nombre siempre dice «Hoy» | ✗ nombre-es-el-de-la-barra 5 de 36 · salida 1 |

No medido en la variante: el contraste del nombre aparte (usa la letra y el color del contador «2 de 4», que `medir.js` sí midió en «al día»), los otros anchos y casos, y el lector de pantalla (el nombre va con `aria-hidden`; la línea sigue diciendo la cuenta).

## Qué se quita y qué se mueve

| Qué | Antes (v8 de hoy) | Después | Cómo llega la persona |
|---|---|---|---|
| Paso «A cuál le toca primero» (Deudas) | ilumina `#planOrder`. Con el camino puesto eso es solo la frase «Terminás todo en unos N meses.» | ilumina el camino entero (`#view .rc-ruta`: las paradas en orden y la marca con esa frase). Misma frase | igual: «?» de Deudas, paso 2 |
| Paso «Atajo para «Ya pagué»» (Deudas) | «En la lista, deslizá una deuda…» | «Deslizá una deuda…»: ya no hay lista, hay camino. Ilumina lo mismo (`#dList`, las paradas) | igual: «?» de Deudas, paso 3 |
| Paso «Anotar» | no existe | en el recorrido de Hoy, 4.º de 5, antes de «Tu plan está en Deudas». Ilumina «Anotar» en la barra | sale solo con el de Hoy; «?» de Hoy |
| Recorrido del PRO | 4 pasos definidos, 3 salen en el ejemplo: la tarjeta de los grupos, la cajita de Comida, «Cambiar montos» | 1 paso: la fila «Lo básico» de «Tu mes», que abre la pantalla donde quedaron los grupos | los pasos 2 a 4 ya no salen (lista de permitidos de `medir.js`): quedan dentro de la pantalla «Lo básico», donde el recorrido no entra |
| Puntos de la tarjeta | 6 px entre punto y punto | 8 px («todo con su espacio»; ya venía así de la 7.114) | — |
| **Solo en «por paradas»** | | | |
| Recorridos que salen solos | 4: Hoy al terminar Armá tu plan, y Deudas, Tu plata y Progreso la primera vez que se entra a cada una | 1: el viaje, al terminar Armá tu plan. Los de pestaña no salen solos | los de pestaña quedan en el «?» de cada una (1 toque, como hoy) |
| En qué paso va | cuenta «2 de 4» y una fila de puntos | en el viaje, la línea de paradas (la cuenta se le dice al lector de pantalla como nombre del dibujo). En el «?», la tarjeta de hoy. La línea sola es un dibujo sin palabras: la variante por votar le pone al lado el nombre del lugar (ver «Variante por votar») | — |
| «Ver el recorrido otra vez» (Ajustes) | abre el de Hoy | abre el viaje | 2 toques, como hoy |
| Dónde queda la app al terminar | donde estaba (Hoy) | el viaje pasa por las cuatro pestañas y al tocar «Listo» o «Saltar» vuelve a Hoy | — |
| «Tu deuda, en horas de trabajo», «Hasta tu día de pago», «Tu plan», «Tu mes», «Tu lista», el ahorro, «Tu álbum», el atajo | salen solos la primera vez | no están en el viaje | «?» de su pestaña |

## Toques

Los de «verlo todo la primera vez» están en la tabla de arriba («Cuándo sale solo»). Lo demás no cambia y se comprobó con clics reales en `medir.js` y `armar.js`: el «?» de cada pestaña abre su recorrido con 1 toque (antes y después); «Ver el recorrido otra vez» son 2 toques (engranaje y fila), antes y después. La capa no cambia a qué hoja llega ningún botón de ninguna pantalla.

## Texto nuevo propuesto (3 frases, por votar; ninguna está aprobada)

| Clave (maqueta) | Español | Inglés | Dónde sale | Por qué |
|---|---|---|---|---|
| `rec_an_b` | Cuando pagués o ahorrés, anotalo aquí. Está en las cuatro pantallas. | When you pay or save, log it here. It is on all four screens. | paso «Anotar»: en Hoy («al día» y el «?») y parada 3 del viaje | no existe ninguna frase que explique «Anotar». El título es `an_door` («Anotar»), que ya existe |
| `rec_debts3_b` | Deslizá una deuda a la izquierda y tocá «Ya pagué». Deslizar solo no anota nada. | Swipe a debt to the left and tap “I paid”. Swiping alone records nothing. | paso 3 de Deudas | es `ct_debts3_b` sin «En la lista,» / “In the list,”: con el camino ya no es cierta |
| `rec_pro_b` | Tus grupos están en «Lo básico». Tocá para verlos y anotar un gasto. | Your groups are in “Essentials”. Tap to see them and log a purchase. | paso único del PRO | `pro_t1_b` habla de «cada cajita con punto de color», que ya no está en Tu plata |

«Por paradas» no necesita ninguna frase más: el viaje usa `rec_an_b` y cinco frases que ya existen. No hay lista aparte «por votar»: son 3 en total.

Frases que siguen siendo ciertas pero conviene que Wil mire: `ct_today4_b` dice «Abajo están las 4 pantallas» (la barra ahora tiene 5 lugares: 4 pantallas y «Anotar»; la frase sigue siendo cierta); `ct_mn1_b` dice «y cuánto es por día» y el paso ilumina la franja, donde no está «Por día» (ya anotado por la rama de construcción en `recorrido.cjs`).

## Hoy y Progreso: qué pasos hay que rehacer cuando Wil vote

Trabajé sobre la v8 de hoy. Con las propuestas que se están armando (`../reacomodo-hoy/ENCARGO.md`, `../reacomodo-progreso/ENCARGO.md`; leídas, no cargadas):

| Paso | Qué ilumina hoy | Con la propuesta ordenada | Con la arriesgada |
|---|---|---|---|
| Hoy 1 «Tu deuda, en horas de trabajo» | `#hoursCard` | sigue (una de las tres filas parejas) | revisar: el bloque pasa a ser una línea de pagos; si la fila de horas sale, el paso se queda sin qué iluminar y la app lo bota en silencio |
| Hoy 2 «Cuando pagués, tocá aquí» | la franja con «Ya pagué» | sigue (la franja queda igual) | sigue |
| Hoy 3 «Hasta tu día de pago» | `#untilCard` | sigue | rehacer: pasa a ser la última parada de la línea del mes |
| Hoy 4 «Anotar» y 5 «Tu plan está en Deudas» | la barra | siguen | siguen |
| Progreso 1 «Tus horas» | `#jarHero` | sigue (la franja queda igual) | sigue |
| Progreso 2 «Tus intereses» | `#intCard` | sigue (cambia de lugar) | revisar dónde queda |
| Progreso 3 «Tu lista» | `#tuLista` | **sale**: el paso y sus dos frases (`ct_prog_tl_t`, `ct_prog_tl_b`) se quitan | revisar |
| Progreso 4 «Tu ahorro de emergencia» | `#fundTop` | **rehacer la frase**: dice «anotalo aquí» y «Agregué» y «Usé» pasan a «Anotar» | revisar |
| Progreso 5 «Tu álbum» | `#stkCard` | sigue | rehacer: los logros pasan a ser paradas |

El viaje de «por paradas» solo depende de dos cosas de esas pestañas, y las dos quedan igual en las cuatro propuestas: la franja de Hoy y la franja de Progreso. «Tus intereses» (segundo paso de la parada 5) es el único que habría que volver a apuntar.

## Defectos que quedan

1. **El recorrido del PRO pierde 3 pasos.** Con los grupos dentro de la pantalla «Lo básico», el recorrido de hoy solo puede señalar la fila que la abre (abrir una hoja cierra el recorrido: `openSheet` llama a `endTour`). Para enseñar «Anotá un gasto», «Cambiá los montos» y «Pegá lo del banco» hace falta que el recorrido pueda correr dentro de una pantalla: es trabajo de la rama de construcción, no de una capa.
2. **A 320 × 568 el camino no cabe en la ventana.** La app corta lo que no cabe sobre la tarjeta (spec 6l G): del camino de 3 deudas se ven 2 paradas (58 % de lo que se ve; la regla de la casa pide 60 %). «Tu mes» ya se corta igual en la v8 de hoy (51 %). Los dos están en la lista `CORTES` de `medir.js`, con su porqué.
3. **Cambiar de pestaña tarda más de 600 ms** (ver «Movimiento»: los tres cambios de pestaña quedan encendidos entre 0,8 y 1,4 s; lo que agrega la capa son unos 450 ms y el resto es el viaje entre pasos que la app ya tiene). **Deudas → Tu plata es el más lento**: al llegar, la app mueve la página 14 px y ese viaje dura 550 ms aunque sea corto. Intenté adelantar la página mientras entra la pestaña y no cambió el tiempo. Se arregla en la app (`tourViaje`), no en la capa.
4. **En el viaje, tocar lo iluminado fuera de Hoy lo deja a medias.** En Hoy, tocar «Ya pagué» abre su hoja y al cerrarla el viaje sigue (medido). En Deudas, Tu plata o Progreso, la app solo retoma si la pestaña es la del recorrido (`tourBack`), y el viaje cuenta como recorrido de Hoy: queda guardado y sigue la próxima vez que se abra la app. Leído en el código; no medido.
5. **Defecto de la capa del camino con el atajo del recorrido** (no es de esta capa): la fila del camino no tiene fondo y, durante la demostración de deslizar, «Ya pagué» se veía debajo del saldo antes de que la fila se corriera. Mi capa lo tapa solo durante la demostración (un recorte atado al reloj de la animación de la app). Con un dedo de verdad arrastrando una fila del camino puede verse lo mismo: no comprobado.
6. **«Al día» hace más largo el recorrido de Hoy**: 5 pasos en vez de 4 (palabras en la tabla). Va contra «poco texto».
7. **La parada 5 del viaje tiene dos pasos** («Tus horas» y «Tus intereses»): la línea no avanza entre uno y otro.
8. La puerta albaricoque de la marca al final de la línea no se midió contra el fondo de la tarjeta (es adorno, igual que la marca del camino); el tallo índigo sí.
9. **El recorrido del PRO, con un solo paso, dice «1 de 1»** y enseña un punto solo (`capturas/al-dia-pro-pro-1-440-dia.png`). Es la tarjeta de la app sin tocar; se ve raro. Quitar la cuenta cuando hay un solo paso es un cambio de la app.
10. **En el paso «Anotar» del viaje la pantalla de atrás es Deudas** y la tarjeta tapa parte del plan (`capturas/paradas-base-viaje-3-440-dia.png`). Lo iluminado (el botón de la barra) queda libre.

## Dudas

- En el viaje la primera parada es «Cuando pagués, tocá aquí» (como pide el encargo). «Tu deuda, en horas de trabajo», que es el gancho, queda en el «?» de Hoy; las horas se enseñan en la parada 5 («Tus horas»). Sin pago pendiente (sin deudas), la parada de Hoy sí es «Tu deuda, en horas de trabajo».
- La parada de Deudas usa la frase que ya existe («A cuál le toca primero»); no dice «camino». Con una sola deuda, ₡0 de más o sin deudas la parada es «Tu plan» (la app tampoco enseña «A cuál le toca primero» en esos casos).
- «Listo» y «Saltar» devuelven a Hoy. La otra opción es quedarse en Progreso.
- «Ver el recorrido otra vez» abre el viaje. El detalle de Hoy queda solo en el «?».
- En el «?» de «por paradas» la tarjeta es la de hoy (cuenta y puntos). Se podría usar la línea también ahí.
- La línea de paradas sin palabras no se probó con personas. Por eso no la recomiendo sola: recomiendo la variante con el nombre del lugar, o dejar la cuenta «2 de 6» a la vista.
- **«Por paradas» quedó a medio camino de un rediseño** (mensaje de Wil del 14 nov, 08:29Z). Lo que sí cambia: de 4 recorridos que salen solos a 1, de 14 pasos a 6, y la tarjeta ya no lleva cuenta ni puntos. Lo que no cambia: sigue siendo una tarjeta que flota con título, texto y dos botones, y la barra de abajo se sigue viendo además de la línea (dos dibujos del mismo orden). Más atrevido, sin construir: **el recorrido vive en la barra**. Los cinco lugares de la barra son las paradas, unidos por la línea del camino; la frase va en una franja delgada pegada encima de la barra, sin tarjeta, y se avanza tocando el lugar que sigue. Necesita que la franja no tape lo iluminado cuando lo iluminado está abajo, y probar con personas que se entiende tocar la barra para seguir.

## No comprobado en

- **iPhone ni Safari**: nada. Todo se midió en Chromium (Playwright).
- El camino real por las pantallas de Armá tu plan: se llamó a lo mismo que la app llama al terminar (`startTour()` con `S.toured` apagado).
- Una recarga de verdad con el recorrido a medias: la capa se inyecta después de cargar; se llamó a lo que la app hace al abrir.
- El lector de pantalla leyendo la línea (VoiceOver, TalkBack).
- Un dedo de verdad: deslizar una fila del camino, tocar fuera de la ventana, «atrás» con el gesto.
- Hoy y Progreso con sus propuestas nuevas (no tienen voto) y la hoja «¿Y si…?» con deslizador (ningún paso entra).
- La 7.114: solo capturas, sin medir.
- Los casos que no son «base» en anchos intermedios (se midieron a 320 y 440).
- El contraste de la tarjeta se midió en «base» a 320 y 440, de día y de noche, pasos 1 y 2.
- **Dos de las seis reglas de comportamiento no se vieron fallar** («atrás a la mitad guarda y retoma» y «el «?» abre el detalle»): el sabotaje de `sale-solo.js` le aplica las reglas a «al día», que también las cumple. Las otras cuatro sí fallaron.
- La variante con el nombre del lugar: solo la matriz corta de `nombre.js` (6 combinaciones); no pasó por `medir.js` ni por `cuadros.js`.
- La línea de paradas con personas: nadie la ha visto. No se sabe si se entiende sola.


# Tercera propuesta: «El recorrido en la barra» (`data-reac="recorrido-en-la-barra"`)

Agregada después de las dos de arriba, que no se tocaron (su medición completa es la de arriba; la capa solo ganó código que corre con este valor). Empezada el Sat Nov 14 09:42:56 UTC 2026; última medición completa terminada el Sat Nov 14 10:25:15 UTC 2026.

## Qué es

El mismo viaje de «por paradas» (6 pasos, 5 paradas, sale solo, vuelve a Hoy, el «?» de cada pestaña abre su detalle) con otra forma:

- **No hay tarjeta flotante.** `#tour` es una franja fija, 8 px encima de la barra de abajo: título, la frase, «Saltar» y «Siguiente» (44 px de alto) y, pegado a la barra, el riel. La franja no se mueve, no se apaga y no cambia de lado entre pasos: cambia el texto.
- **Los cinco lugares de la barra son las paradas.** El riel pone un punto encima de cada lugar y los une con la línea del camino (lleno y tramo seguido: ya pasaste; grande con aro: estás aquí; hueco y tramo punteado: falta). Las palabras del riel son las de la barra misma: ya no es un dibujo sin palabras.
- **La barra queda a la vista**, encima de lo oscuro, con el fondo liso que la app ya usa cuando no hay transparencia (`--cr-glass-solid`). **Tocar el lugar que sigue avanza**; tocar cualquier otro lugar no hace nada (la franja se sacude, igual que al tocar lo oscuro). «Saltar» y «Siguiente» siguen ahí para el teclado y el lector de pantalla.
- **Lo iluminado queda siempre arriba de la franja.** La cuenta de la app (`tourGeo`, `tourFit`, `tourLay`) se hace con el borde de arriba de la franja como piso: si lo iluminado no cabe entero ahí, la página lo sube al tope; si ni así cabe, la app lo corta entre dos filas, como ya hace hoy.
- **Paso «Anotar»:** lo iluminado es el botón de la barra, con un aro del color del marco de la ventana (`--cta`). La página entera queda oscura y no hay tarjeta encima del plan.
- **Parada 5 con dos pasos:** el riel lleva un punto por paso; encima de «Progreso» hay dos puntos juntos y la línea avanza del uno al otro.
- **Cambio de pestaña:** la ventana se apaga de una vez, la pestaña cambia a oscuras (oscuro parejo en toda la pantalla), la página va de una vez a su lugar y el paso se enciende. La capa ya no espera el apagado (120 ms) ni el fundido de pestaña (260 ms).
- Con «reducir movimiento» nada se mueve: la pestaña y el paso cambian en el mismo toque.
- Sin texto nuevo fuera de las tres frases que ya estaban por votar (en el viaje sale una: `rec_an_b`). Sin colores nuevos: `--cr-indigo` (riel), `--cta` (aro), `--cr-glass-solid` (barra) y el oscuro de la capa de la app. Sin dibujos: línea y puntos.


## El viaje, paso a paso (ejemplo «base», 440 × 956, de día)

| Paso | Lugar de la barra | Pantalla de atrás | Qué ilumina | Título | Frase | Palabras ES | Alto de la franja (px) | Alto de la tarjeta de «por paradas» (px) |
|---|---|---|---|---|---|---|---|---|
| 1 | Hoy | Hoy | `#view .focus-card` | Cuando pagués, tocá aquí | La app no ve tu banco. Así baja tu deuda aquí. | 15 | 160 | 198 |
| 2 | Deudas | Deudas | `#view .rc-ruta` | A cuál le toca primero | Todas reciben sus pagos. Cuando una se termina, va a la siguiente. | 17 | 184 | 224 |
| 3 | Anotar | Deudas | el botón «Anotar» de la barra (aro; la página entera queda oscura) | Anotar | Cuando pagués o ahorrés, anotalo aquí. Está en las cuatro pantallas. **(frase nueva, por votar)** | 12 | 184 | 224 |
| 4 | Tu plata | Tu plata | `#view .cr-franja` | Lo que te queda | Lo que te llega, menos lo que sale, es lo que te queda. | 17 | 184 | 224 |
| 5 | Progreso | Progreso | `#jarHero` | Tus horas | Las horas que traés de vuelta a casa. Cada logro trae un sticker. | 15 | 184 | 224 |
| 6 | Progreso | Progreso | `#intCard` | Tus intereses | Lo que te cobró el banco este año. Tocá para ver cuánto te ahorrás. | 16 | 184 | 224 |

## Palabras y toques de una persona nueva

| | Pasos | Palabras ES | Palabras EN | Toques en «Siguiente»/«Listo» | Cambios de pestaña a mano |
|---|---|---|---|---|---|
| v8 de hoy (los cuatro recorridos, de la tabla de arriba) | 14 | 261 | 259 | 14 | 3 |
| «por paradas» | 6 | 92 | (arriba) | 6 | 0 |
| «en la barra» | 6 | 92 | 96 | 6 | 0 |

Las frases son las mismas del viaje de «por paradas» (una sola nueva, `rec_an_b`, sin aprobar). En la barra se puede avanzar también tocando el lugar que sigue: 4 de los 6 toques pueden ser en la barra (los pasos 2, 3, 4 y 5); el paso 6 y «Listo» van con el botón.

## Largo: el alto de la franja contra el de la tarjeta (ejemplo «base», de día; px)

| Pantalla | «por paradas»: tarjeta, alto medio · máximo | «en la barra»: franja, alto medio · máximo |
|---|---|---|
| 440 × 956 | 220 · 224 | 180 · 184 |
| 390 × 844 | 224 · 224 | 184 · 184 |
| 320 × 568 | 211 · 249 | 196 · 208 |

La franja no es tan delgada como suena: los dos botones de 44 px y el riel de 20 px son 64 px fijos. Lo que gana es que no se mueve ni tapa: siempre está en el mismo lugar, pegada a la barra.

## Pruebas (`PROPS=recorrido-en-la-barra node medir.js`, 40 combinaciones: la misma matriz de 40 por propuesta de arriba)

| Regla | Pasan |
|---|---|
| iluminado-existe | 518 de 518 |
| iluminado-en-pantalla | 518 de 518 |
| ventana-cubre-60 | 519 de 519 |
| tarjeta-no-tapa | 518 de 518 |
| toque-44 | 518 de 518 |
| tarjeta-entera | 518 de 518 |
| espacio-8px | 518 de 518 |
| pasos | 626 de 626 |
| llega-al-final | 108 de 108 |
| no-se-pierde | 131 de 131 |
| contraste-texto | 8 de 8 |
| contraste-graficos | 128 de 128 |
| franja-sobre-la-barra (nueva) | 240 de 240 |
| parada-sobre-su-lugar (nueva) | 240 de 240 |
| marca-en-la-barra (nueva) | 240 de 240 |
| sin-errores | 40 de 40 |

Reglas nuevas: **franja-sobre-la-barra** (la franja va fija, a 8 px de la barra, y los cinco lugares de la barra quedan encima de lo oscuro), **parada-sobre-su-lugar** (cada lugar tiene encima sus puntos del riel, a 1,5 px o menos de su centro; un punto por paso) y **marca-en-la-barra** (la parada donde estás es la pestaña elegida o, en «Anotar», lleva el aro y la página queda oscura entera). «tarjeta-no-tapa» es la misma regla de arriba: aquí la «tarjeta» es la franja. El contraste del aro de «Anotar» va en contraste-graficos, calculado de los colores (no de la foto).

## Movimiento (`PROP=recorrido-en-la-barra node cuadros.js`, 440 de día; cuadros en `cuadros-barra/`)

**4 de 4** reglas (✓ capa-600 · ✓ encendido-1500 · ✓ reducir · ✓ franja-quieta).

| «Siguiente» | «por paradas»: lo que agrega la capa · encendido (ms) | «en la barra»: lo que agrega la capa · encendido (ms) | ¿600 ms o menos? |
|---|---|---|---|
| 1 today «Cuando pagués, tocá aquí» → 2 debts «A cuál le toca primero» | 454 · 807 | 105 · 457 | sí |
| 2 debts «A cuál le toca primero» → 3 debts «Anotar» | 0 · 417 | 0 · 342 | sí |
| 3 debts «Anotar» → 4 savings «Lo que te queda» | 458 · 1383 | 91 · 408 | sí |
| 4 savings «Lo que te queda» → 5 progress «Tus horas» | 433 · 826 | 35 · 409 | sí |
| 5 progress «Tus horas» → 6 progress «Tus intereses» | 0 · 479 | 0 · 367 | sí |

Los tiempos dependen de qué tan ocupada esté la máquina (corrían otras pruebas a la vez). En 4 corridas seguidas con la capa final, encendido (ms), de menor a mayor: paso 1→2: 425–693 · paso 2→3: 340–384 · paso 3→4: 406–471 · paso 4→5: 393–439 · paso 5→6: 349–399. En 600 ms o menos: 4 de 5, 5 de 5, 5 de 5, 5 de 5. La tabla es la última corrida.

Encendido en 600 ms o menos: **5 de 5** («por paradas»: 2 de 5). Con «reducir movimiento»: 0 animaciones 50 ms después del toque; la pestaña y el paso cambian en el mismo toque.

## Comportamiento (`BARRA=1 node sale-solo.js`, persona nueva, 440)

**8 de 8** · ✓ sale-solo-en-la-persona-nueva · ✓ despues-de-listo-no-salen-los-de-pestana · ✓ saltar-a-la-mitad · ✓ atras-a-la-mitad-guarda-y-retoma · ✓ tocar-ya-pague-y-seguir · ✓ el-signo-abre-el-detalle · ✓ tocar-el-lugar-que-sigue-avanza · ✓ tocar-otro-lugar-no-hace-nada

| Toque en la barra (desde el paso 1, en Hoy) | Qué pasó |
|---|---|
| «Deudas» (el lugar que sigue) | paso 2, pestaña Deudas |
| «Progreso» (otro lugar) | paso 2, pestaña Deudas |
| «Hoy» (uno ya visto) | paso 2, pestaña Deudas |
| «Anotar» (el que sigue) | paso 3, pestaña Deudas |
| «Anotar» otra vez (el de ahora) | paso 3, pestaña Deudas |
| «Tu plata» (el que sigue) | paso 4, pestaña Tu plata |

## Sabotajes: cada regla nueva se vio fallar

| Sabotaje | Qué rompe | Qué imprimió |
|---|---|---|
| medir.js FALLA=riel | corre el riel 14 px | ✗ parada-sobre-su-lugar 0 de 6 · p. ej. «en-la-barra base 440 día · viaje paso 1 (ct_today2_t): 6 puntos para 6 pasos; lugares sin sus puntos encima: [0,1,2,3,4]» · salida 1 |
| medir.js FALLA=flota | sube la franja a 150 px del borde | ✗ franja-sobre-la-barra 0 de 6 · p. ej. «en-la-barra base 440 día · viaje paso 1 (ct_today2_t): de la franja a la barra 69.0 px (fixed); lugares de la barra a la vista: 5 de 5» · salida 1 |
| medir.js FALLA=tapada | deja la barra debajo de lo oscuro | ✗ franja-sobre-la-barra 0 de 6 · p. ej. «en-la-barra base 440 día · viaje paso 1 (ct_today2_t): de la franja a la barra 8.0 px (fixed); lugares de la barra a la vista: 0 de 5» · salida 1 |
| medir.js FALLA=sinmarca | quita el aro de «Anotar» | ✗ marca-en-la-barra 5 de 6 · p. ej. «en-la-barra base 440 día · viaje paso 3 (an_door): lugar 3: elegida false, aro none 3px, ventana apagada true, otros lugares con aro 0» · salida 1 |
| medir.js FALLA=tapa | sube la franja 140 px (la regla de arriba, sobre la franja) | ✗ tarjeta-no-tapa 11 de 14 · ✗ franja-sobre-la-barra 0 de 6 · p. ej. «en-la-barra base 440 día · viaje paso 6 (ct_prog_int_t): la tarjeta {"x":14,"y":542.9,"w":412,"h":184.1} pisa 28057 px² de la ventana {"x":1» · salida 1 |
| sale-solo.js BARRA=1 FALLA=sininterceptar | los mismos toques sobre «por paradas» con la barra subida (nadie ataja los toques) | ✗ tocar-el-lugar-que-sigue-avanza · ✗ tocar-otro-lugar-no-hace-nada · salida 1 |
| cuadros.js FALLA=salta | la franja deja de ir fija sobre la barra | ✓ capa-600 · ✓ encendido-1500 · ✓ reducir · ✗ franja-quieta · salida 1 |

## Capturas (`node armar.js barra`): 90 en `capturas/`, con nombre `barra-<caso>-viaje-<paso>-<ancho>-<dia|noche>.png`

Los 6 pasos a 440, 390 y 320, de día y de noche (`barra-base-viaje-1…6-…`); a 440 de día, además: nueva, una, cero, sin-deudas, cuotas, pro, inglés (también a 320) y con «reducir movimiento». Cuadros del cambio de pestaña (cada 100 ms): `cuadros-barra/viaje-<de>-a-<a>-NNNNms.png`.


## Defectos de «por paradas» que esta propuesta ataca

| Defecto de «por paradas» | En la barra | De dónde sale el dato |
|---|---|---|
| Cambiar de pestaña tarda 0,8 a 1,4 s (la capa agregaba unos 450 ms) | la capa agrega entre 35 y 105 ms en la última corrida (hasta 379 ms en la más lenta de cuatro); los tres cambios quedan encendidos en 600 ms o menos en 3 de 4 corridas (en la otra, uno tardó 693 ms) | tabla «Movimiento» |
| Deudas → Tu plata era el más lento (la app movía la página 14 px en 550 ms) | la página va de una vez a su lugar, a oscuras, antes del paso: la app ya no tiene que moverla | tabla «Movimiento» |
| En el paso «Anotar» la tarjeta tapaba parte del plan | no hay tarjeta: la franja está donde siempre, lo iluminado es el botón de la barra (aro) y la página queda oscura entera | `capturas/barra-base-viaje-3-440-dia.png` |
| La parada 5 tiene dos pasos y la línea no avanzaba | un punto por paso: dos puntos encima de «Progreso», la línea pasa del uno al otro | `capturas/barra-base-viaje-5-440-dia.png` y `-6-` |
| La línea era un dibujo sin palabras y repetía el orden de la barra | el riel va pegado a la barra: las palabras son las de la barra | regla «parada-sobre-su-lugar» |

No se atacan (son de la app o del viaje, igual que en «por paradas»): el gancho «Tu deuda, en horas de trabajo» no abre el viaje; tocar lo iluminado fuera de Hoy deja el viaje a medias hasta la próxima apertura (leído en el código, no medido); a 320 × 568 el camino de Deudas no cabe en la ventana (se ven 2 de 3 paradas; está en `CORTES`).

## Defectos que quedan en esta propuesta

1. **La frase queda lejos de lo iluminado.** La app pega la tarjeta a lo iluminado (spec 6l A, F2); aquí la franja va siempre abajo y lo iluminado casi siempre arriba: en un teléfono alto hay que bajar la vista media pantalla. Es el precio de que la franja no se mueva. No probado con personas.
2. **La barra se ve viva pero solo un lugar responde.** Tocar un lugar que no es el que sigue no hace nada (la franja se sacude). Puede sentirse como que la app se pegó. No probado con personas.
3. **La franja no es delgada**: ver la tabla de alto. Los botones (44 px) y el riel (20 px) son fijos.
4. **El aro de «Anotar» queda a menos de 8 px de lo que lleva adentro**: 6 px de la palabra a cada lado, 4 px por abajo y 4 px del dibujo por arriba (`aro.js`, a 320 y a 440; en inglés, 8,9 px a los lados). Es un aro por dentro del botón; la barra no tiene más aire. El marco de la ventana de la app usa 9 px, que aquí no caben.
5. **Dos puntos juntos encima de «Progreso»**: no se probó que se entienda como «aquí hay dos pasos».
6. **El texto de la franja cambia de golpe** entre pasos (no se funde). Con «reducir movimiento» es lo que se pide; con movimiento se ve seco.
7. **Al cambiar de pestaña la pantalla queda oscura pareja un momento** (menos de 0,5 s): ya no se ve la pestaña entrar con su fundido.
8. El riel se vuelve a dibujar si cambia el ancho de la pantalla (girar el teléfono): escrito, no probado.
9. **En los 8 px entre la franja y la barra se ve la página de atrás**, oscura; si ahí cae algo de color (un sticker de «Tu lista», de noche) se nota como una rayita (`capturas/barra-base-viaje-5-440-noche.png`).

## Para construcción (es de la app, no de una capa)

- La capa envuelve desde afuera `tourGeo`, `tourFit`, `tourLay` (vía `tourGeo`) y `tourFd`, y sujeta la franja con `!important`. En la app tiene que ser un modo propio de `tourLay` («tarjeta fija sobre las pestañas»), no un parche.
- Lo que sigue tardando en cada paso es de la app (`tourViaje`): apagar la ventana 120 ms y encenderla 200 ms. Con la franja fija ya no hace falta apagar para viajar: se podría encender directo.
- El viaje de página de 550 ms fijo (`TMV`), aunque sean 14 px: la capa lo esquiva moviendo la página antes; en la app debería durar según la distancia.
- Los toques en la barra durante el viaje los ataja la capa en la fase de captura; en la app van en el manejador de la barra. Igual la barra encima de lo oscuro (`z-index`) y su fondo liso mientras dura el viaje.
- Si un paso tiene `tap` (tocar lo iluminado) y está fuera de Hoy, `tourBack` no retoma el viaje: sigue igual que en «por paradas».

## No probado

- **iPhone ni Safari**: nada. Todo en Chromium (Playwright).
- El hueco de abajo del iPhone (`env(safe-area-inset-bottom)`): la franja se pone según dónde quedó la barra, pero no se midió con ese hueco.
- El teclado y el lector de pantalla sobre la barra durante el viaje (los botones de la barra quedan alcanzables; «Enter» sobre un lugar hace lo mismo que el toque: escrito, no probado).
- Un dedo de verdad sobre la barra (se midió con clics en el centro de cada lugar).
- Girar el teléfono a la mitad del viaje y teléfono acostado.
- Con personas: nada. No se sabe si se entiende tocar la barra para seguir, ni si se lee bien la frase abajo y lo iluminado arriba.
- Los casos que no son «base», en anchos intermedios (se midieron a 320 y 440).
- Hoy y Progreso con sus propuestas nuevas.

## Un tropiezo de la medición

A las 10:24Z corrí `cuadros.js` unos 40 segundos mientras todavía terminaba `medir.js` (dos navegadores a la vez; el encargo pide uno). La medición completa terminó bien (todo pasa) y la corrida de movimiento que se cruzó quedó anotada en `datos/cuadros-corridas-en-la-barra.json` (10:25:01Z); las dos de después corrieron solas.

Otro: al final comprobé las dos primeras propuestas con la capa final en la matriz corta (`node medir.js --rapido`, 8 combinaciones: todo pasa; no se repitió su matriz completa de 80). Esa corrida pisó `datos/contraste.json` (el detalle del contraste de la corrida completa de las dos primeras; los «X de Y» de `medir.json` no se tocaron). Ya está arreglado: la matriz corta escribe `contraste-rapido.json`.

## Crítica

- **Queda mejor que «por paradas» con nombre.** No se mueve, nunca tapa lo iluminado, los cambios de pestaña bajan de 0,8–1,4 s a 0,4–0,5 s (0,7 s en la corrida más lenta de cuatro), y las palabras del riel son las de la barra (ya no hace falta la variante con nombre).
- **Lo que pierde:** la frase queda lejos de lo iluminado (arriba la ventana, abajo el texto) y la barra parece viva cuando solo un lugar responde. Las dos cosas se resuelven o se caen probando con 5 personas; sin esa prueba no la daría por ganadora.
- **Cuesta más construirla:** pide un modo nuevo en la colocación del recorrido de la app (hoy es un parche por fuera con cuatro funciones envueltas). «Por paradas» con nombre casi no toca la app.
