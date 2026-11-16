# Navegación y cajitas (P045 y P104): análisis para cerrar la beta

9 nov 2026. Solo lectura sobre el extracto de la v7.112. No se construyó nada.
Abreviaturas: SPEC = `v7112/docs/HOMECOMING-v7-SPEC.md`; APP = `v7112/app/index.html`; PEND = `PENDIENTES.md` (las tres en el scratchpad de la sesión).

## Resumen

- **P045:** los pasos 1 a 5 están construidos. El paso 6 se construyó (v7.101) y Wil lo paró el 5 nov; lo reemplazó lo que él eligió ese día (fila P104). Queda un cabo de código: la hoja del gasto anotado («Súper») sigue con cajita, y Wil dijo «sin cajita me gusta como queda». Y queda su mirada en el iPhone («luego decidimos»).
- **P104:** las cuatro hojas de 6ba.4 eran ideas para **agregar** cajitas. Después del 5 nov la dirección es la contraria. Hay camino sin texto nuevo: dejarlas como están. Cerrar así es descartar una parte de la fila, y eso lo dice Wil.
- Ninguna de las dos bloquea la beta.

## Hechos

### P045, paso por paso (v7.112)

| Paso | Qué era | Estado | Fuente |
|---|---|---|---|
| 1 | «Pegar» (v7.80.2) | Construido y escondido. Wil, 4 nov 21:19:02Z: «Esconderlo hasta después» | APP l.940 (`SW_PEGAR=window.HC_PEGAR===true`), l.2610–2613; SPEC 6az.8 |
| 2 | Base de pantallas completas | Construido. Una sola lista `PANT` con 17 nombres | APP l.3108; SPEC 6v (l.3843–3915) |
| 3 | Las 20 pantallas y el total arriba del teclado | Construido (v7.99) | APP l.550–555 y l.3173–3184; SPEC 6aw (l.4962–4995) |
| 4 | «Lo que trae el PRO» y su recorrido | Construido (v7.100). Tres pasos, porque Pegar está escondido | APP l.2859; SPEC 6az (l.5015+) |
| 5 | Progreso | Construido (v7.82 y v7.111) | APP l.2726 (`#tuLista`), l.2856; SPEC 6w y 6cb |
| 6 | 16 hojas en cajitas | Construido en v7.101, parado por Wil y rehecho sin cajitas | SPEC 6ba.7–6ba.10, 6bb, 6bc |

- Wil paró el paso 6 el 5 nov 06:19:15Z: «dale para y revisemos mejor» (PEND l.55 y l.222).
- De las 16 filas del inventario (SPEC 6ba.3), en la v7.112:
  - Número grande y renglones, sin cajitas: pagos de este mes, qué podés mover, historial de pagos, ¿cuál me conviene?, por día, «Lo gastado» (2 filas). SPEC 6ba.7 y 6ba.8. Aparte de las 16, la ronda 3 pasó cinco hojas más a renglones (6ba.9).
  - De vuelta a como estaban en la v7.100: la dona con una deuda, el grupo del presupuesto, el álbum. SPEC 6ba.8.
  - Sin tocar: `shBgSplit` y `shEss` (son formularios; Wil, 29 oct: los formularios quedan como campos, DECISIONES NAV-FORMS l.247), `shInst`, `shYearlyAgain`, `shMore`.
  - **Con cajita todavía: solo `shGasto`.** APP l.2596–2597 (`<div class="cajitas uno" id="gastoCaj">`).
- Palabras de Wil sobre esa hoja, 5 nov 06:47:34Z (hilo de Diseño; copiadas en PEND l.222): «Super se puede cambiar todo bien sin cajita me gusta como queda».
- El spec la dejó pendiente: 6ba.8 (l.5121) dice que `shGasto` «se queda con su cajita de 6ba.3 7» y que espera el sí de Wilmer. La prueba `gasto-pro` de `pruebas/v7101test.py` (l.779–784) hoy exige la cajita.
- Hubo un cruce de nombres en la ronda 3. SPEC 6ba.9 c (l.5131): «El encargo decía `shGasto`, pero `shGasto` es un gasto anotado del PRO; sigue con su cajita de 6ba.3 7 (la maqueta tampoco la cambia)». Se cambió `shYearlyView` y `shGasto` quedó igual.
- El patrón sin cajita ya existe y no pide texto: `mxHero` (APP l.2233) con el rótulo `f_amount` («Monto»), el monto y la fecha.

### P104 y las cuatro hojas de 6ba.4 (SPEC l.5145–5149)

El título de 6ba.4 es «Para Wilmer: necesita texto nuevo (no se hizo)». Las cuatro:

| Hoja | Idea de 6ba.4 | Texto nuevo que pedía | Hoy en la v7.112 |
|---|---|---|---|
| Lo que debés, deuda por deuda (`shTotal`) | Cajita «La más grande · Carro · 57%» | Rótulo «La más grande» / "The biggest" | Frase `tot_biggest` o `tot_half`, que cambia al tocar el anillo (APP l.1241, l.2368) |
| Gasto del año ya pagado (`shYearlyAgain`) | Cajita «Pagado ✓ · fecha» y la pregunta sola | «¿Es otro pago?» / "Is this a new payment?" | Una frase con la fecha y la pregunta, `yv_again_q` (APP l.3973–3974) |
| Más (`shMore`) | Acortar tres avisos largos | Tres frases nuevas, ES y EN | `set_demo_hint`, `set_demo_hint_own`, `data_hint` (APP l.4062–4066) |
| Ponela en tu inicio (`shInst`) | Tres pasos en cajitas numeradas | Rótulos para cada paso | Título y cuatro párrafos; los pasos salen de 6ar, de las grabaciones de Wil (APP l.2827) |

- Para la primera Wil ya habló: 5 nov 06:47:34Z, «dona queda tal cual». La prueba `total-igual` ya exige que la dona con varias deudas sea igual a la v7.100.
- Las otras tres no tienen respuesta de Wil. Busqué `6ba.4` en PENDIENTES, DECISIONES y los avisos del tablero: solo aparece en la fila P104.
- La dirección del 5 nov es quitar cajitas de lo que solo se lee. Wil, 07:16:17Z: «es bonito darle un refrescamiento con estos nuevos criterios que tenemos de hacer que se vea menos AI».
- DECISIONES.md no tiene filas del 4, 5 ni 6 de noviembre (tampoco en la rama del tablero ni en la de Diseño). Lo que Wil decidió el 5 nov vive en la fila P104, en el spec (6ba.7–6ba.10 y 6bb) y en el chat.

## Decisión por fila

### P045: cerrar con lo construido y quitar la última cajita

- **Decisión:** los pasos 1 a 5 se dan por hechos. El paso 6 se cierra como «reemplazado por P104». Lo único que se construye: `shGasto` pasa al número grande con su fecha, sin cajita, con el mismo `mxHero` de las otras hojas. Cero texto nuevo.
- **Razón:** es la única hoja de solo lectura que quedó distinta, y Wil ya dijo «sin cajita me gusta como queda».
- **Necesita a Wil:** sí, pero solo para mirarlo en el iPhone. Él dejó eso para después: 29 oct 18:21:59Z, «hagámoslo y luego decidimos» y «Luego veo si hay que agregar otras como hoja… devolverlas a pantalla completa o hacer el cambio» (PEND l.55 y P046, l.214). No encontré que ya lo haya dicho.
- **Pregunta:** «Ya están las pantallas completas. ¿La navegación queda así o querés cambiar alguna de lado?» Opciones: **Queda así** (recomendada; se cierra P045 con P046) · **Cambiar alguna** (decís cuál; es una línea en la lista `PANT`) · **Verlo después de la beta** (la fila sigue abierta y no frena nada).
- **Trabajo que falta:** spec primero (cambiar la línea de 6ba.8); la hoja; darle vuelta a la prueba `gasto-pro`; subir el caché; enlace de prueba; actualizar la fila en PENDIENTES.
- **Prueba que puede fallar:** en `shGasto('x1')`, cero `.cajita`; un `.mx-hero` con el rótulo `f_amount`, el monto 35 000 y la fecha de `dateWords`; sin desborde a 320 y 390, ES y EN, día y noche. Con la v7.112 falla porque hay una cajita. La escribe otro, no quien arma la hoja.
- **Bloquea la beta:** no. **Tamaño:** S.
- **Riesgo:** leer mal la frase de Wil. Se baja mostrándole la hoja en el enlace de prueba antes de pasarla al enlace que ya usa.

### P104: pregunta para Wil (una sola)

- **Decisión propuesta:** las cuatro hojas quedan como están y la fila se cierra. Sin texto nuevo.
- **Razón:** las cuatro ideas agregaban cajitas, y el 5 nov Wil pidió lo contrario; la dona ya dijo que queda tal cual.
- **Por qué va a Wil:** cerrar sin hacerlas es descartar una parte de la fila.
- **Pregunta:** «Quedan cuatro hojas que solo cambiarían con texto nuevo: la dona, el gasto del año ya pagado, Más y "Ponela en tu inicio". ¿Las dejamos como están y cerramos?»
- **Opciones:**
  - **Quedan como están** (recomendada). Cero trabajo y cero texto nuevo. La fila se cierra.
  - **Acortar solo los avisos de «Más».** Tres frases nuevas en español y en inglés, con tu sí a cada una. Tamaño S. Borrador:
    - `data_hint`: «Solo están en este celular. Descargá un respaldo cada tanto.» / "Only on this phone. Download a backup now and then."
    - `set_demo_hint`: «Son datos de ejemplo. Elegí otro caso; lo que cambiaste se reemplaza.» / "This is sample data. Pick another case; your changes are replaced."
    - `set_demo_hint_own`: «Un ejemplo reemplaza tus datos. Antes descargá un respaldo, más abajo.» / "A sample replaces your data. Download a backup first, below."
  - **Hacer las cuatro como decía 6ba.4.** Texto nuevo en las cuatro, tamaño M, y vuelve a poner cajitas donde el 5 nov se quitaron.
- **Prueba que puede fallar** (si quedan como están): las cuatro hojas sin `.cajita` y con sus frases iguales a las del diccionario de la v7.112, y el caso `idioma` sin claves nuevas. Falla si alguien les mete cajitas o cambia una frase.
- **Bloquea la beta:** no. **Tamaño:** nada con la recomendada.
- **Riesgo:** bajo. El aviso `set_demo_hint_own` avisa que cargar un ejemplo reemplaza los datos; acortarlo le quita «Con Restaurar un respaldo volvés a lo tuyo». Por eso no recomiendo tocarlo esta semana.

## Lo que no pude comprobar

- **No comprobado en pantalla:** no abrí las hojas en Chromium. Leí el código y el spec. Cómo se ven hoy `shGasto` y las cuatro de 6ba.4 sale de eso, no de capturas nuevas.
- **No comprobado en iPhone:** nada de esto. El spec lo dice igual en 6aw, 6ba.7–6ba.10 y 6bb (el teclado de verdad, el aire del número grande, las hojas a pantalla completa).
- **No comprobado: la galería con datos de prueba** (P034: «No alcanza», sin datos, con error). La fila está unida a P045 y no la revisé.
- **La frase de Súper se puede leer de dos formas.** La leo como «cambiala, sin cajita me gusta». El tablero la leyó igual (PEND l.222: «Super se cambia, sin cajita»). El spec la dejó esperando el sí. No encontré una respuesta posterior de Wil que nombre esa hoja.
- **`PANT` tiene 17 nombres y el spec 6v lista 15.** Los dos de más son `intereses` y `yrlist`. No busqué en qué sección se agregaron.
- **P107** (la hoja que se parte con el teclado en «Cuánto va a cada grupo») toca el paso 3, pero es otra fila y no la analicé aquí.
- No corrí ninguna prueba. Las pruebas que propongo no existen todavía.
