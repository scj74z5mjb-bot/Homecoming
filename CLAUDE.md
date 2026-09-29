# Homecoming — instrucciones para Claude

Leé este archivo completo antes de tocar nada. Después leé `docs/HOMECOMING-v7-SPEC.md`: es la fuente de verdad del producto.

## Qué es
App de finanzas personales (PWA) para Costa Rica. Muestra la deuda en horas de vida (deuda ÷ (salario ÷ 173)), arma un plan para pagarla (bola de nieve o avalancha) y un ahorro de emergencia. Público: personas sin educación financiera. **La simpleza es el secreto del producto.** Todo vive en el teléfono del usuario (localStorage); no hay servidor ni cuentas.

## Con quién trabajás
Wilmer, dueño del producto. Escribile en español de Costa Rica con voseo, frases cortas, sin relleno. Quiere:
- honestidad directa: decí cuando algo está mal, cuando no sabés, y cuando él se equivoca;
- fuentes listadas y evaluadas cuando consultes algo externo;
- al final de cada respuesta, una sección **«Cómo llegué aquí»**: qué supusiste, qué pesaste más, dónde tenés dudas, qué sesgos pudieron influir.
Prueba la app en su iPhone y manda capturas o grabaciones; leelas cuadro por cuadro antes de opinar.

## Estructura
- `app/` — lo que se publica. `index.html` es autocontenido (CSS, JS, textos ES/EN y arte en base64). `sw.js` es el service worker. `netlify.toml` publica `app/`.
- `docs/` — spec y decisiones.
- `arte/aprobadas/` — las 20 ilustraciones finales (resolución completa). `arte/referencias-stickers/` — referencias para Astra.
- `pruebas/` — scripts Playwright (ver abajo).
- `servidor/boveda.mjs` — el servidor del respaldo cifrado (spec 6j): solo guarda paquetes cerrados. `netlify/functions/sync.mjs` lo publica en Netlify con Netlify Blobs (`package.json` en la raíz solo trae `@netlify/blobs`). `servidor/local.mjs` es la misma lógica en memoria para las pruebas.

## Reglas que no se rompen
1. **El spec se actualiza antes que el código.** Todo cambio visual o de comportamiento se propone y Wilmer lo aprueba.
2. **Nunca borrar ni sobreescribir lo que funciona.** Cambios pequeños, un commit por cambio, mensaje claro en español.
3. **Cada versión sube el caché** en `app/sw.js` (`homecoming-v7.N`), si no los teléfonos siguen mostrando la versión vieja.
4. **Ediciones exactas:** al modificar `index.html`, el texto a reemplazar tiene que aparecer una sola vez; si no, parar y revisar.
5. **Nada de expresiones regulares con lookbehind `(?<`** — rompen Safari viejo y tumban toda la app.
6. **Todo texto que escribe el usuario se escapa con `esc()` antes de ir a pantalla como HTML** (nombres de deudas, gastos anuales, tu nombre). No en CSV, calendario ni `textContent`.
7. **Toda frase visible va en el diccionario I18N en español y en inglés** (paridad 1:1; la prueba la verifica). Nada de frases armadas concatenando pedazos.
8. **El código no dibuja ilustraciones.** El arte lo genera un modelo de imagen (ChatGPT/Astra) con prompt y referencias; el código solo integra, convierte a noche y verifica. Lo aprendimos en ocho rondas.
9. **No copiar el contorno de las etiquetas de Chiquita** (marca registrada). Stickers: formas propias estilo Frutopia.
10. **La matemática es lo más importante.** El motor `simulate` tiene que coincidir con `pruebas/mathcheck.py`.

## Diseño (no cambiar sin aprobación)
Hay dos paletas y no se mezclan:
- **Arte generado** (ilustraciones y stickers de ChatGPT/Astra): línea tinta #252B3A; índigo #304DB5, celeste #DBE5F1, albaricoque #F2A97E, durazno #F8DCC8, papel #F6F1E7. Gobierna los píxeles del arte, no el CSS.
- **Interfaz** (tokens CSS de `app/index.html`, claro y oscuro): los que están en el código. Por ejemplo `--apricot` es #F1B38C, no #F2A97E. No se cambian sin aprobación.

Logo 01: la «h» con la puerta. Todo funciona en claro y oscuro. Formularios: filas de dos campos alineadas abajo, nada fuera de pantalla a 390, 360 y 320 px. Tocar el tema o recargar nunca saca al usuario de la bienvenida ni del armado del plan. Transiciones: pasos que se deslizan, fundido entre pestañas, números que ruedan en carretes (0,9–1,8 s), hojas que se cierran arrastrando.

## Pruebas (correr después de cada cambio)
```
pip install playwright Pillow && python -m playwright install chromium
cd pruebas
python invariantes.py    # 8 invariantes, deshacer, confirmación, recorrido, paridad de idioma
python journey.py        # recorrido real: tema en cada pantalla, recargar, borrar todo, recordatorios
python onbtest.py        # bienvenida y onboarding
python wiztest.py        # Armá tu plan de punta a punta, a 390/360/320
python v710.py           # hojas y formularios: desbordes y alineación
python achtest.py        # logros, stickers y carretes
python mathcheck.py      # motor contra reimplementación independiente (240 + 400 escenarios; usa assert)
python stktest.py        # stickers de Astra: script de integración y uso en la app (usa assert)
python nametest.py       # tu nombre: onboarding, saludo, Ajustes, borrar todo (usa assert)
python hoytest.py        # Hoy, logo, carrete, chanchito, gastos básicos, edición en Armá tu plan, recorrido (usa assert)
python v725test.py       # la matemática cuadra en todas las pantallas, historial, ahorro, álbum, tarrito, hallazgos de las revisiones (usa assert, reloj fijo)
python v727test.py       # atrás con el historial, textos, papel de noche, tarrito, escenarios, elegir camino, pago sin «extra», hojas de detalle a 320 px (usa assert, reloj fijo)
python v729test.py       # volver a donde estabas, hoja de deuda y de gasto del año, ¿Y si…?, ahorro por escalones, frases, recorrido nuevo sin tapar a 320/360/390 (usa assert, reloj fijo)
python v734test.py       # Tu plata: lo que te queda y por semana cuadran con Hoy y el recibo, el orden cuando te pagan con ✓ de lo anotado, lo básico, quincena, calendario, consejos (usa assert, reloj fijo)
python synctest.py       # respaldo cifrado: servidor, activar con clave de rescate, conectar con código, cambios a la vez en dos teléfonos, sin internet, sacar teléfonos, borrar (usa assert; levanta servidor/local.mjs con node)
python v740test.py       # la casa de la bienvenida se mueve: piezas de día y de noche, reducir movimiento, 320/360 px, y fondo más piezas igual a la casa aprobada (usa assert)
python presupuestocheck.py # borrador del presupuesto (app/presupuesto.html): matemática contra un modelo escrito desde el spec 6k, 512 escenarios; lo que espera decisión de Wilmer (D2, D7, D9) se lista aparte (usa assert)
python presupuestotest.py  # borrador del presupuesto: montos con decimales, primer toque, un porcentaje, «Empezar con mis números», 320 px, etiquetas, CSV (usa assert)
python syncfix.py        # arreglos del respaldo (v7.42): la cuenta cuadra con la subida cortada, un 404 que no es de la bóveda no desconecta, logros al unirse y deshechos, rotar la clave con respaldo en camino, service worker con errores y sin internet (usa assert; cada caso falla con v7.41)
```
Si Chromium no está en la ruta por defecto: `CHROME=/ruta/al/chrome python ...`. En Claude Code en la web el contenedor ya trae Chromium, así que no hace falta `playwright install`: `export CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`. Sin eso, el Playwright nuevo busca otra versión y falla.
Ojo: las pruebas imprimen JSON y casi no usan `assert`; salir con código 0 no alcanza. Hay que leer cada valor. Todas deben pasar y sin errores de consola antes de proponer un commit.

## Estado (2026-09-29, v7.42)
Bienvenida con la casa tica, «¿Cómo te gustaría que te llame?» opcional (Hoy se titula «Hola, {nombre}»; el logo lleva a Hoy) y onboarding de 3 preguntas; cuatro pestañas (Hoy, Deudas, Tu plata, Progreso); Armá tu plan (con edición de deudas ya anotadas); recorrido de 3 pasos que sale solo una vez al entrar; próximos pasos dinámicos; hoja corta de gastos básicos; «Ya pagué» y «Me cayó plata extra»; recordatorios de calendario (.ics); 26 logros en 7 grupos con stickers (8 de Astra integrados, 01–08; el resto de código hasta que lleguen; cada sticker puede tener forma distinta, decisión de Wilmer); álbum con cajitas «homecoming No. NN» y sticker de cerca (copias de 960 px en `app/stk/`); tarjetas o préstamos (pólizas solo en préstamos); respaldo y exportación. v7.25: revisión de la matemática (spec 6e5): la lista del mes sale del motor y suma el pago mensual, horas que cuadran en todas las pantallas, historial de pagos por deuda, entradas y salidas del ahorro con marcas de 1, 2 y 3 meses, «Cuánto va a cada deuda» en Tu plan. v7.26: arreglos de dos revisiones adversariales (mínimo que se cobra, meta con saldo, deudas quitadas, Armá tu plan con los pagos del mes, deshacer y stickers, fechas, montos con coma decimal, nombres largos). v7.27 (spec 6e7): «pequeña» en vez de «chiquita»; papel blanco de noche en el calendario y el papelito (`herramientas/noche_papel.py`); tarrito lleno de noche con tinta de día dentro de las monedas y animación (tapa, monedas, sale y llega otro); paso 4 de Armá tu plan: tocar selecciona, un botón, «¿Qué es?» con hoja de bola de nieve y avalancha, regla de 40 horas dicha; pago al mes sin «extra» confuso (filas, faltante sin rojo); filas de Tu plan tocables; escenarios de ejemplo en Ajustes (solo con datos de ejemplo; tasas dentro del tope legal); «Hasta que te paguen» abre un recibo y «Debés en total» un anillo con tabla; atrás con el gesto del iPhone y el botón del navegador (historial). v7.28 (spec 6e7 E): arreglos de la revisión de v7.27 (cargar un ejemplo pregunta si ya cambiaste datos; historial de ejemplo hacia adelante; horas por deuda iguales en todas partes; paso 4, día de pago real, «Otras N», teclado, script de noche repetible). v7.29 (spec 6e8): una hoja abierta desde otra vuelve a ella; «Cambiar» al campo exacto; una sola hoja por deuda (sus datos, «Cambiar», historial) y por gasto del año («Ya lo pagué», «Una sola vez» pagado deja de sumar); cajitas de sticker vacías se abren; ¿Y si…? dice qué deuda queda pagada y a cuál va el resto; ahorro por escalones (semana, 1, 2, 3 meses); 56 frases que rotan; recorrido nuevo (4 en Hoy, 2 consejos por pestaña, ventana que ilumina); puerta blanca de noche; monedas del tarrito con ₡; ejemplo «Dos caminos distintos». v7.30 (6e8 F): ¿Y si…? dice cuánto a cada deuda cuando alcanza exacto para una, varias o todas; «Me cayó plata extra» no deja anotar más que el saldo. v7.31: monedas del tarrito con ¢ (solo esas). v7.32 (6e8 G): arte nuevo de ChatGPT (tendedero en «Lo que debés, deuda por deuda», calculadora en avalancha, dominó en bola de nieve, chanchito con cuadro de Wilmer), noche con `herramientas/noche_nueva.py`; «Datos de ejemplo» siempre en Ajustes, con aviso del respaldo. v7.33 (6e9 A): el paso 2 de Armá tu plan pregunta «¿Cuánto más podés pagar cada mes, además de esos {mins}?» (se guarda mínimos + lo de más), la cuenta sale una vez en el paso 5, el paso 3 va en una línea, «Cambiar mi pago» habla igual y avisa si el plan no termina. v7.34 (6e9 B y D): «Tu plata» reemplaza Ahorro (lo que te queda y por semana, «Cuando te pagan, en este orden» con ✓ de lo anotado, un consejo, lo de Ahorro igual debajo), lo básico con ejemplos, línea de quincena en el salario, recordatorio del día de pago; arreglos de la revisión adversarial (el pago ya no se duplica después de la bienvenida, recargar no saca de Armá tu plan). Plan de pruebas con personas: `docs/investigacion/PLAN-PRUEBAS-BETA.md`. v7.35 (6e9 E): «Cambiar» antes del número; el consejo de Tu plata rota; papelito y avioncito blancos de noche; la app sugiere («Te sugiero»), no ordena. v7.36 (6e9 G): tarrito nuevo de ChatGPT (lentes oscuros), se llena moneda por moneda (`herramientas/tarrito_v736.py`); v7.39: la moneda sola de ChatGPT en las que rebosan. v7.41: el tarrito se llena por niveles de ChatGPT (7 intermedios alineados con `herramientas/tarrito_niveles.py`), ya no moneda por moneda. v7.38: borrador del presupuesto PRO en `app/presupuesto.html` (spec 6k, aparte de la app). v7.40 (6e9 H): la casa de la bienvenida se mueve (mecedora, arbusto y agave recortados de la casa aprobada; fondo con la casa sin piezas de Wilmer; `herramientas/casa_v740.py`). v7.37 (6j): respaldo automático cifrado de punta a punta, otros teléfonos y pareja (el mismo plan); clave de rescate que se confirma; código de 10 caracteres para conectar; fusión de tres vías; «Ya uso Homecoming en otro teléfono» en la bienvenida. v7.42: arreglos sin decisión de la revisión del respaldo con agentes (6j; síntesis en `docs/investigacion/2026-09-29/respaldo-revision-SINTESIS.md`) y service worker que baja la app una vez y no guarda errores. En la beta no se cobra; no se cobra nada antes del abogado.

## Pendientes
- **Propuestas 6e9 v2 (2026-09-28):** A construido en v7.33; falta decidir qué pasa con lo de más al agregar una deuda desde Deudas (hoy se mantiene el total). Paso 2 de Armá tu plan: «¿Cuánto más podés pagar cada mes, además de esos {mins}?» y la cuenta una sola vez en el paso 5; B, «Tu plata» reemplaza Ahorro (decidido): lo que te queda y por semana, la lista «Cuando te pagan» con ✓ que salen de lo anotado, lo básico sin contar dos veces, y lo de Ahorro igual debajo. Cinco preguntas abiertas al final de 6e9 B. Investigación completa y verificada en `docs/investigacion/2026-09-28/` (seis informes, seis escépticos, dos críticos); listas de beta y PRO en su LEEME.
- **Stickers:** Wilmer los genera con Astra (`arte/prompts/stickers-astra.md`) y los sube a `arte/stickers/`. La app ya está lista (spec 6i): `python herramientas/integrar_stickers.py` revisa e integra; después subir el caché y correr las pruebas. La ortografía del texto de cada sticker se revisa mirándolo: el script no la verifica. Idioma (decidido 2026-09-27): primero los 26 en español; después un segundo set en inglés.
- **Decisiones de Wilmer (spec 6e7 B y D, v7.27):** recorrido (opciones 0–4; recomendado: esta semana mostrarla desde Safari con «Tarjeta cara», después consejos por pestaña); gastos del año (sobre con lo apartado, 6e6 corregido, o solo fecha y ✓); seis colores del anillo; barra del salario; «Me cayó plata extra» para lo que sobra del pago del mes; «mínimos y cuotas»; probar con 5 personas «la más cara» y «más que los mínimos». Aprobar los textos de 6e7 C (ya están en el código).
- **Arte nuevo (spec 6e8 G):** integrado en v7.32 (`arte/aprobadas/4-nuevas-v732/`, noche con `herramientas/noche_nueva.py`, que se puede correr otra vez). El dominó queda hasta decidir entre dominó, bolinchas o piedras en la quebrada (probar con 5 personas). `noche_chanchito.py` ya no se usa (solo con `--viejo`).
- **Decisiones de v7.29:** «Me cayó plata extra» que reparta sola entre deudas (hoy la app dice anotarlo en dos veces); el ₡ de las monedas (carácter de texto, regla 8); semana = lo básico × 12 ÷ 52.
- **Contraste:** el botón rojo de las confirmaciones, de noche, tiene 2,4:1 (token `--red` oscuro #F08A82 con letra blanca). Viene de antes; cambiar el token requiere aprobación de Wilmer.
- **Probar en iPhone (2 minutos):** instalada, abrir Ajustes y deslizar desde el borde izquierdo (tiene que cerrar la hoja, no salir de la app); en Safari, atrás, adelante y recargar con una hoja abierta. Si instalada no hay gesto, se agrega uno propio como respaldo (spec 6e7 A).
- **Decisiones de Wilmer (spec 6e5 D):** intereses estimados en «Ya pagué»; mostrar o no la fecha de fin; horas con el salario de cada pago; aguinaldo; «La siguiente meta son 6»; pólizas en la comparación de órdenes; «setiembre» o «septiembre». También aprobar los textos nuevos de 6e5 C.
- **Respaldo (6j), antes de ofrecer «Conectar otro teléfono» a la beta:** faltan los paquetes 2–4 de la síntesis de la revisión (lo que pisa datos, servidor honesto probado en Netlify real, saldo que sale de los pagos, validar lo que llega de otro teléfono con `esc()` en ids, fechas y moneda). Decisiones de Wilmer: datos de ejemplo y restaurar con el respaldo encendido, textos nuevos, próximos pasos cerrados compartidos o no.
- **Peso:** `index.html` ~5,3 MB (3,57 MiB con gzip) por el arte a resolución completa; la primera apertura en 4G no se ha medido con v7.41. Opción medida: reducir a 480×360 sin cambiar dibujos. Decide Wilmer.
- **Tasa «No la sé»:** tope legal BCCR 36,48 % colones / 30,11 % dólares (julio–diciembre 2026). **Actualizar en enero 2027.** Ojo: microcréditos pueden llegar a 51,51 %.
- **Confirmar en iPhone:** la fila «Ya de vuelta en casa» alineada (en Chromium ya medía 0 px antes del arreglo) y el recorrido al entrar.
- Revisar los 6 consejos con ojo tico; probar todo en iPhone real.
- Después de la beta, con investigación primero: check-in mensual y lectura de correos del banco.
