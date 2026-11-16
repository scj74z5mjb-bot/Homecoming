# Revisión de la matemática · borrador v7.67 «¿Ya pagaste?», versión 6.1 · 21 oct 2026

Ronda corta en xhigh, solo de lo que toca cuentas. La escribí el 21 oct a las 05:00 UTC (23:00 del 20 oct en Costa Rica).

- Base: rama de App `claude/dreamy-faraday-wt46rh`, del `7b24040` al `c061143`, más el respaldo `b1a42f4c`.
- La app que corrí es el PRO (`proto/v770` @ `8c7d826`), sin tocarlo. Esos commits solo tocan `docs/`: `git diff 3ceb1c75 b1a42f4c -- app/` sale vacío.
- Pruebas: `/mnt/project-files/revision/v767-pruebas/v61/`.
- Según el pedido, no miré C3, C4 ni las fotos.

## Veredicto

**Nada bloquea.** C1 y C2 están bien arreglados y los números se repiten. Corrí el `ejemplos767.py` de App, entero, en el PRO, y corrí mi propio código. Los tres mutantes nuevos de K4 se ven fallar, cada uno en su caso y en nada más.

De las tres reglas nuevas, la matemática de las tres está bien. Ninguna está lista para que Wilmer la elija tal como está escrita:
- a la del respaldo le falta una puerta;
- a la de Tu plata le faltan dos datos;
- a la de la fecha le falta decir qué otra regla cambia y cuándo vale.

La recomendación «1B 2A 3B 4D 5A 6B» es de App, no de Wilmer.

## Las tres reglas nuevas

**R1 · En la hoja de noviembre, el mes de la fila gana sobre la fecha. La matemática está bien. Conviene escribirla mejor antes de la tanda.**
- La regla hace falta. En la copia buena, con la fecha cambiada al 15 de octubre, el campo sigue en ₡26,145. Si la fecha manda, el campo cae a ₡0 y «Bajó la deuda» dice ₡55,500 (`e19b_rev.py`, `mut_sync_fecha`). Con ₡0, «Terminás» se adelanta un mes (C1).
- Para que Wilmer la elija hacen falta tres cosas:
  1. **Nombrar la otra regla que cambia.** La regla también cambia la 8e.4 («la póliza que falta en el mes de la fecha del pago; si cambiás la fecha, cambia»), no solo la U2 regla 5. App ya escribe «el interés y la póliza», pero cita solo la U2.
  2. **Decir cuándo vale: solo con la 1 B y la 5 A.** La hoja de noviembre existe solo con la 1 B, y el mes de la fila existe solo con M1.
  3. **Darle su fila en la tabla, con su costo.** Hoy está escrita dentro del conflicto 12.
     - A: vale el mes de la fila (la que recomienda App).
     - B: la fecha manda, como en la hoja del mes de hoy. Costo, ya **corrido**: con la fecha en octubre, el interés anotado es ₡0 y «Terminás» dice un mes antes de lo cierto.
- Una nota de texto, no de cuentas: en esa hoja, «este mes» de `pay_int_over` y de `pay_int_done` quiere decir noviembre, pero se lee como octubre (ver N4).

**R2 · Restaurar un archivo borra la marca. La idea está bien, pero le falta una puerta. Conviene arreglar.**
- «Traer tus datos» también cambia los datos del teléfono. Es la hoja que pide un «Código o clave de rescate» (`sy_join_h`, `sy_join_l`; la carga está en :3529). Su texto dice: «Los datos de este teléfono se cambian por los del respaldo» (`sy_join_replace`).
- Esa puerta no pasa por `restoreFromFile` (:2364) y no toca la marca. Deja el mismo hueco que App quiere cerrar: alguien hace la bienvenida en un teléfono nuevo, trae con su clave los datos de `beta-prueba`, y se queda con el 30 sin la pregunta. Esto es **inferido** del código: no lo corrí, porque necesita el servidor del respaldo.
- Arreglo: escribir «restaurar un archivo o traer tus datos con un código o la clave borra la marca», y sumar ese caso a K7.
- Otra salida, para que la elija App o Wilmer: guardar la marca dentro de `S` en vez de afuera.
  - Ventajas: restaurar y traer datos traen el estado del archivo, y una sola respuesta sirve para un plan compartido.
  - Costo: una clave nueva que `okShared` y `okFile` tienen que validar (como `mes`, conflicto 13).

**R3 · Con la 6 B, preguntar también en Tu plata. La idea está bien. Faltan datos para elegirla.**
- La cajita sí queda mal mientras nadie contesta: del 24 al 29 dice «Hasta el 30 · ₡615,000», cuando lo cierto es «Por semana» ₡195,000 a ₡253,000. Lo dice E20, que corrió App y que yo repetí. Preguntar arriba de la cajita apunta al lugar donde está el error.
- Para que Wilmer la elija, la regla tiene que decir:
  - que la marca es una sola: contestar en Hoy o en Tu plata quita las dos;
  - que solo sale con el PRO prendido, y nunca en la bienvenida, en Armá tu plan, en el recorrido ni con datos de ejemplo (como en Hoy);
  - qué muestra la cajita mientras nadie contesta: el número calculado con el 30, debajo de la pregunta. Taparlo hasta que contestés sería otra opción.
- Conviene que sea su propia línea dentro de la B, con su consecuencia: B solo en Hoy, o B en Hoy y en Tu plata.
- Lo mismo pasa con el arreglo de la C. «Preguntarle a esa persona una vez, en Tu plata» tiene la ambigüedad de C4. Hay que decir si es «hasta que la conteste» o «una vez, contestada o no».

## Notas

- **N1 · C1 se repite.** El `ejemplos767.py` de App (`c061143`), corrido por mí en el PRO, da en E19_anotado:
  - con la hoja como hoy, o con el mes solo al abrir: intereses ₡0, saldo ₡816,000, ago. 2028 el 30 de octubre y jul. 2028 desde el 1 de noviembre;
  - con las cuatro llamadas: ₡26,145, ₡842,145 y ago. 2028.
  Es lo mismo que mi `e19_rev.py` de la versión 6. Sin errores de consola en toda la corrida.
- **N2 · C2: la tabla de `shPay` y sus líneas están bien.** Revisé :2665, :2673, :2674, :2677, :2680, :2681, :2684, :2699 y :2702 contra el PRO. E19_20000 y E19_fecha dan lo que dice el borrador. E20 da el 24 y el 29 lo que dice el borrador: ₡615,000 «Hasta el 30» contra ₡195,000 y ₡253,000 por semana.
- **N3 · Los tres mutantes nuevos de K4 se ven fallar** (`e19b_rev.py`, cada uno contra la copia buena):
  - `upd` por la fecha: con ₡20,000, la línea dice la frase de siempre y no avisa «unos ₡26,145». Todo lo demás da igual.
  - `payConfirm` sin `mes`: el 30 de octubre, «Pagos de este mes» trae la Tarjeta pagada con ₡111,000. El 1 de noviembre vuelve a pedir ₡55,500 y «Terminás» dice jul. 2028.
  - `sync` por la fecha solo al cambiar la fecha: es la copia que el borrador dice «no corrida». Después de escribir el monto, el campo dice ₡26,145. Después de cambiar la fecha al 15 de octubre, cae a ₡0 y «Bajó la deuda» dice ₡55,500. App puede citar esta corrida y quitar el «no corrida».
- **N4 · Texto en la hoja de noviembre.** Pasa el 30 de octubre, en «Pagos de noviembre»:
  - `pay_int_over` dice «Si no pagás más este mes, la deuda sube».
  - `pay_int_done` dice «Los intereses de este mes…».

  «Este mes» quiere decir noviembre, pero se lee como octubre. El spec dice que el texto de `pay_int_over` lo decidió Wilmer. No propongo cambiarlo: solo lo dejo anotado para Wilmer y Diseño.
- **N5 · «La pieza que elijás va junto con el PRO»** cambia el orden que aprobó Wilmer (A080: el PRO antes que «¿Ya pagaste?»). Haría falta pasar una pieza de la v7.67 a la v7.70, o esperar con el PRO.
  - El dato de fondo es cierto: mientras tanto, la cajita sale mal a quien tiene el 30 viejo (E20).
  - En `beta-prueba` hay otra salida: quien prueba cambia su día en Ajustes.
  - La página tendría que decir que esto cambia el orden aprobado. Es **inferido** de A080; decide Wilmer.

## Lo que corrí

| Archivo | Qué mira | Resultado |
|---|---|---|
| `ejemplos767.py` de App (`c061143`), entero | todo el JSON de la versión 6.1 | E19_anotado, E19_20000, E19_fecha y E20 (24 y 29) como dice el borrador; sin errores de consola |
| `e19b_rev.py` | los tres mutantes nuevos de K4 contra la copia buena: ₡20,000, la fecha cambiada al 15 de octubre, y la hoja anotada con lo del 30 de octubre y el 1 de noviembre | cada mutante falla en su caso y solo en ese |

Lectura de código, sin correr: `restoreFromFile` (:2364) y la carga de «Traer tus datos» (:3529) para R2.

## Fuentes

- **El código del PRO** (`8c7d826`, leído en una copia sin la línea del arte). Es la fuente primaria. Límite: la v7.67 y M1 no existen; los saco de copias que los imitan.
- **El borrador y el `ejemplos767.py` de App** (`c061143`). Es lo que reviso. Corrí su script tal cual para ver si da lo que dice el texto; no lo uso como oráculo.
- **Mis pruebas de la versión 6** (`../v6/`). Son mías: el sesgo es confirmarlas. Por eso las comparé con la corrida de App y no al revés.
- No consulté nada externo.

## Cómo llegué aquí

- **Qué supuse:**
  - que la copia que imita M1, con `payConfirm` guardando el 1 de noviembre, se porta como la v7.67;
  - que «Traer tus datos» reemplaza `S` como restaurar un archivo. Lo dice su texto y lo leí en :3529, pero no lo corrí.
- **Qué pesé más:** que Wilmer pueda elegir cada regla viendo su costo. Por eso pido una fila con A y B para R1, y una línea propia para R3.
- **Dónde tengo dudas:**
  - si la clave de rescate sirve entre sitios (de `beta-prueba` a `beta`). Dentro del mismo sitio, el hueco de R2 existe igual;
  - si guardar la marca dentro de `S` le conviene más a App que borrarla al restaurar. Pesé las dos y no elijo: es diseño.
- **Sesgos:** el pedido de esta ronda viene de mi propio informe de la versión 6. Para no verlo con los ojos de entonces, corrí el script de App en vez de releer mis números, y busqué puertas de datos que yo no había nombrado.
