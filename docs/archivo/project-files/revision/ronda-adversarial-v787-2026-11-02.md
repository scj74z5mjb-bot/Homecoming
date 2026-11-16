# Ronda adversarial sobre la v7.87 publicada · Revisión, 2 nov 2026, 02:55Z

**Pedido.** Wil, 2 nov 01:58:05Z: «Aprovecha para seguir testeando y revisones adversariales». La directora repartió las áreas: el PRO prendido y apagado, el respaldo y la importación, la Bienvenida y el primer uso, el tour «Ya pagué», el plan de pagos contra la referencia, y la caché y la actualización. Todo sobre `beta-prueba` @ 1d030a22 (v7.87). Solo leí: no hice commits ni cambios en ninguna rama, y no llamé a ningún servicio en vivo.

## Veredicto

**Nada bloquea.** Hay 1 falla real, que conviene arreglar. Hay 6 dudosos: dos piden una decisión de Wil y los demás son notas. Descarté 8.

## Real

### R1 · Un respaldo que no cabe en el teléfono dice «Respaldo restaurado.» y no guarda nada

- **Pasos.** Con la bienvenida hecha, restaurar un respaldo válido que trae además una clave desconocida de 6 millones de letras. Después anotar un pago y recargar.
- **Esperado.** Si el archivo no se puede guardar, que la app avise y no cambie nada, como con los otros archivos raros (spec U3, «no perder datos», y 6j: «si no cumple, no se aplica nada»).
- **Observado (lo corrí yo, `rep_bk2.log`).**
  - Sale «Respaldo restaurado.» y la pantalla muestra las 4 deudas del archivo.
  - El teléfono sigue guardando lo de antes: 1 deuda, 440 letras.
  - El pago anotado después tampoco se guarda (`later_payment_saved: false`).
  - Al recargar vuelve «Todas mis deudas», y se pierde todo lo de esa sesión.
- **Causa.** `save()` traga el error del tope de espacio: `try{localStorage.setItem(...)}catch(e){}` (línea 1729 sin la línea WEBP). `okShared` acepta claves desconocidas a propósito. Ni la restauración ni `save()` revisan si se pudo escribir. Los textos conocidos sí se cortan a 40 letras (`capTexts`), así que con ellos no pasa: el nombre de pago enorme y el gasto del año enorme sí se guardan.
- **Qué tan probable.** Baja: hace falta un archivo editado a mano, o uno de una versión futura con un campo nuevo muy grande. Pero cuando pasa, la pérdida es callada y el mensaje dice lo contrario.
- **Arreglo posible (lo decide App).** Que `save()` diga si pudo escribir. Si no pudo, que la restauración vuelva atrás y muestre el mensaje de archivo malo. Otra opción es descartar las claves desconocidas grandes. Cualquiera de las dos necesita una prueba que falle hoy (`b/bk2.py` sirve).
- **Clase:** conviene arreglar.

## Dudosos

| # | Qué pasa | ¿Lo corrí yo? | Quién decide |
|---|---|---|---|
| D1 | «El plan no termina» en planes que sí terminan | sí (`rep_nunca.log`) | Wil: es una regla de cálculo |
| D2 | Una deuda guardada sin `apr` da intereses NaN en el plan | sí (`rep_sinapr.log`) | nota |
| D3 | Restaurar un respaldo viejo (sin `pro`) con el PRO prendido apaga el PRO y borra sus gastos | no (`b/bk.log`) | Wil |
| D4 | En Armá tu plan, recargar deja el paso pero borra lo escrito sin agregar | sí (`rep_wiz.log`) | nota para App |
| D5 | Con red lenta, la versión nueva tarda varias aperturas en activarse | no (`b/pwa_*.log`) | nota |
| D6 | En un teléfono nuevo hay que pasar la bienvenida antes de restaurar | no (`b/bk.log`) | ya decidido en 3A; nota |

**D1 · «No termina» cuando sí termina.**
- Caso realista: un préstamo con «No la sé» de ₡3.000.000 (la app supone 36,48 %) con cuota de ₡80.000, más un microcrédito de ₡800.000 al 51,51 % con cuota de ₡40.000.
- Con ₡121.000 a ₡125.000 al mes, `simulate` da `ok:false` en los dos órdenes.
- La cuenta mes a mes, hecha aparte de la app y de `mathcheck.py`, termina en 278 meses (con ₡121.000) y en 108 meses (con ₡125.000): el total sube unos meses y después baja.
- La app pide «Con ₡6.000 al mes ya empieza a bajar», que es correcto. Pero `wi_no_plan` dice «Con tu pago de ahora el plan no termina», y eso es falso en estos casos.
- **El código sigue la regla escrita.** El spec C6 (línea 1284 en 1d030a22) dice: «Si el saldo total no baja en un mes completo, después del segundo, el plan no termina». La línea 1802 de la app y la línea 72 de `mathcheck.py` hacen eso. El agente dijo que el §3 no lo define; eso estaba mal, y lo corregí aquí.
- En 8.000 casos buscados a propósito, 166 caen aquí. Todos son planes de 95 meses o más.
- Wil elige: dejar la regla y cambiar el texto («no empieza a bajar»), o cambiar la regla (y `mathcheck.py` con ella). Recomiendo cambiar solo el texto. Es más simple, no toca la matemática, y a quien tiene una deuda que primero crece le sirve más «subí ₡6.000 y empieza a bajar» que un plan de 23 años.

**D2 · Deuda sin `apr`.** `dueMin` usa `d.apr||0`, pero `simulate` usa `d.apr` tal cual. Con la clave faltante, el plan da `ok:false`, Infinity meses y NaN de intereses. Con `apr:null` da 9 meses. No encontré un camino normal para llegar ahí: `okFile` rechaza ese archivo y la pantalla no muestra NaN. Es una línea de diferencia dentro del mismo motor.

**D3 · Restaurar un respaldo viejo con el PRO prendido.** El PRO y el gasto «Pali» se van. Es coherente con «Reemplaza los datos que tenés ahora» y con R14. Pero «Cargar un ejemplo» deja el PRO como estaba. Decide Wil si un respaldo sin `pro` debe dejar el PRO de ahora.

**D4 · Armá tu plan pierde lo escrito al recargar.** El paso se mantiene, así que la regla de no sacar a la persona se cumple. Pero los campos de la deuda (paso 1) y los montos de los pasos 2 y 3 vuelven vacíos si no se tocó «Agregar» o «Siguiente»: 16 de 28 casos. En la bienvenida sí vuelve lo escrito. En el iPhone una recarga sola pasa al cambiar de app.

**D5 · Actualización con red lenta.** Probé en un servidor local que imita Netlify. Si `index.html` tarda 9 s, el service worker nuevo queda esperando más de 40 s y tres aperturas. Mientras tanto hay dos cachés de unos 8 MB y HTML nuevo con service worker viejo. Al quedar quieta la app, se arregla sola y borra la vieja. Con 5 s se actualiza en la primera apertura. Solo Chromium; Safari activa distinto.

**D6 · Restaurar en un teléfono nuevo.** No hay botón de restaurar en la bienvenida. El caso 3A del spec ya supone «bienvenida hecha». Lo dejo como nota de producto.

## Descartados

1. Un pago extra sube los intereses con bola de nieve (22 de 9.941). Ya está decidido en 8e.8 (H7, Wil 16 oct «Aprobar»). Ojo: el §5 invariante 3 del spec todavía dice «nunca aumenta intereses», sin esa excepción.
2. Dos diferencias de intereses de 3 × 10²²: es el redondeo de los números, en un caso que no se puede armar desde la app (pago 0).
3. `pfToggle` rehace un `S.pro` roto: no se pierde nada que se viera.
4. Dólares mezclados con colones: no existen en la beta.
5. y 6. Dos fallas del respaldo eran errores de la prueba del agente (un gasto con `src:''`, y archivos que se pisaban). Corregidas, el ida y vuelta da 0 diferencias.
7. Cambiar el tema a mitad del tour: la capa del tour tapa el botón, así que nadie puede tocarlo.
8. Consejos de Deudas que no volvían al recargar: era la preparación de la prueba. En el flujo real vuelven.

## Lo que pasó bien

- **Plan de pagos:** 6.400 casos al azar con semilla fija contra `mathcheck.py`, con 0 diferencias reales. La peor diferencia en un plan que termina es ₡0,02. Cuatro invariantes del §5 sobre el motor de la app no fallan nunca, en 14.400, 14.400, 354 y 440 casos. Estos no dependen de `mathcheck.py`.
- **PRO:** 672 pares de prendido y apagado en 168 estados, con 36 formas de romper `S.pro`, más recarga. Hay 0 diferencias en «Lo que te queda», «Por día», Hoy, «Tu mes» y la quincena. No sale NaN, undefined ni Infinity en pantalla, y no hay errores de consola. Abrir 8 hojas 592 veces no cambió nada guardado.
- **Respaldo:** el ida y vuelta da el mismo estado. Los 12 archivos rotos se rechazan sin cambiar nada. Los nombres con HTML o script se ven como texto. Los respaldos de v7.16, v7.30 y v7.60 entran completos.
- **Bienvenida y Armá tu plan:** tema y recarga en cada paso, a 320, 360, 390 y 440, de día y de noche, sin desbordes.
- **Tour «Ya pagué»:** recargar, saltar o terminar a mitad no deja ningún pago falso. Correrlo tres veces no cambia nada.
- **Caché:** se llama `homecoming-v7.87`. Sin red de verdad, la app abre con los datos. De v7.86 a v7.87 con red normal se actualiza en la primera recarga, borra la caché vieja y mantiene los datos.

## Nota para las pruebas del repo

El agente vio que `context.set_offline(True)` de Playwright no corta los pedidos del service worker. Una prueba de «abre sin red» hecha así no prueba nada. `synctest.py`, `syncfix.py` e `iniciotest.py` la usan, pero para el sync, no para la caché. No comprobé si eso las afecta (inferido).

## Archivos y agentes

- Guiones, registros y los dos informes de los agentes: `/mnt/project-files/revision/ronda-adversarial-v787-2026-11-02-pruebas/` (ver `LEEME.md`).
- Agente A, plan de pagos y PRO: tool_use toolu_01SWj9oFCEU38cmejyYrNTRR, 02:02:03Z, pedido con model opus y esfuerzo xhigh, unos 28 min.
- Agente B, flujos y caché: tool_use toolu_011HZDc2y7tWr6wxfr9xsUuW, 02:02:19Z, model opus y esfuerzo high, unos 46 min.
- Yo: claude-opus-5-5, esfuerzo xhigh. Volví a correr R1, D1, D2 y D4 entre 02:31Z y 02:52Z.

## Fuentes

- `beta-prueba` @ 1d030a22: `app/index.html` (md5 54ce8442) y `sw.js` (cf6c4b67), los mismos de lo publicado. Es primaria.
- El spec en 1d030a22 (C6 en la línea 1284, §5, 8e.8, U3, 6j, R14, 3A). Es la regla contra la que leí cada hallazgo.
- `pruebas/mathcheck.py`. Ojo: es un port del mismo motor, así que coincidir con él no prueba que el motor esté bien. Por eso pesan más los invariantes y la cuenta aparte de D1.
- Los informes de los dos agentes. Son útiles, pero no son primarios: el de A se equivocó sobre el §3, y lo corregí con el spec.

## Cómo llegué aquí

Repartí las seis áreas en dos agentes, por el tope de dos. Volví a correr yo lo que cambia una decisión: el real y tres dudosos. D3, D5 y D6 los cuento como los vio el agente B; no los volví a correr. Pesé más lo que la persona ve, como un mensaje que dice lo contrario de lo que pasó o un número que cambia. Los conteos (166 de 8.000, 16 de 28) salen de casos buscados a propósito y no dicen cuántos usuarios lo verían. Todo corrió en Chromium; nada en un iPhone ni en Safari, y eso pesa sobre todo en D5.
