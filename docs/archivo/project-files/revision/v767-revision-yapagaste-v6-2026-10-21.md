# Revisión de la matemática · borrador v7.67 «¿Ya pagaste?», versión 6 · 21 oct 2026

Ronda corta en xhigh. Escrita el 21 oct a las 04:15 UTC (22:15 del 20 oct en Costa Rica).
Base: rama de App `claude/dreamy-faraday-wt46rh`, del `24be1ff` al `3ceb1c75`. La app que corrí es el PRO (`proto/v770` @ `8c7d826`), sin tocarla.
Los commits del `24be1ff` al `3ceb1c75` solo tocan `docs/`: `git diff 24be1ff~1 3ceb1c75 -- app/` sale vacío.
Pruebas: `/mnt/project-files/revision/v767-pruebas/v6/` (scripts, `LEEME.md` y `salidas/`).

## Veredicto

**Nada bloquea.** La matemática de la versión 6 está bien en lo que App pidió mirar:

- P1 es la hoja entera y da lo mismo que el oráculo. Confirmé el 120 de 120 y el 5 de 5. Además, el P1 escrito por App da 60 de 60 en estados nuevos.
- El conflicto 12 es cierto: las cuatro llamadas de `shPay` necesitan el mes de la fila.

Hay cuatro cosas que conviene arreglar antes de la tanda: un mes mal deducido, una columna mal explicada y dos huecos en lo que la página le dice a Wilmer sobre la pregunta 6.

La recomendación «1B 2A 3B 4D 5A 6B» es de App, no de Wilmer. Esta revisión no la aprueba ni la rechaza: decide Wilmer.

## Conviene arreglar

**C1 · Con ₡0 de intereses, «Terminás» pasa a jul. 2028, no a jun. 2028.**
- El borrador dice que es **inferido** que salta a jun. 2028 (conflicto 12, l. 660, y «Cambios de la versión 6», punto 4, l. 779).
- Yo lo **emulé** en `e19_rev.py`. Es E1 en copias del PRO que imitan M1. `payConfirm` guarda el pago de noviembre con fecha del 1 de noviembre, como el adelanto de E8.
- Resultado: con la hoja como hoy, o con el mes solo al abrir y escribiendo el monto, el pago se guarda con ₡0 de intereses. El saldo queda en ₡816,000 en vez de ₡842,145. El 30 de octubre «Terminás» sigue en ago. 2028; **desde el 1 de noviembre dice jul. 2028**.
- El oráculo dice ago. 2028: lo de noviembre anotado el 1 de noviembre en el PRO tal cual, con ₡26,145 de intereses.
- El jun. 2028 de la 5B es otro caso. Sin M1, el pago cuenta en octubre y la fila de noviembre vuelve a salir.
- Arreglo: poner jul. 2028 y marcarlo **emulado (revisión)**. La conclusión no cambia: la app promete terminar un mes antes de lo cierto.

**C2 · En la tabla de `shPay`, la fila de `upd` dice mal qué hace. Y a la tabla le falta `payConfirm`.**
- «Bajó la deuda» sale del campo «Intereses incluidos» (`pr = tot − i − ins`), no del `payInt` de `upd`.
- El `payInt` de `upd` (:2681) elige la línea de abajo (`#pOver`): «Este pago no alcanza para los intereses del mes (unos ₡26,145)…» o la frase de siempre.
- Lo corrí en `e19_rev.py`, caso `*_20000`: un pago de ₡20,000 en la hoja de noviembre, menos que el interés.
  - Con el mes solo al abrir, «Bajó la deuda» dice ₡0, que está bien, pero la línea dice la frase de siempre, que está mal.
  - Con `upd` por el mes de la fila, la línea avisa «unos ₡26,145».
- Las cuatro hacen falta, cada una por algo distinto:
  - `PI0` y la póliza dan el campo al abrir.
  - `sync` (:2684) lo vuelve a calcular con cada cambio. Ahí cae a ₡0.
  - `upd` da el aviso de que no alcanza.
- Sumar a la tabla dos cosas:
  - `payConfirm` (:2699) tiene que guardar `mes` = el mes de la fila (M1).
  - Con el mes de la fila en `sync`, cambiar la fecha en la hoja de noviembre ya no cambia el mes del interés. U2 reglas 4 y 5 dicen que sí lo cambia. El spec tiene que decir cuál vale en esa hoja.

**C3 · Pregunta 6: la página no dice quién tiene hoy el 30 viejo. Eso pesa en la decisión.**
- `git ls-remote` (04:1x UTC) solo trae `beta-prueba` y `main`. La rama `beta` todavía no existe.
- `main` publica la v7.16 (`homecoming-v7.16` en su `sw.js`). Su bienvenida también guarda `payday:30` (lo busqué en `origin/main:app/index.html`).
- Entonces, al salir la v7.67, tienen el 30 viejo:
  - quien hizo la bienvenida en `beta-prueba` (Wilmer y quien pruebe, como Marco);
  - quien use el sitio de `main`, si algún día recibe esta versión. No sé si ese sitio tiene usuarios (**inferido**).
- Si `beta` abre con la v7.67 y la gente empieza de cero, ahí nadie tiene el 30 viejo. La excepción: quien traiga un respaldo de `beta-prueba`. El archivo trae el 30, y la marca queda afuera de `S`, así que la B pregunta una vez.
- El código de la B solo actúa en instalaciones de antes de la v7.67. Después, `onbFinish` siempre pone la marca.
- «Un aviso no llega a todos» es débil para `beta-prueba`: Wilmer conoce a todos los que prueban. Es fuerte solo si `main` tiene usuarios o si se van a pasar respaldos.
- Mi posición: la B sigue siendo la más segura para la plata, porque cuesta poco y no depende de acordarse. Pero la página tiene que decir para quién es, para que Wilmer pese el costo con ese dato.

**C4 · Pregunta 6 B: «Sale una sola vez» no es lo que dice K7.**
- K7 dice que «Sí» la quita y no vuelve al recargar. Sin contestar, sale en cada carga. Mientras está, «¿Ya pagaste?» espera (Y14).
- Quien la ignore nunca ve «¿Ya pagaste?». Con el día 30 de verdad, el 30 de octubre ve «¿Te pagan el 30?» en lugar de «¿Ya pagaste?».
- La página tiene que decir «sale hasta que la contestés» y qué pasa con «¿Ya pagaste?» mientras tanto. Si eso no le sirve a Wilmer, es una regla más para la tanda.
- A K7 le faltan dos cosas:
  - la mutación «`ingSave` sin la marca» (está la de `setSave`);
  - un caso de respaldo: restaurar un archivo con el 30 y sin la marca pregunta una vez y no rompe.

## Notas

- **N1 · P1, la hoja entera.**
  - Mi `sondas_v5.py`, sin cambios, en el PRO: la variante `hsr` da 120 de 120 (79 normales, 18 con tope, 23 covered; 41 en dólares) y 5 de 5 casos fijos. Sin errores de consola. Es lo que dice App.
  - El P1 escrito por App (`P1PAR_V6` de `ejemplos767.py`, leído sin correr ese archivo) da 120 de 120, 5 de 5 y **60 de 60** en estados nuevos (A3, `sondas_v6.py`). A3 trae hoy del 29 al 31 de octubre y:
    - 18 estados con compras a cuotas, 15 con una fila de cuotas sin pagar;
    - 34 pólizas con céntimos;
    - 47 pagos al mes con céntimos.
  - Cada parte de la regla hace falta. Sin el `Math.round` del pago al mes, A3 falla 2 de 60. Sin «una deuda sin fila se queda con su saldo», fallan los covered. Sin el tope de `payInt`, falla el caso fijo del tope.
  - No corrido: `int1` con adelantos. Solo cuenta con M1; App lo emula en sus copias.
- **N2 · P1 hereda el ₡1 de resto** cuando el interés termina en ,50 (nota N1 de mi revisión del PRO). Como P1 es la hoja, predice lo que la app va a mostrar, con ese resto incluido. El resto no es de P1; ya estaba en la v7.66.
- **N3 · Los números de E19 cuadran.**
  - Octubre: 900,000 × 3 % = 27,000. Noviembre: 871,500 × 3 % = 26,145. Lo que baja: 55,500 − 26,145 = 29,355.
  - El ₡0 solo sale si la persona toca el monto, la póliza o la fecha. Con la hoja sin tocar, el mes al abrir alcanza (`hoja_abre_sin_tocar`).
  - Igual `sync` hace falta: con la 1 B la persona puede escribir otro monto.
- **N4 · E20 es cierto todos los días de octubre** (`e20_rev.py`).
  - Del 1 al 14 la app muestra de menos: 0.32 a 0.48 veces lo cierto.
  - Del 15 al 23 muestra de más: 2.08 a 3.28 veces.
  - Del 24 al 29 dice «Hasta el 30 ₡615,000», contra 195,000 a 253,000 por semana: 2.43 a 3.15 veces.
  - El 30 y el 31 vuelve a mostrar de menos (0.53): con el 30, el gasto de ₡35,000 del 18 sale del período.
  - La página dice «de menos del 1 al 15». Más exacto: «de menos del 1 al 14 y el 30 y 31; de más del 15 al 29».
- **N5 · «Por día» sin el PRO** cambia de 1.00 a 1.03 veces con el 30 o con el 15 (`e20_sinpro.py`, **corrido**). La deducción de App, «sobre todo las fechas», se sostiene.
- **N6 · El orden de la marca de Y15 se sostiene.** El 20 de octubre el período empieza el 30 de septiembre con el 30 y el 15 de octubre con el 15 (`paydays()`, :2021, **corrido** en `e20_rev.py`). Una marca calculada antes de poner el día marcaría el período equivocado: la tarjeta saldría ese mismo día. La tarjeta no existe; la lógica de períodos sí está corrida.
- **N7 · La condición `S.payday === 30` es segura.** `normPlan` (:1624) redondea el día de un archivo o del otro teléfono, y lo que no es número lo rechaza `okShared`. El día de pago viaja entre teléfonos (`SH_KEYS`, :3427): «Cambiar» en uno arregla el otro, y «Sí» no viaja porque la marca es de cada teléfono. Calza con «en otro teléfono sale otra vez, una vez».
- **N8 · Quincena.** Quien cobra el 15 y el 30 contesta «Sí» y dice la verdad. La pregunta no arregla su «hasta el 30» de la primera mitad. Eso es lo que el spec deja para después: «la quincena y la semana con su propio día de pago». No es culpa de la B.
- **N9 · Fotos.** `Y25-dia30-440-dia.png` dice «Por semana ₡430,000», «10 días, hasta el 30»: es E20. `6B-1` es maqueta, con otra persona (₡80,000 pagados), y sirve solo para la forma. No miré las 100 fotos: miré estas dos porque son las de la pregunta 6.

## Lo que corrí

| Archivo | Qué mira | Resultado |
|---|---|---|
| `sondas_v5.py` (el de la v5, sin cambios) | P1 en 6 variantes contra el oráculo, 120 estados, 5 fijos y la 4B | `hsr` 120/120, 5/5; la 4B da oct. 2027 en los tres caminos |
| `sondas_v6.py` | lo mismo, más el P1 de App (`app6`) y A3 (60 estados con cuotas, pólizas con céntimos, del 29 al 31) | `app6` y `hsr`: 120/120, 60/60, 5/5 |
| `e19_rev.py` | la hoja de noviembre el 30 de octubre en cuatro copias (como hoy, mes al abrir, al abrir más `upd`, las cuatro), sin tocar y escribiendo el monto, anotada; un pago de ₡20,000 | C1, C2, N3 |
| `e20_rev.py` | la cajita del PRO cada día de octubre, con el 30 y con el 15 | N4, N6 |
| `e20_sinpro.py` | «Por día» sin el PRO, con el 30 y con el 15 | N5 |

Todo con reloj fijo a las 10:00, hora de Costa Rica, en Chromium. Sin errores de consola en ninguna corrida.

## Fuentes

- **El código del PRO** (`proto/v770` @ `8c7d826`, leído en una copia sin la línea del arte): `shPay`, `payInt`, `payConfirm`, `monthPayments`, `paydays`, `normPlan`, `SH_KEYS`. Es la fuente primaria, porque la v7.67 se construye encima. Límite: la v7.67 no existe; lo de M1 sale de copias que la imitan.
- **El borrador de App** (`docs/investigacion/2026-10-20/v767/spec-v767-borrador.md` @ `3ceb1c75`) y su `ejemplos767.py`. Es lo que reviso: no lo uso como prueba de sí mismo. Usé su `P1PAR_V6` como texto a probar, no como oráculo.
- **El repo:** `git ls-remote` para las ramas y `origin/main` para la v7.16. Es primaria, pero no dice si el sitio de `main` tiene usuarios.
- **Mis informes anteriores** (v7.67 v5 y PRO construido). Son mi propio trabajo: el sesgo es que tienda a confirmarlos. Por eso volví a correr las sondas en el PRO en vez de citar los números.
- No consulté nada externo.

## Cómo llegué aquí

- **Qué supuse:**
  - que la copia que imita M1 se porta como lo haría M1 en saldos, intereses de la hoja y «Terminás»;
  - que `payConfirm` con M1 guarda el pago para noviembre. Lo emulé con la fecha del 1 de noviembre, como App en E8;
  - que `beta` no existe porque `git ls-remote` no la trae.
- **Qué pesé más:** que la app no prometa una fecha ni una plata que no son. Por eso C1 y C3 van en «conviene arreglar», aunque ninguno rompe la cuenta.
- **Dónde tengo dudas:**
  - si el sitio de `main` tiene usuarios de verdad. Eso cambia cuánto vale la B;
  - si Wilmer va a pasar sus datos de `beta-prueba` a `beta` con un respaldo;
  - `int1` con adelantos no lo corrí.
- **Sesgos:** reviso la respuesta de App a mi propia ronda de la v5. Puedo ver bien lo que ya pedí y mal lo nuevo. Por eso sumé estados nuevos (A3) y casos que no estaban: la hoja sin tocar, ₡20,000 y la hoja anotada.
