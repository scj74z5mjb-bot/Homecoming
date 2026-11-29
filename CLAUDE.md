# Homecoming — instrucciones para Claude

Leé este archivo completo antes de tocar nada. `docs/HOMECOMING-v7-SPEC.md` es la fuente de verdad del producto; es demasiado largo para leerlo entero: buscá la sección que toca tu tarea (por número, por ejemplo «6v8.49») y leé esa.

## Qué es
App de finanzas personales (PWA) para Costa Rica. Muestra la deuda en horas de vida (deuda ÷ (salario ÷ 173)), arma un plan para pagarla (bola de nieve o avalancha) y un ahorro de emergencia. Público: personas sin educación financiera. **La simpleza es el secreto del producto.** Todo vive en el teléfono del usuario (localStorage); no hay servidor ni cuentas.

## Con quién trabajás
Wilmer, dueño del producto. Escribile en español de Costa Rica con voseo, frases cortas, sin relleno. Quiere:
- honestidad directa: decí cuando algo está mal, cuando no sabés, y cuando él se equivoca;
- fuentes listadas y evaluadas cuando consultes algo externo;
- al final de las respuestas con decisiones o análisis, una sección **«Cómo llegué aquí»**: qué supusiste, qué pesaste más, dónde tenés dudas, qué sesgos pudieron influir. En una respuesta de logística, una línea o nada.
Prueba la app en su iPhone y manda capturas o grabaciones; leelas cuadro por cuadro antes de opinar.

## Estructura
- `app/` — lo que se publica. `index.html` es autocontenido (CSS, JS, textos ES/EN y arte en base64). `sw.js` es el service worker. `netlify.toml` publica `app/`.
- `docs/` — spec y decisiones.
- `arte/aprobadas/` — las 20 ilustraciones finales (resolución completa). `arte/referencias-stickers/` — referencias de los stickers (las de Astra, 01–08; los 09–26 se hicieron con Weave).
- `pruebas/` — scripts Playwright (ver abajo).
- `servidor/boveda.mjs` — el servidor del respaldo cifrado (spec 6j y 6v8.49): solo guarda paquetes cerrados. `netlify/functions/sync.mjs` lo publica en Netlify con Netlify Blobs y `netlify/functions/sync-limpiar.mjs` limpia lo viejo. `servidor/local.mjs` es la misma lógica en memoria para las pruebas. Cómo se prueba: `pruebas/LEEME.md`.

## Reglas que no se rompen
1. **El spec se actualiza antes que el código.** Todo cambio visual o de comportamiento se propone y Wilmer lo aprueba.
2. **Nunca borrar ni sobreescribir lo que funciona.** Cambios pequeños, un commit por cambio, mensaje claro en español.
3. **Cada versión sube el caché** en `app/sw.js` (el nombre `homecoming-v…` que tiene el archivo; en la v8, `homecoming-v8.N`), si no los teléfonos siguen mostrando la versión vieja.
4. **Ediciones exactas:** al modificar `index.html`, el texto a reemplazar tiene que aparecer una sola vez; si no, parar y revisar.
5. **Nada de expresiones regulares con lookbehind `(?<`** — rompen Safari viejo y tumban toda la app.
6. **Todo texto que escribe el usuario se escapa con `esc()` antes de ir a pantalla como HTML** (nombres de deudas, gastos anuales, tu nombre). No en CSV, calendario ni `textContent`.
7. **Toda frase visible va en el diccionario I18N en español y en inglés** (paridad 1:1; la prueba la verifica). Nada de frases armadas concatenando pedazos.
8. **El código no dibuja ilustraciones.** El arte lo genera un modelo de imagen (ChatGPT o Weave) con prompt y referencias; el código solo integra, convierte a noche y verifica. Lo aprendimos en ocho rondas.
9. **No copiar el contorno de las etiquetas de Chiquita** (marca registrada). Stickers: formas propias estilo Frutopia.
10. **La matemática es lo más importante.** El motor `simulate` tiene que coincidir con `pruebas/mathcheck.py`.
11. **Skills:** leé una skill solo si aplica a la tarea. Al entregar no hace falta nombrar cuáles usaste ni cuáles no, porque ninguna falla registrada vino de no usarlas (Wil 24 nov 07:12Z, auditoría H6; antes, decisión del 1 oct: cargarlas y nombrarlas en cada entrega).

## Diseño (no cambiar sin aprobación)
Hay dos paletas y no se mezclan:
- **Arte generado** (ilustraciones y stickers de ChatGPT o Weave): línea tinta #252B3A; índigo #304DB5, celeste #DBE5F1, albaricoque #F2A97E, durazno #F8DCC8, papel #F6F1E7. Gobierna los píxeles del arte, no el CSS.
- **Interfaz** (tokens CSS de `app/index.html`, claro y oscuro): los que están en el código. Por ejemplo `--apricot` es #F1B38C, no #F2A97E. No se cambian sin aprobación.

Logo 01: la «h» con la puerta (en el arte). El ícono de la pantalla de inicio es, desde la v7.81, la marca del encabezado sobre papel (ICONO-A, Wilmer 29 oct 21:49:22Z; spec 6v.7). Todo funciona en claro y oscuro. Formularios: filas de dos campos alineadas abajo, nada fuera de pantalla a 390, 360 y 320 px. Tocar el tema o recargar nunca saca al usuario de la bienvenida ni del armado del plan. Transiciones: pasos que se deslizan, fundido entre pestañas, números que ruedan en carretes (0,9–1,8 s), hojas que se cierran arrastrando.

## Pruebas
Después de cada cambio, las que miden lo que cambiaste. La lista entera, antes de subir a `beta-prueba`. Ninguna prueba sale de la lista.
```
pip install playwright Pillow && python -m playwright install chromium
cd pruebas
```
Qué mide cada prueba, cuáles están VIEJAS y no cuentan, y cómo se corren las de la v8 (node): `pruebas/LEEME.md`, sección «Lista de pruebas». Cada prueba nueva se anota ahí, no en este archivo.
Si Chromium no está en la ruta por defecto: `CHROME=/ruta/al/chrome python ...`. En Claude Code en la web el contenedor ya trae Chromium, así que no hace falta `playwright install`: `export CHROME=/opt/pw-browsers/chromium` (enlace que el contenedor mantiene al Chromium que trae; el 24 nov apunta a chromium-1243). Sin eso, el Playwright nuevo busca otra versión y falla.
**Dos letras (12 oct, spec punto 21):** la app usa la letra del teléfono, y la del contenedor cambia (Inter en unos, Liberation Sans en otros). Las pruebas de medidas (`achtest`, `etiquetadtest`, `rtest`, `botonestest`, `margenestest`, `v710`, `tuitest`) se corren también con `FONTCONFIG_FILE=$PWD/letra-angosta.conf` desde `pruebas/`, y tienen que pasar con las dos; `fc-match sans-serif` dice cuál está puesta. Nunca `FONTCONFIG_FILE` vacío: deja al navegador sin letras. La de Apple (SF Pro) no está: lo último lo mira Wilmer en su iPhone.
Revisor visual: el agente `revisor-iphone` (`.claude/agents/revisor-iphone.md`) corre margenestest y botonestest, mira las capturas y compara con las de Wilmer; solo informa.
Ojo: las pruebas que no dicen «usa assert» imprimen JSON, y en esas salir con código 0 no alcanza: hay que leer cada valor. Antes de proponer un commit tienen que pasar, sin errores de consola, todas menos las marcadas VIEJA; el resultado se dice «X de Y».

## Estado
El estado al día está en `docs/PENDIENTES.md` de la rama `claude/tablero` y en el handoff más nuevo del hilo Constructor (`/mnt/project-files/constructor/HANDOFF.md`). La historia de la v7.16 a la v7.51 está en `docs/HISTORIA-v7.md`. Todo es gratis para todos desde el 19 nov; no hay una versión paga. La única acción voluntaria es donar con Ko-fi (6v8.52).

## Pendientes
- **Propuestas 6e9 v2 (2026-09-28):** A construido en v7.33; lo de más al agregar una deuda desde Deudas lo decidió D8 (Wil, 3 oct; spec línea ~1075): lo de más se queda y el pago al mes nunca baja. Quitar «Todas mis deudas» a mano y después agregar una deuda no tiene voto (K165, Revisión). Paso 2 de Armá tu plan: «¿Cuánto más podés pagar cada mes, además de esos {mins}?» y la cuenta una sola vez en el paso 5; B, «Tu plata» reemplaza Ahorro (decidido): lo que te queda y por semana, la lista «Cuando te pagan» con ✓ que salen de lo anotado, lo básico sin contar dos veces, y lo de Ahorro igual debajo. Cinco preguntas abiertas al final de 6e9 B. Investigación completa y verificada en `docs/investigacion/2026-09-28/` (seis informes, seis escépticos, dos críticos); listas de beta y PRO en su LEEME.
- **Stickers:** los 26 ya están en la app (spec 6i): 01–08 de Astra; 09–26 los generó el chat de Diseño con el modelo de imagen de Weave (visto bueno de Wilmer, 15 oct, STK-VB y STK-VB2); 10–12 con colchón desde la v7.66.2. Los nuevos se hacen con Weave (`arte/prompts/stickers-astra.md` tiene los prompts al día). Para cambiar uno: `python herramientas/integrar_stickers.py` revisa e integra; después subir el caché y correr las pruebas. La ortografía del texto de cada sticker se revisa mirándolo: el script no la verifica. Idioma (decidido 2026-09-27): primero los 26 en español; después un segundo set en inglés.
- **Decisiones de Wilmer (spec 6e7 B y D, v7.27):** recorrido (opciones 0–4; recomendado: esta semana mostrarla desde Safari con «Tarjeta cara», después consejos por pestaña); gastos del año (sobre con lo apartado, 6e6 corregido, o solo fecha y ✓); seis colores del anillo; barra del salario; «Me cayó plata extra» para lo que sobra del pago del mes; «mínimos y cuotas»; probar con 5 personas «la más cara» y «más que los mínimos». Aprobar los textos de 6e7 C (ya están en el código).
- **Arte nuevo (spec 6e8 G):** integrado en v7.32 (`arte/aprobadas/4-nuevas-v732/`, noche con `herramientas/noche_nueva.py`, que se puede correr otra vez). El dominó queda hasta decidir entre dominó, bolinchas o piedras en la quebrada (probar con 5 personas). `noche_chanchito.py` ya no se usa (solo con `--viejo`).
- **Decisiones de v7.29:** «Me cayó plata extra» que reparta sola entre deudas (hoy la app dice anotarlo en dos veces); el ₡ de las monedas (carácter de texto, regla 8); semana = lo básico × 12 ÷ 52.
- **Contraste:** el botón rojo de las confirmaciones, de noche, tiene 2,4:1 (token `--red` oscuro #F08A82 con letra blanca). Viene de antes; cambiar el token requiere aprobación de Wilmer.
- **Probar en iPhone (2 minutos):** instalada, abrir Ajustes y deslizar desde el borde izquierdo (tiene que cerrar la hoja, no salir de la app); en Safari, atrás, adelante y recargar con una hoja abierta. Si instalada no hay gesto, se agrega uno propio como respaldo (spec 6e7 A).
- **Decisiones de Wilmer (spec 6e5 D):** intereses estimados en «Ya pagué»; mostrar o no la fecha de fin; horas con el salario de cada pago; aguinaldo; «La siguiente meta son 6»; pólizas en la comparación de órdenes; «setiembre» o «septiembre». También aprobar los textos nuevos de 6e5 C.
- **Respaldo (6j), antes de ofrecer «Conectar otro teléfono» a la beta:** faltan los paquetes 3–4 de la síntesis de la revisión (servidor honesto probado en Netlify real, subida que se puede repetir, saldo que sale de los pagos, validar lo que llega con un aviso y la CSP, que decide Wilmer). Decisiones de Wilmer: datos de ejemplo y restaurar con el respaldo encendido, textos nuevos, próximos pasos cerrados compartidos o no.
- **Peso:** `index.html` ~5,3 MB (3,57 MiB con gzip) por el arte a resolución completa; la primera apertura en 4G no se ha medido con v7.41. Opción medida: reducir a 480×360 sin cambiar dibujos. Decide Wilmer.
- **Tasa «No la sé»:** tope legal BCCR 36,48 % colones / 30,11 % dólares (julio–diciembre 2026). **Actualizar en enero 2027.** Ojo: microcréditos pueden llegar a 51,51 %.
- **Confirmar en iPhone:** la fila «Ya de vuelta en casa» alineada (en Chromium ya medía 0 px antes del arreglo) y el recorrido al entrar.
- Revisar los 6 consejos con ojo tico; probar todo en iPhone real.
- Después de la beta, con investigación primero: check-in mensual y lectura de correos del banco.
