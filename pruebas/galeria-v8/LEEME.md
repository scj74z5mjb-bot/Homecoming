# Galería de estados de la v8

Salvaguarda 4 de Wil (29 oct, P034, unida a P045): datos de prueba fijos para cada estado, fotos a 440 px de día y de noche de todas las hojas y pantallas, y el revisor mira la galería entera. Ajuste de Wil del 6 nov 19:38:34Z: la galería entera se saca **solo antes de subir a beta-prueba**; en los pasos intermedios, solo fotos de lo que cambió (`VISTAS=` y `ESTADOS=`).

Nada de esta carpeta toca la app ni los módulos de la v8: abre `app/index.html` como archivo, con el reloj fijo (miércoles 11 nov 2026, 10:00 en Costa Rica) y los datos del estado ya guardados en el teléfono.

## Cómo se usa (desde `pruebas/galeria-v8/`)

```
export NODE_PATH=$(npm root -g)
node galeria.cjs        # las fotos: unos 29 min con 4 a la vez (TRABAJOS=4) en un contenedor de 4 núcleos (14 nov: 3354 vistas, 2550 con foto y 804 «no aplica», 2932 fotos)
python3 pagina.py       # la página para el teléfono: salida/pagina/index.html + salida/pagina/s/*.webp
node comprobar.cjs      # la prueba: sale con 1 si la galería no está completa o no es de esta app
```

Para una parte: `ESTADOS=base,pro VISTAS=month,total TEMAS=light node galeria.cjs` (comprobar.cjs dice entonces «corrida parcial»). `ESCALA=2` saca las fotos al doble (pesan 4 veces más). `BARRIDO=0` salta el barrido de toques. `APP=ruta` fotografía otro `index.html`. `JUNTAR=1` rehace solo lo pedido y lo junta con la corrida anterior, para mirar lo que cambió en un paso intermedio. Cada fila lleva la huella de la app, de los scripts y de los datos de su estado: si algo de eso cambió, las filas viejas quedan y `comprobar.cjs` falla hasta la corrida entera. Antes de subir a beta-prueba, la corrida entera sin `JUNTAR` (borra las fotos de antes). `SALIDA=carpeta` escribe en otro lado. Si Chromium no está en la ruta por defecto: `CHROME=/ruta/al/chrome`.

`salida/` no va a git (`.gitignore`).

## Qué hay

| Archivo | Qué hace |
|---|---|
| `catalogo.cjs` | Los 19 estados y las vistas: cada hoja, pantalla, pestaña, paso de Armá tu plan, paso de cada recorrido, pantalla de la bienvenida, confirmación y error de campo, con cómo se abre y cuándo aplica. `FUERA`: lo que el código tiene y no se fotografía, con la razón. |
| `datos/<estado>.json` | Los datos fijos de cada estado. Los hizo `hacer-datos.cjs` una vez, desde los ejemplos de la app y desde la bienvenida recorrida con toques reales; después quedan quietos. Sin marcas (P130): «Préstamo Popular», «Tarjeta Credix», y «Celular en Gollo» de los ejemplos se cambiaron por «Préstamo personal», «Tarjeta» y «Celular a cuotas». El gasto del año «Riteve» se queda como en la app (Wil, 14 nov). |
| `hacer-datos.cjs` | Rehace `datos/`. Solo si cambia la forma de los datos de la app; revisar el diff antes de subir. |
| `galeria.cjs` | Saca las fotos. Para cada estado × tema abre la app, y para cada vista vuelve al estado guardado, la abre y la fotografía; si lo abierto se desliza, saca más partes hacia abajo (hasta 6). Escribe `salida/resultado.json` (cada estado × vista × tema: con foto, «no aplica» con su razón, o falla) y `salida/barrido.json`. |
| `pagina.py` + `pagina.html` | Arma la página: cada vista con día y noche lado a lado, «Por estado» o «Por hoja», tocar una foto la abre grande (día o noche). Las fotos idénticas en varios estados se guardan una vez y dicen «igual que en …». Las fotos van juntas en pliegos WebP para que un Artifact las admita (tope de 511 archivos). |
| `comprobar.cjs` | La prueba (abajo). |
| `esperado.json` | Qué muestra cada vista (el id de lo abierto) y en qué estados sale, de la última galería revisada. Si la app cambia a propósito: mirar la galería, `ACTUALIZAR=1 node comprobar.cjs` y revisar el diff en git. |

## Los estados

El PRO prendido cobra por quincena, para que salga la hoja de la quincena.

Los 9 que pidió la directora (14 nov 07:50Z): **no alcanza**, **PRO prendido**, **PRO apagado** (dos: nunca prendido, y prendido y vuelto a apagar con grupos guardados), **sin datos**, **error** (dos: el teléfono no guarda; los datos guardados están rotos), **primer uso**, **con cuotas**, **con ahorro en 0**, **fila mayor que el ingreso** (lo básico ₡1,600,000 con ₡1,450,000 al mes).

«No alcanza» es el ejemplo «tight» de la app: le llegan ₡650,000 y lo básico (₡450,000) más las deudas (₡243,000) dan más; Hoy y Tu plata dicen «No alcanza por ₡43,000». En Deudas no se ve: el pago al mes sí cubre los mínimos.

Los que salieron del código: «Recién llegado» (lo que deja la bienvenida: una sola deuda «Todas mis deudas»), los 7 ejemplos de `demoData` (base, tight, cuotas, house, small, cards, split), deudas terminadas, inglés y dólares.

## La prueba (`comprobar.cjs`)

- **A. Cobertura contra el código.** Saca de `app/index.html` (sin la línea `const WEBP=`) cada `function sh…`, cada pantalla de `PANT` (con las 3 que agrega la v8), cada recorrido de `TIPS`, cada campo de `SET_F`, las pestañas de la barra, «Anotar», Armá tu plan y la bienvenida. Falla si alguno no tiene vista ni está en `FUERA` con razón, o si `FUERA` nombra algo que ya no existe.
- **B. Estados.** Están los 9 pedidos y cada archivo de datos cumple lo que su estado promete (por ejemplo, en «No alcanza» lo de las deudas al mes es menos que los mínimos más las pólizas).
- **B también lee la pantalla:** en «No alcanza» y en «Fila mayor que el ingreso», la foto de Tu plata (y de Hoy) tiene que decir «No alcanza por».
- **C. Sin marcas** en `datos/` (lista de bancos, tiendas y servicios; «Riteve» se permite porque Wil aprobó que se quede como en los ejemplos de la app).
- **Centinelas.** Armá tu plan y cada recorrido tienen un paso de más (`centinela`). Si ese paso sale con foto, la app ganó un paso y la prueba pide agregarlo.
- **D. Fotos.** Son de esta misma app, scripts y datos (huella por estado), la corrida fue completa, cada estado × vista × tema tiene foto o «no aplica» con razón, ninguna falla, ningún error de consola, cada foto mide 440 × 956 por la escala, día y noche dicen lo mismo, y cada vista de datos sale en al menos un estado. Además:
  - cada foto se llama como su fila y es la que se sacó (sha); no hay fotos sueltas de otra corrida ni filas de vistas que ya no existen;
  - cada foto muestra lo que su vista promete: el paso de Armá tu plan, el paso del recorrido y la pestaña los fija el catálogo (`idEs`); las hojas y confirmaciones, `esperado.json` (la clave `SHCUR.k` de la app o la clave del diccionario de su título);
  - cada vista sale en los mismos estados que en `esperado.json` (un «no aplica» que aparece de pronto falla);
  - dos vistas distintas no tienen las mismas fotos en un estado, salvo las de `IGUALES` (la primera deuda es la tarjeta, etc.).
- **E. Barrido.** Toca cada cosa visible de las 4 pestañas en cada estado de datos y anota qué abre; falla si algo de eso no tiene foto en ese estado.

Para verla fallar: `FALLA=1` saca «Pagos de este mes» del catálogo (falla A), `FALLA=2` mete «Tarjeta Credix» en los datos (falla C), `FALLA=3` cambia la huella (falla D). `CAMBIAR=a` a `CAMBIAR=e` repiten lo que hizo la revisión del 14 nov a una copia de la galería (fotos de otra vista, un «no aplica» falso, una foto cambiada, una vista que ya no existe, datos de antes): cada una hace fallar D.

## Qué hace el revisor

Abre la página (o `salida/fotos/`) y mira la galería entera, estado por estado, de día y de noche. `comprobar.cjs` en verde dice que la galería está completa; no dice que se vea bien. Eso lo dice el revisor.

## Lo que no está comprobado

- **No es un iPhone.** Son fotos de Chromium en una computadora con la letra del contenedor; Safari, la letra del teléfono (SF Pro) y el desenfoque del vidrio pueden verse distinto. Lo último lo mira Wil en su iPhone.
- **Movimiento reducido.** Las fotos se sacan con `reducedMotion: reduce` para que salgan iguales cada vez: los carretes y las animaciones salen en su cuadro final.
- **«Logro nuevo»** se esconde en las fotos (sale cuando quiere); solo se ve en «Error: el teléfono no guarda», donde el aviso es lo que se mira (y la vista comprueba que sea «No se pudo guardar en este teléfono.» y que lo anotado haya entrado).
- **La página en Safari.** Son unos 170 pliegos WebP de hasta 7 MP (unos 50 MB), que bajan al acercarse. No está medido cuánta memoria aguanta Safari en el iPhone al recorrer la galería entera.
- **Lo que dice cada foto.** `comprobar.cjs` sabe qué hoja o paso quedó abierto y que no es la foto de otra vista; no lee cada cifra. Eso lo mira el revisor.
- **Una sola deuda por tipo.** Las hojas de una deuda se fotografían con la primera de cada tipo (tarjeta, préstamo con póliza, compra a cuotas), no con todas.
- **Respaldo cifrado** (`shSync…`) y **«Pegar lo del banco»** (`shPaste`): apagados en la beta (spec 6bl.5 y 6az.8), fuera de la galería. Si «Pegar» deja de depender de `HC_PEGAR`, `comprobar.cjs` falla.

## Agregar algo

- **Una hoja nueva:** una línea `hoja('id', 'Nombre', 'shAlgo()', { en: 'pestaña', aplica: 'condición', cubre: ['shAlgo'] })` en `catalogo.cjs`. Si `comprobar.cjs` la pide, es porque la app la tiene y la galería no.
- **Un estado nuevo:** una fila en `ESTADOS`, cómo se hacen sus datos en `hacer-datos.cjs`, y lo que promete en `PROMESA` de `comprobar.cjs`. Correr `SOLO=<id> node hacer-datos.cjs`.
