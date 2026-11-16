# v7.89 (emoji de los grupos del PRO) · segunda revisión independiente · 2026-11-02

Revisor: Claude Opus 5.5 (subagente, segunda revisión, «modelo grande»). Solo leí y corrí pruebas; no cambié código ni hice commits.
Qué revisé: `proto/v789` @ 65071ecd en un worktree propio (`/tmp/claude-0/w789-rev2`), contra el spec `## 6ac, v7.89` (6ac.1 a 6ac.4) y contra la v7.88 (`proto/v788` @ 1aa53ed6).

## Veredicto

**No tal cual. Se puede subir al enlace de prueba después de arreglar H1** (es un cambio chico de 3 o 4 líneas, con su prueba). Lo demás (H2 a H7) se puede subir **diciéndoselo a Wilmer** y arreglarlo después.

H1 no es de seguridad ni de plata. Es que, con el movimiento normal (sin «reducir movimiento»), si tocás un emoji que está lejos y enseguida tocás «Listo» o un color, se guarda **otro** emoji: el que iba pasando por el centro. La persona lo ve después en el círculo, pero lo que escogió no es lo que quedó.

Lo que sí está bien (y lo comprobé): la matemática no cambia. La regla 6 se cumple en todo lo que se pinta. Un archivo con un `e` malo entra con el grupo sin emoji. La regla 5 se cumple. Sin `\p`, la app no se cae y acepta solo los 20 de la fila. No quedan oyentes repetidos. Arrastrar la hoja no la cierra al deslizar la fila. Las flechas funcionan aunque se toquen rápido. Los textos de 6ac.1 están exactos.

## Hallazgos

### H1 · Tocar un emoji lejano y enseguida «Listo» o un color guarda otro emoji · **arreglar antes de subir**

- **Dónde:** `bgPkInit`, `app/index.html` líneas 2338–2347, en el oyente de `scroll` y en `go()`.
- **Por qué pasa:** `go(i,true)` marca `i` de una vez (`mark(i)`). Pero mientras dura el deslizamiento suave, cada evento `scroll` llama `mark(Math.round(scrollLeft/W))` y cambia `bgCSel.e` por el emoji que va pasando. Si en ese rato se toca «Listo» (`bgColorOk` lee `bgCSel.e`) o un color (`bgPickC` vuelve a pintar la hoja con ese `bgCSel.e`), queda el emoji del medio del camino.
- **Evidencia** (`/tmp/claude-0/rev2s/race.py`, Chromium 1243, 390 px, Gustitos, la fila empieza en «?»):

  | Movimiento | Toque | Después | Queda en el borrador |
  |---|---|---|---|
  | normal | 🎁 | «Listo» a 100 ms | ⛽ |
  | normal | 🎁 | «Listo» a 200 ms | 💡 |
  | normal | 🎁 | «Listo» a 350 ms | 👕 |
  | normal | 🎁 | «Listo» a 600 ms | 🎁 (bien) |
  | normal | 🎁 | color rosado a 250 ms | 🚗 (en la hoja que se vuelve a pintar) |
  | normal | 🍚 (vecino) | «Listo» a 80 ms | 🍚 (bien) |
  | reducir | todos | igual | el tocado (bien: salta directo) |

  Las flechas del teclado pasan por el mismo `go(i,true)`, así que tienen la misma ventana.
- **Por qué no lo atrapó `emoji.py`:** e02 y e03 esperan a que la fila se detenga antes de tocar «Listo», y e10 mide el salto con «reducir movimiento».
- **Arreglo propuesto:** que el deslizamiento que hace la app no cambie el escogido.
  ```js
  const go=(i,smooth)=>{i=Math.max(0,Math.min(L.length-1,i));r.__to=(smooth&&!still)?i:null; …scrollTo…; mark(i);};
  r.addEventListener('scroll',()=>{if(raf)return;raf=requestAnimationFrame(()=>{raf=0;const j=Math.round(r.scrollLeft/W());
    if(r.__to!=null){if(j!==r.__to)return;r.__to=null;}mark(j);});},{passive:true});
  ['pointerdown','touchstart','wheel'].forEach(n=>r.addEventListener(n,()=>{r.__to=null;},{passive:true}));   // el dedo manda otra vez
  ```
  Con eso «en vivo» sigue igual cuando el dedo desliza. Lo que cambia es que, cuando el deslizamiento lo hace la app, el escogido ya es el tocado desde el primer momento. De paso se puede quitar `r.__skip`: solo vale `true` si `i0<0`, y eso no pasa nunca porque el emoji de afuera siempre entra a la fila.
- **Prueba que tiene que fallar hoy:** sin «reducir movimiento», tocar 🎁 y tocar «Listo» a 100 ms. El borrador de Gustitos tiene que decir 🎁. Hoy dice ⛽.
- **Comprobé el arreglo** en una copia aparte (`/tmp/claude-0/rev2fix/app`, con estas tres sustituciones; no es el repo). Con `race.py`, los 14 casos quedan con el emoji tocado. Con `emoji.py` corrí `SOLO=e02,e04,e07,e10,e11` sobre esa copia y pasan los 5, incluido «en vivo con el dedo todavía abajo» de e02.

### H2 · La regla deja entrar cosas que se ven como dos o más emojis y se salen del círculo · **después (decírselo a Wilmer)**

- **Dónde:** `BG_EMO_RX`, línea 2258.
- **Qué entra hoy** (en Node 22 y en Chromium, que usan el mismo motor):
  - cadenas ZWJ inventadas: `🍚‍🍚‍🍚‍🍚‍🍚` (14 unidades) y `🍚‍🐶`;
  - un tono de piel sobre algo que no lo lleva: `🍚🏽`;
  - un indicador regional suelto, `🇦` (se dibuja como una «A» en un cuadro);
  - un par que no es bandera, `🇦🇦`.

  Todo esto entra por «Otro emoji» y también por un archivo de respaldo (comprobado: `t8b` restaura `🍚‍🍚‍🍚‍🍚‍🍚` y `🇦`).
- **Cómo se ve:** captura `/tmp/claude-0/rev2out/shots/t6_320_dark_color.png`. Los cinco arroces se salen del círculo de 48 px, tapan los círculos vecinos y, en la fila, tapan a los vecinos. La medición `fuera: true` sale en `.bg-cbtn` y en `.bg-ci` a 320 y 390, de día y de noche.
- **Contra el spec:** al pie de la letra se cumple. UAX #29 cuenta `🍚‍🍚` como un solo grafema, y 6ac dice «un solo grafema con dibujo». Pero 6ac 6 también dice «dos emojis no se aceptan», y en pantalla se ven dos. No es de seguridad: todo pasa por `esc()`. Solo lo ve quien lo armó a propósito o quien restaura un archivo hecho a mano.
- **Arreglo propuesto:**
  - (a) CSS: `overflow:hidden` en `.bg-ci`, `.bg-cbtn` y `.bg-pe`, y en `.bg-emo` un `max-width:1.5em;overflow:hidden`, para que nada se salga del círculo pase lo que pase;
  - (b) en «Otro emoji», después de la regla, medir con un canvas `measureText(v).width ≤ 1.4 × measureText('🏠').width`. Esto mide lo que de verdad dibuja la letra de ese teléfono: si no conoce la secuencia, la dibuja en varios pedazos y se rechaza;
  - (c) en la regla: el tono de piel solo después de `\p{Emoji_Modifier_Base}`, `\p{RI}` solo en pares y como mucho 3 ZWJ.

### H3 · La bandera de Escocia (y las de Inglaterra y Gales) no entra, aunque 6ac.2 dice «banderas» · **después**

- **Dónde:** `BG_EMO_RX`, línea 2258.
- **Qué pasa:** 🏴󠁧󠁢󠁳󠁣󠁴󠁿 es 🏴 seguido de letras de etiqueta (U+E0061–E007A) y de U+E007F. La regla no tiene esa forma, así que se rechaza (comprobado en t7: el campo se sacude y el emoji no cambia).
- Pasa lo mismo, por el tope de 16 unidades (`bgEmoOk` y `maxlength="16"`), con las familias de 4 personas con tono de piel de Emoji 15.1 (`🧑🏻‍🧑🏻‍🧒🏻‍🧒🏻` mide 19). Las de 3 personas, los besos y los apretones de mano con tonos sí caben (14–15).
- **Arreglo:** agregar a la regla `|\\u{1F3F4}[\\u{E0061}-\\u{E007A}]{2,6}\\u{E007F}` (con la bandera `u`, `\u{…}` funciona dentro de `new RegExp`) y subir el tope a 32 en los dos lugares. Si no, cambiar 6ac.2 para que diga «banderas de país».

### H4 · Enfocar un botón de la fila que no se ve lo desliza y cambia el escogido; en el último, el escogido no es el enfocado · **después (VoiceOver no comprobado)**

- **Evidencia** (`/tmp/claude-0/rev2s/foco.py`): con `focus()` en el botón, que es lo que hace un lector de pantalla cuando mueve el cursor:
  - 🐶, 🎁 y 🏠 quedan escogidos solo con recibir el foco;
  - con el foco en ⚽, el escogido (con `aria-pressed="true"`) es 🎁, porque el imán centra el vecino.
- **Qué significa para VoiceOver:** no lo pude comprobar. En Chromium, recorrer la fila con el foco va cambiando el emoji. Si la persona después toca «Listo» sin activar ninguno, queda el último por el que pasó y no el que oyó «seleccionado».
- **Arreglo:** un `focusin` en la fila que haga `go(+b.dataset.i,false)` con el botón enfocado. Así enfocar es escoger, como en el selector de ruedita de iOS, y el foco y `aria-pressed` siempre coinciden. Otra opción es que el `scroll` no marque mientras el foco está en un botón que no es el del centro. Hay que probarlo en un iPhone con VoiceOver.

### H5 · El emoji de «Otro emoji» se va de la fila al tocar un color, sin cerrar la hoja · **después**

- **Evidencia** (t9): escribo 🦜 y la fila queda `?, 🦜, 🏠…`. Después toco 🏠 y luego el color verde, y la fila queda `?, 🏠, 🍚…`. 🦜 ya no está, aunque la hoja sigue abierta.
- **Contra el spec:** 6ac 6 dice que se va «si se escoge otro **y se cierra la hoja**». Pasa porque `bgPickC` vuelve a pintar la hoja y la fila se arma con `bgCSel.e`.
- **Arreglo:** guardar el de afuera en `bgCSel.x` y armar la fila con `bgCSel.x || (e fuera de BG_EMO ? e : '')`. Otra opción: cambiar el texto de 6ac 6.

### H6 · En un navegador sin `\p`, guardar cualquier cosa borra sin avisar el emoji de afuera de la fila que ya tenía otro grupo · **después**

- **Evidencia** (`/tmp/claude-0/rev2s/viejo.py`: simulé un `RegExp` que tira error con `\p{`, como un Safari viejo):
  - `BG_EMO_RX` queda en `null`, sin errores de página;
  - «Otro emoji» rechaza 🦜 y acepta 🎉 (es de la fila). Esto es lo que dice 6ac.2;
  - pero Casa tenía 🦜 (de un archivo hecho en otro teléfono). Cambié el emoji de Comida y guardé, y Casa quedó sin emoji: `bgGrp` lo descarta al leer y `bgSave` guarda lo que leyó.
- **Arreglo:** en `bgSave`, para los grupos que no se tocaron, conservar el `e` crudo de `S.pro.grp` si ya estaba guardado. Otra opción: decirlo en 6ac.2 («en ese navegador, los de afuera se pierden al guardar»). Afecta poco: hace falta un Safari muy viejo y un archivo de otro teléfono.

### H7 · Detalles · **después**

- **Teclados que componen (Android, no comprobado):** el oyente de `input` de «Otro emoji» ignora `ev.isComposing` y no escucha `compositionend`. Si un teclado mete el emoji componiendo (por ejemplo, una sugerencia de Gboard), no se valida nunca hasta la siguiente tecla. Para el iPhone no importa, porque el teclado de emojis inserta sin componer. Arreglo: validar también en `compositionend`.
- **El botón del círculo en «Cuánto va a cada grupo»:** su nombre para el lector dice «Color y emoji de Casa», pero no dice cuál emoji tiene ahora (el emoji está con `aria-hidden`). El spec no lo pide. Quizás agregarlo.
- **El `e` vacío:** cuando no hay emoji, el grupo se guarda sin la clave `e`; 6ac dice «o vacío». Para la app es lo mismo, y `emoji.py` acepta las dos formas. Si se quiere al pie de la letra, guardar `e:''`.

## Lo que revisé y está bien

1. **6ac palabra por palabra:**
   - el orden de la hoja (título, frase, 5 círculos, fila chica, campo, selector, muestra, «Listo»);
   - el «?» blanco y en negrita sobre el color, y en `--muted` fuera del centro;
   - el emoji del grupo que se edita, en vivo, en su círculo;
   - con dos grupos del mismo color, primero el que se edita y si no el primero de D1;
   - un color que nadie usa queda vacío;
   - la fila con «?» y los 20 en el orden de 6ac 5, y el de afuera justo después del «?»;
   - al abrir, el emoji del grupo en el centro;
   - «Listo» va al borrador y «Guardar» a `S.pro.grp`;
   - «Datos de ejemplo» (`loadDemo` arma `{id,n,a:0,c}`, sin `e`);
   - `S.pro` no está en `SH_KEYS`;
   - las 8 claves de 6ac.1, exactas en ES y EN;
   - `aria-pressed`, «Sin emoji», Tab con tabindex que se mueve, y las flechas;
   - «reducir movimiento» (sin `smooth` y sin escala).

   Lo único distinto es H5. El caché sube a `homecoming-v7.89`.
2. **Regla 6:** todo lugar donde llega un emoji o un nombre a `innerHTML` pasa por `esc()`: `bgMark`, el círculo de `shBgSplit`, `ciE` en `shBgColor`, `data-e` y `aria-label` y el contenido de cada botón de la fila, y la muestra. `bgEmoPaint` usa `textContent` o `bgMark`. Además, todo `e` pasa por `bgEmoOk` en `bgGrp`, `bgGrpClean`, `bgSave` y `bgColorOk`. Restaurar un archivo con `e` = `"‮🏠"` (RTL), `"🏠\u0000"`, `"🏠"×5000`, `["🦜"]` u `{toString:"🦜"}` entra sin errores y deja los 5 grupos sin emoji (t8). Lo que ya cubría e05 (`<img onerror>`, «ab», «🦜🦜», 7, `{}`) pasa.
3. **Regla 5 y Safari viejo:** no hay `(?<` en el archivo. La regla se arma con `new RegExp(…,'u')` dentro de `try/catch`; sin `\p` queda `null` y la app sigue (H6 aparte).

   **La regla contra la lista del pedido:**

   | Acepta | Rechaza |
   |---|---|
   | 🇨🇷 | ☺ sin FE0F |
   | 1️⃣, #️⃣, *️⃣ | 1⃣ sin FE0F |
   | 👍🏽 | © y ™ solos |
   | 👨‍👩‍👧‍👦 | dígitos |
   | 🏳️‍🌈, 🏳️‍⚧️, 🏴‍☠️ | espacio |
   | 🧑🏽‍❤️‍💋‍🧑🏻 (15 unidades) | dos emojis seguidos |
   | 🫱🏻‍🫲🏿, 👩‍🦰, 🏃‍➡️, 🐦‍🔥 | «🏠» con U+FE0E |
   | ☺️, ©️, ™️ (con FE0F: así los mete el teclado de iOS y 6ac.2 los permite) | ZWJ suelto, ZWJ al final, dos ZWJ seguidos |
   | | un control o un RTL pegado |
   | | la bandera de Escocia (H3) |
   | | `<`, `<b>`, «a», «12» |

   Lo que entra de más está en H2.
4. **La matemática:** el diff no toca `simulate`, `proQuin` ni las sumas de `bgState`; solo agrega `e` al objeto que devuelve. `python mathcheck.py` en mi worktree pasa: 240 + 580 escenarios, 0 diferencias en todos los contadores. El `info_bgState` de v780 c01 da los mismos M, X, Sg, O y G de la maqueta.
5. **Guardar, Listo, salir, recargar, ejemplo, borrar, restaurar, la v7.88 abriendo un archivo de la v7.89:**
   - `emoji.py` (11 casos) pasa en mi worktree, con la v7.88 congelada para e01 y e05;
   - aparte, comprobé:
     - (t1) salir con atrás sin «Listo» y volver a abrir la hoja empieza de cero, porque `bg-color` pone `bgCSel=null`; en la v7.88 el color hace lo mismo;
     - (t10) recargar con la hoja de color abierta no guarda nada y la hoja no vuelve;
     - (t2) «Listo» tocado durante la inercia del dedo guarda lo que está en el centro en ese momento, sin errores.
6. **El selector en uso:**
   - (t3) a 320 y 390, arrastrar el dedo hacia abajo o en diagonal sobre la fila no cierra ni mueve la hoja; desde el título sí cierra y vuelve a «Cuánto va a cada grupo»;
   - (t4) 5 flechas a la derecha cada 30 ms, sin «reducir movimiento», terminan en ⛽ (5) con el foco ahí; 3 a la izquierda terminan en 🍚;
   - (t11) a 320, 390 y 440, de día y de noche, en ES y EN, con «Otro emoji» abierto, la página y la hoja no se deslizan de lado (scrollWidth = ancho). Revisé las capturas.
   - el contraste del «?» blanco sobre los 10 colores va de 3,34 a 5,26:1, y el «?» va a 20 px en negrita (texto grande, hace falta 3:1).
7. **Rendimiento:**
   - (t5) después de abrir la hoja, cambiar 4 colores y meter 🦜 (6 pintadas), hay **un solo** oyente vivo de cada tipo en `#bgPR` (scroll, pointerdown, touchstart, wheel, click, keydown), en `#bgEO` y en `#bgEI`. Los de antes quedan en elementos sueltos, porque `openSheet` cambia el `innerHTML`, y se recogen;
   - el `scroll` es pasivo y va con `requestAnimationFrame`, y `bgEmoPaint` solo corre cuando cambia el emoji.

## Cómo llegué aquí

**Lo que corrí:**
- en `/tmp/claude-0/w789-rev2`, con Chromium 1243 y la letra del contenedor: `mathcheck.py`, que pasa;
- `v789/emoji.py ../app`: 11 de 11 pasan, sin errores de consola;
- `v780test.py`: 13 de 13 pasan, sin ningún `ok_` en falso;
- `v770test.py` y `v787/gratis.py`: el resultado está en la sección de abajo;
- mis guiones en `/tmp/claude-0/rev2s/`:
  - `adv.py`, con t1 a t11 (salida en `/tmp/claude-0/rev2out/adv.json` y capturas en `/tmp/claude-0/rev2out/shots/`);
  - `race.py`, para H1;
  - `foco.py`, para H4;
  - `viejo.py`, para H6, con un `RegExp` sin `\p` simulado;
  - `t.js` en Node 22, para la regla con 60 casos.

**Lo que no corrí:**
- `viejas.sh`, porque escribe en `/tmp/claude-0/v789-viejas`, que podían estar usando las pruebas de otro agente; corrí sus pruebas una por una con la salida en mi carpeta;
- `botonestest` y `margenestest`: el pedido dice que la batería vieja ya estaba en verde y no las repetí;
- la letra angosta.

**Supuestos:**
- que Chromium y Node sirven de muestra para la regla, porque son el mismo motor V8; Safari (JavaScriptCore) tiene su propia tabla Unicode y no la pude ver;
- que `focus()` en Chromium se parece a lo que hace VoiceOver al mover el cursor (H4);
- que el deslizamiento suave dura en Safari algo parecido a Chromium (unos 500 ms para 18 lugares). Si dura menos, H1 se achica; no desaparece.

**No comprobado:**
- en iPhone, en Safari y en WebKit no comprobé nada: ni el imán con el dedo, ni la inercia de iOS, ni el dibujo de los emojis de Apple (sobre todo los de H2), ni `touch-action: pan-x` dentro de una hoja con `pan-y`;
- con VoiceOver no comprobé H4;
- en Android no comprobé los teclados que componen (H7);
- tampoco qué versión de Safari deja de entender `\p{Extended_Pictographic}` o `\p{RI}`.

**Lo que pesé más:**
- H1, porque se guarda algo distinto de lo que la persona tocó;
- después, la seguridad, que salió limpia;
- lo de H2 a H7 lo bajé a «después» porque hace falta hacerlo a propósito, o tener un teléfono o navegador raro, o porque no está comprobado.

**Dudas:**
- si H1 debería ser «bloquea». Lo dejé en «antes de subir» porque se ve (el círculo de «Cuánto va a cada grupo» muestra lo que quedó) y se arregla tocando otra vez;
- H2 al pie de la letra cumple el spec. Quizás Wilmer prefiera solo el CSS (a) y no el canvas (b).

**Sesgos:**
- buscaba romperlo, así que pude haber inflado lo raro (H2, H3);
- y como `emoji.py` ya era muy completo, pude haberle tenido demasiada confianza en lo que cubre: no repetí e01 a e11 a mano.

## Pruebas viejas (`v770test.py` y `v787/gratis.py`)
`v770test.py` pasa 17 de 17, con salida 0 y sin `ok_` en falso. `v787/gratis.py` pasa 11 de 11, con salida 0 y sin `ok_` en falso. Las dos corrieron con la letra del contenedor.

Hora UTC al terminar: 2026-11-02 00:54 UTC
