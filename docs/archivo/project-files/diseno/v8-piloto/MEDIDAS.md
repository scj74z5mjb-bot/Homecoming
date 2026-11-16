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

---

# Ronda 2 (12 nov): «Corredor» y «Vidrio» en las cuatro pestañas

Criterio de Wil: «es orden lo que siento que le falta… y demasiada competencia interna». En cada pestaña manda un dato,
que ya existía en la 7.114: **Hoy**, tu próximo pago · **Deudas**, debés en total · **Tu plata**, lo que te queda ·
**Progreso**, horas a casa. Va arriba, a 68 px, en la franja (Corredor) o el resplandor (Vidrio), con su rótulo pequeño.
Todo lo demás baja a filas dentro de bloques planos, sin bordes. Ninguna frase ni cifra cambia.

Sigue la línea de la ronda 1 (con el crema donde estaba). Los arreglos pedidos: sin perro, el monto arriba en «Ya pagué» y la
fecha a 15 px (ajustes de la supervisión, ya integrados en los fuentes). El «sin crema» es un extra aparte
(`corredor-sin-crema.css`, solo Hoy y Deudas, de día, a 440).

Archivos: `ronda2/` (hojas `r2-*.png`, `paginas/` con la página entera de cada pestaña, `capturas/` con las 82 capturas, `datos/`).
Sistema: `SISTEMA.md`. Scripts nuevos: `hojas2.js`, `sistema.js`, `analisis2.js`; `armar.js`, `competencia.js` y `medir-v8.js`
ampliados a las 4 pestañas (las versiones de la ronda 1 quedan en `ronda1/scripts/`).

## R2-1. `medir-v8.js` por pestaña (ejemplo «base», 440 px, de día, página entera)

| Pestaña | Versión | Alto (px) | Palabras | Cajas con borde | Bloques sin borde | Flechas › |
|---|---|---|---|---|---|---|
| Hoy | 7.114 | 1.271 | 99 | 4 | 4 | 6 |
| | Corredor | 1.285 | 99 | 0 | 3 | 6 |
| | Vidrio | 1.332 | 97 | 0 | 3 | 4 |
| Deudas | 7.114 | 2.028 | 192 | 3 | 3 | 8 |
| | Corredor | 1.948 | 192 | 0 | 3 | 8 |
| | Vidrio | 1.976 | 192 | 0 | 3 | 8 |
| Tu plata | 7.114 | 1.807 | 136 | 7 | 7 | 11 |
| | Corredor | 1.748 | 136 | 0 | 4 | 11 |
| | Vidrio | 1.776 | 136 | 0 | 4 | 11 |
| Progreso | 7.114 | 1.686 | 117 | 4 | 5 | 8 |
| | Corredor | 1.714 | 117 | 0 | 3 | 8 |
| | Vidrio | 1.742 | 117 | 0 | 3 | 8 |

«Corredor sin crema» mide igual que «Corredor» (solo cambia el color de la hoja).
«Bloques sin borde» es nuevo en esta ronda: elemento con fondo propio distinto del de su padre, radio ≥ 10 y más de 120 × 60.
Las palabras no cambian (en Vidrio, Hoy cuenta 2 menos porque las flechas de los dos accesos no se ven).

**Montos repetidos (iguales en las tres versiones, porque el contenido no cambia):** Hoy ninguno · Deudas ₡520,000 ×3,
₡84,500 ×3, ₡55,500 ×2, ₡165,000 ×2, ₡215,000 ×2 · Tu plata ₡800,000 ×3, ₡41,292 ×2, ₡28,708 ×2 · Progreso ninguno.
Es lo que más compite en Deudas y en Tu plata y no se puede arreglar solo con presentación: quitar una repetición es
quitar una frase. Queda como pregunta para Wil (abajo).

## R2-2. Competencia interna por pestaña (lo que se ve sin bajar, 440 × 956, «base»)

Mismas definiciones que la sección 2. (e) = tamaño del dato que manda ÷ el siguiente tamaño más grande en pantalla.

| Pestaña | Versión | (a) tamaños | (b) rellenos | (c) negrita o acento | (d) acciones | (e) razón |
|---|---|---|---|---|---|---|
| Hoy | 7.114 | 7 | 4 | 19 | 6 | 0,98 |
| | Corredor día / noche | 7 / 7 | 3 / 5 | 13 / 13 | 5 / 5 | 2,43 |
| | Vidrio día / noche | 7 / 7 | 2 / 6 | 13 / 13 | 6 / 6 | 2,43 |
| Deudas | 7.114 | 6 | 0 | 14 | 5 | 0,98 |
| | Corredor | 7 / 7 | 1 / 3 | 6 / 6 | 5 / 5 | 2,43 |
| | Vidrio | 7 / 7 | 1 / 3 | 5 / 5 | 5 / 5 | 2,43 |
| Tu plata | 7.114 | 6 | 0 | 17 | 5 | 0,98 |
| | Corredor | 7 / 7 | 1 / 4 | 10 / 10 | 5 / 5 | 2,43 |
| | Vidrio | 7 / 7 | 1 / 4 | 10 / 10 | 5 / 5 | 2,43 |
| Progreso | 7.114 | 8 | 1 | 20 | 2 | 0,98 |
| | Corredor | 6 / 6 | 3 / 5 | 12 / 12 | 2 / 2 | 2,43 |
| | Vidrio | 6 / 6 | 3 / 5 | 12 / 12 | 2 / 2 | 2,43 |

Lectura honesta:
- **(e) es el cambio grande.** En la 7.114 el título de la pantalla (34 px, serif) es más grande que el dato (33,6 px) en
  las cuatro pestañas: nada manda. En las dos maquetas el dato es 2,4 veces lo siguiente, en las cuatro.
- **(c) baja entre 30 y 60 %** (Deudas 14 → 6; Tu plata 17 → 10; Progreso 20 → 12; Hoy 19 → 13). Para eso, en esta ronda
  las cifras de las filas bajaron de negrita a peso medio y solo los totales quedaron en negrita; «Tu lista» dejó de poner
  en negrita los nombres que no son la próxima. Lo que queda en negrita son los rótulos (12 px, mayúscula) y el dato.
- **(a) no baja**: 6 a 8 en la 7.114, 6 o 7 en las maquetas. Lo que sí baja es el total del sistema (ver SISTEMA.md: 7
  tamaños en todo, contra 11 de la 7.114 en estas mismas pantallas).
- **(b) no baja de día y sube de noche**: la franja y la barra de pestañas cuentan como relleno (la 7.114 casi no tiene
  rellenos porque sus tarjetas son casi del color del fondo, por eso marca 0). De noche, el criterio de contraste ≥ 1,5:1
  cuenta los bloques #272E3D sobre #202532 (Corredor) o los de vidrio. No es competencia en el sentido de Wil: son las
  superficies que ordenan, no cosas que gritan; pero el número es el número.
- **(d) igual**: no quité acciones (ninguna frase se va).

## R2-3. Contraste por píxel, 4 pestañas y dos hojas, día y noche

Mismo método que la sección 3 (texto transparente, peor píxel de fondo bajo cada línea de texto). Datos:
`ronda2/datos/contraste-r2.txt`. **Todo pasa.** El peor de cada pantalla:

| Pantalla | Corredor día | Corredor noche | Vidrio día | Vidrio noche |
|---|---|---|---|---|
| Hoy | 5,59 (rótulo del dato) | 6,16 | 5,74 | 6,15 |
| Deudas | 5,74 | 6,86 | 5,74 | 6,98 |
| Tu plata | 5,74 | 6,86 | 5,74 | 6,98 |
| Progreso | 5,74 | 6,86 | 5,74 | 6,98 |
| Ya pagué | 6,21 | 7,79 | 6,71 | 7,79 |
| Hoja de una deuda | 6,21 | 8,08 | 4,95 («Cambiar») | 7,90 |

Sin crema: Hoy 5,59; Deudas 5,70. Ficha de «Tu lista» con el número en blanco: 3,91:1 sobre el verde (20 px negrita = texto
grande, mínimo 3).

Se arregló en el camino (primera medición de Vidrio en las otras pestañas): la bruma celeste subía hasta la última línea de
la franja y «Ver deuda por deuda», «Cuánto del camino llevás» y los rótulos quedaban entre 3,03 y 4,24:1. El resplandor
ahora tiene índigo pleno hasta 100 px antes de donde termina la franja en cada pestaña. «Cambiar» en la hoja de una deuda
(4,24:1 sobre el brillo cálido) pasó de #B5C6FF a #CBD6FF.

## R2-4. Vidrio: capas con desenfoque a la vez, y menos transparencia

Se recorrió cada página de pantalla en pantalla (440 × 956, de día) contando los elementos visibles con `backdrop-filter`.

| Pantalla | Máximo a la vez | Cuáles |
|---|---|---|
| Hoy | 2 | bloque de horas y día de pago, barra de pestañas |
| Deudas | 2 | «Tus deudas», barra |
| Tu plata | 3 | por día / día de pago, «Lo básico», barra |
| Progreso | 3 | «Tus intereses», «Tu lista», barra |
| Ya pagué abierta | 3 | bloque de Hoy, barra, la hoja |
| Hoja de una deuda | 2 | «Tus deudas», la hoja |

Antes del arreglo eran 4 en Hoy y 6 con «Ya pagué» abierta (los dos accesos redondos y la sombra también desenfocaban).
Ahora: solo desenfocan los bloques que empiezan a menos de 300 px del final del resplandor (más abajo el fondo es liso y el
desenfoque no se vería); los accesos y la sombra bajo las hojas ya no desenfocan.

`prefers-reduced-transparency: reduce` (simulado con CDP en Chromium): coincide en las 6 pantallas y quedan **0** capas con
desenfoque; todo pasa a su color opaco. Captura: `ronda2/capturas/vidrio-hoy-base-440-dia-menos-transparencia.png` y la de la
hoja de una deuda.

## R2-5. Revisión automática

`armar.js`: 78 capturas en la pasada completa + 40 repetidas después de los arreglos de Vidrio y del chevrón de «Ya pagué».
Resultado de todas: nada fuera de pantalla a lo ancho, nada cortado, nada encimado, 0 errores de consola. Cifras que
encogieron para caber (`data-fit`): a 320 px el dato de Deudas («₡16,220,000») baja de 68 a 52 px y el monto escrito en «Ya pagué» a 60; los demás datos entran a 68.
(`ronda2/datos/revision.json` también guarda las entradas de la ronda 1, porque el script suma.)

## R2-6. Qué moví, oculté o agregué en esta ronda

- **Quité**: el perro (de las dos). No hay personaje esta ronda.
- **Moví a la franja** el bloque del dato de cada pestaña: `#totalCard` (Deudas), `#moneyCard` (Tu plata, sale de `#mnTop`),
  `#jarHero` (Progreso). Sus imágenes (`.fr-art`, `.card-art`) ya estaban ocultas en la 7.114; lo comprobé: no oculté arte.
- **Rehíce sin cajas**: las cajitas gemelas («Por día» / «Hasta tu día de pago», «Apartá al mes») son filas de tabla; los
  botones de un bloque («Cambiar mi pago», «¿Y si…?», «Revisar mi plan paso a paso», «Agregué», «Usé») son filas de acción
  en índigo con flecha; «+ Agregar…» es una fila; la lista de «Cuánto va a cada deuda» ya no tiene caja.
- **Agregué (decorativo, `aria-hidden`)**: la barrita de color de cada deuda en «Cuánto va a cada deuda» (con `ringColor`,
  el mismo color de la 7.114). El punto de color de «Tus deudas» pasó a barrita (es el mismo elemento). La flecha de las filas
  de acción es CSS (`content:"›"/""`, fuera del nombre accesible: en Chromium el lector lee «¿Y si…?» exacto; no comprobado
  en Safari).
- **Hoja de una deuda**: el historial (cifra, segmentos, filas) va envuelto en un bloque (`.cr-bloque`); «Sus datos» en otro.
- **«Ya pagué»**: vuelve el orden de la 7.114: primero el monto (68 px, encoge hasta 36 si no cabe), después el recibo con
  la raya punteada arriba.
- **Mayúsculas**: los rótulos («TUS DEUDAS», «HORAS A CASA») son el mismo texto con `text-transform`.

## R2-7. Preguntas para Wil que salieron de medir

1. Las repeticiones de Deudas (₡520,000 tres veces, ₡84,500 tres veces) y de Tu plata (₡800,000 tres veces) son la
   competencia que queda. Quitarlas cambia frases: decide Wil.
2. En Tu plata, el título de la pantalla dice «Lo que te queda este mes.» y el rótulo del dato dice «Lo que te queda»: se
   repite a 40 px de distancia. Igual: es texto.

No comprobado en iPhone ni en Safari. Las áreas seguras no se emularon en esta ronda.

## R2-8. Ajustes de la supervisión en la ronda 2 (12 nov, después del informe del agente)

Hechos por la supervisión al mirar las 18 hojas. No tienen otra revisión independiente.

1. **Texto de la página debajo de la barra de pestañas.** En todas las pestañas, de día, de noche y a 320, se leían pedazos de texto debajo y a los lados de la píldora («al mes, a tus deudas», «₡520,000», «cada colón.»). Arreglo en `fuente/corredor.fuente.css`: `.app::after` fijo abajo, 128 px de alto, que desvanece la página hacia el color de la hoja (`--cr-pie`; «Vidrio» lo cambia a `--vd-base`). Solo cuando la app muestra las pestañas (`body:not(.scr-full):not(.onb-mode):not(.set-mode)`). Va por debajo de la píldora (`z-index:9`; la píldora es 10).
2. **Texto de la página a través de las hojas oscuras de «Vidrio».** Con la hoja al 74 % (día) y 78 % (noche), en la captura de pantalla entera se leía «₡520,000» (hoja de una deuda) y «cada colón» («Ya pagué») en la zona de las pestañas. En una captura con `clip`, Chromium no aplicó el desenfoque de la hoja y se leía toda la página de atrás. Quitar el desenfoque de las pestañas con `:has(#sheet.open)` no lo arregló. Arreglo en `vidrio.css`: `--vd-sheet` al 96 % en los dos temas. Consecuencia: la hoja de «Vidrio» ya no es translúcida de verdad; su carácter queda en los dos resplandores de adentro.
3. **Lo que no volví a medir.** El contraste por píxel (R2-3) es de antes de estos dos ajustes. El ajuste 2 oscurece y empareja el fondo de la hoja, así que el texto claro no pierde contraste. El ajuste 1 no cambia colores de texto; el texto que queda bajo el desvanecido se atenúa a propósito, igual que el contenido que sale por abajo.
4. **Herramienta nueva:** `armar-corredor-css.js` arma solo `corredor.css` desde `fuente/` (`--probar` dice si ya está igual). `construir.js` sigue sin usarse. Copias de antes de los ajustes: `ronda2/datos/*.antes-supervision.css`.

---

# Ronda 3 (12 nov): «Vidrio completo»

Wil eligió «Vidrio». Tres cambios: las tarjetas al nivel de «Corredor», la hoja oscura de pantalla completa sin división
arriba, y «Vidrio sin crema» como extra. Los dos ajustes de R2-8 (desvanecido bajo la píldora y hoja al 96 %) se quedan.
Archivos: `vidrio.css` (cambiado), `vidrio-accesos.css` (nuevo, solo para comparar), `vidrio-sin-crema.css` (nuevo),
`ronda3/` (13 hojas `r3-*.png`, `capturas/` con 56 capturas, `datos/`). Copia de lo de antes: `ronda2/css/`.
Scripts nuevos: `armar3.js`, `hojas3.js`, `nivel.js`, `analisis3.js`, `costura.py`. `corredor.css` no cambió (`armar-corredor-css.js --probar`: igual).

## R3-1. Nivel de las tarjetas (`nivel.js`)

Borde de arriba del primer bloque (primera tarjeta con fondo propio dentro de la hoja), en px desde arriba de la página,
ejemplo «base», de día. Meta: Vidrio a no más de 2 px de Corredor.

| Ancho | Pestaña | Corredor | Vidrio ronda 3 | Diferencia | Vidrio ronda 2 | Vidrio con accesos redondos |
|---|---|---|---|---|---|---|
| 440 | Hoy | 548 | 548 | 0 | 648 | 620 |
| 440 | Deudas | 444 | 444 | 0 | 472 | — |
| 440 | Tu plata | 364 | 364 | 0 | 392 | — |
| 440 | Progreso | 420 | 420 | 0 | 448 | — |
| 320 | Hoy | 526 | 526 | 0 | 630 | 598 |
| 320 | Deudas | 426 | 426 | 0 | 458 | — |
| 320 | Tu plata | 342 | 342 | 0 | 374 | — |
| 320 | Progreso | 416 | 416 | 0 | 448 | — |

Cómo: Vidrio usa ahora la misma franja (92 px bajo el dato, antes 120) y la misma hoja montada (−24 / 24, antes −12 / 12)
que Corredor, y Hoy usa el arreglo de Corredor («Ver los 3 pagos del mes ›» en la franja, «Anotar un pago extra» como fila
abajo). El resplandor: índigo pleno hasta 80 px antes del final de la franja y se funde hasta 90 px después, es decir, detrás
de la parte de arriba del primer bloque (antes −100 / +20). Con los accesos redondos (`vidrio-accesos.css`), Hoy queda 72 px
más abajo que Corredor a 440 y a 320: no cumple la meta; por eso es la variante, no la principal (hoja `r3-7`).

## R3-2. Competencia (a)–(e) de Vidrio, sin bajar, 440 × 956

| Pestaña | (a) | (b) | (c) | (d) | (e) | Ronda 2, para comparar |
|---|---|---|---|---|---|---|
| Hoy, día / noche | 7 / 7 | 2 / 4 | 13 / 13 | 5 / 5 | 2,43 | a 7, b 2 / 6, c 13, d 6, e 2,43 |
| Deudas | 7 / 7 | 1 / 3 | 6 / 6 | 5 / 5 | 2,43 | c 5 |
| Tu plata | 7 / 7 | 1 / 4 | 10 / 10 | 5 / 5 | 2,43 | igual |
| Progreso | 6 / 6 | 3 / 5 | 12 / 12 | 2 / 2 | 2,43 | igual |

No empeoró. Hoy baja una acción (d 6 → 5) y de noche un relleno (6 → 4) al quitar los accesos redondos. Deudas sube un
punto en (c) (5 → 6): lo más probable es que, al subir las tarjetas 28 px, entre en pantalla un texto más en negrita o
en índigo del primer bloque (no lo aislé).

## R3-3. Contraste por píxel (lo que cambió)

Método de siempre. Datos: `ronda3/datos/contraste-r3.txt`. **Todo pasa.** El peor de cada pantalla:

| Pantalla | Vidrio día | Vidrio noche | Vidrio sin crema (día) |
|---|---|---|---|
| Hoy | 4,85 («Tu deuda, en horas de trabajo» sobre el bloque) | 6,15 | 4,90 |
| Deudas | 4,87 | 6,98 | 4,90 |
| Tu plata | 4,86 | 6,98 | 4,90 |
| Progreso | 4,90 | 6,98 | 4,90 |
| Ya pagué | 7,79 | 7,79 | 7,79 |
| Hoja de una deuda (barra incluida) | 5,12 | 7,90 | 5,12 |

El texto de la franja con el resplandor nuevo: 5,74:1 de día y 6,98:1 de noche como peor caso (los rótulos del dato), igual
que en la ronda 2. Lo que bajó es el rótulo gris de los bloques (5,7 → 4,85): ahora el primer bloque está encima de la
fundida índigo y su vidrio se tiñe de celeste. Pasa, pero con poco margen; si se quiere más, el rótulo en los bloques de
vidrio puede ir en tinta (#252B3A) en vez de gris.

## R3-4. La barra de arriba de la hoja de pantalla completa

Antes: la barra «‹ Atrás · Tarjeta» tenía fondo opaco propio (#2A3040 de día, #1E2330 de noche) y la hoja, una línea clara
de 1 px en el borde de arriba. Ahora la hoja de pantalla completa y su barra llevan el mismo fondo opaco (el color de la hoja
al 96 % ya mezclado con el índigo que tiene detrás) y el mismo brillo cálido con la misma geometría; el borde de abajo de la
barra se desvanece en 14 px. Un desenfoque en la barra no sirvió (Chromium no desenfoca el contenido de la propia hoja que
pasa por debajo: se leía «Día que toca pagar» a través del título).

Prueba de costura (`costura.py`): con el texto transparente, en la orilla izquierda (x de 2 a 16 px, donde no hay bloques),
el salto de color más grande entre dos filas vecinas en los primeros 140 px. Más de 6 = división.

| Pantalla | Quieta | Bajada 300 px |
|---|---|---|
| Hoja de una deuda, día | 3 | 3 |
| Hoja de una deuda, noche | 2 | 2 |
| Ya pagué, día / noche | 0 / 0 | 39 / 13 (a 14 px: es el borde de arriba de la hoja, que solo baja 117 px; no hay barra) |
| Hoy, Deudas, Tu plata, Progreso, de noche | 0 | de 0 a 4 |

Las hojas bajadas se probaron en una pantalla de 440 × 600 (a 440 × 956 la hoja de una deuda cabe entera y no baja). La
barra de arriba de las pestañas no es pegajosa (se va con la página), así que de noche no hay nada que dividir arriba.
Capturas: `ronda3/capturas/*-bajada300.png` y la hoja `r3-10`, `r3-11`.

## R3-5. Capas con desenfoque a la vez (Vidrio, recorriendo cada página) y menos transparencia

| Pantalla | Máximo, día y noche |
|---|---|
| Hoy | 2 |
| Deudas | 2 |
| Tu plata | 3 |
| Progreso | 2 |
| Ya pagué abierta | 3 |
| Hoja de una deuda | 1 (la hoja de pantalla completa ya no desenfoca: es opaca) |

Para no pasar de 3 con «Ya pagué» abierta (daba 4 al subir las tarjetas), solo desenfocan los bloques que empiezan a menos
de 200 px del final del resplandor (antes 300). Con `prefers-reduced-transparency` (simulado en Chromium): coincide en las
12 pantallas y quedan 0 capas.

## R3-6. Alto de página y revisión automática

Alto (440, «base», de día), Vidrio ronda 3: Hoy 1.285 · Deudas 1.948 · Tu plata 1.748 · Progreso 1.714 px; igual que
Corredor (ronda 2 de Vidrio: 1.332 · 1.976 · 1.776 · 1.742). Palabras: Hoy vuelve a 99 (las mismas de Corredor).
Sistema (`sistema.js`): siguen 7 tamaños, 3 radios, 4 pesos, día y noche.

`armar3.js`: 56 capturas, nada fuera, nada cortado, nada encimado, 0 errores de consola. La revisión ahora no cuenta como
encimado el texto que pasa por debajo de la barra opaca de una hoja (antes marcaba «‹ Atrás ✕ Día que toca pagar» al bajar).

## R3-7. Vidrio sin crema

`vidrio-sin-crema.css`, solo de día: base #FBFAF8, bloques sin desenfoque #FFFFFF, desvanecido bajo la píldora y píldora
sobre esa base. Los resplandores cálidos se quedaron: sobre el casi blanco no se ven sucios (hojas `r3-1` a `r3-4`). El
cambio casi no se nota, porque el resplandor cubre casi toda la pantalla de arriba y los bloques de vidrio son los mismos;
solo cambia el final de la página.

No comprobado en iPhone ni en Safari. El fondo que se mueve no está (lo hace la supervisión aparte).

# Ronda 4 · accesos redondos en Deudas, Tu plata y Progreso

Solo sobre «Vidrio con crema»: `vidrio.css` + `vidrio-accesos.css` + `vidrio-accesos-pestanas.css`, con
`accesos-pestanas.js` después de `corredor.js`. «Sin accesos» = Vidrio con crema con accesos solo en Hoy (ronda 3).
La versión principal no cambia (`armar-corredor-css.js --probar`: igual).

## R4-1. Qué se movió y qué pasó con el «+» y los valores

| Pestaña | Accesos (botón que ya existía, movido) | De dónde salió |
|---|---|---|
| Deudas | «Ver deuda por deuda» · «+ Agregar una deuda» | la franja, bajo «En 3 deudas.» · el pie del bloque «Tus deudas» |
| Tu plata | «Anotar a mano» · «+ Agregar un gasto del año» | la fila del final (queda «Presupuesto por grupo» sola) · el pie de «Gastos del año» |
| Progreso | «Tus logros» (8 de 26) · «Historial de pagos» (5) | las dos filas del final (sus contenedores vacíos se quitan) |

- El «+»: sigue en el botón. Su texto suelto pasa sin cambios a un `span` y el CSS lo deja en tamaño 0 (`::first-letter`);
  la sangría compensa el espacio que sigue. Nombre accesible igual: `button "+ Agregar una deuda"` y
  `button "+ Agregar un gasto del año"`, con y sin accesos. Centrado: la etiqueta queda a 2 px del centro del botón.
- Los valores: «8 de 26» y «5» quedan en el botón, debajo de la etiqueta, a 13 px en gris, igual que la línea chica de
  Hoy. Nombre accesible igual: `button "Tus logros 8 de 26"`, `button "Historial de pagos 5"`.
- La flecha «›» se esconde, como en Hoy (es `aria-hidden`).
- Clic (`prueba4.js`): los 6 accesos abren lo mismo que abrían en su fila (la misma hoja con el mismo texto), y hay 1
  solo botón de cada uno. 0 errores de consola.
- Sin deudas (`vac4.js`): en Deudas, Tu plata y Progreso falta uno de los dos botones, así que no se arma la fila y
  la pantalla queda igual que sin accesos. En «tight» la fila sale en las tres.

## R4-2. Nivel del primer bloque (borde de arriba, px desde arriba de la página, «base», de día)

| Ancho | Pestaña | Sin accesos | Con accesos | Diferencia | Primer bloque |
|---|---|---|---|---|---|
| 440 | Hoy | 620 | 620 | 0 | cajitas |
| 440 | Deudas | 444 | 516 | +72 | Tus deudas |
| 440 | Tu plata | 364 | 498 | +134 | Por día |
| 440 | Progreso | 420 | 548 | +128 | Tus intereses |
| 320 | Hoy | 598 | 598 | 0 | cajitas |
| 320 | Deudas | 426 | 498 | +72 | Tus deudas |
| 320 | Tu plata | 342 | 476 | +134 | Por día |
| 320 | Progreso | 416 | 544 | +128 | Tus intereses |

En Deudas la franja se acorta 56 px porque «Ver deuda por deuda» sale de ella; por eso baja menos. A 320 × 568, con
accesos, en las tres pestañas no se ve ningún bloque sin bajar: la fila de accesos ocupa el sitio del primero.

## R4-3. Competencia interna sin bajar (440 × 956, «base»)

(a) tamaños de letra, (b) rellenos, (c) negritas o acento, (d) acciones, (e) cifra y razón con la siguiente.

| Pestaña | Tema | (a) sin → con | (b) | (c) | (d) | (e) |
|---|---|---|---|---|---|---|
| Deudas | día | 7 → 7 | 1 → 1 | 6 → 6 | 5 → 5 | 68 / 28 = 2,43, igual |
| Deudas | noche | 7 → 7 | 3 → 5 | 6 → 6 | 5 → 5 | igual |
| Tu plata | día | 7 → 6 | 1 → 1 | 10 → 12 | 5 → 5 | igual |
| Tu plata | noche | 7 → 6 | 4 → 6 | 10 → 12 | 5 → 5 | igual |
| Progreso | día | 6 → 7 | 3 → 2 | 12 → 12 | 2 → 4 | igual |
| Progreso | noche | 6 → 7 | 5 → 6 | 12 → 12 | 2 → 4 | igual |

- (b) de noche sube porque los dos círculos de los iconos son de color sólido sobre el fondo oscuro (de día casi no
  contrastan con el resplandor y no cuentan).
- (c) las dos etiquetas en negrita entran; salen las que quedaron más abajo («TU PLAN», «en 4 meses», «2»).
- (d) en Deudas y Tu plata el número no sube: las dos acciones nuevas reemplazan a dos filas que bajaron («Lo básico», «Tus
  deudas»). En Progreso sube de 2 a 4.
- Hoy no cambia (mismos números que la ronda 3).

## R4-4. Contraste de las etiquetas de los accesos sobre el resplandor (peor píxel)

| | Etiquetas (15 px, peso 600) | Valores (13 px, gris) |
|---|---|---|
| Día | 8,28:1 peor («+ Agregar una deuda», «+ Agregar un gasto del año», «Historial de pagos» sobre #D0C3C6) | «5» 5,04:1 sobre #E8D8CE · «8 de 26» 5,39:1 |
| Noche | 9,18:1 peor («+ Agregar un gasto del año» sobre #3F3F4E) | «5» 6,95:1 · «8 de 26» 7,18:1 |

Todo pasa 4,5:1. `contraste.py tmp4`: 0 «NO PASA» en las 8 pantallas.

## R4-5. Capas con desenfoque a la vez y revisión automática

- Capas (`analisis4.js`, de pantalla en pantalla): máximo 2 en las 4 pestañas, de día y de noche (tope 3). Con
  `prefers-reduced-transparency`: 0. Los círculos no desenfocan (son color sólido desde la ronda 3).
- `armar4.js`: 38 capturas. Nada fuera, nada cortado, 0 errores de consola. Un encimado: Tu plata, «tight», 320 px,
  «₡43,000 ✕ Podés bajar el ahorro o l…». Sale igual sin accesos: viene de Vidrio, no de los accesos (el aviso de la
  franja queda en tinta oscura sobre índigo y toca la cifra). Se deja anotado; no se arregló esta ronda.
- Lo mismo con la franja de Tu plata vacía («Anotá lo básico para ver cuánto te queda.» en tinta oscura sobre índigo),
  igual con y sin accesos.

## R4-6. Etiquetas que se parten en dos líneas

| | 440 | 320 |
|---|---|---|
| «Ver deuda por deuda» | 2 líneas | 2 líneas |
| «Agregar una deuda» | 1 | 1 |
| «Anotar a mano» | 1 | 1 |
| «Agregar un gasto del año» | 2 líneas | 2 líneas |
| «Tus logros», «Historial de pagos» | 1 | 1 |

Se parten igual a 440 que a 320: la fila mide 300 px como máximo (lo mismo que en Hoy, donde también se parten «Ver los 3
pagos del mes» y «Anotar un pago extra»).

No comprobado en iPhone ni en Safari (`::first-letter` con tamaño 0 incluido).

# Ronda 5 · espacios

Versión principal: Hoy = `vidrio.css` + `vidrio-accesos.css`; Deudas, Tu plata y Progreso = `vidrio.css`. «Después» suma
`vidrio-espacios.css` al final. No se tocó `vidrio.css` ni `vidrio-accesos.css`; `armar-corredor-css.js --probar`: igual.
`vidrio-accesos-pestanas.css` y `accesos-pestanas.js` quedan archivados (no se usan).

## R5-1. La regla

Una sola regla de ritmo, con la escala de SISTEMA.md (4 · 8 · 12 · 16 · 20 · 24 · 32):

- Lo último de la franja → lo primero de la hoja = **32**. En Hoy es «Ya pagué» → círculos; en las otras, → primer bloque.
- Círculo → etiqueta = 8, y etiquetas → primer bloque = 24 (ya eran así).

Elegí 32 también en Deudas, Tu plata y Progreso, y no 40–48. Hay dos razones:
- 40 y 48 no están en la escala.
- Con 32 en las cuatro pestañas el ritmo es uno solo. Con 40–48, el primer bloque de las otras pestañas quedaría más lejos
  que los círculos de Hoy, sin motivo.

Cómo se logra:
- La franja guarda 32 abajo (antes 92), y 36 bajo 360 px, porque ahí la hoja tiene 20 arriba y no 24.
- El desvanecido índigo → crema ya no se cuenta desde el final de la franja sino desde la última línea blanca: índigo pleno
  hasta 8 px debajo de ella, crema a 96 px.
- El paso queda detrás de los círculos (Hoy) o del primer bloque de vidrio, que lo difuminan. No se ve un corte.

Dos arreglos aparte del ritmo, que pedía la prueba (d):
- En Tu plata «tight» y vacía, la frase de ayuda de la franja estaba dentro de `.fr-body` y no le llegaba la regla de la
  franja. Salía en tinta oscura sobre índigo, arriba de la cifra y tocándola. Ahora va en blanco, después del rótulo, como
  la línea de abajo del dato en las otras pestañas.
- En Tu plata vacía, «Anotar lo básico» pasa abajo de esa frase, a 16.
- Ninguna frase ni cifra cambia. En «Corredor» las dos cosas siguen igual que antes.

## R5-2. Distancias verticales (px), «base», día y noche iguales

| Medida | 440 antes → después | 320 antes → después |
|---|---|---|
| Hoy: última línea de la franja → «Ya pagué» | 25 → 25 | 25 → 25 |
| Hoy: «Ya pagué» → círculos | 92 → 32 | 88 → 32 |
| Hoy: círculo → etiqueta | 8 → 8 | 8 → 8 |
| Hoy: etiquetas → primer bloque | 25 → 25 | 25 → 25 |
| Deudas: franja → primer bloque | 92 → 32 | 88 → 32 |
| Tu plata: franja → primer bloque | 92 → 32 | 88 → 32 |
| Progreso: franja → primer bloque | 92 → 32 | 88 → 32 |
| Hoy sin deudas: franja → primer bloque | 124 → 32 | 102 → 32 |

- Los 25 son 24 de margen más 1 px del renglón.
- En «tight» las distancias son las mismas; solo la etiqueta «Ver los 3 pagos del mes» ocupa 3 líneas en vez de 2.

**Cuánto sube el primer bloque:**

| | Hoy | Deudas | Tu plata | Progreso |
|---|---|---|---|---|
| 440 | 620 → 560 | 444 → 384 | 364 → 304 | 420 → 360 |
| 320 | 598 → 542 | 426 → 370 | 342 → 286 | 416 → 360 |

- Sube 60 px a 440 y 56 a 320 en las cuatro pestañas.
- Hoy sin deudas sube 92 a 440 y 70 a 320.

## R5-3. Pruebas

Las pruebas (a) y (c) se vieron fallar con `falla5.css` (desvanecido de −60 a 240 px):
- El primer bloque bajó a 4,12:1.
- El texto de la franja de Tu plata bajó a 4,48:1.

| Prueba | Antes | Después | |
|---|---|---|---|
| (a) texto de la franja, peor píxel | 5,74 día · 6,98 noche | 5,74 día · 6,98 noche | pasa; la última línea blanca sigue sobre índigo pleno |
| (b) etiquetas de los accesos | 7,83 día · 9,29 noche (peor de 440 y 320) | 9,61 día · 8,97 noche (peor de 440 y 320) | pasa |
| (c) rótulo gris del primer bloque, de día | 4,77–4,90 | Deudas, Tu plata y Progreso 4,64–4,69 · Hoy 6,18 | pasa, con poco margen (ver abajo) |
| (d) 320: base, tight y vacío, 4 pestañas | 1 encimado (Tu plata tight) | nada encimado, cortado ni fuera; 0 errores | pasa |
| (e) capas con desenfoque con «Ya pagué» abierta | 3 a 440 · 2 a 320 | 3 a 440 · 3 a 320 | pasa (tope 3) |
| (f) noche, hoja de pantalla completa, arriba | salto 2 | salto 2, quieta y bajada 300 | sin división (umbral 6) |

**Sobre (c):**
- Pasa, pero el margen bajó de unos 0,35 a 0,14. El bloque sube 60 px sobre un fondo más índigo.
- Si se quiere más margen, hay tres caminos:
  1. Bajar `--vd-fade-fin` de 96 a 80. El fondo bajo el bloque queda más crema, a cambio de un paso un poco más corto.
  2. Que el primer bloque de las pestañas sin «Ya pagué» no sea de vidrio.
  3. Oscurecer un poco la tinta suave solo en el primer bloque de vidrio. Esto cambia un token, así que lo decide Wil.

No comprobado en iPhone ni en Safari.

# Ronda 6 · ayuda arriba

«¿Cómo funciona esta pantalla?» pasa de la fila del final de cada pestaña a un «?» en la barra de arriba, a la izquierda
del engranaje. Base: «Vidrio con crema» con `vidrio-espacios.css` (la versión «después» de la ronda 5). Archivos nuevos:
- `vidrio-ayuda.css`, que va al final.
- `ayuda.js`, que corre después de `corredor.js`.

Es una maqueta para que Wil decida; no es un sí final.

## R6-1. Qué hace

- `ayuda.js` mueve el botón que ya existe (`button.door.how[data-action=tour][data-tt]`) a la barra, delante del
  engranaje, y le pone un icono de trazo.
  - El icono es un «?» dentro de un círculo: 22 px, trazo 1,7, `currentColor`, el mismo color que el engranaje.
  - No crea otro botón ni cambia el texto.
- Cada vez que la app vuelve a dibujar la pestaña, el botón nuevo reemplaza al de la barra.
- Fuera de una pestaña (bienvenida, Armá tu plan, Ajustes), el «?» se quita.
- El texto queda en el botón, fuera de la vista (técnica de solo lector de pantalla), como nombre accesible. La flecha «›» se esconde.
- Sin la fila, el último bloque de Hoy y de Deudas traía 16 px de margen abajo: se quitó. Las cuatro pestañas terminan
  igual, con los 120 de la hoja para la píldora.
- La fila de Ajustes que vuelve a mostrar el recorrido (sin `data-tt`) no se toca.

## R6-2. Pruebas

Las pruebas (a) y (c) se vieron fallar con `falla6.js`:
- El «?» de Hoy apuntando a «debts» abrió el recorrido de Deudas.
- Achicado a 36 px y montado sobre el engranaje: 36 × 36, separación −4.

| Prueba | Resultado |
|---|---|
| (a) clic en el «?» abre el mismo recorrido que la fila | Pasa en las 4 pestañas, de día y de noche: mismo `data-tt`, misma pestaña, mismo paso 1 y mismo número de pasos (Hoy 4, Deudas 3, Tu plata 2, Progreso 5). 1 solo botón de ayuda por pestaña (0 en la página). 0 errores de consola. |
| (b) nombre accesible | Igual: `button "¿Cómo funciona esta pantalla?"` antes y después, en las 4 pestañas. |
| (c) zonas de toque | «?» 44 × 44 y engranaje 44 × 44, a 440 y a 320; separación 8 (≥ 0). El logo no se corta: a 320 le quedan 34,9 px hasta el «?» (a 440, 146,9). |
| (d) contraste del icono contra la franja, peor píxel | 7,36:1 de día (#FFFFFF sobre #304DB5) y 9,36:1 de noche (#F6F1E7 sobre #2F3C6E). Igual que el engranaje. |
| (e) alto de página (440, «base», de día) | Hoy 1.244 → 1.176 (−68) · Deudas 1.888 → 1.820 (−68) · Tu plata 1.688 → 1.635 (−53) · Progreso 1.654 → 1.601 (−53). Al final quedan 120 px en las 4 pestañas (antes también 120 debajo de la fila). No hay raya suelta: en Tu plata y Progreso la raya de arriba era de la fila y se fue con ella. |
| (f) hojas, Ajustes, bienvenida y Armá tu plan | No aparece. Detalle abajo. |
| (g) durante el recorrido | El «?» nunca cae en la ventana que ilumina ni bajo la tarjeta del consejo, en ningún paso de las 4 pestañas, a 440 y a 320. Cuando está en pantalla, queda bajo el velo oscuro, como el engranaje. Ningún paso ilumina la barra de arriba. Al terminar queda 1 solo «?». 0 errores. |

**Detalle de (f):**
- Hojas («Ya pagué» y la de una deuda): el «?» se esconde y el engranaje queda donde estaba. Con la hoja que sube de abajo, la barra queda bajo la sombra.
- Ajustes: no hay «?» ni engranaje; queda el logo. Al volver a la pestaña, vuelve el «?».
- Bienvenida: no hay «?»; siguen el sol del tema y la píldora del idioma, como en la 7.114.
- Armá tu plan: no hay «?»; queda el sol del tema. Al salir, vuelve el «?».

**Capturas** (`ronda6/capturas/`, pantalla completa, 2x):
- `antes-…` = ronda 5 «después».
- `despues-…` con el «?».
- Hoy y Deudas a 440 de día, Hoy a 440 de noche, Hoy a 320 de día.
- `antes/despues-hoy-440-dia-final.png`: el final de Hoy, bajada hasta abajo.

No comprobado en iPhone ni en Safari (`:has()` para esconderlo con una hoja abierta incluido; Safari lo tiene desde la 15.4).
No comprobado con VoiceOver: el nombre accesible se midió con el árbol de accesibilidad de Chromium.

# Ronda 7 · hojas de detalle

Base: `vidrio.css` + `vidrio-espacios.css`. «Después» suma `vidrio-hojas.css` y `hojas-detalle.js`. Este último solo agrupa
en un bloque «Sus datos · Cambiar» y las filas del gasto. Sin `vidrio-ayuda.css`, hasta que Wil vote.

Antes y después, ejemplo «base»:
- «antes» = 7.114 sin CSS de la v8.
- «base» = la base de arriba tal como sale hoy.
- «después» = con esta ronda.

## R7-0. Qué hojas hay

- **La hoja de un gasto del año** («Marchamo»: Tu plata → «Ver los 3 gastos del año» → Marchamo). Hecha.
- **«Lo que debés, deuda por deuda»** (Deudas → «Ver deuda por deuda», o Hoy → «Tu deuda, en horas de trabajo»). Hecha.
- **«Hasta que te paguen» (el recibo): no existe como hoja en la 7.114.**
  - «Hasta tu día de pago» en Hoy lleva a la pestaña Tu plata (spec 6l T6), y el recibo ahora es el bloque «Tu mes» de
    esa pestaña.
  - No armé nada en su lugar.
- **Otras hojas de solo leer** que vi en el código y no armé (las de la lista sin abrir las anoto como probables):
  - «Gastos del año» (la lista, `shYrList`, pantalla completa).
  - «Los 3 pagos del mes» (`shMonth`).
  - «Por día» (`shPerDay`).
  - «Tus intereses» (`shInt`).
  - «Historial de pagos» (`shPays`).
  - «Tus cuotas» (`shCuotas`).
  - El historial del ahorro (`shFundLog`).
  - «¿Qué es?» de bola de nieve y avalancha (`shWhy`, `shWay`).

## R7-1. Qué cambió

**Gasto del año:**
- «GASTO DEL AÑO» pasa a rótulo (12, mayúscula de CSS; el texto es el mismo).
- «Marchamo» es el título (28).
- «Se paga en diciembre…» va a 15, en tinta suave.
- «Sus datos · Cambiar» y las 4 filas van en un bloque de vidrio (radio 24), como «Sus datos» de una deuda.
- **El monto manda**: «₡210,000» a 28/700 con «Monto» debajo. Es la misma fila, en el mismo orden del DOM; solo se dio
  vuelta con CSS.
- «Si empezás hoy de cero…» a 15, debajo del bloque.
- Un solo botón albaricoque: «Ya lo pagué».
- **El dibujo (el recibo) vuelve.** `corredor.css` lo escondía en todas las hojas. Queda arriba a la derecha, al lado
  del título, como en la 7.114 (96 × 72), encima del bloque. No compite con el monto: va al lado del título, no del dato.

**Lo que debés, deuda por deuda:**
- **El total manda, adentro del anillo**: «₡16,220,000» pasa de 14 a 28 (17 a 320, donde el hueco mide 130 px).
- «Debés en total · 1,935 h de trabajo» a 13 en tinta suave.
- Los % de afuera a 13/600.
- «Carro es más de la mitad…» a 17.
- Las 3 filas van en un bloque (radio 24), con el punto de color de cada deuda.
- «Tocá una deuda…» a 13.
- Hoja oscura de Vidrio, pantalla completa, sin división arriba (la de la ronda 3).
- **El tendedero no se ve, y tampoco en la 7.114.** La app lo esconde en todas las hojas de pantalla completa desde la
  v7.86, por decisión de Wilmer («A: quitar el dibujo», 1 nov). La v8 no lo quita; sigue igual.

**Por qué hay una sola versión de cada hoja:**
- En el gasto, el dato que manda podría ser el monto o «Apartá al mes». Elegí el monto: la hoja es de ese gasto. La
  otra opción queda para Wil.
- En el anillo, la opción «total arriba y anillo más chico» pide sacar el total del dibujo (es texto de SVG que cambia
  cuando tocás un color). Eso es escribir una copia del texto en otro lado: no lo hice. Queda para Wil.

## R7-2. Competencia (440 × 956, de día; de noche da igual salvo donde se dice)

| Hoja | (a) tamaños | (b) rellenos | (c) negrita o color | (d) acciones | (e) cifra ÷ siguiente |
|---|---|---|---|---|---|
| Gasto · 7.114 | 4 | 3 | 9 | 2 | 22 («Marchamo») ÷ 17 = 1,29; el monto iba a 17 como las otras filas |
| Gasto · base | 5 | 1 | 4 | 2 | 28 (título) ÷ 17; el monto a 17 |
| Gasto · después | 4 | 3 | 5 | 2 | monto 28 ÷ 17 = 1,65 (igual que el título, que es 28/400) |
| Total · 7.114 | 2 | 0 (1 de noche) | 11 | 7 | total 14 ÷ título 17 = 0,82: el total era más chico que el título |
| Total · base | 4 | 1 | 11 | 7 | total 14 ÷ 17 = 0,82 |
| Total · después | 4 | 2 | 5 | 7 | total 28 ÷ 17 = 1,65 |

- (d) del total cuenta los 3 aros que se tocan.
- 320 da los mismos números, salvo el total: 17 ÷ 17.

**Montos repetidos dentro de la misma hoja:** 0 en las dos, antes y después.

Lo que sí se repite, para que lo vea Wil:
- En el total, cada % sale dos veces: «57%» al lado del anillo y «57% de lo que debés…» en la fila.
- En el gasto conviven dos montos «al mes» distintos: «Apartá al mes ₡17,500» y «₡105,000 al mes durante 2 meses».

## R7-3. Pruebas (440 × 956 y 320 × 568, de día y de noche)

| Prueba | Resultado |
|---|---|
| Contraste de todo el texto, peor píxel (incluye los % y el centro del anillo) | Pasa en todas. Lo más bajo: gasto «Cambiar» 5,17:1 (320, bajada) y total «›» 6,19:1 (320, bajada); el texto de las filas, 6,56:1 o más. |
| Nada encimado, cortado ni fuera | 0 en las 6 capturas y en las 2 bajadas. |
| Capas de desenfoque | 1 (la hoja). Tope 3. |
| Cerrar y volver (clic real) | Igual que la 7.114. Total → tocar «Carro» abre su hoja → «‹ Atrás» vuelve a «Lo que debés…» → «‹ Atrás» cierra. Gasto → tocar fuera vuelve a «Gastos del año» → abrir Marchamo → atrás del navegador vuelve a la lista → «‹ Atrás» cierra. |
| Errores de consola | 0. |
| Textos visibles iguales a la 7.114 | Iguales: la misma lista de textos, en el mismo orden, en las 6 combinaciones. |

**Notas de la medición:**
- El método marca «no pasa» en la 7.114 a 320 con la hoja del gasto bajada («Gasto del año» 1,87:1). Es texto que la
  hoja ya cortó al subir y que el método mide contra lo de atrás. No es un defecto de la 7.114 ni de la v8.
- No hice una prueba de error forzado aparte; esa marca muestra que la prueba sí puede dar «no pasa».

**Capturas** (`ronda7/capturas/`, pantalla completa, 2x, sin `clip`):
- `antes-…` (7.114), `base-…` (base de hoy), `despues-…`.
- Cada una a 440 de día, 440 de noche y 320 de día.
- `-bajada` donde la hoja es más alta que la pantalla.

No comprobado en iPhone ni en Safari.

# Ronda 8 · fondo de la hoja y encabezado

## Parte 1 · análisis (escrito antes de armar nada, 12 nov)

**a. El brillo.**
- Qué hace: nada de información. Es decoración de «vidrio»: hace que la hoja no se vea como un rectángulo plano. Lo puse en la ronda 2 para dar profundidad; no señala nada.
- Hay dos manchas, no una: la cálida (albaricoque) arriba a la derecha y una fría (índigo) abajo a la izquierda. De día se ven las dos (cálida .30, fría .35). De noche casi no se ven (cálida .14, fría gris). Por eso Wil ve dos hojas distintas.
- Compite. El albaricoque del brillo tiene casi el mismo tono que el pedazo naranja del anillo (Préstamo Popular, #B95C3A de día) y que el puntito de esa fila. Le pone «otro naranja» a una pantalla donde el naranja ya significa una deuda. En «Ya pagué» queda detrás del botón y del monto. En la hoja del gasto del año queda detrás del dibujo. En ninguna está detrás del dato.
- Día y noche: tiene que ser igual. La hoja es oscura en los dos temas, así que no hay motivo para que la luz cambie. Que cambie es justo lo que confunde.
- Mi posición: **«Hoja lisa»** como opción principal. Va con el criterio de Wil (orden, menos competencia), y el color ya lo ponen el anillo y los puntos. Como segunda opción, **«Luz detrás del dato»** en crema (papel #F6F1E7), muy suave: el crema es el único tono del sistema que no es de ningún pedazo del anillo (verde, naranja, azul) y es el «con crema» de «Vidrio con crema». Antes de medir, sospecho que la luz detrás del total le baja un poco el contraste a la letra del centro. Hay que medirlo.
- Algo que encontré y no estaba en la pregunta: de día el anillo usa los colores pensados para papel claro (#B95C3A, #009276, #5277C7). Esta hoja es oscura también de día. Calculando a mano, quedan cerca de 3:1 contra el fondo. Hay que medirlo. Si no pasan, el arreglo es usar en la hoja los colores de noche del anillo. Eso cambia colores y lo decide Wil; no lo armo.
- Cuarta opción, para aislar la causa: **«Brillo de noche también de día»**. Es la de hoy con el brillo a .14 en los dos temas, el cambio más chico posible. Si a Wil le basta con que día y noche sean iguales, es esta.

**b. El encabezado.**
- Hoy: «‹ Atrás» a la izquierda y el título centrado en la barra (17/600, hasta dos líneas). A 440 cabe en una línea, apretado contra «‹ Atrás». A 320 se parte en dos líneas: la barra pasa de unos 56 a unos 100 px y el título queda corrido a la derecha del centro, porque «‹ Atrás» empuja.
- «Lo que debés» aparece 5 veces en la hoja: el título, la frase de abajo del anillo y las 3 filas («… de lo que debés · tasa …»). Con «Debés en total» del centro son 6 veces «debés». Eso no lo puedo tocar (sería cambiar texto), pero lo anoto para Wil.
- Apple, según lo que sé de la guía de interfaz (no lo volví a consultar hoy): el título grande es para pantallas de nivel alto, como una pestaña o una lista. Una pantalla de detalle a la que se entra desde otra usa el título chico en la barra. En la barra, Apple corta el título con «…»; no lo parte en dos líneas.
- Este caso está en el medio. Es una pantalla de detalle (va con el título en la barra), pero el título es largo (31 caracteres) y a 320 rompe la barra. Apple no lo pondría así.
- Mi posición: **«Título grande bajo la barra»**. La barra queda limpia con solo «‹ Atrás». El título va a la izquierda, alineado con el texto de la hoja, y puede usar dos líneas sin romper nada. Tamaño: menos que el total (28/700 a 440; a 320 el total baja a 17/700, así que ahí el título va a 17/600, del mismo tamaño y menos peso).
- Riesgo: un título grande más es una cosa más en la pantalla. Lo compenso con peso 600 y sin color.
- Una tercera opción (título cortado con «…» en la barra) escondería palabras. No la armo.

## Qué se armó
- `vidrio-hoja-fondo.css`: archivo nuevo. No toca ningún archivo anterior (`vidrio.css`, `vidrio-accesos.css` y `vidrio-hojas.css` siguen iguales; `armar-corredor-css.js --probar` sigue dando «igual»). Se elige con `<html data-fondo="…" data-encabezado="…">`.
- **Fondos:**
  - «Hoja como está».
  - «Hoja lisa»: sin manchas.
  - «Luz detrás del dato»: una luz crema al 9 % que se apaga dentro de su caja, detrás del anillo, del monto de «Ya pagué» y del monto del gasto.
  - «Brillo de noche también de día»: las dos manchas con los valores de noche en los dos temas.
- **Encabezados** (solo en la hoja del total):
  - «Título en la barra».
  - «Título grande bajo la barra»: en la barra queda solo «‹ Atrás». El título usa el mismo `h3` de la hoja, a la izquierda, a 22/600 (17/600 a 320). La copia de la barra se esconde, así que no hay texto repetido. La hoja de una deuda («Carro») sigue con su título en la barra.
- **Pruebas:**
  - `prueba8.js`: 48 casos.
  - `contraste8.py`.
  - `falla8.css`: solo para ver fallar las pruebas.

## Pruebas (números)
| Prueba | Resultado |
|---|---|
| Contraste de todo el texto, peor píxel, día y noche, 440 y 320, arriba y bajada | Pasa en todas las variantes. Lo más bajo es «Cambiar» del gasto con «Hoja como está» a 320, bajada: 5,17:1. Con «Hoja lisa» lo más bajo es 5,45:1 («Total pagado», «Ya pagué», 320, bajada; ahí el fondo es el campo). |
| Colores del anillo contra el fondo, de noche | Pasan en todas las variantes: 5,86–7,38:1. |
| Colores del anillo contra el fondo, de día | **Solo «Hoja lisa» pasa**: 3,08–3,56:1. «Hoja como está»: 2,64–2,99, no pasa. «Luz detrás del dato»: verde 3,12–3,18 pasa; naranja 2,70–2,76 y azul 2,80–2,89 no pasan (la luz aclara el hueco). «Brillo de noche también de día»: 2,97–3,15, justo en el borde. |
| Puntos de las filas (Carro, Préstamo, Tarjeta), de día | **No pasan en ninguna variante**: 2,07–2,81:1, sobre el bloque (blanco al 8 %). De noche: 4,26–5,98. |
| Puntos de los % del anillo | De día 2,96–3,56 (a 320 con «Hoja como está», 2,96, no pasa). De noche 6,53–7,38. |
| Nada encimado, cortado ni fuera a 320 (y a 440), arriba y bajada | 0 · 0 · 0 en los 48 casos. |
| «‹ Atrás» con clic real (total → «Carro» → ‹ Atrás → ‹ Atrás) | En las 6 variantes que se probaron con clic, a 440 y 320: «Lo que debés, deuda por deuda» → «Carro» → «Lo que debés, deuda por deuda» → cerrada. |
| División arriba de noche (salto entre filas y cambio en 20 px) | Ninguna. Salto máximo 2, cambio en 20 px 3 (el límite es 6 y 12). |
| Textos visibles | Los mismos en todas las variantes, y los mismos que en la ronda 7. |
| Errores de consola | 0 en los 48 casos. |
| Barra del total | Hoy mide 56 px a 440 y 60 a 320 (título en dos líneas). Con el título grande mide 56 en los dos anchos. El total baja 36 px a 440 y 28 a 320. |

**Las pruebas pueden fallar.** Con `falla8.css` (`FALLA=1`, total a 320, día y noche):
- el texto del centro da 1,00 y no pasa;
- los pedazos dan 1,00–1,61 y no pasan;
- el revisor marca 3 cortados;
- el clic en «‹ Atrás» se queda en «Carro»;
- la división arriba aparece (cambio en 20 px: 84).

Lo encontré así: la prueba de la división no fallaba la primera vez, porque la barra se desvanece en 14 px. Le agregué el cambio en 20 px.

## Lo que vi y cambió mi opinión
- **«Luz detrás del dato» queda descartada.** Aclara justo el fondo del anillo y le baja el contraste al naranja y al azul por debajo de 3:1. En las capturas casi no se ve (crema al 9 %), así que cuesta contraste y no aporta. La primera versión además dejaba un rectángulo visible en el monto del gasto; lo arreglé (la luz se apaga dentro de su caja), pero no cambia el veredicto.
- **«Hoja lisa» queda más firme como recomendación.** Es la única en la que los pedazos del anillo pasan 3:1 de día, y es la que más ordena.
- **«Brillo de noche también de día»** arregla lo que confundía a Wil (día y noche iguales), pero los pedazos quedan en el borde (2,97–3,15).
- **Lo nuevo y más importante: los puntos de color de las filas no pasan 3:1 de día en ninguna variante.** El fondo no lo arregla. Pasa porque de día el anillo y los puntos usan los colores pensados para papel claro (`--ring-N` de día) sobre una hoja que es oscura. Con los colores de noche del anillo en esta hoja pasarían (de noche, 4,26–5,98). Eso cambia colores: **lo decide Wil.** No lo armé.
- **El encabezado: sigo con «Título grande bajo la barra».** A 320 es donde más se nota: la barra queda de 56 px y el título no se corre. A 440 el título a 22 compite un poco más que en la barra, pero no le gana al total (28/700). Le cuesta 36 px de alto a la hoja.

## Para Wil (sin armar)
- «Lo que debés» aparece 5 veces en esta hoja (título, frase, 3 filas). Recortarlo es cambiar texto.
- Los colores del anillo de día en la hoja oscura: ver arriba.

## Capturas (`ronda8/capturas/`, pantalla completa, 2x)
- `fondo-<variante>-total-440-dia|noche`, `fondo-<variante>-ya-pague-440-dia`, `fondo-<variante>-gasto-440-dia`: 16.
- `encabezado-<variante>-total-440|320-dia`: 4, con «Hoja como está».
- Datos en `ronda8/datos/`: `prueba8.json`, `contraste8.json`, `contraste8.txt`, los de la falla, y `parte1-analisis.md`.

No comprobado en iPhone ni en Safari. En especial, `:has()` y el fondo de un `<svg>` en línea.

## Ronda 8 (b) · el título a 9 anchos (día, alto 800, fondo «Hoja como está»)
**Con el título en la barra, el título se parte en dos líneas de 320 a 402 px.** Eso incluye 375, 390 y 393, los anchos de la mayoría de los iPhone. Queda en una línea recién desde 414.

| Ancho | En la barra: líneas | Alto de la barra | Libre entre «‹ Atrás» y el título | ¿Centrado? | Bajo la barra: líneas | Alto de la barra |
|---|---|---|---|---|---|---|
| 320 | 2 | 60 | 23 px | sí (0 px) | 1 (17/600) | 56 |
| 360 | 2 | 60 | 12 px | sí (0) | 1 (17/600; antes del arreglo, 2 a 22/600) | 56 |
| 375 | 2 | 60 | 20 px | sí (0) | 1 (22/600) | 56 |
| 390 | 2 | 60 | 27 px | sí (0) | 1 | 56 |
| 393 | 2 | 60 | 29 px | sí (0) | 1 | 56 |
| 402 | 2 | 60 | 33 px | sí (0) | 1 | 56 |
| 414 | 1 | 56 | 12 px | sí (0) | 1 | 56 |
| 430 | 1 | 56 | 20 px | sí (0) | 1 | 56 |
| 440 | 1 | 56 | 25 px | sí (0) | 1 | 56 |

- **Cómo se cuentan las líneas:** de dos maneras, y coinciden en los 18 casos. Una cuenta los renglones distintos del texto; la otra divide el alto del título por el alto de línea.
- **Control que puede fallar:** a 320, con el título en la barra, tienen que salir 2 líneas (ya se vio en la captura), y sale «sí». 0 errores.
- **Script y datos:** `medir8b.js` y `ronda8/datos/medir8b.json`.

**Corrección a la parte 1.** Escribí que a 320 el título quedaba «corrido a la derecha del centro». Es falso: medido, queda centrado en la pantalla en todos los anchos (0 px). El espacio libre hasta «‹ Atrás» baja a 12 px a 360 y a 414.

**Lo que encontré (ya arreglado, ver «Ronda 8 (c)»):** el título grande también se partía, a 360 px. A 22 px mide 329 de ancho y a 360 hay 316. El arreglo fue bajarlo a 17/600 también hasta 374 px. Entre 375 y 440 ya quedaba en una línea.

**Conclusión:** con el título en la barra, en los iPhone comunes (375–402) la barra queda de dos líneas y 60 px. El título grande queda en una línea en todos los anchos menos 360.

No comprobado en iPhone ni en Safari: el corte de línea depende de la letra que dibuja cada navegador.

## Ronda 8 (c) · los dos encabezados sobre «Hoja lisa»
**Arreglo:** con «Título grande bajo la barra», el título va a 17/600 hasta 374 px y a 22/600 desde 375. Antes, 17/600 era solo hasta 359.
- Volví a correr `medir8b.js`. El título grande queda en **1 línea en los 9 anchos** y la barra en 56 px. La tabla de «Ronda 8 (b)» ya está al día.
- El título en la barra no cambió: 2 líneas de 320 a 402.
- El control de 320 (2 líneas con el título en la barra) sigue dando «sí».

**Opción nueva en `vidrio-hoja-fondo.css`:** `data-encabezado-en="todas"`. Aplica el título grande a todas las hojas de pantalla completa. Sirve solo para ver si funciona como regla; sin ese atributo, el título grande sigue solo en la hoja del total.

**Otra hoja: «Historial de pagos»** (Progreso → «Historial de pagos»).
- Es el título más largo que encontré en una hoja de pantalla completa a la que se llega con los datos de ejemplo.
- Hoy va igual que la del total: centrado en la barra, al lado de «‹ Atrás». Todas las hojas de pantalla completa usan esa misma barra.
- A 390 cabe en una línea en los dos encabezados. Con el título grande, el título (22/600) queda arriba del total del historial, que es más grande, y no le gana.
- Hay títulos más largos, como «Cuánto va a cada grupo», en hojas a las que no llegué con los datos de ejemplo. No los capturé.

**Capturas** (`ronda8/capturas/`):
- `enc-lisa-<encabezado>-<440|390|320>-<dia|noche>.png`: 12.
- `enc-lisa-<encabezado>-historial-390-dia.png`: 2.

**Contraste del título, peor píxel** (`ronda8/datos/titulo8c.txt`):
- De día, 12,35:1 en todos los casos.
- De noche, 15,26:1 en todos los casos.
- Vale en las dos variantes y en las dos hojas. Fondo de día #252C3F, de noche #171B27.

**Encimado, cortado y fuera:** 0 · 0 · 0 en las 14 capturas, arriba y bajando la hoja a 320. 0 errores.

**La prueba falla con `falla8.css`.** Le agregué una regla que oscurece el título.
- El contraste del título baja a 1,19–1,65:1 (`titulo8c-falla.txt`).
- A 320, el revisor marca 3 cortados y 3 encimados (`prueba8c-falla.json`).

**Visto en la captura, sin medir:** a 390, «₡16,220,000» del centro del anillo queda a unos 10 px del borde de adentro del aro. Pasa con los dos encabezados, porque viene de la ronda 7. Ninguna prueba mide esa distancia.

No comprobado en iPhone ni en Safari.

# Ronda 10 · el centro del anillo

**Qué cambió (archivos nuevos; no se tocó ningún CSS anterior).** Se borró `vidrio-anillo-monto.css`, el `clamp` por ancho de la ronda 9.
- `vidrio-anillo-centro.css` + `anillo-centro.js`. Mismos renglones, otro acomodo: el rótulo («Debés en total» o «39% de lo que debés») arriba, el monto en la línea del medio y las horas abajo. El orden del DOM es igual al que se ve. El monto toma el tamaño más grande del sistema (68, 28, 20, 17, 15) con el que **cada** renglón queda a ≥ 8 px del borde de adentro del aro. Para el monto se mide la **tinta** de los caracteres (canvas `measureText`, `actualBoundingBox*`, con la misma letra, peso, tamaño y letter-spacing); para los renglones de 13 px, su caja. Se vuelve a medir cada vez que el centro cambia. Con un pedazo tocado, el monto no pasa del tamaño del total.
- `vidrio-encabezado-390.css` (se carga después de `vidrio-hoja-fondo.css`): el título grande queda en 17/600 hasta 389 px. Antes era hasta 374. **Es una propuesta: la regla de 375 la aprobó Wilmer; hay que consultarle.**
- `vidrio-fila-resaltada.css`: la fila que se resalta al tocar un pedazo (`.row-btn.dh-on`) usa blanco al 12 % (el bloque está al 8 %), radio 12. Sale 8 px a cada lado para que el punto y la «›» no queden pegados al borde. El texto no se mueve.
- `armar10.js`, `medir10.js` y `prueba9.js` cargan los tres. `armar10.js` suma 375 de día y 390 de noche. Prueba nueva: `resalte10.js` + `resalte10.py`. `medir9.js` todavía nombra el archivo borrado, pero solo con `AJUSTE=1`.

**Pruebas que pueden fallar.**
- `medir10.js` mide la tinta del monto **con píxeles**: pinta solo el monto en magenta, saca una foto y toma el rectángulo de lo pintado. Es otra medida que la del JS. A 390, el canvas y los píxeles dan lo mismo: 155–156 × 26 px, contra una caja de 157 × 34. También cuenta las líneas del título.
  - Antes (ronda 9): **falla en 21 casos**, de 0 a 7 px.
  - Después: **pasa**. 10 anchos × 4 estados. El título va en 1 línea en los 9 anchos. El centro cambia al tocar y vuelve. 0 fuera, cortado o encimado. 0 errores.
- `resalte10.js` mide el peor píxel del texto de la fila resaltada, en 6 casos × 3 pedazos.
  - Antes: **falla en 12 casos (todos los de día), 1,13:1**.
  - Después: **pasa**. Peor de día 4,81:1 (320), peor de noche 5,29:1.
  - Fila resaltada contra el bloque: 1,41–1,45:1 (antes 8,62 de día y 1,34 de noche).

| Ancho | Título | Monto | Monto ÷ título | Libre mín. (total / pedazos) |
|---|---|---|---|---|
| 320 | 17 | 17 | 1,00 | 9,9 / 8,1 |
| 360 | 17 | 20 | 1,18 | 15,9 / 15,3 |
| 375 | 17 | 20 | 1,18 | 23,4 / 22,8 |
| 390 | 22 | **28** | **1,27** | 8,9 / 12,8 |
| 393 | 22 | 28 | 1,27 | 9,9 / 13,8 |
| 402 | 22 | 28 | 1,27 | 12,9 / 16,8 |
| 414 | 22 | 28 | 1,27 | 17,4 / 21,3 |
| 430 | 22 | 28 | 1,27 | 22,9 / 26,8 |
| 440 día y noche | 22 | 28 | 1,27 | 26,9 / 30,8 |

`armar10.js` da 0/0/0 y 0 errores en los 6 casos.
- 390, 440 (día y noche): manda el monto, 28 contra 22.
- 375: manda el monto, 20 contra 17.
- 320: lo más grande sigue siendo el «›» de las filas, a 20, que viene de la app.

**A 390, mirado ampliado** (`final-total-390-dia.png`): el «₡» y el último «0» no tocan el aro, pero el número llena el hueco casi de borde a borde. A ojo se ve apretado, no pegado. Es el caso más justo: 8,9 px medidos.

**Montos más largos** (solo cambia el texto del nodo). Todos quedan a ≥ 8 px:
- «₡116,220,000»: 28 desde 414; 20 de 360 a 402; 17 a 320.
- «₡1,116,220,000»: 28 desde 430; 20 de 375 a 414; 17 a 320 y 360.
- Más largos, no medido.

**Solo como dato, grosor del aro.** Con la medida de la caja, para un 28 a 390 el aro tendría que medir 35 px. Con la medida de la tinta, el aro de 36 alcanza. A 375 no entra un 28 ni con la tinta: queda a 1,5 px.

**Regla para construir:** el monto del centro usa el tamaño más grande del sistema con el que cada renglón queda a ≥ 8 px del aro. El monto se mide por la tinta de sus caracteres y los demás renglones por su caja. Se vuelve a medir cada vez que el centro cambia, y el monto de un pedazo no pasa del tamaño del total.

**Contraste general** (`prueba9.js` + `contraste8.py tmp9`): el peor texto, 6,81:1.

No comprobado en iPhone ni en Safari. Las cajas, la tinta y el corte de línea del título son los de Chromium. Safari dibuja la letra con otro motor, y `letterSpacing` del canvas puede no existir en Safari viejo; sin él la tinta se mide más ancha, del lado seguro.

# Ronda 11 · un gasto del año

Hoja: Tu plata → «Gastos del año» → Marchamo. Configuración final de `armar10.js`, más dos archivos nuevos. Prueba: `armar11.js`, que sale con 1 si algo falla. Datos en `ronda11/datos/`.

**Lo que no se esperaba.** La hoja del gasto **no es de pantalla completa**: sube desde abajo, encima de «Gastos del año». Por eso la regla del título grande (`#sheet.full`, 22/600 desde 390) no le llegaba. «Marchamo» seguía en 28/400, **del mismo tamaño que el monto** (28/700). La razón era 1,00 en todos los anchos.

**Arreglos (archivos nuevos; ningún CSS anterior tocado):**
- `vidrio-titulo-gasto.css`: el título de esta hoja (y de sus dos preguntas) va como en las hojas de pantalla completa: 22/600 desde 390 px, 17/600 más angosto. El monto queda en 28.
  - Descarté subir el monto a 68 (el tamaño del dato de cada pestaña): a 320 no entra en el bloque.
  - Descarté dejar el título a 22/400 (una negrita menos): sería un tercer estilo de título.
- `vidrio-gasto-estados.css`: dos estados tenían texto claro sobre fondo claro dentro de la hoja oscura. Pasan a la familia del bloque, como la fila resaltada de la ronda 10:
  - «¿De cuál octubre es este pago?»: las cajitas daban 1,13:1. El contorno de la elegida pasa de #304DB5 al índigo de la hoja. Rótulo y recibo como en la hoja del gasto.
  - «Cambiar»: «Una sola vez» daba 1,09:1; «Quitar de mi plan» daba 1,89:1 y pasa al rojo de noche #F47C7C.

| Ancho | Título | Monto | Monto ÷ título | Recibo: aire con el título |
|---|---|---|---|---|
| 320 | 17 | 28 | 1,65 | 106 px |
| 360 | 17 | 28 | 1,65 | 138 |
| 375 | 17 | 28 | 1,65 | 153 |
| 390 | 22 | 28 | 1,27 | 142 |
| 393 | 22 | 28 | 1,27 | 145 |
| 402 | 22 | 28 | 1,27 | 154 |
| 414 | 22 | 28 | 1,27 | 166 |
| 430 | 22 | 28 | 1,27 | 182 |
| 440 (día y noche) | 22 | 28 | 1,27 | 192 |

- El título va en 1 línea en todos los anchos.
- El recibo (96 × 72) queda dentro de la pantalla y no toca ningún texto.
- La frase de abajo del título va en 2 líneas hasta 375 y en 1 desde 390.
- 0 fuera, cortado o encimado, arriba y con la hoja bajada (320). 0 errores.
- Contraste, peor píxel: 6,43:1 o más en la hoja. El botón «Ya lo pagué» da 7,79:1. En los estados, lo más bajo es «Quitar de mi plan», 4,73:1.

**Competencia a 440** (a tamaños, b rellenos, c negrita o acento, d acciones, e cifra ÷ siguiente):

| | a | b | c | d | e |
|---|---|---|---|---|---|
| 7.114 | 4 | 3 | 9 | 2 | 22 ÷ 17 = 1,29 |
| Final sin el arreglo | 4 | 3 | 5 | 2 | 28 ÷ 17, pero título y monto empatan en 28 |
| Final | 5 | 3 | 6 | 2 | monto 28 ÷ título 22 = 1,27 |

La 7.114 da exactamente lo mismo que en la ronda 7. El arreglo suma un tamaño (22) y una negrita (el título a 600).

**Estados** (`shYearlyView`; capturas a 390 de día en `ronda11/capturas/gasto-estado-*`):
- Alcanzados, con toques reales:
  - pendiente;
  - «Ya lo pagué» → pagado («Volvés a apartar desde enero», botón «Todavía no lo pagué», «Apartá al mes ₡0»);
  - de vuelta a pendiente;
  - «Cambiar» (el formulario);
  - «Una sola vez», pendiente y pagado;
  - «Se paga este mes» (mes cambiado a noviembre);
  - mes de gracia: octubre → «Ya lo pagué» abre «¿De cuál octubre…?» → «Guardar» → «Contó para el de octubre que pasó».
- **«Ya lo pagué» no abre una confirmación.** Guarda en el acto y muestra un aviso abajo, «Listo: Marchamo pagado ✓.» (captura `ya-lo-pague-aviso`). El aviso tapa la fila «Apartá al mes».
- No alcanzado: «Ya anotaste el de {mes} {año}… ¿Es otro pago?» (`shYearlyAgain`). Pide un pago del cobro anterior fuera de los meses de gracia, y con la fecha fija de la prueba no se puede llegar.
- Sin fecha: no hay un estado así; el mes siempre existe.

**Pruebas que fallan como deben:**
- `MODO=sin-arreglo`: 5 fallas, título = monto.
- `MODO=sin-arreglo-estados`: «Una sola vez» 1,09:1, «Quitar de mi plan» 1,89:1 y las cajitas 1,13:1.
- `MODO=falla` (con `falla11.css`): el recibo encima del texto, el botón a 1,38:1, el monto más chico que el título y «Sus datos» encimado.

**Los dos «al mes» siguen en pantalla**, en el estado pendiente: «Apartá al mes ₡17,500» (última fila del bloque) y «Si empezás hoy de cero: ₡105,000 al mes durante 2 meses» (debajo del bloque). A mi juicio confunden. Son dos montos mensuales, uno seis veces el otro, y nada dice que el primero es el de todos los años y el segundo el de ponerse al día. No se tocó.

**Visto, no arreglado:**
- Ya pagado, el botón «Todavía no lo pagué» es celeste claro: pasa (5,78:1), pero es lo más brillante de la hoja.
- La lista de atrás deja el título «Gastos del año» en la barra, porque la hoja de arriba no es de pantalla completa.
- El formulario «Cambiar» tiene su propio título, «Gasto del año», a 28/400.
- El control «Cada año / Una sola vez» y el botón rojo deben tener el mismo problema en los otros formularios dentro de hojas oscuras. No medido.

Lado a lado: `ronda11/lado/` tiene la 7.114 (`app-gasto-*`) y la final sin el arreglo (`sin-arreglo-*`), con un `.json` de cajas al lado de cada captura. El «después» está en `ronda11/capturas/`.

No comprobado en iPhone ni en Safari.
