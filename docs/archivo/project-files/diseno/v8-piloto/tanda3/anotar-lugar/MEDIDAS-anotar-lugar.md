# Dónde vive «Anotar» y qué botones repetidos se quitan · medidas

Maqueta del 13 nov 2026 sobre la 7.114 con la base «Vidrio» aprobada (la misma de `tanda2/anotar/comun.js`). Tres versiones, mismos datos (ejemplo «base»):
1. **«Anotar solo en Hoy»** (`solo-hoy`): lo aprobado de `tanda2/anotar/`, versión «anotar», copiado sin cambios (`base-anotar.css`, `base-anotar.js`). Es el «antes».
2. **«Anotar en la barra»** (`barra`): botón «Anotar» en el centro de la barra (Hoy, Deudas, Anotar, Tu plata, Progreso) en las cuatro pestañas; salen de la vista el acceso redondo «Anotar» de Hoy y «Anotar a mano» de Tu plata.
3. **«Anotar en la barra, sin repetidos»** (`barra-sin-repetidos`): lo mismo y además salen de Progreso «Agregué» y «Usé».

Todas las cifras salen de `toques.js`, `medir.js` y `alto.js` (salidas en `datos/`). No comprobado en iPhone, Safari ni VoiceOver.

## 1. Toques (`toques.js`, clics reales, 390 de día, estado normal)

Cada celda: **Anotar solo en Hoy / Anotar en la barra / Anotar en la barra, sin repetidos**. Toques desde esa pestaña hasta que está abierta la hoja donde se anota (la del botón que guarda). En cada celda se prueban los dos caminos que existen («directo»: la pestaña del botón + el botón; «anotar»: el acceso + la fila) y queda el más corto que llega a la MISMA hoja que el botón de verdad (título, texto entero y pestaña). Datos: `datos/toques-normal.json` y `.txt`.

| Acción | Desde Hoy | Desde Deudas | Desde Tu plata | Desde Progreso |
|---|---|---|---|---|
| Ya pagué (pago del mes) | 1/1/1 | 2/2/2 | 2/2/2 | 2/2/2 |
| Anotar un pago extra | 2/2/2 | **3/2/2** | **3/2/2** | **3/2/2** |
| Ya lo pagué (gasto del año) | 3/3/3 | 3/3/3 | 2/2/2 | 3/3/3 |
| Anotar a mano (un gasto) | 2/2/2 | 2/2/2 | **1/2/2** | 2/2/2 |
| Lo básico | 2/2/2 | 2/2/2 | 1/1/1 | 2/2/2 |
| Agregué (al ahorro) | 2/2/2 | 2/2/2 | 2/2/2 | **1/1/2** |
| Usé (del ahorro) | 2/2/2 | 2/2/2 | 2/2/2 | **1/1/2** |
| **Suma (28 celdas)** | 14/14/14 | 16/15/15 | 13/13/13 | 14/13/15 |

- Totales: **57 · 55 · 57**. «En la barra» baja 3 celdas (pago extra desde Deudas, Tu plata y Progreso: de 3 a 2) y sube 1 («Anotar a mano» desde Tu plata: de 1 a 2). «Sin repetidos» además sube 2 («Agregué» y «Usé» desde Progreso: de 1 a 2).
- Lo que se temía (que quitar un botón aleje la acción desde su pestaña) se cumple pero en 1 toque, no en 2: con la barra la acción queda a 2 desde cualquier pestaña, en vez de «ir a Hoy, Anotar, fila» (3).
- «Ya pagué» desde Deudas también se llega por la fila de la deuda o deslizándola: igual en las tres versiones (no se quita), no medido acá.
- Resultado: **84 de 84** celdas con un camino que llega a la misma hoja; cada fila de «Anotar» abre la misma hoja que el botón de verdad desde las cuatro pestañas; «¿Qué querés anotar?» nunca queda debajo; 0 errores de consola.
- Visto fallar (`ROMPER=1 VER=barra PEST=debts`, `datos/toques-romper.txt`): sale con 1 e imprime «barra · desde debts · Agregué (al ahorro) · camino anotar: la hoja no es la misma que la del botón de verdad (Agregué a mi ahorro 57-1e071lw progress | Usé mi ahorro 42-12vbkq8 progress)».
- Estado vacío y sin gastos: no corrí la tabla de toques (13 min por estado). Lo que sí se mide en todos los estados es que la hoja muestra solo las filas cuyo botón existe (§3, prueba 6).

## 2. El botón de la barra

- `button` sin `data-action`, nunca `on`, no cambia de pantalla; dentro del `#nav` de la app, entre Deudas y Tu plata. Círculo de 48 px en `--cr-apri`, dibujo del acceso aprobado (`corredor.js`, el de «Anotar un pago extra») de 24 px en `--cr-on-apri` (la tinta de «Ya pagué»), rótulo debajo con la clase `.tab` (12 px, la misma letra y color que las pestañas). Ningún color nuevo.
- La barra pasa de 5 columnas iguales a: pestañas `minmax(min-content,1fr)`, el botón `auto` (48 px), 8 px entre columnas y 4 px de relleno a los lados de cada pestaña (antes 0 y 4 px entre columnas). Con eso, a 320 en inglés («Progress», «Money») entra todo con 8 px o más entre tintas: **no hizo falta el círculo de 44**.
- **Alto de la barra: 63 → 88 px (+25)** en todos los anchos (`alto.js`, medido en 320, 390 y 440): el círculo de 48 más el rótulo mandan. A 320 × 568 se ven 25 px menos de pantalla sobre la barra (472 en vez de 497).
- Arreglo de «todo con su espacio» que ya venía de la 7.114: entre el dibujo de cada pestaña y su rótulo había 4 px (espacio-lib: 4–5 px). En las versiones 2 y 3 lo pasé a 8 px; no suma alto porque la barra ya la manda el botón del centro. En «Anotar solo en Hoy» queda como estaba (es lo aprobado; no se mide ahí).
- Donde hoy la barra no sale (hojas, Ajustes, bienvenida, Armá tu plan, recorrido) sigue sin salir: el botón vive dentro de la misma barra de la app; no agregué nada que la muestre.
- En Hoy queda un solo acceso redondo («Ver los 3 pagos del mes»). La rejilla de la base es de dos columnas: sola, el círculo quedaba en la columna izquierda; le puse una regla para centrarlo (`.lg-uno`). Queda un círculo solo en el centro, así que armé también la **alternativa de fila** (`data-lugar-hoy=fila`, «Ver los 3 pagos del mes ›» bajo «Ya pagué», como «Corredor»). Capturas de las dos: `barra-hoy-…` y `barra-hoy-fila-…`.

## 3. Pruebas (`medir.js`)

Por caso: versión × estado × idioma × tema × ancho × pestaña, y la hoja en español desde Hoy (arriba y deslizada hasta abajo). La versión 1 es la referencia.

| Prueba | Estado normal (9 anchos × día y noche × español e inglés) | largo · sin-gastos · vacío (9 anchos × día y noche × español) |
|---|---|---|
| Casos sin falla (fuera/cortado/encimado en pantalla y hoja; barra dentro, rótulos en un renglón y sin cortar; toques ≥ 44; espacio ≥ 8 en barra y hoja; ningún par nuevo en Hoy, Tu plata y Progreso; no se pierde nada; textos de la hoja; filas = botones; 0 errores) | **288 de 288** | **432 de 432** (largo y sin-gastos 288 de 288 en `datos/medir-otros.txt`; vacío 144 de 144 en `datos/medir-vacio.txt`, corrido otra vez después de arreglar la lista, ver abajo) |
| Contraste de los rótulos de la barra y de las filas de la hoja (≥ 4,5:1) | **54 de 54** | no medido (la barra no cambia con el estado) |
| Círculo contra la barra y dibujo contra el círculo (≥ 3:1) | **54 de 72: FALLA** | — |

- **El círculo albaricoque de día no cumple 3:1 contra la barra: 1,47 a 1,62:1** (peor: #F1B38C sobre #ECE6DF, 320 de día). De noche pasa (8,07:1 peor). El dibujo contra el círculo pasa siempre (7,79:1) y el rótulo «Anotar» también. Es la decisión del encargo que no cabe. Medí una salida chica: un aro de 1,5 px en `--cr-on-apri` (la tinta de «Ya pagué», sin color nuevo), `data-lugar-aro=si`: **36 de 36** de día, peor 11,05:1. No es lo que se ve en las capturas; lo decide el hilo de diseño o Wil.
- Peor texto de la barra: «Today» 6,54:1 en la pestaña elegida, igual que en la versión 1 (no es de esta maqueta). Peor de la hoja: la «›» 7,71:1.
- Error mío en la prueba, hallado y arreglado: en el primer pase de los otros estados (`datos/medir-otros-primera.txt`) fallaron los 36 casos de Tu plata en vacío con «txt: › se esperaba −1 y dio 0»: sin deudas no hay tarjeta del presupuesto, así que no hay «Anotar a mano» ni su flecha que salga. La lista esperaba −1 igual. Ahora el renglón «›» cuenta solo si «Anotar a mano» existe en la versión 1 (`"si": "pf-hand"`). La maqueta no cambió.
- Filas = botones, en cada estado: normal y largo, las 7; sin gastos, 6 (sin «Ya lo pagué»); vacío, 3 («Anotar lo básico», «Agregué», «Usé»). Captura: `barra-vacio-hoja-440-…`.
- Ya trae la base y no se cuenta como falla: «Cuánto del camino llevás 2 % ›» en Progreso mide 288 × 34 (toque menor de 44; también en la versión 1, en los 72 casos de Progreso). Pares a menos de 8 px que ya trae la base en Hoy, Tu plata y Progreso: 0.
- Contraste medido solo en Hoy, estado normal; la hoja con los nombres propuestos no tiene contraste medido (mismo estilo, otros textos).
- Visto fallar (`FALLA=1`, 390 de día, español, normal; `falla.css` + `falla.js`; `datos/medir-falla.txt`): sale con 1 y 16 fallas, una o más de cada tipo: rótulo cortado («cortado: «Anotar» 39>24» y «el rótulo se sale de su botón»), espacio en la barra («span.lg-circ | «Anotar» 3 px pegado»), texto inventado en la hoja («Pagué»), fuera de pantalla (`an-s 424→748`), toques de 30 px en la hoja, no se pierde nada («txt: Anotar a mano» se esperaba −1 y dio 0), la hoja distinta de la versión 1, contraste del rótulo (1,28:1), del círculo (1,58:1) y del dibujo (1,14:1).
- `espacio-lib.js`: ningún aviso falso visto. Nota: mide el dibujo de las pestañas por su caja de 22 px y no por su trazo; la casa de «Hoy» tiene ~2,75 px de aire dentro de la caja, así que los 4–5 px que da en la versión 1 son ~7 px de tinta real: igual menos de 8, el aviso es correcto.

## 4. «No se pierde nada» (`permitido.json`, contra la versión 1, mismo caso y pestaña)

Cuentas exactas. Si el botón no existe en ese estado en la versión 1, se espera 0.

| Zona | Renglón | Cuenta | Versiones |
|---|---|---|---|
| barra | `txt: Anotar` (inglés `Log`) | +1 | 2 y 3 |
| barra | `toca: button \| anotar` (`log`) | +1 | 2 y 3 |
| Hoy | `txt: Anotar` | −1 | 2 y 3 (el acceso redondo de la versión 1; dice «Anotar» también en inglés porque tanda2 no pintó el inglés) |
| Hoy | `toca: button \| anotar` | −1 | 2 y 3 |
| Tu plata | `txt: Anotar a mano` (`Log it by hand`) | −1 | 2 y 3 |
| Tu plata | `toca: pf-hand \| anotar a mano ›` | −1 | 2 y 3 |
| Tu plata | `txt: ›` | −1 | 2 y 3 (la flecha de esa fila) |
| Progreso | `txt: Agregué`, `txt: Usé` (`I added`, `I used`) | −1 y −1 | 3 |
| Progreso | `toca: fund \| agregué`, `toca: fund \| usé` | −1 y −1 | 3 |
| Deudas | — | 0 | — |
| hoja | — (las mismas filas y textos que la versión 1) | 0 | 2 y 3 |

## 5. Alto que gana cada pestaña (`alto.js`, normal, español, de día; px de CSS; igual en 320, 390 y 440)

| Pestaña | Anotar en la barra | (Hoy con fila) | Anotar en la barra, sin repetidos |
|---|---|---|---|
| Hoy | −20 (el rótulo «Ver los 3 pagos del mes» pasa a un renglón al quedar solo) | −72 (sin círculo: la fila va bajo «Ya pagué») | −20 |
| Deudas | 0 | 0 | 0 |
| Tu plata | −52 (la fila «Anotar a mano») | −52 | −52 |
| Progreso | 0 | 0 | **−106** (la fila de «Agregué» y «Usé») |
| La barra, en todas | +25 de alto (tapa 25 px más) | +25 | +25 |

Neto: en Hoy y Tu plata la página se acorta, pero lo que se ve sin deslizar baja 25 px en todas las pestañas por la barra. En Deudas solo se pierde (25 px). En renglones: Tu plata pierde 1 renglón (la fila), Progreso 1 fila de botones en la versión 3, Hoy 1 renglón (o el círculo entero con la fila).

## 6. Nombres de las filas

- Comprobado en el diccionario (`idx-nowebp.html`): «Pagué un gasto del año» y «Anotar un gasto» no existen con ninguna clave. **Equivalente que ya existe: `pro_t2_t` «Anotá un gasto»** (EN «Log a purchase»), el título de un paso del recorrido del PRO. Si se quiere no sumar texto, «Anotá un gasto» podría servir; ojo que es imperativo y las otras filas son hechos o acciones en infinitivo.
- En inglés la app dice «Yearly costs» (`eb_yearly`) y también «yearly expense» (`yr_see_one`): «I paid a yearly expense» calza con el segundo.
- Con los nombres propuestos las filas pierden la línea chica: a 320 × 568 entran las 7 filas sin deslizar; con los de hoy la última («Usé») queda cortada abajo (`barra-hoja-nombres-hoy-320-dia.png` contra `…-propuestos-320-dia.png`).

## 7. Qué habría que cambiar en la app de verdad (hallado, no arreglado)

- **Spec antes que el código:** sección nueva de la v8. Deshace decisiones con palabras de Wil: D10 (el botón de Hoy dice lo que hace: «Anotar un pago extra», ya tocado por la versión 1); PRO P2 A («Anotar a mano ›» al final de Tu plata: «si pero que esté abajo mejor», spec línea ~2988 y 3075); L32 4b-a y 6z.1 («Agregué» y «Usé» debajo de la barra del ahorro, solo versión 3); la barra de cuatro pestañas (spec 6l y siguientes).
- **I18N:** «Anotar»/«Log», «¿Qué querés anotar?»/«What do you want to log?» (de tanda2); con los nombres propuestos, dos más: «Pagué un gasto del año»/«I paid a yearly expense», «Anotar un gasto»/«Log an expense».
- **Recorrido:** los 4 pasos de Hoy (`#hoursCard`, la tarjeta del pago, `#untilCard`, `.tabs [data-tab=debts]`) no apuntan a nada que sale; el 4.º sigue existiendo en la barra de cinco. Tu plata (`#mnTop`, `#payOrder`) no cambia. **Progreso, versión 3:** el paso 4 ilumina `#fundTop` y dice «Cuando metás o saqués plata del ahorro, anotalo aquí» (`ct_prog_fd_b`, `ct_prog_fdn_b`): sin «Agregué» y «Usé», «aquí» ya no tiene botón. Ningún paso señala la barra nueva.
- **Textos que nombran un botón que sale:** `cah_3s` «Tocá «Agregué» y la barra sube.» (hoja «¿Querés ahorrar? Acá te ayudo», versión 3); `wi_extra_how` y `plan_split_left` («Anotalo en Hoy, en «Anotar un pago extra»…»): ya mal desde la versión 1; con la barra deberían decir «Anotar». Son texto: los decide Wil.
- **Funciones:** ninguna cambia. En la app: `renderNav()` dibuja el botón (no es `[data-action=tab]`); la lista de filas sale del estado (`monthPayments`, `liveName`, `S.yearly`, `bgState().card`), no de la pantalla, porque la hoja se abre desde cualquier pestaña; la fila cierra la hoja antes de abrir la otra (`closeSheet(true)`).
- **Pruebas de la 7.114 que tocan lo que sale** (en `w114/pruebas/`): «Anotar a mano»/`pf-hand` en 11 archivos (v7802test.py, v6bz/sugerir.py, v770/t70-c01 y c02, v780/c07-llegan y c11-hojas, v7811/bn.py, v787/_g787 y gratis, v790/arreglos y rev790); «Agregué»/«Usé»/`data-k=add|use`/`fundBtns` en 19 (campostest, v725test, v734test, v782test, v783test, v6bz/ahorrar, v7100/_prog, _v7100, prog-ejemplo, prog-sin-ahorro, prog-sin-basico, prog-sin-deudas, v7111/pestanas_z, q_ahorro, v7114/revext, v751/v750-4, v764/q17, v765/t65-p25, t65-p27i); más las 44 del acceso de Hoy que ya contó tanda2. Las que tocan el botón seguirían andando si queda escondido en la página; las que miran su texto o su lugar, no. Y las que cuentan columnas de la barra (botonestest, margenestest) verían 5.

## 8. No comprobado

- No comprobado en iPhone, Safari ni VoiceOver: el lector debería decir «Anotar, botón» sin «seleccionado»; el orden del foco (Hoy, Deudas, Anotar, Tu plata, Progreso); el área segura de abajo con la barra de 88 px.
- La tabla de toques solo en estado normal; los estados largo, sin gastos y vacío están en `medir.js` (filas = botones, y todo lo demás) pero sin tabla de toques.
- Estados largo, sin gastos y vacío: medidos solo en español (el inglés de la barra está medido completo en el estado normal; la barra no cambia con el estado).
- Contraste: solo Hoy, estado normal. La hoja con nombres propuestos sin contraste medido.
- Con el PRO encendido, «todo el mes pagado» y «¿Ya pagaste?»: no armados.
- La hoja en inglés no se pintó (encargo); el título en inglés que trae `lugar.js` es propuesta.

## 9. Dudas

- **Dos albaricoques en Hoy.** SISTEMA/LEEME: «un solo botón albaricoque por pantalla». En Hoy, «Ya pagué» y el círculo de la barra son albaricoque a la vez (se ve en `barra-hoy-…`). En las otras pestañas el círculo es el único. El encargo lo decidió así; lo dejo dicho.
- **El dibujo es un «+» en un círculo.** El encargo pide el dibujo aprobado y «nada de «+» genérico»: el aprobado (de `corredor.js`) ES un «+» dentro de un círculo. Usé el aprobado.
- La pestaña elegida a 390 queda justa: el rótulo «Progreso» con ~5 px de su píldora a cada lado (las columnas se achican para dar lugar al botón). espacio-lib no mide texto contra el borde de su propia caja.
- En Tu plata, al salir «Anotar a mano», la raya fina de la fila PRO queda arriba sola (viene de la base; no la toqué).
- Los datos de ejemplo de la app traen «Préstamo Popular» (nombre de un banco) y «Riteve» (empresa): son de la app, no los cambié; salen en las capturas.

## 10. Archivos

`lugar.css`, `lugar.js` (versiones 2 y 3) · `base-anotar.css`, `base-anotar.js` (copia de tanda2, versión 1) · `comun.js` · `toques.js` · `medir.js`, `permitido.json`, `falla.css`, `falla.js` · `alto.js` · `armar.js` → `capturas/` (134: las tres versiones en hoy, deudas, tu-plata, progreso y hoja a 440, 390 y 320, día y noche; `barra-hoja-nombres-hoy|propuestos-440|320-…`; `barra-hoy-fila-…`; `<version>-vacio-…-440-…`; `barra-hoy-320|440-dia-en.png`; 0 errores de consola) · `sonda.js` (trabajo, no es prueba) · `datos/`.

## 11. Opinión (cinco líneas)

Para una persona sin educación financiera sirve más **«Anotar en la barra»** (la 2): un solo lugar, siempre en el mismo sitio, a 2 toques de cualquier cosa desde cualquier pestaña, y la página de Tu plata y Hoy queda más corta.
No quitaría «Agregué» y «Usé» (la 3): están junto al monto del ahorro, que es donde la persona piensa en el ahorro, y quitarlos deja el recorrido de Progreso y `cah_3s` hablando de un botón que no está, a cambio de 1 toque más.
En contra de la barra: tapa 25 px más en todas las pestañas, pone un segundo albaricoque en Hoy junto a «Ya pagué» (la acción principal), su círculo de día no llega a 3:1 sin el aro, y una barra de cinco con uno distinto es un patrón de otras apps que hay que probar con personas.
También en contra: «Anotar a mano» se aleja de 1 a 2 toques en Tu plata y deshace P2 A, una decisión de Wil con sus palabras.
Si Wil la quiere, la probaría con el aro y con la fila en Hoy («Ver los 3 pagos del mes ›»), que acorta Hoy 72 px y deja un solo círculo en la pantalla.


## 12. Círculo: aro y tinta (encargo 2)

`circulo.js` (salida en `datos/circulo.txt` y `.json`). Mide con contraste8.py, peor píxel, ≥ 3:1: el círculo (o su aro) contra la barra y el dibujo contra el círculo. Hoy, estado normal, español, 9 anchos, día y noche. Todo en la versión «Anotar en la barra»; la 3 usa la misma barra.

| Variante | ≥ 3:1 | Círculo de día | Dibujo de día | Círculo de noche | Dibujo de noche |
|---|---|---|---|---|---|
| albaricoque (encargo 1, referencia) | 27 de 36 | **1,49:1** (#F1B38C/#EEE8DF) | 7,79:1 | 8,16:1 | 7,79:1 |
| aro (`data-lugar-aro=si`) | 27 de 36 | 11,52:1 (el aro) | 7,79:1 | aro **1,05:1** | 7,79:1 |
| tinta (`data-lugar-circulo=tinta`) | **36 de 36** | 11,61:1 (#252B3A/#EEE8DF) | 12,56:1 | 13,17:1 (#F6F1E7/#232737) | 13,6:1 |
| tinta de día, albaricoque de noche (`tinta-dia`) | **36 de 36** | 11,61:1 | 12,56:1 | 8,16:1 | 7,79:1 |

- **Aro de noche:** las 9 fallas son el aro, que es oscuro (`--cr-on-apri`) sobre la barra oscura y no se ve (1,05–1,16:1). De noche lo que marca el borde es el relleno albaricoque, que da 8,16:1 contra la barra. En la práctica, el aro cumple de día por el aro y de noche por el relleno. La prueba lo cuenta como falla porque mide el aro; no le bajé el nivel.
- `tinta-dia`: en `circulo.json` sus casos de noche quedan rotulados «de día» (el nombre de la variante lleva «-dia»); el 8,16:1 es el albaricoque de noche. Las cuentas están bien.
- Tinta, espacio y toques en la barra (espacio-lib, 8 px; toques ≥ 44), a 320, 390 y 440, día y noche, 4 pestañas: **24 de 24**.
- Visto fallar (`FALLA=1`, el dibujo de tinta en `--cr-muted`; `datos/circulo-falla.txt`): sale con 1. El dibujo da 2,02:1 de día y 1,34:1 de noche, y lo marca en los 18 casos.
- Capturas (22): `barra-tinta-{hoy,deudas,tu-plata,progreso}-{440,320}-{dia,noche}.png`, `barra-tinta-hoy-fila-440-{dia,noche}.png`, `barra-aro-{hoy,tu-plata}-440-{dia,noche}.png`. No capturé `tinta-dia` (solo medida); de día es igual a tinta y de noche igual al albaricoque.
- Lo que se ve: con tinta de día, el círculo oscuro pesa más que la pestaña elegida (índigo) y le compite. De noche el círculo crema es lo más claro de la barra y compite con la píldora celeste de la pestaña elegida. El albaricoque de noche se ve más tranquilo.

Opinión: me quedo con **tinta de día y albaricoque de noche**. Pasa 36 de 36, saca el segundo albaricoque de Hoy de día y de noche no compite tanto. Ojo: de noche Hoy sigue con dos albaricoques.
Si se quiere un solo color en los dos temas, iría el aro, que no agrega peso de día. La tinta pura de noche se ve peor que el albaricoque.

### 12b. Sin círculo (encargo 3, `data-lugar-circulo=sin`)

`sincirculo.js` (salida en `datos/sincirculo.txt` y `.json`). El dibujo aprobado va a 22 px (el tamaño de los dibujos de las pestañas), con trazo de 1,6 como ellas y en la tinta de las pestañas sin elegir. El rótulo no cambia. El relleno es el de las pestañas (6 px arriba, 4 a los lados, 5 abajo), así que el rótulo cae en la misma línea de base.

- **Alto de la barra: 69 px a 320, 390 y 440** (la 7.114 mide 63). No vuelve a 63 por los 8 px entre el dibujo y el rótulo («todo con su espacio»), que en la 7.114 son menos. Con el espacio de la 7.114 volvería a 63, pero dibujo y rótulo quedarían a 4–5 px y fallaría espacio-lib. Contra la barra con círculo (88 px) gana 19.
- Barra a 320, 390 y 440, día y noche, 4 pestañas en español, más 320 y 440 en inglés: **40 de 40**. Revisa espacio ≥ 8, toques ≥ 44, que nunca quede elegido, el rótulo en un renglón y la misma línea de base.
  - La primera corrida dio 0 de 40: copié el relleno de 8/6 px, las pestañas usan 6/5, y el rótulo quedó 1 px más abajo (820 contra 819). Lo arreglé.
- Contraste, Hoy, 9 anchos, español:
  - dibujo contra la barra **18 de 18** (peor de día 9,94:1, #343845/#F2ECE2; de noche 12,11:1);
  - rótulos de la barra **18 de 18** (peor «Hoy» elegido, 6,54:1, el mismo de la base).
- Visto fallar (`FALLA=1`, dibujo y rótulo en #DDD6C8 y sin espacio entre ellos; `datos/sincirculo-falla.txt`): sale con 1 y 98 fallas. El dibujo da 1,23:1 y el rótulo 1,27:1 de día, y marca «svg | «Anotar» 3 px pegado». Esa corrida es anterior al arreglo del relleno, así que también marcó la línea de base.
- Capturas (18): `barra-sin-circulo-{hoy,deudas,tu-plata,progreso}-{440,320}-{dia,noche}.png` y `barra-sin-circulo-hoy-fila-440-{dia,noche}.png`.
- Se ve: a 320, la píldora de la pestaña elegida queda justa alrededor de su rótulo («Tu plata» casi toca el borde). Viene de achicar las columnas para cinco lugares y pasa igual con círculo. espacio-lib no mide un texto contra el borde de su propia caja.

¿Se entiende que es un botón y no una pestaña? A mi juicio, no. Con el mismo peso, la misma tinta y el mismo lugar que las pestañas, se lee como una quinta pantalla, y al tocarlo no queda elegido, sino que sube una hoja: es lo que la persona no espera.
Es la forma más callada, pero pierde la señal de «acción». Si va, lo probaría con personas antes y, entre las que pasan 3:1, me sigue pareciendo más clara la tinta de día con albaricoque de noche.

### 12c. La píldora de la pestaña elegida (encargo 4)

`pildora.js` (salidas `datos/pildora.txt` y `.json`; antes del arreglo `datos/pildora-sin-arreglo.*`). En cada pestaña elegida mide tres cosas, en 9 anchos × 4 pestañas × español e inglés, de día, en las formas sin círculo, albaricoque y tinta (216 casos):
- el rótulo, medido en su tinta (canvas), a 8 px o más de cada lado de su píldora;
- la píldora a 4 px o más del borde de la barra;
- 8 px o más entre la píldora y la tinta del vecino.

La versión 1 se mide igual, como referencia, y no cuenta.

- **Sin arreglo: 165 de 216.** Falla en todos los anchos de 320 a 402 en español y de 320 a 393 en inglés (sin círculo en inglés, de 320 a 390). La versión 1 pasa el mismo criterio en todos.
- **Arreglo** en `lugar.css`, para todas las formas:
  - cada columna mide su contenido y el sobrante se reparte (`repeat(5,auto)` con `space-between`);
  - las pestañas llevan 9 px de relleno a los lados y 44 px de ancho mínimo, y «Anotar» lleva 8 px;
  - bajo 340 px: relleno de 8,25 px, la barra con 4 px de relleno a los lados (antes 6) y el círculo de las formas con círculo pasa de 48 a 40 px.
  - La letra sigue en 12 px y no se cortó ni se quitó nada.
- **Con arreglo: 216 de 216.** Pasaron por el camino tres corridas que fallaron:
  - con 8 px de relleno, «Progreso» quedaba a 7,8 px (la «o» se sale 0,2 px de su caja);
  - con 9 px de relleno y círculo de 40, a 320 en español «Tu plata» quedaba a 7,4–7,8 px de «Anotar»;
  - lo arreglé con los 8,25 px y los 4 px de la barra.
- **Las cuentas de 320 en español.** Hay 292 px adentro de la barra. Los rótulos miden: Hoy 23 (44 por el toque), Deudas 44, Tu plata 45, Progreso 53. «Anotar» mide 39 sin círculo o lo que mida el círculo.
  - Con 8 px de aire más un poco por la «o», 8 en «Anotar» y círculo de 48, faltan unos 6 px.
  - Por eso el círculo baja a 40 bajo 340 px. A 320 la barra con círculo mide 80 de alto, no 88.
  - En inglés cabe con el círculo de 48.
- **Vuelto a correr después del arreglo:**
  - `sincirculo.js` (alto, espacio, toques ≥ 44, nunca elegido, un renglón, línea de base): 40 de 40; dibujo 18 de 18; rótulos 18 de 18. Alto de la barra sin círculo: 69 px, igual que antes.
  - `circulo.js` sin capturas: tinta 36 de 36; espacio y toques de la tinta 24 de 24; albaricoque y aro igual que antes (27 de 36). Salida en `datos/circulo-e4.txt`.
- **Lo que la prueba no ve y se ve en la captura.** Con radio 999 la píldora es casi un círculo a 320 (57 de alto por 62–71 de ancho). El rótulo va abajo, donde la curva se mete unos 11 px.
  - Por eso, aunque tenga 8 px a los lados de la caja, «Tu plata» y «Progreso» todavía pisan la curva: la medida «a la altura del texto» da −2,9 px.
  - La versión 1 también da −1,1 px con esa medida, solo que se nota menos porque sus píldoras son más anchas.
  - **Propuesta medida, no capturada:** `data-lugar-pildora-radio=12` (el tercer radio del sistema, en vez de 999 solo en la pestaña elegida). Pasa 144 de 144 en sin círculo y albaricoque, y a la altura del texto queda 6,5 px en el peor caso (320 en español, «Progreso»): todavía menos de 8 a 320. Cambiar el radio de la pestaña activa lo decide Wil (SISTEMA: «999 para la pestaña activa»). Salida en `datos/pildora-radio12.txt`.
- **Capturas nuevas** (solo sin círculo):
  - `barra-sin-circulo-{hoy,deudas,tu-plata,progreso}-{320,360,440}-dia.png`;
  - `barra-sin-circulo-hoy-{320,440}-noche.png`;
  - `barra-sin-circulo-hoy-320-dia-en.png`.
  - Las de tinta y aro a 320 del encargo 2 son de antes del arreglo (círculo de 48): ya no muestran lo que hace el CSS de ahora.

## 13 · Vuelto a medir con el `lugar.css` de las 07:28Z (13 nov, 08:31Z a 09:42Z)

La revisión de entrega halló que tres cifras de arriba salían de corridas anteriores al arreglo de la píldora. Se volvieron a correr sin cambiar los scripts; las salidas llevan el sufijo `-0830` (y `sincirculo-0940.txt`) en `datos/`.

- Estado normal: 288 de 288. Círculo y dibujo a 3:1 o más: 54 de 72 (falla el círculo albaricoque de día, como antes).
- Largo, sin gastos y vacío: 432 de 432.
- Alto de la barra con círculo: 88 px de 360 a 440; **80 px a 320** (el círculo baja de 48 a 40 px bajo 340 px, en español y en inglés). La cifra «63 → 88 en todos los anchos» de arriba vale de 360 en adelante. Sin círculo: 69 px en los 9 anchos.
- Rótulo de la pestaña elegida contra la CURVA de su fondo, peor caso («Progreso», 320, español): −2,9 px con radio 999 en las tres formas; 6,5 px con radio 12 en las tres formas (ahora también «Círculo oscuro»). La versión 1 (lo aprobado): −1,1 px. `pildora.js` mide la caja y da 216 de 216 en las dos corridas.
- Antes del arreglo de la píldora fallaba de 320 a 402 px en español y de 320 a 390 o 393 en inglés.
