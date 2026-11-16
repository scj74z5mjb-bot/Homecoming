# v7.113, pctDown con montos enormes (K063) · Revisión xhigh, 10 nov 2026

**Pedido.** La coordinación (07:23Z) pidió revisar el arreglo de pctDown (5dd17763) y su prueba `pruebas/v7113/pctdown.py` (b9255529). La prueba la escribió el mismo que hizo el arreglo, así que la coordinación pidió revisarla con más cuidado o escribir una referencia propia. Hice las dos cosas. Solo leí y corrí copias.

Corrí sobre 5dd17763 (app md5 717b2cff…).

## Respuesta corta

- **El arreglo funciona.** Con montos de 10^304 a 10^306, pctDown da el número exacto: 5e304 de 1e305 da 50. Antes daba Infinity, y la pantalla decía 99 %.
- **Nunca da NaN ni Infinity.** En 22,017 casos de mi referencia, todos los resultados son enteros de 0 a 100.
- **pctdown.py hace lo que dice App.** Pasa con 5dd17763. Falla con 9a2cc5a7 en enorme_50, enorme_33 y enorme_mitad_306.
- **Con montos reales es exacto.** Cuando el total es de menos de 10^12 colones, mi referencia da 0 diferencias en 44,000 casos.
- **Queda una diferencia con montos absurdos, y no la trajo este arreglo.** Desde 10^12 colones, cuando el porcentaje exacto es un número entero, la app puede dar 1 de menos. Desde 10^13 colones también puede dar 1 de más. Ya pasaba con 9a2cc5a7 (mismos resultados).
- **La decide Wil.** Mi recomendación es aceptarla y escribir el límite en el spec (sección 3).

## 1. El arreglo

`if(!(isFinite(P*100)&&isFinite(T)))`: antes se revisaba solo `P`. Con montos de 10^304 a 10^306, `P` cabe pero `P*100` se desborda. Ahora esos montos van por la cuenta sin céntimos (`Math.floor(p/tt*100)`). El resto de la función no cambió.

## 2. Mi referencia

`ref.py` no usa la app. Lee cada monto como el decimal que se escribió y lo pasa a céntimos (redondeo a la mitad hacia arriba, como `Math.round`). Después saca el porcentaje hacia abajo con fracciones exactas. Con un total de 0 da 0.

| Grupo | Casos | Distintos con 5dd17763 | Distintos con 9a2cc5a7 |
|---|---|---|---|
| Reales, porcentaje entero exacto (hasta 10^12 colones) | 4,000 | 0 | 0 |
| Reales, al azar | 4,000 | 0 | 0 |
| Grandes (10^12 a 10^15) | 2,000 | 9 | 9 |
| Rotos, porcentaje entero exacto (10^15 a 10^306) | 6,000 | 1,239 | 1,267 |
| Rotos, al azar | 6,000 | 0 | 42 (daba Infinity) |
| Bordes | 17 | 2 | 4 |

Por décadas (`umbral.py`: 3,000 casos con porcentaje entero exacto y 3,000 al azar en cada una):

| Total | Porcentaje entero exacto | Al azar |
|---|---|---|
| 10^6 a 10^12 colones | 0 de 18,000 | 0 de 18,000 |
| 10^12 a 10^13 | 58 dan 1 de menos | 0 |
| 10^13 a 10^14 | 129 de menos, 6 de más | 0 |
| 10^14 a 10^15 | 245 de menos, 480 de más | 0 |

## 3. La diferencia desde 10^12 colones

- **Por qué pasa.** `P*100` pasa de 2^53 y deja de ser exacto. Ya no hay redondeo exacto, y el resultado cae justo al lado del entero.
- **Ejemplos:**
  - 27,004,634,724,573 de 90,015,449,081,910 es 30 % exacto, y la app dice 29.
  - 515,637,565,411,625 de 652,705,779,002,057 da 78.99999…, y la app dice 79: más que el valor exacto.
  - 2.9e305 de 1e306 es 29 %, y la app dice 28: vuelve el error de 0.29 × 100.
- **Se puede escribir.** El saldo no tiene tope: `debtSave` solo rechaza lo que desborda los céntimos. Un pago acepta hasta 10^19. Así que basta con escribir un saldo de 13 cifras.
- **Lo que no pasa:** nunca sale NaN ni Infinity. Con montos al azar no encontré diferencias; solo cuando el porcentaje exacto es un número entero.
- **Opciones:**
  - **A (recomendada): aceptarla y escribir en el spec que el porcentaje es exacto hasta 10^12 colones.** Nadie debe 10^12 colones (más de mil millones de dólares; el tipo de cambio es inferido). Arreglarlo sería código nuevo para montos que no existen.
  - **B:** cuenta exacta con BigInt cuando `P*100` pasa de 2^53. Es código nuevo y pide prueba nueva.
  - **C:** ponerle tope al saldo y al pago (como el presupuesto, que ya tiene `< 1e12`). Es un cambio de comportamiento y pide texto nuevo.
- Según la regla de Wil, una diferencia conocida no se sube sin arreglo o sin su sí.

## 4. La prueba pctdown.py

- Tiene 8 casos escritos a mano. Su referencia usa fracciones exactas, pero no pasa a céntimos. Con montos de 2 decimales da lo mismo.
- **Mutantes** (cada uno es un cambio en pctDown; la prueba tiene que fallar):

| Mutante | pctdown.py | Otra prueba |
|---|---|---|
| Revisa `P`, no `P*100` (9a2cc5a7) | muere | — |
| Sin la cuenta de montos enormes (2b9396ce) | muere | — |
| `Math.round` en la cuenta normal | muere | — |
| Divide antes de multiplicar (`P/T*100`) | muere | — |
| ×99 en la cuenta de montos enormes | muere | — |
| Sin `Math.round` al pasar `P` a céntimos | vive | **muere en camino** (c12, c13) |
| Sin `Math.round` en `P` ni en `T` (mc4) | vive | **muere en camino** |
| `Math.round` en la cuenta de montos enormes | vive | — |
| Sin `isFinite(x)`, o `T>=0` | viven | no se alcanzan (inferido): los dos lugares que usan pctDown ya piden un total mayor que 0 |

- **Hueco chico (no bloquea):** el mutante de `Math.round` en la cuenta de montos enormes vive. Se mata con un caso enorme con decimales: 2e305 de 3e305 da 66, y con ese mutante da 67.
- **Controles en 5dd17763:** pctdown.py, camino.py, v751/v750-8.py y v7113/meses.py, todas en verde.

## 5. Lo que falta

1. Wil: aceptar o no la diferencia desde 10^12 colones (sección 3).
2. Opcional: agregar a pctdown.py el caso de 2e305 de 3e305.
3. Sigue pendiente la última vuelta, cuando App ponga al día meses.py e igual7112.

La subida la decide Wil.

## Archivos

En `/mnt/project-files/revision/v7113-pctdown-revision-2026-11-10-guiones/`:

- `ref.py`: mi referencia y los 22,017 casos. `ref_out.json`: 5dd17763, 9a2cc5a7 y 2b9396ce. `ref_mut.json`: los mutantes que viven en pctdown.py.
- `umbral.py`, `umbral_out.txt` (5dd17763) y `umbral_9a2.txt` (9a2cc5a7): las décadas.
- `pd_*.js`: pctDown de cada commit. `mut_*.js`: los mutantes.
- `p5.json` y `p5.jsonl`: los controles y los mutantes en camino. `registros/`: sus registros.
- En los archivos, `<trabajo>` es mi carpeta de trabajo.

Llamadas: modelo claude-opus-5-5, esfuerzo xhigh, sin subagentes. Empecé después de las 07:23Z y terminé a las 07:32Z.

## Fuentes

- `app/index.html` y `pruebas/v7113/pctdown.py` de 5dd17763 y b9255529; pctDown de 9a2cc5a7 y 2b9396ce (git). Son primarias.
- Mis corridas en Node 22 y en Playwright con Chromium 1194. Son primarias.
- Mi informe de 6bl.2 (`v7113-6bl-revision-2026-11-10.md`), para saber qué mutantes ya estaban cubiertos.

## Cómo llegué aquí

- Lo que más pesé: escribir la referencia sin mirar la de App, y probarla en todos los tamaños, no solo en los casos del arreglo. Así salió la diferencia desde 10^12.
- Mi referencia lee cada monto como el decimal que se escribió. Con datos rotos de 10^100, eso es una elección mía: otra referencia (el valor exacto del número guardado) podría dar otros números en esos casos. En montos reales las dos dan lo mismo.
- Que nadie llegue a 10^12 colones es una suposición mía, no un dato.
