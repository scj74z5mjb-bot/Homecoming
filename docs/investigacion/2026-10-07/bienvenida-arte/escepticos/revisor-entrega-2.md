# Segunda revisión independiente del research del 7 oct y de las dos páginas (regla 12)

Revisor: `revisor-entrega`, segunda pasada. Solo leí y medí; no cambié nada del repo salvo este archivo. Mis guiones y capturas están en el scratchpad (`rev2/`), fuera del repo.

**Veredicto: no se entrega todavía.** Hay 3 bloqueos, cada uno de una frase o una palabra. Los 8 puntos de «Arreglar» son del mismo tamaño. Con eso hecho, y diciendo lo de «No pude comprobar», se puede entregar.

**Primera revisión, estado de cada punto:** B1, B2 (en el texto), A2, A6, A7, A8 y las notas 1 a 6 están bien arregladas. A3 (religión), A1 (should y must) y A9 (registro de errores) quedaron a medias. A4 y A5 están arreglados, con un resto menor (Notas 2 y 5). Las dos páginas son la salida exacta de sus `build*.py` con los `.md` de hoy (reconstruí las dos y `cmp` dio idéntico).

---

## Bloquea

### BL1. «La disposición de `yp-1` (monto grande, fecha como píldora)»: `yp-1` no tiene la fecha como píldora
- **Dónde dice eso:** `para-wilmer.md` l.46 (decisión 2), `SINTESIS.md` l.39 (R1 e) y l.214 (decisión 24), y la página M, «Te toca» 1 (`build_m.py` l.29). Las dos páginas lo repiten.
- **Qué hay en `yp-1`:** la imagen `m-yapague-opciones.jpg` (19:24), panel `yp-1`, muestra «Fecha» como un campo de fecha normal (`10/05/2026` con el calendario). `maquetas/M/NOTAS.md` l.63 describe `yp-1` como «monto grande arriba; intereses como hoy; una frase viva; las horas a casa en una línea verde». No dice nada de una píldora.
- **De dónde sale la píldora:** `F3-pantallas.md` l.415: «*Recomiendo* `yp-1`, con la fecha como píldora «Hoy» **si querés una fila menos**». Es una idea de F3 (copiada de Debt Payoff Planner, `F3` l.44), no algo que `yp-1` traiga. `F3` l.59 lo dice: «El informe proponía solo la fecha como píldora».
- **Por qué bloquea:** es la recomendación principal de «Ya pagué», y Wilmer la va a contestar mirando la imagen. Va a buscar una píldora que no está.
- **Arreglo:** «la disposición de `yp-1` (monto grande, sin su frase); si querés una fila menos, F3 propone la fecha como píldora «Hoy», que M no dibujó». Igual en `SINTESIS.md` l.39 y l.214 y en la página M.

### BL2. Las dos páginas nombran «Claude»
- `pagina/build.py` l.139 y `build_m.py` l.25: «ni en el visor de la app de Claude». La regla pide que ningún nombre de modelo de IA salga en lo que ve Wilmer (ChatGPT sí). Vale también para `ESTADO.md` §7 («nunca nombres… de modelo en documentos»).
- **Arreglo:** «ni en el visor de claude.ai», que es lo que el propio encargo pide decir. El nombre también está en `cruces.md` l.54, `F5-arte-tico.md` l.163 y l.1158 y `SINTESIS.md` l.70 («instrucción de Wilmer a Claude»); ver A4.

### BL3. La página M le dice a Wilmer «Pregunta: ¿Qué te no cierra?»
- `build_m.py` l.47 (pie de `m-yapague-opciones.jpg`): «¿Qué te no cierra? Recomiendo la disposición de yp-1…». No es español; lo vi en la captura de 390 de noche. Va contra la regla de idioma y forma.
- **Arreglo:** «¿Qué es lo que no te cierra?», como en «Te toca» 1 (l.29), que está bien.

---

## Arreglar

### A1. «No hay desbordes a 320, 360 ni 390» omite lo que la misma revisión halló
- `build_m.py` l.66, en «La revisión… Comprobó además». `REVISION.md` hallazgo 3 (l.82–85) y `NOTAS.md` §10 punto 6: en **WebKit de Linux a 320 hay 11 px de scroll horizontal** en todas las pantallas (la píldora «English» y el engranaje terminan en 331); igual en la v7.57. El cero es de Chromium.
- **Arreglo:** «En Chromium no hay desbordes a 320, 360 ni 390, de día ni de noche. En WebKit de Linux a 320 hay 11 px en el encabezado, igual que la v7.57».

### A2. «Should, no must» sigue en F7 y F8 (A1 de la primera revisión, a medias)
- Lo arreglaron `para-wilmer.md` l.19, `cruces.md` 20, `SINTESIS.md` decisión 50 y §6. Lo comprobé con el texto de hoy de `developer.apple.com/app-store/review/guidelines/` (`curl`, 200): 3.2.1(viii) «should be submitted by the financial institution … **and must have** necessary licensing…».
- Siguen con la versión corta: `F7-nativa.md` l.38, l.47, l.57 («las dos dicen «should», no «must»») y l.343 («las dos guías dicen «should»»); `F8-captura.md` l.14 («dice «should», no «must»»). `F7` l.69 y `F8` l.225 sí lo dicen bien, así que cada informe se contradice.
- **Arreglo:** en esas líneas, ««should» para quién presenta; «must» para tener licencias y permisos».

### A3. «Hoy es cierto porque el respaldo no se ofrece en la beta» no tiene marca ni comprobación
- `para-wilmer.md` l.17; igual en `SINTESIS.md` l.45 y l.22.
- En `app/index.html` (copia sin `const WEBP=`), `syncBlock()` entra en Ajustes sin condición (l.1922) y muestra «Activar respaldo automático» activo cuando hay `https` (l.2007). La promesa de `guia.html` falla hoy para quien lo active, si la función `netlify/functions/sync.mjs` está publicada en el enlace de la beta. Eso no lo puedo saber.
- **Arreglo:** «hoy no se invita a la beta a encenderlo [I]; el botón sí está en Ajustes [V código]».

### A4. La «instrucción de Wilmer a Claude de no suponer su religión» reemplazó una afirmación sin fuente por otra sin fuente
- `cruces.md` l.54, `F5-arte-tico.md` l.163 y l.1158, `SINTESIS.md` l.70: «calza con tu instrucción a Claude de no suponer tu religión (está en tus preferencias de la sesión, no en `docs/`)». La primera revisión (A3) pidió quitarla o citar el mensaje. No lo cita, y yo tampoco puedo verlo.
- **Arreglo:** quitarla, o marcarla `[NV: solo Wilmer puede confirmarlo]`. En los dos casos, sin el nombre del modelo (BL2). La página del research no la trae.

### A5. «Anotados en `docs/ESTADO.md` §7b» es cierto solo para 2 de 12 filas
- `SINTESIS.md` l.324. `ESTADO.md` §7b tiene las dos filas del 7 oct sobre `data_hint` y sobre «el 14 px / áreas seguras» (l.217–218); la regla del JSON de la ficha está en §7 (l.166). Las otras filas de la tabla de §6 (prompts fuera de convención, casa grande, Duolingo, Charlie, fuentes mal usadas, premisas sin correr la app, verbos modales, tamaño de prueba, medidas de carga, conteos) no están. `grep` de «Charlie», «Duolingo», «27 scripts» y «should» en `ESTADO.md`: 0 resultados.
- Como las cazaron los escépticos antes de llegar a Wilmer, no son «errores que se escaparon»; pero el texto dice otra cosa.
- **Arreglo:** «anotados los dos que cazó el revisor (7b); la regla del JSON está en §7; los de los escépticos quedan solo acá».

### A6. «Los bancos muestran el desglose en el estado de cuenta» generaliza dos folletos
- `build_m.py` l.53. `REVISION.md` l.68 y `NOTAS.md` §10 (b): «Popular y BCR muestran el desglose en el estado de cuenta»; «no verificable en tarjeta». BAC, BN y Promerica no se leyeron (`SINTESIS.md` §8).
- **Arreglo:** «Popular y BCR muestran…».

### A7. «Las cuatro dicen algo falso … si el préstamo trae pólizas» (página M, «Te toca» 1)
- `build_m.py` l.29. `REVISION.md` l.66: «Solo F1 tiene variante para pólizas, y esa dice la verdad». Con pólizas son falsas F2, F3 y F4. La sección 2 de la misma página lo dice bien (l.52) y `para-wilmer.md` l.26 también.
- **Arreglo:** «las cuatro, si la tarjeta cobró comisión; F2 a F4, si el préstamo trae pólizas».

### A8. La página M reemplaza la que Wilmer ya usa, sin pasar por un enlace de prueba
- `build_m.py` l.1: «reemplaza a I–L en el mismo enlace». Ese enlace está en `ESTADO.md` §4 (`5o5xrq…`). El candado `enlace-de-wilmer.sh` pide su permiso. Hay vuelta atrás: `build_ijkl.py` (lo construí: da la página anterior). Las dos pesan parecido (5,36 y 5,45 MB), así que el tamaño no es un riesgo nuevo.
- **Arreglo:** primero al enlace de prueba (`Pq23PK…`), y decirlo. No lo puedo comprobar en el visor (ver abajo).

---

## Notas

1. **Sin `<meta charset>`.** Las dos páginas empiezan en `<title>`. Servidas por `http.server` sin charset, Chromium las mostró con mojibake («quiÃ©n»); abiertas por `file://` salen bien. Las páginas F–L tienen el mismo patrón y Wilmer las vio en claude.ai, así que el visor probablemente lo resuelve. No comprobado en el visor. Agregar `<meta charset="utf-8">` no cuesta nada.
2. **La fauna.** `para-wilmer.md` l.10, «La fauna no es un cliché; evitarla es un gusto de marca», quedó sin marca; en `SINTESIS.md` R4 sí la tiene ([V\*] y [I]).
3. **0,9 s.** `para-wilmer.md` l.62: «3,4 s con 10 Mbps y 19 s con 1,6 Mbps; sin el arte, 0,9 s». El 0,9 s es de 1,6 Mbps; con 10 Mbps son 0,2 s (`F1` l.156 y l.532). Se lee como si fuera para los dos.
4. **Ambigüedad de números.** `para-wilmer.md` l.61: «Las decisiones 3 y 6 dependen de esto». Son los números de la lista corta de arriba (bienvenida, camino), no los de `SINTESIS.md` §3 (que usa `(14)` en la misma línea). En la página las dos listas están a la vista.
5. **`F5-arte-tico.md` l.152** conserva «con 34 px de área segura inferior, justo» (sin los 47 de arriba). El arreglo (837 contra 810) quedó solo en `SINTESIS.md` l.53.
6. **`SINTESIS.md` R6 contra la decisión 17.** R6 dice de la acera «no es nuevo… redibujaría otra casa»; la decisión 17 recomienda probarla. Las dos frases están en el texto; falta unirlas («se prueba para descartar»).
7. **`escepticos/revisor-entrega.md`** (la primera revisión) cita `cruces.md` con la numeración vieja (17 = Navidad, 19 = iOS 27). Hoy son 19 y 17. Es un registro, pero conviene una línea «numeración anterior».
8. **La página del research mete etiquetas de proceso.** Las decisiones 17, 24, 33, 49 y 50 llevan «[corregido tras la revisión: …]» y todas llevan «[F2-2, F5-1…]». Wilmer las va a leer. No es un error; es ruido que se puede sacar en `build.py`.
9. **Orden de la página del research:** «Sitios bloqueados» va antes de las 12 recomendaciones y las 55 decisiones. Se lee bien, pero lo que más pesa queda más abajo.
10. **Skills (regla 11).** Ninguna de las dos páginas ni sus `build*.py` dice qué skills se usaron o no aplicaban. Depende del mensaje de entrega; no lo puedo comprobar.
11. **Commit `37fe229`** junta los dos generadores (`build.py` y `build_m.py`): dos cambios en un commit (regla 2).
12. **«23 filas» de Ajustes** (página M) es una cuenta de F3 (l.147, [I]) que la página da sin marca. Conté 6 + 3 + 2 botones del respaldo + 7 ejemplos + 3 archivos + recorrido + borrar = 23 con la imagen `m-ajustes.jpg`; la suma escrita en F3 da 22 si «respaldo» cuenta uno.

---

## Comprobé y está bien

**Primera revisión, punto por punto**
- **B1.** `data_hint` ya no se afirma falso. `app/index.html` l.1923: `t(SY?'data_hint_sync':'data_hint')`; `data_hint_sync` = «Además del respaldo automático, podés descargar un archivo de respaldo cuando querás». `guia.html` l.4 («Tus números se quedan en tu celular; nadie más los ve») y l.11 («Todo vive en tu celular») existen tal cual. Corregido en `para-wilmer.md` l.17 y l.52, `SINTESIS.md` l.22, l.45, l.169 y l.242. El error está en `ESTADO.md` §7b (l.217).
- **B2.** Texto sin la frase F1 en `para-wilmer.md` l.46, `SINTESIS.md` R1(e) y decisión 24 (con la salvedad de BL1). R1 y la tabla de «Qué ya hizo M» citan `REVISION.md`.
- **A2.** «Tu preferencia» sobre el 14 px: 0 resultados en `*.md`. Quedó «la ronda K lo puso en 14; vos preguntaste…». La cita de Wilmer coincide con `LENGUAJE.md` l.78. `para-wilmer.md` l.111 pone el sesgo de defender lo aprobado en F6, F5, M y la coordinación, y no en los escépticos (`SINTESIS.md` §7).
- **A4.** 837 contra 810 (`SINTESIS.md` l.53). La tabla de F5 da el botón en y = 740–790, y 790 + 47 = 837 > 810.
- **A5.** `[V*]` con dos significados: aclarado en `SINTESIS.md` l.7. «27 px» pasa a [I] (`cruces.md` 8, `SINTESIS.md` R6, `para-wilmer.md` l.15). Cleo y Dave marcados (R5 punto 7). «Frascos» y «tarritos» con las listas completas y el chanchito «tradicional» (`para-wilmer.md` l.12).
- **A6.** Decisión 17 dice cuál «C1» es cuál.
- **A7.** `F2-tarrito.md` ya tiene «Cómo llegué aquí» (l.408) y sacó `journals.sagepub.com` de la pregunta 9 (11 hosts; los conté).
- **A8.** Los pies de `m-yapague-frases.jpg` (`para-wilmer.md` l.26 y `SINTESIS.md` l.35) coinciden con la imagen de 19:24: seis paneles, y el sexto «F1 al abrir (sin tocar intereses)» con el campo en 0 y sin frase. `git status` limpio; la imagen no cambió después.
- **A9.** 61 y 74 pruebas, «no pasó por revisor-entrega» corregido, hosts 360/341/19, Charlie con las dos versiones (`cruces.md` 4, `F2` l.8, `SINTESIS.md` R5). `cruces.md` va de 1 a 22 seguido.
- **Notas 1 a 6.** Decisión 14, R12 y R9 están en `para-wilmer.md` l.61–63; la línea de «5 personas» en l.65; «entre 14 y 15 horas… no 17» en `SINTESIS.md` l.32 (121.400 ÷ 8.382 = 14,48; 140.000 ÷ 8.382 = 16,7); el 40 % ya no está en `para-wilmer.md`; la causa del enojo de Duolingo en R5.
- **Citas «cruces N».** Revisé con `grep` las de `F1` a `F8`, `SINTESIS.md`, `hosts-bloqueados.md` y `para-wilmer.md`: todas apuntan al número de hoy (Ley = 18, Navidad = 19, pruebas = 16, iOS 27 = 17, should/must = 20). Ninguna quedó desfasada, salvo la del registro de la primera revisión (Nota 7).
- **`SINTESIS.md` = copia exacta** de `reports/Bienvenida arte compañero y hojas.md`: `diff` solo muestra las 2 líneas de aviso del principio, 4 rutas de imagen y 18 rutas de enlaces. Todos los enlaces relativos de `SINTESIS.md`, `para-wilmer.md`, `cruces.md` y `LEEME.md` resuelven.
- **Apple.** Releí hoy el texto de 3.2.1(viii) y 5.1.1(ix) (`curl`): coincide con `cruces.md` 20.

**Página del research** (`pagina-research/bienvenida-arte.html`, 1.279.942 B)
- Reconstruida con `build.py`: idéntica. Todas las líneas de `para-wilmer.md` están en el texto de la página (la comparación solo marcó dos por la `\*` de `[V\*]`; las miré: bien).
- **12 recomendaciones:** 12 `<li>` en `.recs`, con los títulos de `SINTESIS.md`. **55 decisiones:** 55 `<li>` en 6 `<details>` (5, 9, 7, 15, 13 y 6); las `<ol>` arrancan en 1, 6, 15, 22, 37 y 50. Las 55 líneas de `SINTESIS.md` §3 están en el texto de la página.
- **Botón «Copiar la lista»** (probado en Chromium con Playwright). Con permiso: «Copiada.» y el portapapeles queda igual a las 15 líneas de la lista. Con `writeText` que rechaza (`NotAllowedError`), con `writeText` que lanza al llamarlo y con `navigator.clipboard` indefinido: «Seleccionada: copiala a mano.» y la selección es la lista entera (15 líneas). El botón mide 124 × 44 px.
- **Imágenes (4):** cargan con su tamaño real (2436, 1800, 982 y 900 px de ancho), ninguna rota. El visor ampliado abre al tocar y cierra con Escape y al tocar.
- **320 y 390, día y noche (4 combinaciones):** `scrollWidth` = ancho en las cuatro, con y sin los `<details>` abiertos; 0 elementos fuera; 0 errores o avisos de consola; 0 peticiones fallidas. La lista de hosts cabe en 246 px sin barra. Miré las capturas de 320 de día y 390 de noche.
- **Contraste** de los pares de colores definidos (calculado): texto atenuado 5,57 (claro) y 8,25 (oscuro); enlace 6,54 y 6,6; botón 7,36 y 6,6; todos ≥ 4,9 incluso sobre `--soft`. Colores definidos para claro y oscuro con `prefers-color-scheme`.
- `<title>` «Bienvenida y arte tico». Cierra con «Cómo llegué aquí». Dice «no comprobado en iPhone… ni en el visor» (con el nombre de BL2). Sin base64 de `WEBP`, sin `.xlsx`, sin apellidos; las fotos de prensa dicen «solo como referencia». Voseo sin tuteo.

**Página M** (`pagina-m/opciones-interfaz.html`, 5.356.528 B)
- Reconstruida con `build_m.py`: idéntica. 320 y 390, día y noche: sin desborde, 0 errores de consola, 8 imágenes más el visor, todas cargan. Título «Opciones de interfaz». Cierra con «Cómo llegué aquí».
- **Números contra sus fuentes:** 407 y 865 px (`REVISION.md` l.33; 865 − 458 y 2190 − 1783); 5,78 y 11,1 de día, 7,26 y 10,84 de noche (`NOTAS.md` l.92); 28 comparaciones (7 casos × 4 variantes, `REVISION.md` l.144); 35,5 px (`$`, `£`, `€`; `₡` 38,3); ₡215,000 − ₡88,000 = ₡127,000, menos ₡18,000 de pólizas = ₡109,000 (`REVISION.md` l.64). Las «23 filas» ver Nota 12.
- **Lo atribuido a Wilmer** coincide con `LENGUAJE.md`: «Ya pagué» albaricoque en toda la app (15), arte chico en hojas (16), franja en Deudas (17), cajitas en «Sus datos» (18), menos texto salvo «¿Cuál me conviene?» (19), Ajustes en una página (20), «hay algo que no me cierra» (21), «18 px es bien, tal vez a 14 o queda rara?» (l.78).
- **Imágenes contra sus pies:** `m-deudas.jpg` (reloj en franja, sin el «^», «Tu plan» a los 865 px), `m-gasto-anio.jpg` (2 × 2 a 390; a 320 en columna y «Ya lo pagué» cortado), `m-ajustes.jpg` (siete secciones), `m-pagos-mes.jpg` (albaricoque, línea roja en 347), `m-noche.jpg`, `m-yapague-opciones.jpg` (tres rediseños; ver BL1), `m-yapague-frases.jpg` (seis paneles; el último sin frase), `m-barras.jpg` (12, 14 y 18).
- **La revisión que cita** dice lo que dicen `REVISION.md` y `NOTAS.md` §10: dos cosas que no podían llegar así (llama y frases), 120 casos de `esc()`, 985 claves, «¿Cuál me conviene?» idéntica, Ajustes igual a la v7.57 con el servidor de prueba, y «los arreglos no tuvieron segunda revisión».

**Reglas** — español de Costa Rica con voseo en las dos páginas; ningún `.xlsx`, ningún apellido, ninguna línea `const WEBP=`; ningún nombre de modelo salvo BL2 (ChatGPT sí). Nada en `main` (rama `claude/investigacion-finerd`). Lo temporal (HTML y capturas) está en el scratchpad; los generadores, en `docs/`.

---

## No pude comprobar

- **iPhone, Safari de iOS, Android, personas y ChatGPT.** Mi navegador fue Chromium de Linux (`chromium-1194`). Dicho en las dos páginas.
- **El visor de claude.ai.** No se publicó nada. Sin comprobar: si carga una página de 5,3 MB (la anterior de 5,45 MB sí cargó), el permiso del portapapeles dentro de su iframe, si el visor lee UTF-8 sin `<meta charset>` y si deja pasar la fuente de Google Fonts (si no, cae a Georgia y la letra del sistema; se ve bien igual). El botón «Copiar la lista» solo lo vi fallar con las tres fallas que simulé yo, no con la del visor.
- **La instrucción de Wilmer sobre su religión** (A4): no está en `docs/` ni en mi contexto.
- **Foro de Apple 703944** (el rechazo que escribió «must»): la página pide verificación humana; la decisión 50 depende de eso, con marca [V\*].
- **Si el respaldo está publicado en el enlace de la beta** (A3).
- **La maqueta M misma.** No la corrí: contraste, 540 casos, 120 de `esc()` y 28 comparaciones son de otro agente. Solo comparé la página con sus notas e imágenes.
- **Las citas de Wilmer** las comprobé contra `LENGUAJE.md`, `ESTADO.md` y `encargo.md`, no contra la conversación original.
- **Skills (regla 11)** de quien armó las páginas (Nota 10).
- Lo que no abrí: las secciones de prompts de F5, las tablas de imágenes de cada informe y lo que la primera revisión ya dijo que no abrió.

---

## Cómo llegué aquí

- **Supuse** que lo que Wilmer lee primero es lo que importa: las dos páginas y `para-wilmer.md`. Empecé por reconstruir cada página con su `build*.py` para saber que lo que reviso es lo que se publicaría, y después comparé contra las fuentes que el encargo nombra.
- **Pesé más** lo que Wilmer va a ver y contestar (la imagen de `yp-1`, el pie con el error de español, la frase de los desbordes) que el estilo.
- **Dudas.** BL1 es el hallazgo del que estoy más seguro (imagen, notas de M y F3 coinciden). BL2 es de la regla del encargo; si «Claude» como producto se tolera, baja a «Arreglar». A3 y A4 son «no encontré la fuente», no «no existe».
- **Sesgos.** Vine a refutar y miré con más lupa lo que el primer revisor ya había señalado; pude dejar sin mirar lo que ninguno miró (por ejemplo las secciones largas de F5). Soy el mismo tipo de modelo que escribió parte del paquete y que revisó la primera vez: puedo compartir sus puntos ciegos, sobre todo en cómo se lee «lo tico» y «preferencia».
- **Skills (regla 11).** No cargué ninguno: el entregable de esta tarea es un informe `.md` y mediciones con Playwright; `docs`, `artifact-design` y los de gráficos no aplican a lo que hice. No revisé si quien armó las páginas los usó.
