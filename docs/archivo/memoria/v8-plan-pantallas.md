---
name: v8-plan-pantallas
description: Orden para rediseñar las pantallas que faltan de la v8 (corregido 12 nov 2026 20:15Z): bienvenida de segunda, hojas por familias, voto en bloque diario
metadata:
  type: project
  modified: 2026-11-12T20:10:15.935Z
---

- Wil, chat principal, 12 nov 06:01–06:02Z: pide las opciones de cómo se van a ver las otras pantallas y «vamos paso a paso con las decisiones».
- PLAN APROBADO por Wil 12 nov 20:08:24Z («ok», cmsg_0133ZathTTJuAGqCPyYETvPG2QjUDP2gC3UWqjbJp1pS3g, a la propuesta de la directora cmsg_0133ZathTTJuAGqCPyYETvPGBmywjM5VtLQjLKAzGCJpNF): Fable se dedica solo al reskin v8 mientras dure su reset; termina las hojas y las muestra LADO A LADO con preguntas en tarjeta; App sigue con la v7.115; Wil vota en bloque una vez al día; la beta sale con el reskin solo si las pruebas pasan en verde, si no sale con la v7 y el reskin entra después.
- Wil 20:09:25Z (cmsg_0133ZathTTJuAGqCPyYETvPGGdyoZg4UeEAL7tLicwsQah): «otra cosa que va a cambiar entonces es la pagina de bienvenida… la que tenemos ya no hace match con el app».
- Aprobado hasta el 12 nov: las 4 pestañas (Vidrio con crema, accesos solo en Hoy, 32 px, «?» arriba), fondo «brillo suave», título grande bajo la barra (22 desde 390 px), tonos claros del anillo, hoja «Lo que debés, deuda por deuda» ([[v8-ronda10-centro-anillo]]).
- ORDEN dicho a la directora 20:15Z (falta que Wil confirme el voto por familia):
  1. Hoja de un gasto del año (ronda 11, en marcha).
  2. Bienvenida y las 3 preguntas (la casa tica se queda: arte aprobado).
  3. Armá tu plan (5 pasos).
  4. Hojas por familias: una muestra por familia lado a lado; la regla aprobada se aplica a las demás y solo vuelven a Wil las que no calcen.
  5. Ajustes y respaldo.
  6. Logros, álbum, recorrido, confirmaciones y avisos.
- INVENTARIO (código de la 7.114): unas 50 hojas (57 funciones `sh*`, ~40 títulos). Familias: (a) solo leer con una cifra: total y gasto (hechas), «Historial de pagos», «Tus intereses», «Tus cuotas», «Por día», «Por quincena», «Pagos de este mes», «Pagos hasta el {date}», «Entradas y salidas», «Cuánto del camino llevás»; (b) con campos: «Anotar un pago extra», «Cuánto pago al mes», «Gasto del año», «Lo básico», deuda, «Moneda», «Anotar a mano», «Pegar lo del banco», «¿Y si…?», «Ya pagué»; (c) elegir: «Color y emoji de {group}», color de deuda, «¿Cuál me conviene?», «Qué podés mover», «Cuánto va a cada grupo», «¿Querés ahorrar? Acá te ayudo»; (d) «Ajustes», «Tus datos», «Más», «Datos de ejemplo», «Tu respaldo», «Tu clave de rescate», «Confirmá tu clave», «Traer tus datos», «Conectar otro teléfono»; (e) «Tu álbum», logros, sticker de cerca; (f) sueltas: «Ponela en tu inicio», «Contanos», «Tus pagos en el calendario», «Presupuesto PRO».
- Sueltos: dos arreglos de Tu plata a 320 px (hechos, sin mostrar; [[v8-ronda5-espacios]]), dónde vuelve el arte en las hojas, textos repetidos.
- Reglas: un dato manda por pantalla; un solo botón albaricoque; 7 tamaños, 3 radios, 4 pesos; ninguna frase nueva sin el sí de Wil; cada cambio con su antes y después en UNA imagen; medir en 9 anchos (320–440) y con estados tocados.
- Construir de verdad: rama propia, hilo nuevo con pase escrito, permiso expreso de Wil para commits. Nada está en git.

**Why:** Wil quiere ver antes de decidir y el tiempo de la beta no da para 50 votos.
**How to apply:** bloque diario de hasta 4 preguntas en tarjeta; lo que solo aplica reglas aprobadas se cuenta sin preguntar. Ver [[v8-rediseno-direccion]].
