# Notas de App, 29 oct 2026 (hilo «Rediseñar la página de Progreso»)

Lo que encontré hoy y le sirve al rediseño de pantallas completas (Diseño) y al próximo hilo de App. Base: v7.80.1 en beta-prueba (ce42b63d).

## Total sobre el teclado («Cuánto va a cada grupo», `shBgSplit`)
- El total «Lo básico al mes» (`#bgSum`) **ya se actualiza con cada tecla** (listener de `input`). El problema es solo que el teclado de iOS y su barra ˄ ˅ ✓ lo tapan: miden unos 378 de los 956 puntos (captura de Wil, 15:20Z).
- Fotos A (pegado encima del teclado) y B (fijo arriba): `/mnt/project-files/app/teclado-29oct/`. Guiones: `docs/investigacion/2026-10-29/teclado/`. **Wilmer eligió A en la tarjeta (15:48:00Z, «A · Encima del teclado»).** Se construye con la pantalla completa de Diseño, con el spec primero. **Vale también en pantalla completa:** el teclado tapa igual el final de la pantalla.
- Las dos necesitan `visualViewport`, porque iOS no achica la ventana con el teclado y corre la pantalla. Hay que comprobarlo en el iPhone.
- «Hoy tenés {amount} de lo básico» (`bg_now`) es lo guardado. Recomendé que no se mueva.

## Por qué se cerró la hoja al bajar
- El arrastre para cerrar arranca cuando `sh.scrollTop` es 0 (`touchstart` de `#sheet`). Si la lista ya está arriba, bajar el dedo cierra la hoja. Una pantalla completa con Atrás lo evita.

## «Pegar lo del banco» (video de Wil, 15:35Z)
- `pfPaste` llama `navigator.clipboard.readText()`. iOS muestra su burbuja «Paste» al lado del botón, y Wil no la tocó. Después de unos 2 s se abrió la hoja (`shPaste`).
- En la hoja, mantener apretado el cuadro no mostró «Pegar». La causa no está comprobada: puede ser lo copiado o iOS. Le pregunté a Wil si tenía algo copiado.
- Con el cuadro vacío, «Anotar» dice «No encontramos el monto en lo que pegaste» (`pf_noread`). Está mal.
- Arreglo chico propuesto, sin construir: quitar `readText`, abrir la hoja con el cuadro listo y avisar cuando el cuadro está vacío (texto nuevo). Calculo 1 a 2 h. Diseño pregunta si sale de la beta.

## Progreso
- Borrador, crítica de Fable y tanda: `docs/investigacion/2026-10-29/progreso/` y `/mnt/project-files/app/progreso-29oct/`. Tanda enviada a Wil a las ~15:45Z: «1A 2A 3A 4A» son las recomendadas. Espera su respuesta.
- La hoja de cada deuda (`shHist`) no muestra su fecha de fin. La fecha por deuda solo sale en el paso 5 de Armá tu plan.

## Desfases que vi al arrancar
- `docs/MEMORIA-CORTA.md` de esta rama sigue en la v7.70.4 (28 oct). El handoff del 29 oct (v7.80.1) está solo en `/mnt/project-files/app/handoff-2026-10-29-app.md`, no en git.

## «Probá esto» de la v7.80.1 (salvaguarda 5, enviada a Wil ~15:50Z)
1. Montos por grupo y la suma en «Lo básico al mes».
2. Un gasto de ₡5,000 en Comida baja la cajita. «Lo que te queda» no cambia mientras el gasto quepa en el grupo (6u B9).
3. «Ver los 3 gastos ›» sale solo con 3 o más gastos (1A).
4. Cuando no alcanza, «Tu mes» muestra «No alcanza por» y «Qué podés mover ›» (4A).
La versión siguiente no sube a beta-prueba sin la prueba de Wil o su «seguí».
