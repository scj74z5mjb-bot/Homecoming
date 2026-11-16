# v8 · etapa 0 · maquetas de Hoy y «Ya pagué» · medidas

12 nov 2026. Maquetas sobre la 7.114 (`proto/v7114-int`), inyectadas con Playwright (Chromium) en `http://127.0.0.1:8114/index.html`. Reloj fijo 2026-11-11 10:00 (Costa Rica). No se tocó la app ni git.

**No comprobado en iPhone ni en Safari.** Todo lo de abajo es Chromium de escritorio.

## Qué hay

| Maqueta | Archivos que se inyectan | Qué es |
| --- | --- | --- |
| Puerta | `puerta.css` + `puerta.js` | La sobria: sección 8 del documento de dirección, con los ajustes de abajo |
| Puerta, fondo más oscuro | `puerta.css` + `puerta-fondo.css` + `puerta.js` | Variante de prueba: fondo `#EAE6DE` para que el bloque blanco se distinga |
| Corredor | `corredor.css` + `corredor.js` | Mezcla con Cushion como carácter: resplandor índigo, cifra gigante, saludo liviano |
| Vidrio | `corredor.css` + `vidrio.css` + `corredor.js` | Cushion a fondo, para comparar. Una pasada: solo 440, ejemplo «base», día y noche |

«Financy directo» no se hizo: el pedido cambió a mitad del trabajo.

Regenerar: servir la app en 8114 y correr `node armar.js` (capturas y `capturas/revision.json`), `node hojas.js` (hojas de comparación), `node medir-v8.js <versión>`, `node competencia.js`, `node analisis.js` y después `python3 contraste.py` (los dos desde esta carpeta). `node construir.js` arma los CSS a partir de `fuente/`, porque las fuentes van adentro en base64.

Letra: Plus Jakarta Sans (las tres) y Bricolage Grotesque para cifras y títulos (Corredor y Vidrio). Son las variables de Google Fonts, subconjuntos latin y latin-ext con el `unicode-range` de Google. El ₡ (U+20A1) está en latin-ext y lo revisé con fontTools en los dos archivos. Cifras tabulares en los montos.

## 1. `medir.js` · Hoy, ejemplo «base», 440 px, de día

`medir-v8.js` es una copia de `scripts/medir.js` que solo agrega la inyección. Las definiciones son las mismas. Mi copia da lo mismo que el documento para la 7.114 (1.271 px, 99 palabras, 4 cajas).

| | 7.114 | Puerta | Puerta, fondo oscuro | Corredor | Vidrio |
| --- | --- | --- | --- | --- | --- |
| Alto de página | 1.271 | **1.210** | 1.210 | 1.376 | 1.407 |
| Palabras | 99 | 99 | 99 | 99 | 97 |
| Cajas con borde | 4 | **0** | 0 | 0 | 0 |
| Cifras repetidas | ninguna | ninguna | ninguna | ninguna | ninguna |
| Flechas «›» | 6 | 6 | 6 | 6 | 4 |
| Tamaños de letra (`medir.js`) | 6 | 5 | 5 | 6 | 6 |
| Pesos | 4 | 3 | 3 | 4 | 4 |
| Radios | 3 (13, 16, 20) | 3 (12, 16, 28) | 3 | 4 (12, 24, 28, 999) | 3 (12, 28, 999) |

- **La meta de 1.000 px no se cumple.** Puerta baja 61 px (−4,8 %). Corredor y Vidrio quedan más altas que la 7.114: el resplandor y la cifra de 68 px ocupan espacio.
- Vidrio da 97 palabras y 4 flechas porque en su fila de accesos van ocultas las dos «›», y `medir.js` cuenta cada «›» como palabra. Ninguna frase cambió.
- Las cajas con borde quedan en 0 porque ningún bloque tiene borde. Vidrio usa una línea interior hecha con `box-shadow`, que `medir.js` no cuenta como borde.

## 2. Competencia interna · lo que se ve sin bajar en Hoy (440 × 956, «base»)

`competencia.js` mide lo que está en pantalla entre el borde de arriba y la barra de pestañas. Cuenta el encabezado y Hoy, pero no la barra.

- **(a)** Tamaños de letra distintos.
- **(b)** Fondos de color o rellenos fuertes. Cuenta los elementos de 24 × 24 px o más con fondo opaco que contrasta 1,5:1 o más con el fondo de la pantalla, o que es de color (croma 0,08 o más) y se distingue del fondo (1,1:1 o más). Un degradado cuenta como 1 y una imagen de 40 px o más también.
- **(c)** Textos en negrita (peso 600 o más) o en color de acento (croma 0,15 o más).
- **(d)** Botones y enlaces de acción dentro de Hoy.
- **(e)** Tamaño de la cifra principal ÷ el siguiente tamaño más grande.

| | (a) tamaños | (b) rellenos | (c) negrita o acento | (d) acciones | (e) razón |
| --- | --- | --- | --- | --- | --- |
| 7.114, de día | 7 | 4 | 19 | 6 | **0,98** (la cifra mide 33,6 px y la marca «homecoming» 34,4 px) |
| Puerta, de día | **5** | **3** | **14** | **5** | **1,71** (48 / 28) |
| Puerta, de noche | 5 | 5 | 14 | 5 | 1,71 |
| Corredor, de día | **6** | **3** | **13** | **5** | **2,43** (68 / 28) |
| Corredor, de noche | 6 | 4 | 13 | 5 | 2,43 |
| Vidrio, de día | 6 | 3 | 10 | 5 | 2,43 |
| Vidrio, de noche | 6 | 6 | 10 | 5 | 2,43 |

Detalle de cada lista en `datos/competencia.json` (7.114 y Puerta) y en `datos/competencia3.json` (Corredor y Vidrio).

- De día, las dos maquetas principales bajan en (a)–(d) respecto de la 7.114 y pasan (e) ≥ 1,6. Pero bajan poco. Las acciones pasan de 6 a 5, y los rellenos de 4 a 3. De esos 4 de la 7.114, dos son los bordes de la «pila» de tarjetas.
- De noche, (b) sube porque cualquier bloque oscuro de color se distingue del fondo con 1,1:1 o más. Es una limitación de la regla, no un cambio de diseño.
- **Qué simplifiqué por este criterio** (se nota en las primeras rondas):
  - Puerta: la cifra pasó de 40 a 48 px. Con 40, (e) daba 1,43.
  - Puerta: las filas y enlaces pasaron de peso 600 a 400, y las flechas a 20 px.
  - Puerta: la descripción del paso bajó a 14 px y la marca a 20 px.
  - Puerta: «Anotar un pago extra» bajó al final.
  - Corredor: quité la fila de accesos redondos (PhonePe). Sumaba 2 iconos con fondo y (d) quedaba igual a la 7.114. «Ver los 3 pagos del mes» quedó bajo el botón y «Anotar un pago extra» bajó al final.
  - Corredor: el perro dejó de estar bajo el botón y pasó al consejo, fuera de la primera pantalla.
  - Corredor: los iconos de los accesos pasaron de celeste a blanco. Después se quitaron.

## 3. Contraste WCAG

### Texto: medido en los píxeles reales

`analisis.js` toma dos capturas: una normal y otra con todo el texto transparente. `contraste.py` busca, debajo de cada texto, el color de fondo que da peor contraste. Ignora los colores que ocupan menos del 3 % de la caja de ese texto. Mínimo: 4,5:1, o 3:1 para texto grande (24 px o más, o 18,66 px o más en negrita). Mide la página entera de Hoy y la hoja abierta, a 440 y con el ejemplo «base».

**Todos los pares pasan** en las cuatro versiones, de día y de noche. Lista completa en `datos/contraste.txt`. Los más bajos de cada una:

| Versión | Par más bajo | Contraste |
| --- | --- | --- |
| 7.114, Hoy | índigo `#304DB5` sobre celeste `#DBE5F1` («Tu próximo pago») | 5,78 |
| Puerta, de día | gris `#53596A` sobre fondo `#F4F2EE` (la fecha, los rótulos) | 6,25 |
| Puerta, fondo oscuro | `#53596A` sobre `#EAE6DE` | 5,61 |
| Puerta, de noche | `#CFD2DC` sobre el bloque `#323B52` («Tu próximo pago») | 7,38 |
| Corredor, de día | `#DCE3F7` sobre el resplandor, en su peor punto `#4862BD` («Hoy es miércoles…», 28 px) | 4,36 (texto grande: pasa) |
| Corredor, de noche | `#CFD2DC` sobre `#3D496B` (la misma frase) | 5,88 |
| Vidrio, de día | blanco sobre el resplandor `#526BC1` («Tarjeta / Toca pagar…», 17 px) | 4,96 |
| Vidrio, de noche | `#B5C6FF` sobre el vidrio `#3D4256` («01») | 5,91 |
| Hojas «Ya pagué» | la más baja es Corredor de día: `#53596A` sobre papel | 6,21 |

**Lo que falló en el camino y se arregló** (para que se sepa dónde está el riesgo):

- Corredor, de día: «Ver los 3 pagos del mes» en blanco sobre el borde del resplandor daba 3,47:1. El resplandor ahora empieza a fundirse más abajo.
- Vidrio, de día: «Tu próximo pago» daba 2,71:1 y «Tarjeta / Toca pagar…» 2,87:1, porque el toque cálido subía detrás del texto. Lo bajé 180 px.
- Mi medida marcaba «Tarjeta» en la hoja con 2,2–3,9:1. Era un error de la medida: tomaba el cuadro de color de la deuda como fondo. Ahora mide solo los nodos de texto.

Cualquier cambio de altura en el resplandor puede volver a meter texto en la zona clara. Por eso este es el punto débil de Corredor y de Vidrio.

### Bloques contra el fondo de la pantalla

| Versión | Bloque | Fondo | Contraste |
| --- | --- | --- | --- |
| Puerta, de día | blanco `#FFFFFF` | `#F4F2EE` | 1,12 |
| Puerta, fondo oscuro | blanco `#FFFFFF` | `#EAE6DE` | 1,24 |
| Puerta, de día | tinta `#252B3A` (el principal) | `#F4F2EE` | 12,65 |
| Puerta, de día | consejo celeste `#DBE5F1` | `#F4F2EE` | 1,14 |
| Puerta, de noche | bloque `#272E3D` | `#1B1F2A` | 1,21 |
| Puerta, de noche | principal `#323B52` | `#1B1F2A` | 1,48 |
| Puerta, de noche | consejo `#2B3346` | `#1B1F2A` | 1,30 |
| Corredor, de día | resplandor índigo `#304DB5` | papel `#F6F1E7` | 6,54 |
| Corredor, de día | blanco | papel | 1,13 |
| Corredor, de noche | franja `#343F60` | `#202532` | 1,48 |
| Corredor, de noche | bloque `#272E3D` | `#202532` | 1,13 |
| 7.114, de día (referencia) | tarjeta `#FBF8F1` y la del próximo pago `#DBE5F1` (con borde) | `#F6F1E7` | 1,06 y 1,13 |

Botones:

- Albaricoque con letra tinta: 7,79:1.
- Albaricoque sobre el bloque tinta de Puerta: 7,79:1.
- Albaricoque sobre el índigo de Corredor: 4,05:1. Es más de 3:1, el mínimo para un control.
- Pestaña elegida índigo sobre la píldora opaca: 6,1:1.

**¿Se distingue el blanco sobre `#F4F2EE` (1,12:1)?** En la captura a 2×, en mi pantalla, sí: se ve la forma del bloque, pero apenas. En un iPhone con brillo alto y al sol, lo dudo. La variante con fondo `#EAE6DE` (1,24:1) se ve clara: `capturas/puerta-fondo-hoy-base-440-dia*.png`. No probé la raya fina. Habría sumado cajas con borde a `medir.js`, que es justo lo que se quiere bajar.

## 4. Cuánto cabe sin bajar (app instalada)

Lo emulé con CSS en Chromium:

- Arriba: `body` con relleno igual al área segura, más el encabezado de 48 px que la app ya usa cuando está instalada.
- Abajo: la barra de pestañas termina encima del área segura.

«Entero» quiere decir que el elemento se ve completo. «Asoma» quiere decir que se ve cortado.

| Áreas seguras | | Alto útil | Monto + «Ya pagué» | «Ver los 3 pagos» | Horas (cifra y línea) | Hasta tu día de pago | Tus próximos pasos | Primer paso | «Anotar un pago extra» |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 47 / 34 (las del iPhone 13 instalada, ESTADO 7 oct, aplicadas a 440 × 956) | 7.114 | 795 | entero | entero | entero | entero | asoma | no | entero |
| | Puerta | 800 | entero | entero | entero | entero | entero | asoma | abajo (no) |
| | Corredor | 800 | entero | entero | entero | asoma | no | no | abajo (no) |
| | Vidrio | 800 | entero | entero | asoma / no | no | no | no | entero |
| **Supuesto** 62 / 34 (440 × 956) | 7.114 | 780 | entero | entero | entero | entero | no | no | entero |
| | Puerta | 785 | entero | entero | entero | entero | entero | asoma | abajo (no) |
| | Corredor | 785 | entero | entero | entero | asoma | no | no | abajo (no) |
| | Vidrio | 785 | entero | entero | no | no | no | no | entero |

**Supuesto, de dónde sale:**

- 440 × 956 son los puntos del iPhone 16 Pro Max y del 17 Pro Max. Para esos modelos, el área segura que recuerdo de la documentación de Apple es 62 arriba y 34 abajo.
- No lo verifiqué hoy. Es un dato de memoria, no una medida: hay que medirlo en el iPhone de Wil con `env(safe-area-inset-*)`.

Capturas en `capturas/sinbajar-*.png`.

## 5. La cifra larga «₡16,220,000»

Para la prueba reemplacé el texto que dibuja la app. No queda en ninguna captura de estado.

**Regla de reducción** (está en `puerta.js` y `corredor.js`): la cifra empieza en su tamaño de diseño y baja de 2 en 2 px hasta que cabe en su caja, sin pasar del piso.

- Puerta: Hoy de 48 a 28 px. Las horas de 28 a 22 px. La hoja, de 40 a 28 px.
- Corredor y Vidrio: Hoy de 68 a 36 px. La hoja, de 44 a 30 px.
- Interlínea: tamaño + 4 en Puerta y tamaño + 2 en Corredor.

| | Hoy a 320 | Hoy a 440 | Hoja a 320 | Hoja a 440 |
| --- | --- | --- | --- | --- |
| 7.114 | 33,6 px, cabe | 33,6 px, cabe | 36 px, cabe | 36 px, cabe |
| Puerta | 48 → **40 px**, cabe (termina en 279 de una caja de 284) | 48 px, cabe | 40 px, cabe | 40 px, cabe |
| Corredor | 68 → **52 px**, cabe (301 de 304) | 68 px, cabe (402 de 420) | 44 px, cabe | 44 px, cabe |

Con los montos reales de los tres estados, la regla nunca tuvo que achicar nada: `capturas/revision.json`, campo `fit`. Capturas en `capturas/larga-*.png`.

## 6. Revisión automática de las 55 capturas

`armar.js` revisa cada captura:

- Elementos de Hoy o de la hoja que se salen a lo ancho.
- Texto cortado (`scrollWidth` mayor que `clientWidth`).
- Textos encimados: cajas de texto que se cruzan más de 2 px. Lo de un `details` cerrado no cuenta.
- Errores de consola.

**Resultado: 0 en todo** (`capturas/revision.json`). En la primera ronda marcó «Intereses incluidos ✕ Anotar el pago». Era el campo escondido dentro de «Cambiar intereses o fecha», que estaba cerrado. Lo corregí en la medida, no en el diseño.

## 7. Qué moví, oculté o agregué (ninguna frase ni cifra nueva)

**En las tres**
- Oculto `.pila-e`, los dos bordes de la «pila» de tarjetas debajo del próximo pago. Son decoración.
- Oculto `.pila-band`, la franja de arte del bloque. En la 7.114 mide 0 px.
- Oculto `#toast` («Logro nuevo…») **en todas las capturas, también en las de la 7.114**. Sale al azar y tapaba contenido.
- `text-transform: none` o `uppercase` en los rótulos. Las mayúsculas de Corredor y Vidrio son solo CSS; el texto es el mismo.
- La marca «homecoming» pasa a Plus Jakarta (Puerta) o a Bricolage (Corredor y Vidrio), con el mismo texto. La «h» del logo no cambia. En Corredor y Vidrio su barra va en `#B5C6FF`, el color que el logo ya usa de noche, porque sobre índigo la barra índigo desaparece.
- La barra de pestañas pasa a píldora flotante de vidrio, con respaldo opaco y con `prefers-reduced-transparency`.
- El botón de Ajustes queda sin borde.

**Puerta**
- «Hasta tu día de pago» deja de ser cajita y pasa a fila dentro de un bloque blanco (`.pt-lista`).
- «Anotar un pago extra» baja al final, antes de «¿Cómo funciona esta pantalla?».
- Las horas quedan sin caja, a 28 px.
- La cifra principal va a 48 px, no a los 40 de la sección 8. El motivo está en el punto 2.

**Corredor**
- Arriba, sobre el resplandor: «Hola», la fecha y el bloque del próximo pago.
- El rótulo «Tu próximo pago» va debajo del monto, con `order`.
- «Ver los 3 pagos del mes» va bajo el botón. «Anotar un pago extra» va al final.
- «Ya pagué» como recibo:
  - Orden nuevo con `order`: nombre, «Bajó la deuda», «Horas a casa», la línea de explicación, una raya punteada y después «Total pagado» con el campo.
  - Ficha de color de la deuda, de 40 px. El color sale del dato que la app ya tiene (`ringColor`).
- **Arte:** el perro de la casa de la bienvenida (`stk/barrio-perro-dia.png` y `-noche.png`, ya existen en la app) echado sobre el consejo, abajo. No es arte nuevo. Lo sirvo por URL. En la app tendría que ir embebido.

**Vidrio**
- Lo mismo que Corredor, más la fila de accesos con dos iconos de línea SVG (calendario y «+»). Esos iconos los dibujé yo con 2 o 3 trazos. Son decorativos y van con `aria-hidden`.
- El perro va arriba, bajo el botón.

**Lo que no pude hacer sin inventar**
- «Antes → después» del saldo: la hoja no muestra el saldo antes ni después, solo «Bajó la deuda».
- Fichas de monto: la hoja no ofrece opciones de monto.
- Barra de avance de las horas (Financial Dashboard): Hoy no trae porcentaje. Dibujarla sería una cifra nueva.
- Botón desactivado pálido: dejé el estilo (`:disabled`), pero en estos estados el botón nunca está desactivado. No hay captura.
- Sticker en el éxito de «Ya pagué»: la hoja no muestra uno. Los stickers de logros traen texto («PRIMER PAGO»…). Ponerlos en Hoy como adorno diría un logro que la persona no ganó, así que no los usé.

## 8. La noche: qué cambié respecto de los tokens de noche de la 7.114

**Puerta**

| Uso | 7.114 noche | Puerta noche |
| --- | --- | --- |
| Fondo | `--ink #202532` | **`#1B1F2A`** (más oscuro, para que el bloque se distinga) |
| Bloque | `--card #272E3D` | igual |
| Bloque principal | no existe (la tarjeta era `--accent-soft #343F60` con borde) | **`#323B52`**, plano, sin borde, entre `--hero #2C354C` y `#343F60` |
| Consejo, bloque teñido | — | **`#2B3346`** |
| Raya entre filas | `--hair #424C60` | **`#363E50`** |
| Borde de campo | `--line #657084` | **`#6E788C`** |
| Texto, secundario, albaricoque, verde, rojo, índigo | `#F6F1E7`, `#CFD2DC`, `#F1B38C`, `#A8D4C8`, `#F47C7C`, `#B5C6FF` | iguales |
| Píldora de pestañas | — | `rgba(39,46,61,.72)` con desenfoque; opaca `#272E3D` |

**Corredor**

| Uso | Corredor noche |
| --- | --- |
| Resplandor (franja) | `#343F60` (`--accent-soft` de noche) con brillo `rgba(181,198,255,.10)`; se funde por `#2C3550` y `#252B3D` |
| Papel (hoja que sube) | `#202532` (`--ink`) |
| Bloque | `#272E3D` (`--card`) |
| Raya | `#3A4356` (nuevo) |
| Píldora | `rgba(32,37,50,.72)`; opaca `#2A3141` (`--ink-2`) |

**Vidrio**, de noche: base `#1A1E29`, masa `#2F3C6E`, vidrio `rgba(39,46,61,.55)` y hoja `rgba(22,26,36,.78)`. Todo nuevo.

## 9. Supuestos y cosas no comprobadas

- **No comprobado en iPhone ni en Safari.** El desenfoque (`backdrop-filter`), los degradados, `:has()` en la hoja de Corredor y las fuentes variables solo los vi en Chromium.
- El estado «sin deudas» sale del camino real:
  - La bienvenida no deja poner 0 en «¿Cuánto debés en total?»; responde «Poné un monto mayor que cero.».
  - Hice la bienvenida completa (500,000 / 50,000 / ₡1,450,000, día 24 / «5 días de 8 horas»), «Entrar», cerré el recorrido con `endTour()` y quité la deuda con «Quitar» (`debtRemove` y el botón de la confirmación).
  - Sin deudas no hay «Ya pagué», así que esa pantalla no existe en ese estado.
- Áreas seguras de 440 × 956: el supuesto de 62/34 está en el punto 4.
- `prefers-reduced-transparency`: lo simulé con CDP (`Emulation.setEmulatedMedia`).
  - Chromium reconoce la consulta (`matches: true`).
  - Las tarjetas de Vidrio quedan opacas (`#FBF8F3`, sin filtro): `capturas/vidrio-hoy-base-440-dia-menos-transparencia.png`.
  - No comprobado en iOS.
- Vidrio: solo 440, ejemplo «base», día y noche, Hoy y «Ya pagué». No hice 320, «tight» ni «sin deudas» (pedido del 11 nov).
- Las capturas usan `serviceWorkers: 'block'` y `deviceScaleFactor: 2`. Las de página entera ponen el alto de la ventana igual al de la página, así la barra de pestañas queda abajo y no a la mitad.


## Ajustes de la supervisión (12 nov, después del informe del agente)

Quien supervisa miró las hojas de comparación una por una y cambió cuatro cosas. Las tablas de arriba son de antes de estos ajustes.

1. «Corredor» y «Vidrio»: la línea de la fecha («Hoy es miércoles 11 de noviembre.») pasó de 28 px a 15 px, en blanco pleno. A 28 px competía con la cifra. «Hola» queda a 28 px.
2. «Corredor»: el perro bajó de 96 a 84 px de ancho para no pisar la tarjeta de arriba.
3. «Puerta»: las esquinas de abajo del bloque tinta pasaron de 6 a 16 px. Con 6 se leía como un error, no como la puerta del logo.
4. «Vidrio»: se quitó el perro del encabezado (flotaba sobre el resplandor) y los dos accesos van centrados.

Después de los ajustes se corrió `armar.js` completo: 55 capturas, 0 problemas (nada fuera de pantalla, nada cortado, nada encimado, sin errores de consola).

Alto de página nuevo (Hoy, ejemplo base, 440, de día): 7.114 = 1.271 px; Puerta = 1.210; Corredor = 1.326 (antes 1.376); Vidrio = 1.357 (antes 1.407).

No comprobado en iPhone ni en Safari.

Contraste de la línea de la fecha después del ajuste (texto de 15 px contra el píxel más claro del fondo a su altura, medido en las capturas; mínimo exigido 4,5:1): Corredor de día 6,89:1; Corredor de noche 8,91:1; Vidrio de día 7,36:1; Vidrio de noche 9,36:1.
