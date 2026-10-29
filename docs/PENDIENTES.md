# Pendientes de Wil · la lista única

Lo aprobó Wil el 29 oct («Ok, eso está bien», 15:33:01Z; «Ok si dale», 15:35:26Z). Esta es la única lista de lo que Wil pidió y sigue abierto. La memoria del project y los handoffs apuntan a este archivo. No copian la lista.

**Reglas**
1. Cada pedido nuevo de Wil es una fila en el mismo turno en que llega. La directora lo pasa por el hilo de Tablero.
2. Una fila pasa a `hecho` solo con evidencia: un commit, un aviso (`A0NN`, `D0NN`, `T0NN`) o el id de un mensaje (`cmsg_…`).
3. `después` y `descartado` necesitan las palabras de Wil entre «», con su hora. Ningún hilo pospone una fila por su cuenta. Una «decisión de quien construye» que deja fuera algo pedido vuelve a Wil como pregunta.
4. `sin comprobar` quiere decir que Tablero no encontró el estado en git ni en beta-prueba. Wil dice si sigue o sobra.
5. Cada handoff cita este archivo. Antes de cerrar un hilo, el hilo compara los mensajes de Wil desde el último handoff contra estas filas.
6. Prueba: `bash tools/pendientes-check.sh` tiene que imprimir `OK` antes de cada commit que toque este archivo.

**Estados:** `abierto`, `en curso`, `hecho`, `después`, `descartado`, `sin comprobar`. **Dueños:** App, Diseño, Tablero, Wil, Directora (juntos con « + »).

Comprobado por Tablero el 29 oct de 2026, 15:40Z, contra `beta-prueba` = v7.80.1 (ce42b63d; caché `homecoming-v7.80.1`) y el spec de `proto/v780-wip`.

## 1. Pedidos de Wil abiertos

| Id | Pedido (palabras de Wil) | Hora (UTC) | Fuente | Dueño | Estado | Evidencia y qué sigue |
|---|---|---|---|---|---|---|
| P001 | «Tenemos un tour de esto? Para que las personas sepan usarlo? Es vital pensaría yo, si estamos vendiendo un producto». El 29 oct se le suma que explique cómo anotar en grupos (lo pasó la directora; palabras de Wil sin citar todavía). | 2026-10-28 02:31:11Z | Memoria `pro-necesita-recorrido`; aviso A105; spec 6u.4 punto 7 | Diseño | abierto | El spec 6u lo tiene (pantalla 7: 3 pasos al guardar los montos). La v7.80 lo dejó fuera por una decisión de quien construye (6u.5b, 80-Q7: «sus textos van en una tanda aparte»). Esa tanda nunca llegó a Wil. El borrador 16ab0c1f es del PRO viejo. Sigue: Diseño trae fotos y textos; App lo construye. |
| P002 | El teclado tapa el total en la hoja de montos por grupo del PRO («Cuánto va a cada grupo») (resumen; palabras de Wil sin citar). | 2026-10-29 15:20Z | Memoria del project, «Estado (29 oct 15:30Z)» | Wil + App | abierto | App hizo las fotos A (total encima del teclado, la recomendada) y B (total fijo arriba). Wil quiso ver las dos y no eligió todavía. |
| P003 | La hoja del PRO se cerró al hacer scroll; quiere «un rediseño grande»: quizá pantallas completas con swipe atrás en vez de hojas, «revisemos toda la aplicación». Acepta atraso. | 2026-10-29 15:27Z | cmsg_0133ZathTTJuAGqCPyYETvPG19iDCi8PuiPBarKW7HNZ8k | Wil + Diseño | abierto | Wil va a mandar un video antes de decidir. Después Diseño trae 2 o 3 caminos con el costo en días. Relacionado: P015 (hojas de Ajustes, hecho). |
| P004 | «El pegar no sirve, lo deja afuera» (con video). Antes, 28 oct 05:48:22Z: «lo del banco, si no está terminado, se quita». | 2026-10-29 15:35:41Z | cmsg_0133ZathTTJuAGqCPyYETvPGMT3KZojRb9GZLqp44heY6T; para-el-libro (28 oct) | App + Diseño | abierto | «Pegar lo del banco» sigue en la v7.80.1 (2 apariciones en `app/index.html` de beta-prueba). App diagnostica con el video. Diseño le pregunta a Wil si se quita o se explica. Su regla del 28 oct ya dice: si no está terminado, sale de la beta. Tablero no vio el video. |
| P005 | «termine eso y veamos lo del borrador para ver qué piensa Fable»; «lo que hemos conversado no lo perdamos». | 2026-10-29 01:07:00Z | Memoria `progreso-ideas-despues-de-beta`; /mnt/project-files/app/consulta-29oct/progreso-lo-conversado.md | App | en curso | Borrador f3cce05a y crítica de Fable 754d2785 (rama de App). Sigue: la tanda de decisiones para Wil. |
| P006 | «¿Ya pagaste?» binario: «4 A y que le vuelva a recordar en 3 días por última vez». | 2026-10-27 09:03Z | Aviso A102 | App | abierto | Decidido (A102). No está construido: «Recordame» no aparece en la v7.80.1. En el plan es la v7.67, «sale si no da». |
| P007 | «si la gente escoge colores para sus deudas, ese color debe de ir en las barritas, excepto en la principal superior»; tarjeta 06:16:05Z: «Las dos». | 2026-10-28 06:15:18Z | cmsg_0133ZathTTJuAGqCPyYETvPGLRCwVvx2BubQ18ZkX7UDAT; memoria `pro-rediseno-beta-espera`; spec 6r.12 | App | abierto | Los grupos ya tienen color (v7.80). Las deudas no: el spec 6u.7 dice «lleva su propio borrador». |
| P008 | Liquid Glass de Apple en la barra de pestañas de abajo («el slider de las opciones de abajo»). | 2026-10-26 09:38Z | cmsg_0133ZathTTJuAGqCPyYETvPGE1Pwh6pNttNFRc8zFkYQtN; para-el-libro (26 oct) | App | abierto | Va con la app nativa (plataforma nativa al final; solo la beta es PWA). En la PWA solo se puede imitar con CSS. |
| P009 | Verificación formal con TLA+/TLC o Lean 4 antes de commit; «Como recomiendas… ejercicio exploratorio». | 2026-10-24 02:06Z | cmsg_0133ZathTTJuAGqCPyYETvPGF6UJaMkTPiZxuuvymBkqgD; memoria del project, «Cómo trabajar con Wil» | Directora | abierto | Arranca después del PRO. La directora propone el hilo y espera el sí de Wil. |
| P010 | Plan «PRO primero»: v7.72 Bienvenida, después v7.74 Lista, ensayo de Wil y `beta` con sus finanzas reales. | 2026-10-20 | Memoria del project, «Meta y alcance»; recordatorio trig_01Gz749Vjb8NAtkhLD4FRWoj | App | abierto | La Bienvenida tiene ensayo en `proto/v772-sobre-766` (741ca4b); la unión va después del PRO. Qué es la v7.74 «Lista»: sin comprobar. |
| P011 | Las preguntas de VIVA-17 se le hacen cuando la v7.72 esté en beta-prueba. | 2026-10-17 | DECISIONES VIVA-17; handoff de Diseño del 29 oct | Diseño | abierto | Espera a P010 (v7.72). |
| P012 | «quiero que metamos en el spec del lunes construir este feature… daily calls del api del bccr» (tasa y tipo de cambio). | 2026-10-10 | DECISIONES §6, X1 | App | sin comprobar | La v7.80.1 trae `RATE_CAP_HASTA` y ninguna llamada al BCCR. Tablero no encontró si se pospuso con palabras de Wil. |
| P013 | Tasa «No la sé»: «pensemos en como se lo explicamos a la gente no? luego la mate no se ve bien. pensemos.» Actualizar el tope en enero 2027. | 2026-10-10 | DECISIONES §7, T10; CLAUDE.md, Pendientes | App | sin comprobar | El tope vigente es julio–diciembre 2026. Tablero no encontró cómo se le explica a la gente. |
| P014 | Tareas viejas de Wil sin respuesta: X2 enlace por WhatsApp, X3 respuestas del barbero, X4 botones de iOS con captura, T4 estado de cuenta de la hija, T6 pruebas 1, 2 y 4 de finerd. | 2026-10-10 | DECISIONES §6 y §7 | Wil | sin comprobar | Wil dice cuáles siguen y cuáles sobran. |
| P016 | Pendientes de Wil en la memoria del project: el respaldo, el id de Weave en git, Android con Marco. | 2026-10-29 | Memoria del project, «Pendiente de Wil» | Wil | sin comprobar | La memoria no dice qué se espera de cada uno. Wil lo aclara o lo quita. |
| P021 | Cajitas: «hay que diseñar todo lo que se haga con el diseño de cajitas y veo cosas que no tienen cajitas y mucho texto. Cuidado al detalle, no quiero sloppyness». | 2026-10-20 16:28Z | Aviso A082; spec 6r.4; `docs/investigacion/2026-10-21/cajitas-barrido/LISTA.md` (rama de App) | Diseño + App | abierto | Se hizo solo una parte. La v7.66.2 (24f929d2) arregló 16 lugares con frases que traían datos. La lista del barrido dice «INCOMPLETO (se paró por límite de uso)». Separó 10 lugares de «mucho texto, sin datos», entre ellos «Qué podés mover» (`mv_talk`), y no los cambió. No revisó a fondo Ajustes, el álbum, los stickers ni la bienvenida. Las hojas nuevas del PRO (v7.70 a v7.80.1) nunca pasaron por un barrido. Sigue: P030. |
| P030 | «Siguen apareciendo bottom sheets sin cajitas, dijiste que revisaste todas y sigo viendo sorpresas como esta, que pasa» (captura de la hoja «Qué podés mover», de noche). | 2026-10-29 15:39:28Z | cmsg_0133ZathTTJuAGqCPyYETvPGKLT8fHFqPxf9r8F2Y5hu2w | Diseño + App | abierto | Diseño hace la auditoría de TODAS las hojas y pantallas de la v7.80.1, con la lista de lo que queda fuera escrita y mostrada a Wil. Después App construye. Va junto con P003 (rediseño de las hojas). |

## 2. Lo que dejaron abierto los hilos (no lo pidió Wil, pero puede necesitar su sí)

| Id | Pedido (palabras de Wil) | Hora (UTC) | Fuente | Dueño | Estado | Evidencia y qué sigue |
|---|---|---|---|---|---|---|
| K001 | La quincena con un gasto grande entero en una mitad (alquiler el 30) da un «no alcanza» falso (no es palabra de Wil). | 2026-10-28 | Spec 6u.7; Revisión 3, caso `alquiler_el_30` | App | abierto | Cambia N7: necesita pregunta a Wil. |
| K002 | Céntimos: una deuda con ₡0,60 muestra una fila de ₡1 el mes siguiente (no es palabra de Wil). | 2026-10-28 | docs/handoff/2026-10-28-app.md, punto 2 | App | abierto | Necesita spec. |
| K003 | Último mes del plan: si las partes suman menos que el pago al mes, «Tus deudas» no llega al ✓ (no es palabra de Wil). | 2026-10-28 | docs/handoff/2026-10-28-app.md, punto 4 | App | abierto | Otra tanda. |
| K004 | La pregunta de 6t.6 sale una vez a quien paga a tiempo el gasto del año siguiente (no es palabra de Wil). | 2026-10-28 | docs/handoff/2026-10-28-app.md, punto 1 | Wil + App | abierto | Una regla más angosta necesita el sí de Wil. |
| K005 | Los textos en inglés de 6t.4 y 6t.6 los lee una persona antes de la beta (no es palabra de Wil). | 2026-10-28 | docs/handoff/2026-10-28-app.md, punto 5 | Wil | abierto | Antes de `beta`. |
| K006 | Observaciones del revisor de la v7.80.1: O2 (pegar un gasto en B0 no cambia nada visible), O3 («Qué podés mover › Lo básico» lleva a la tarjeta), H4 (grupo con monto 0 dice «sin monto»), sospecha del «<» con teclado que compone (no es palabra de Wil). | 2026-10-29 09:40Z | /mnt/project-files/app/handoff-2026-10-29-app.md | App | abierto | Para más adelante. |
| K007 | Hoja de colores: no marca los que ya usa otro grupo; el dorado de noche y el rojo de «faltante» se parecen para daltónicos (no es palabra de Wil). | 2026-10-29 | Spec 6u.7 | Diseño | abierto | Puede volver a Diseño (handoff de Diseño del 29 oct). |
| K008 | Avisos A112 y A113 de App sobre la v7.80 y la v7.80.1 (no es palabra de Wil). | 2026-10-29 | `docs/avisos.md` de App termina en A111 | App | abierto | Tablero ya anotó las dos versiones en su libro (T092). |
| K009 | Libro de Tablero atrasado: A106–A111 y las 3 maquetas de Diseño del 28 oct (no es palabra de Wil). | 2026-10-29 03:45Z | docs/handoff/2026-10-29-tablero.md | Tablero | abierto | v7.80 y v7.80.1 ya están (T092). |
| K010 | Kanban viejo: `tab-lunes-26oct` habla de la v7.66.2 y `meta/camino` muestra la v7.66.3 (no es palabra de Wil). | 2026-10-29 03:45Z | docs/handoff/2026-10-29-tablero.md | Tablero | abierto | Ponerlos al día o archivarlos. |
| K011 | La prueba L mide Ajustes dentro de `#view` (punto 10 de la lista del lunes) (no es palabra de Wil). | 2026-10-26 | Memoria del project, «Lista del lunes» | App | sin comprobar | Tablero no encontró un commit que lo cierre. |
| K012 | Ramas que no se pudieron borrar: `proto/prueba-push-borrar` y `proto/v780-prueba-push` (no es palabra de Wil). | 2026-10-29 09:40Z | /mnt/project-files/app/handoff-2026-10-29-app.md | App | abierto | Limpieza. |

## 3. Cerrados (con evidencia)

| Id | Pedido (palabras de Wil) | Hora (UTC) | Fuente | Dueño | Estado | Evidencia y qué sigue |
|---|---|---|---|---|---|---|
| P015 | Hojas de Ajustes: «No quiero que… se desaparezca lo del fondo… O usamos un pop up nativo o que esa tarjeta salga y de ahí que el fondo si se oscurezca». | 2026-10-26 | Memoria del project, lista del lunes punto 11; aviso A102 («3 A») | App | hecho | Spec 6r.16 en la v7.66.8 (aviso A104). |
| P017 | Página 70-Q1 (punto 1 de Choques). | 2026-10-27 09:03Z | Aviso A102 («1 Sí») | App | hecho | A102: «Choques punto 1 = Sí». |
| P018 | Stickers 10, 11 y 12 con colchón: «si». | 2026-10-21 13:56:25Z | cmsg_0133ZathTTJuAGqCPyYETvPGNuzd11pSyvZiYCzLpPNyJK | App | hecho | a4796a2a (v7.66.2, spec 6r.1). |
| P019 | Barritas sin PRO: «Si dale» a la tarjeta. | 2026-10-26 09:32:33Z | Aviso A102 («2 B») | App | hecho | A102: barritas = B, solo PRO. La v7.80 quitó las barras de «Tu mes» (6u.3, 1A; f57a8929). |
| P020 | Intereses de los datos de ejemplo: «sigamos con tus recomendaciones». | 2026-10-26 16:07:53Z | Memoria `revision-intereses-ejemplo`; spec 6r.5 | App | hecho | 9f98a748; los cinco pagos nuevos (25569, 22136, 98024, 97020, 89200) están en la v7.80.1. |
| P022 | Quitar la píldora «Más abajo»: «quiero que quitemos la opción de mas abajo»; «está de más». | 2026-10-26 09:37:05Z | cmsg_0133ZathTTJuAGqCPyYETvPGXzCEUHe7h1CW27C1qCSVzK | App | hecho | 4f07fbde (spec 6r.2). |
| P023 | La dona más gruesa. | 2026-10-26 09:38Z | cmsg_0133ZathTTJuAGqCPyYETvPGE1Pwh6pNttNFRc8zFkYQtN; spec 6r.3 | App | hecho | Aviso A103 (v7.66.7, dona a 15–17 px en 440). |
| P024 | «Ya pagué» en el tour. | 2026-10-26 | Memoria del project, lista del lunes punto 8 | App | hecho | Aviso A106 (v7.70.1, spec 6s). |
| P025 | Arte de las tarjetas grandes de Deudas y Tu plata: «dame 4 opciones de cada una… algo hermoso como lo que hicimos en Hoy»; quitar el reloj de arena; la billetera se corta. | 2026-10-21 20:18:18Z | cmsg_0133ZathTTJuAGqCPyYETvPG9N6HAuhJmFB4RA5u1R94fk; spec 6r.7–6r.11 | Diseño | hecho | La repisa en Tu plata (6r.7), las matas en Deudas (6r.10, v7.66.4), la franja igual a Hoy (aviso A101). No comprobado en iPhone. |
| P026 | Marco de la ventana en Hoy de noche: «hay una linea gruesa en la ventana». | 2026-10-26 | Memoria del project, lista del lunes punto 13 | Diseño | hecho | b1ce5c72 (Diseño: no hacía falta tocar el código). |
| P027 | Prueba inestable primerusotest (idioma a 320). | 2026-10-26 | Memoria del project, lista del lunes punto 9 | App | hecho | Aviso A105: «primerusotest «idioma» 12 de 12 con carga». |
| P028 | Dónde va la tarjeta del presupuesto: «no recuerdo haber aprobado que esa tarjeta estuviera arriba encima de la que tiene la imagen». | 2026-10-29 00:27:31Z | Aviso A110 | App | hecho | Aviso A111: va abajo de «Lo que te queda» (tarjeta 00:44:02Z). Está en la v7.80 (f57a8929). |
| P029 | Anotar en el libro la v7.80 (07:46Z) y la v7.80.1 (09:37Z) (pedido de la directora, no es palabra de Wil). | 2026-10-29 | Nota de la directora; memoria del project | Tablero | hecho | `docs/tablero/para-el-libro.md`, aviso T092. |
