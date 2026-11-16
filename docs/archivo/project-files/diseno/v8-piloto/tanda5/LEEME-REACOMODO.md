# Tanda 5 · El reacomodo por área (14 nov 2026) · reglas comunes

Sos un agente que arma la maqueta del reacomodo de UNA área de Homecoming (PWA de finanzas para Costa Rica, un solo `app/index.html`). Otro agente arma otra área a la vez. El hilo de diseño revisa tu trabajo antes de que lo vea Wil (el dueño). Escribí todo en español.

Leé primero, completo: `../tanda1/LEEME-AGENTES.md` (carpeta de red, línea WEBP, nombres sin marca, «todo con su espacio», qué se entrega). Lo de abajo cambia algunas de esas reglas para esta tanda.

## Por qué existe esta tanda (palabras de Wil)
- 12 nov: «También mover funciones» antes de la beta. Criterio de la v8: «es orden lo que siento que le falta a homecoming y demasiada competencia interna».
- 13 nov 23:26Z: «tomando riesgos, pensando fuera de lo que hemos llevado en línea de diseño, utilizando las guías… de Apple, tener que innovar… no me has enseñado qué cambios realmente han sucedido, qué cambios se están proponiendo, qué acomodos. Por ejemplo, como lo de anotar y el botón, me pareció genial el hecho que tomaste la iniciativa y mostraste que anotar va a ser un botón y vamos a simplificar estas acciones… por favor no me mantengas a ciegas».
- 14 nov 00:28Z, al escoger la opción arriesgada de la bienvenida contra la segura: «Esos son el tipo de riesgos que yo quiero que tomemos. Hay que innovar.» y «Riesgo/innovación».
- 13 nov: «esos niveles de transición y de pulido es lo que estoy buscando» y «no quiero sloppyness».

Por eso cada área lleva DOS propuestas con nombre: una ordenada y una arriesgada. La arriesgada se construye con el mismo cuidado que la ordenada.

## Qué es una maqueta en esta tanda
- La base es la v8 REAL: `$HC_SCRATCH/wv8/app/` (rama del hilo que construye, commit 99b44bc7). Tu capa es CSS y JS que se inyecta con Playwright encima. No cambiés nada dentro de `wv8/` ni de `w114/`. No hay git: ni commits ni push.
- El «antes» es la 7.114: `$HC_SCRATCH/w114/app/`.
- Serví las dos carpetas vos mismo, cada una en un puerto tuyo (`python3 -m http.server <puerto> --bind 127.0.0.1` lanzado desde tu script y cerrado al terminar). `lib.js` de la raíz sirve de modelo (reloj fijo en 2026-11-11T10:00:00-06:00, `serviceWorkers:'block'`, ejemplo «base»), pero su URL sale de `HC_PUERTO`: copiá a tu carpeta lo que necesités.
- Para leer el código de la v8: `$HC_SCRATCH/idx-v8-leer.html` (las líneas de arte y de letra ya van recortadas). Para la 7.114: `$HC_SCRATCH/idx-nowebp.html`. NUNCA leás ni imprimás `app/index.html` directo; con grep, cortá con `cut -c1-300`. Las fuentes de la capa v8 están en `$HC_SCRATCH/wv8/v8/css/` y `v8/js/`.
- `export HC_SCRATCH=/tmp/claude-0/-home-user/ed6fd163-376d-57e1-9393-593cb13c290f/scratchpad` al inicio de cada comando.

## Lo que SÍ se puede en esta tanda (y en la tanda 1 no)
- Mover bloques y filas, juntar dos bloques, quitar de una pantalla una cifra o un botón repetido, y dibujar con código barras o líneas de interfaz (como el anillo de Deudas; no son ilustraciones).
- Un botón que sale de la vista sigue en la página, escondido, y la fila nueva lo toca (mismo mecanismo que `v8/js/11-anotar.js`). No reescribás funciones de la app.

## Lo que NO se puede
- Ninguna cifra nueva ni calculada distinto. Toda cifra que pintés sale de un nodo o de una función que la app ya usa para esa misma cifra; decí cuál.
- Ninguna frase nueva sin listarla. Buscá primero en el diccionario I18N una frase que ya exista. Si de verdad hace falta una nueva, ponela en la maqueta y anotala en «Texto nuevo propuesto» (español, inglés, dónde sale): Wil la vota. Máximo 3 por propuesta.
- Nada de marcas en datos nuevos. Los datos de ejemplo de la app no se cambian; si una captura muestra uno con marca, decilo.
- Ningún color nuevo: solo tokens que ya existen. Siete tamaños de letra, tres radios, cuatro pesos, espacios 4·8·12·16·20·24·32. Un solo botón albaricoque por pantalla. Letra Plus Jakarta Sans (ya viene en la v8).
- Lista de cosas a evitar (de Wil): degradados de adorno, vidrio para todo, tarjetas flotantes para todo, píldoras de más, docenas de cajas iguales, emojis como iconos, texto de mercadeo, animación de adorno.
- Movimiento: suave, una sola vez, 600 ms o menos, y nada se mueve con «reducir movimiento».

## Qué entregás (todo en tu carpeta)
1. `reac.css`, `reac.js` y, si hace falta, un archivo por propuesta. `data-reac="<propuesta>"` en `<html>` elige la propuesta.
2. `MEDIDAS-<carpeta>.md`, corto, con tablas que salen de scripts:
   - **Qué se quita y qué se mueve**: cada texto, cifra o botón, de dónde a dónde, y cómo llega la persona ahora.
   - **Toques**: por cada función de la pantalla, toques desde la pestaña antes (v8 de hoy) y después, con clics reales, y comprobando que abre la MISMA hoja o pantalla (huella de texto).
   - **Cifras repetidas**: por cada monto visible, cuántas veces sale en la pantalla, antes y después.
   - **Largo**: bloques y alto total de la pantalla a 440 y a 320, antes y después.
   - **Texto nuevo propuesto**, **dudas**, y **no comprobado en** (iPhone y Safari siempre).
3. `medir.js`, que sale con 1 si algo falla. Anchos 320, 360, 375, 390, 393, 402, 414, 430, 440; día y noche; los estados de tu encargo. Comprueba: nada fuera de pantalla, cortado ni encimado; toques de 44 × 44 o más; contraste (texto 4,5:1; lo demás 3:1; `contraste8.py`); «todo con su espacio» con `../../espacio-lib.js` (8 px); y «no se pierde nada» contra la v8 de hoy con lista de permitidos EXACTA (cada cosa que sale, con su cuenta y su porqué). Vela fallar con un sabotaje por regla y decí qué imprimió.
4. Capturas en `capturas/`, alto completo, a 440, 390 y 320, día y noche: `antes-7114-…`, `v8-hoy-…`, y una por propuesta y estado. Nombres claros.
5. Cuadros del movimiento, si lo hay, cada 100 ms a 440 de día.
6. Informe final corto: qué hiciste, «X de Y» de cada prueba, qué decisiones necesitan a Wil (máximo 3, con la que recomendás), defectos que quedan, qué no comprobaste, y hora de inicio y de fin (`date -u`). Cada número sale de un script.

Guía de tiempo: 120 minutos. Si no terminaste, entregá lo que haya y decí qué falta. No bajés una prueba para que pase. No inventés texto para llenar un hueco.
