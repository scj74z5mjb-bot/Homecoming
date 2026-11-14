# Mapa de alcance de la beta v8 (14 nov, 16:30Z)

Sacado de la fuente: `PASE-V8.md` (filas 1 a 35), `docs/PENDIENTES.md`, el git de `claude/project-thread-lni42k` (constructor 1), `claude/v8-paralelo` (constructor 2), `proto/v7116` y `beta-prueba` (fetch 16:10Z), y los informes de Revisión del 14 nov. «Construida» y «probada» salen del mensaje de cada commit: no corrí las pruebas.

## La respuesta corta

Lo que votaste hasta las 07:42Z de hoy ya está casi todo construido: 34 de las 35 filas de `PASE-V8.md`. Lo que dispersa no es lo votado. Son cuatro frentes abiertos que no tienen fecha de cierre:

1. **Hoy, Progreso y el recorrido rediseñados.** No están votados ni construidos. El plan del 12 nov no los traía: PASE §4b dice «Nada de P045 (…Progreso…)».
2. **Pasar la v7.115 y la v7.116 a la v8.** No empezó. La rama `claude/v8-port-v7116` no existe y la v7.116 no ha subido.
3. **Juntar las dos ramas de la v8.** `v8-paralelo` tiene 34 commits que `lni42k` no tiene. Juntarlas choca en `app/index.html` y en el spec (comprobado con `git merge-tree`).
4. **El peso de la app (C1).** Tarda 50 s en abrir con 4G lento. Bloquea la beta y espera tu decisión.

Volver los escenarios (P138) a después de la beta (16:09Z) acerca la beta.

## 1. Qué se aprobó para la beta (plan del 12 nov)

- 12 nov 20:08:24Z, «ok» al plan: beta con la v8. Primero Vidrio, después el reacomodo.
- 12 nov 20:14:01Z (tarjeta, según la directora): el reacomodo va antes de la beta (PASE §4b).
- Filas 1 a 13 de PASE (Vidrio), votadas el 12 nov.

## 2. Construido, con su commit

| Qué | Fila | Rama y commit | Prueba (según el commit) |
|---|---|---|---|
| Vidrio, bienvenida, Armá tu plan, «Anotar» en la barra, letra, logo | 1–26, 28–30 | lni42k (12–14 nov) | una prueba por fila |
| Íconos por lugar | 27 | lni42k b50a68be | sí |
| Deudas «El camino a casa» | 31 | lni42k ed24f82d, f08a8042 | camino.cjs, tourtest |
| Cuotas «pagado el N» | 32 | lni42k ea158543, 71ef7899 | cuotaspagado.cjs |
| «¿Y si…?» «Deslizar y ver» y su tope | 33 | v8-paralelo 76d35dd0, d13ee7d0 | ysi.cjs 10877 de 10877 (7efe1950) |
| Tu plata «Barritas con porcentaje» | 35 | v8-paralelo 5614cb76 | tuplata.cjs 17708 de 17708; 4 puntos votados esperan a Diseño |
| Términos y privacidad (P139) | — | v8-paralelo dd1fb1a7, 67666923 | politica_vs_codigo.py |
| Encuesta aprobada (P119) | — | v8-paralelo c79f3f74 | sí |
| Arreglos que bloqueaban: tasa en blanco (H1) y dos copias (H2) | — | lni42k cf48d9f9, 7e216f1f | doscopias.cjs 15 de 15 |
| Seguridad S1, S2, S3 | — | lni42k 95726abd, ce4341e2, bcb7073e | csp.cjs y otras |
| Galería de estados (herramienta de prueba, no se ve en la app) | — | lni42k 574fc6bf | comprobar.cjs |

## 3. Qué falta para la beta

| Qué | Estado | Espera de |
|---|---|---|
| Fila 34 «El plan primero» | votada; «NO CONSTRUIR TODAVÍA»: la segunda y la tercera revisión hallaron errores | Diseño, después verla vos |
| Hoy, Progreso, Ajustes y el recorrido | tres propuestas cada uno, en revisión | tu voto |
| Pasar la v7.115 y la v7.116 a la v8 | sin empezar; antes, subir la v7.116 | App |
| Juntar `v8-paralelo` con `lni42k` | choca en 2 archivos | constructor 1 |
| C1, el peso (50 s en 4G lento) y P1, el `sw.js` | bloquean | C1 lo decidís vos (tarjeta de 13:24Z) |
| P141: arreglos del recorrido de persona nueva y de seguridad | desde el lunes 16 | App y Diseño |
| «Te quedan ₡X de ₡Y» en Lo básico (votado 07:25Z) | no encontré un commit con ese nombre; puede ir dentro de la fila 35 | lo confirma el constructor 2 |
| Corrida completa «X de Y», revisión de la matemática, revisión grande, iPhone | no empezó (va al final) | Revisión |

## 4. Lo que se agregó después del 12 nov

| Cuándo | Qué | Tus palabras | ¿Construido? |
|---|---|---|---|
| 13 nov 01:41Z–14 nov 01:38Z | Filas 14 a 30 de PASE (sin dibujo en las hojas, «Anotar» en la barra, sin Bricolage, 34 íconos, «Tus horas» en dos páginas, objetos flotando, logo) | tarjetas; por ejemplo «Me gusta un solo anotar» (13 nov 03:28Z) | sí |
| 14 nov 07:01–07:42Z | Filas 31 a 35: los votos del reacomodo | tarjetas | sí, menos la 34 |
| 14 nov 07:30Z | Términos y privacidad (P139) | «haz un policy de terms and conditions» | sí |
| 14 nov 08:03Z | Encuesta (P119) | «Sí, todo, con citar» | sí |
| 14 nov 08:00–08:26Z | Paquete para las tiendas (P140) | 4 tarjetas | no (después de la beta) |
| 14 nov 08:29Z | Rediseño de Hoy, Progreso y el recorrido | «simplificar, innovar, tomar riesgos y rediseñar todo» | no, ni votado |
| 14 nov 16:02–16:09Z | Escenarios en «¿Y si…?» (P138) | «ok hagamoslo así»: se vota ahora, se construye después | no (después de la beta) |
| 14 nov 16:06Z | Arreglos del recorrido de persona nueva y de seguridad (P141) | «a partir del lunes» | no |

## 5. Lo que la beta no necesita

- **P138, escenarios:** ya va después de la beta (16:09Z).
- **P140, tiendas:** ya va después de la beta.
- **Hoy y Progreso rediseñados:** la v8 ya los trae en Vidrio. Es mi lectura y la decidís vos: la beta puede salir sin el rediseño y llevarlo a la v8.1. El recorrido sí hace falta, porque cada función nueva cambia el recorrido (regla de fondo).

Lo que sí hace falta, aunque se agregó después: P139 (las 4 personas de prueba no encontraron términos ni privacidad), P141 (seguridad) y la encuesta (es como se mide la beta).

## 6. Diseño de la v8 por área: listo y no listo

«Listo» = votado y construido. Nada está probado en iPhone todavía.

| Área | Listo | No listo |
|---|---|---|
| Vidrio en toda la app (colores, hojas, títulos, espacios) | sí | — |
| Bienvenida (preguntas, «Tus horas» en dos páginas, objetos flotando) | sí | — |
| Logo con pellizco y letra Plus Jakarta | sí | — |
| Íconos planos | sí | — |
| Armá tu plan | sí | la frase «Podés cambiar todo esto en Deudas.» espera tu voto |
| «Anotar» en la barra | sí | — |
| Deudas «El camino a casa» y cuotas | sí | — |
| «¿Y si…?» «Deslizar y ver» | sí, en la otra rama | juntar las ramas |
| Tu plata «Barritas con porcentaje» | sí, en la otra rama | 4 puntos votados esperan a Diseño; el inglés de «<1 %» |
| Ajustes en grupos | sí | el rediseño de la tanda nueva |
| Términos, privacidad y encuesta | sí, en la otra rama | juntar las ramas |
| Revisar mi plan «El plan primero» | votado | no construido: Diseño corrige errores primero |
| Hoy | solo Vidrio | rediseño sin votar |
| Progreso | solo Vidrio | rediseño sin votar |
| Recorrido | el de la v7.114 | rediseño sin votar; hace falta para la beta |

## 7. ¿Hay una primera v8 completa del 16 al 22 nov?

**Decidido (Wil, 16:17:30Z): la beta v8 sale del 25 al 27 nov, con todas las pantallas pulidas y la matemática de confianza.** Que Hoy y Progreso rediseñados entran es lectura de la directora. Lo de abajo es la estimación que había antes de la decisión.

**Sí, si la primera v8 no trae el rediseño de Hoy y Progreso. Con Hoy y Progreso, no: lo más pronto sería del 25 al 27 nov.**

| Trabajo | Días (estimado) | Depende de |
|---|---|---|
| Juntar las dos ramas de la v8 | 0,5 | nada; puede empezar ya |
| C1 (peso) y P1 (`sw.js`) | 1 | tu decisión sobre C1 |
| Subir la v7.116 y pasarla a la v8 junto con la v7.115 | 2 a 3 | la revisión grande del lunes 16 |
| Fila 34 «El plan primero» | 1 | Diseño (lunes) y que la veas |
| Recorrido nuevo | 1,5 | tu voto (Diseño, lunes) |
| P141: persona nueva y seguridad | 1 a 3 | algunos puntos tocan la matemática, que lleva revisión xhigh |
| Final: «X de Y», matemática, revisión grande, iPhone y arreglos | 1,5 | todo lo anterior |
| Hoy y Progreso (si entran) | 3 a 4 | tu voto y después construir |

Supuestos:
- Dos constructores en paralelo, al ritmo de hoy. La fila 31 tardó unas 7 horas, de las 04:15Z a las 11:00Z, del spec a las pruebas viejas al día.
- Diseño vuelve el lunes 16 con el modelo grande, que está al 100 % hasta el reinicio del lunes a las 7:00 AM (hora de CR).
- El uso semanal alcanza. A las 09:43Z iba en 41 %; si se acaba, todo corre.
- Cada voto llega el mismo día en que se pide.

Sin Hoy ni Progreso, la suma con dos constructores en paralelo da de 5 a 7 días desde el lunes 16: termina entre el viernes 20 y el domingo 22 si nada se atrasa. Como las fechas de antes se atrasaron, le doy cerca de 50 % de llegar al 22 nov. Lo más incierto es el paso de la v7.116: lleva 105 commits desde el 13 nov y todavía no ha subido. Con Hoy y Progreso se suman de 3 a 4 días.

Una v8 juntada en un enlace de prueba para que la mirés en tu iPhone, sin el paso de la v7.116 ni la revisión final, puede estar el martes 17 o el miércoles 18.

## Cómo llegué aquí

Supuse que «construido» es lo que dice el mensaje del commit; no corrí las pruebas. La frase «Hoy y Progreso no hacen falta para la beta» es mi lectura, no una regla aprobada. No encontré en qué momento entraron Hoy y Progreso a la tanda: P045 los nombra a las 07:30Z como parte de una tanda que ya existía. Los días de la sección 7 son una estimación con base en el ritmo de hoy, no una medida; ya fallé una vez dando fecha («una semana más», 13 nov). Este mapa no pasó por revisión independiente.
