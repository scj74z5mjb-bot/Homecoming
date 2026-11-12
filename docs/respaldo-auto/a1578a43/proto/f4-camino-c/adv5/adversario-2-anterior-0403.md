# Adversario · verificación 2 · Camino C («Te sugiero… ¿dale?») + D3-A sin apodos

Worktree `/home/user/Homecoming/.claude/worktrees/carril-2`, rama `proto/carril-2`, commits `95aaa4c`, `22536ed` y `f4503cd` (ronda 1) sobre `49fab52`. Solo probé y escribí; no toqué código ni hice commits. Guion: `adv2/adv2.py`, resultados `adv2/adv2.json`, salidas de pruebas `adv2/t-*.txt`, capturas `adv-b1-*`, `adv-c2-*`, `adv-c3-*`, `adv-c4-*`.

## Veredicto
**B1 quedó arreglado** (reproducido con los datos del informe anterior: el porqué habla de la segunda deuda, no inventa ahorro, la fila dice «Después de… mejor seguir por…» con «Es el orden que te sugiero»; ES y EN; 430 y 320, día y noche; nada fuera de pantalla; sin errores de consola). **Pero el arreglo mira solo la segunda posición: con cuatro deudas cuyos dos órdenes coinciden en los dos primeros blancos vuelve a decir algo falso en plata y la fila-puerta ofrece lo mismo que ya hace el plan (B2, bloqueante).** Las pruebas pasan, ninguna quedó debilitada, el motor no cambió.

## 1. Lo que marqué antes
| Hallazgo | Estado |
|---|---|
| B1 · mismo primer blanco, órdenes que divergen después | **Arreglado** en `f4503cd` (`wizWhy(..., nx)`, `after(m)`, `sameFirst`, 7 claves nuevas ES/EN, `wz4_door_sug_then`). Verificado: plan sin armar «…Después, seguir por la más cara te ahorraría ₡53,990 de intereses, menos de una semana de tu trabajo.» + «Después de Tarjeta chica, mejor seguir por Préstamo mediano ›»; al tocar: «…Después, seguir por Préstamo mediano te ahorra ₡53,990 de intereses frente a seguir por la más pequeña.» + «Después de Tarjeta chica, mejor seguir por Préstamo grande › / Es el orden que te sugiero». ₡53,990 = `Sn.interest−A.interest`. Revisar con avalancha ya elegida: igual, con «Seguir con Tarjeta chica». Sin salario: sin «semana». EN: «After it, continuing with…». Capturas `adv-b1-{nuevo,swap}-{430,320}-{light,dark}.png`, `adv-b1-nuevo-430-light-en.png`. |
| M1 70 palabras, M2 literal de «casi igual», M3 horas en Deudas (D2-A), M4 la página sube al tocar la fila, M5 aviso en capturas | Sin cambio, como dijo el constructor; siguen siendo menores o de decisión de Wilmer. `method_sheet_words` sigue en 70. |

## 2. Pruebas corridas (CHROME=chromium-1194), leídas valor por valor
| Prueba | Leído |
|---|---|
| `mathcheck.py` | `scenarios 240, mismatches 0, new_scenarios 400, new_mismatches {}, split_sum_bad 0`, exit 0. |
| `invariantes.py` | i1–i6, i8 `true`, `i6_leaks []`, i18n **783/783** `ok true`, undo ok, confirm cancel `open true`, tour ok, `errors []`. |
| `wiztest.py` | `method_screen`: `shows_diff/shows_target/says_sugiero` `true`, `recommended snowball`; `result_rows_sum 260000 == result_budget 260000`; `layout_problems []`; `errors_390/360/320 []`. Únicos `false`: dos banderas de póliza de las deudas del ejemplo y `after.banner` (de antes). |
| `v727test.py` | 79 `true`, 0 `false`; `same_first_why_is_true` y `same_first_swap_why_is_true` `true`; `method_sheet_words 70`; todos los `errors_* []`; assert pasa, exit 0. |
| `v729test.py` | 88 `true`, 0 `false`; `errors_* []`; exit 0. |
| `botonestest.py` | 320/360/390 × día/noche: solo imprime las pantallas con algo que decir y la única es Ajustes con la columna permitida (`on|>seg`, Español/Claro); `fuera []`, `cortado []`, `*-errores []`; exit 0. |

### ¿Debilitó pruebas? (`git diff 22536ed f4503cd -- pruebas/`)
No. Solo agrega dos casos a `v727test.py` (`same_first_why_is_true`, `same_first_swap_why_is_true`) con texto exacto y el monto del motor. Lo demás del paso ya lo revisé en la verificación 1: ningún assert ni caso borrado.

## 3. Intentos de romperlo (nuevos)
- **C2 · cuatro deudas, los dos órdenes coinciden en los blancos 1 y 2 y se separan en el 3** → falla (B2, abajo).
- **C3 · la más cara es un préstamo en su última cuota** (Tarjeta ₡50,000 al 20 %, mín 5,000; Préstamo ₡60,000 al 40 %, mín 60,000; pago 80,000). `rank` por saldo da [Tarjeta, Préstamo] y por tasa [Préstamo, Tarjeta], pero el motor ataca el Préstamo en los dos (queda en ₡2,000 tras la cuota). Pantalla: «Te sugiero empezar por Préstamo (última cuota) · Es la más pequeña y también la que cobra más intereses. Después da casi igual por cuál sigás.» y fila «Después de Préstamo (última cuota), mejor seguir por Tarjeta ›». Con dos deudas no hay otra por la que seguir: la fila ofrece lo mismo que el plan, y al tocarla cambia el título a «Tu plan empieza por…» con «Es el orden que te sugiero» debajo de la misma fila. «La más pequeña» contradice lo que se ve en Deudas (₡60,000 contra ₡50,000). Captura `adv-c3-ultima-cuota-430-light.png`. Diferencia del motor ₡0.
- **C4 · saldos parecidos, mínimos distintos** (Tarjeta A ₡100,000 al 20 %, mín 5,000; Tarjeta B ₡105,000 al 30 %, mín 20,000; pago 60,000): el motor ataca B en los dos órdenes (tras los mínimos B queda más pequeña). Pantalla: «Te sugiero empezar por Tarjeta B · Es la más pequeña y también la que cobra más intereses. Después da casi igual por cuál sigás.» + «Después de Tarjeta B, mejor seguir por Tarjeta A ›». Mismo problema que C3: «la más pequeña» no es la que la persona ve más pequeña, y la fila ofrece lo único que queda. Captura `adv-c4-minimos-430-light.png`.
- **C5 · tres deudas con la cara en última cuota**: coherente (el ahorro de ₡4,879 sí viene de la segunda deuda y la fila ofrece otra). Bien.
- **C6 · mismo primer blanco con diferencia de 243 horas** (sugiere la cara): «Después, seguir por Préstamo mediano te ahorra ₡1,686,403 de intereses frente a seguir por la más pequeña» y al tocar «seguir por la más cara te ahorraría ₡1,686,403» con «Es el orden que te sugiero». Bien.
- **Regresiones con los seis ejemplos**, nuevo y revisar: textos iguales a la verificación 1; el monto del paso 4 aparece en `cmp_aval_saves` de Deudas en cards (₡405,021), small (₡27,802), split (₡95,651), house (₡174,351), tight (₡8,128); base «Elegí cualquiera». House ahora cae en el caso «mismo primer blanco» («Después de Tarjeta, mejor seguir por Carro ›»), correcto: `rank` pequeña = [Tarjeta, Carro, …], cara = [Tarjeta, Casa, …]… lo comprobé con `rankS/rankA` en `adv2.json`.
- **Una sola deuda**: `[5, false]` (salta al paso 5). **Sin salario**: B1 sin «semana». **Inglés**: B1 y C2 sin `snowball/avalanche/path/attack`.
- **Palabras viejas** en Hoy, Deudas, Tu plata, Progreso y la hoja: solo los dos «camino» de recorrido en Progreso («% del camino», «acorta el camino»), que el spec conserva. `(?<`: 0. `esc()`: sin cambios desde la verificación 1 (`{next}` lleva `esc`).
- **Tamaños**: en `.wz-sug` lo único bajo 14 px es el `eyebrow` «Paso 4 de 4 · Cómo pagar» (12 px, `.eyebrow{font-size:.75rem}`), que ya estaba igual en `49fab52` y en toda la app; el paso no tocó ese CSS. Lo anoto por honestidad (en la verificación 1 dije «nada bajo 14 px» y ese rótulo ya estaba): no es de este paso.
- Sin errores de consola en ninguna corrida.

## 4. Hallazgos

### BLOQUEA
**B2 · El arreglo de B1 mira solo la segunda posición: cuando los dos órdenes coinciden en los dos primeros blancos (o cuando no queda otra deuda por la que seguir), el porqué vuelve a decir un ahorro que no existe y la fila-puerta ofrece lo mismo que ya hace el plan.**
Datos (`adv2.py`, caso C2): Tarjeta chica ₡100,000 al 45 % (mín 6,000), Tarjeta grande ₡300,000 al 35 % (mín 15,000), Préstamo carro ₡500,000 al 15 % (mín 20,000), Préstamo personal ₡800,000 al 25 % (mín 30,000); pago ₡150,000; salario 1,200,000. `rank` pequeña = [chica, grande, carro, personal]; cara = [chica, grande, personal, carro]. Diferencia real ₡17,751 (3 horas), y viene de la **tercera** deuda.
- Plan sin armar: «Te sugiero empezar por Tarjeta chica · Es la más pequeña y también la que cobra más intereses. **Después, seguir por la más cara te ahorraría ₡17,751** de intereses, menos de una semana de tu trabajo.» + fila «**Después de Tarjeta chica, mejor seguir por Tarjeta grande ›**». La más cara después de la chica es Tarjeta grande, que es también la siguiente del orden elegido: seguir por ella no ahorra nada. La fila ofrece exactamente lo que el plan ya hace.
- Tocando la fila: «Tu plan empieza por Tarjeta chica · …**Después, seguir por Tarjeta grande te ahorra ₡17,751 de intereses frente a seguir por la más pequeña.**» + «Después de Tarjeta chica, mejor seguir por Tarjeta grande › / Es el orden que te sugiero». «La más pequeña» después de la chica es Tarjeta grande: la frase se compara consigo misma. Igual que B1, un nivel más abajo.
- Variante con dos deudas (C3 y C4): `after(other)` y `after(pick)` devuelven la única deuda que queda, así que la fila dice «Después de X, mejor seguir por Y ›» donde Y es lo único posible, y al tocarla la pantalla pasa a «Tu plan empieza por X» con «Es el orden que te sugiero» bajo una fila que ofrece lo mismo. Además en C3/C4 el porqué dice «Es la más pequeña» de una deuda que en Deudas se ve más grande (el motor ordena con los saldos después de los mínimos del mes; `wizTarget` sigue al motor, la frase no).
Por qué bloquea: misma regla que B1 (CLAUDE.md 10 y «sin inventar» del spec 6l): afirmación en plata contradicha por lo que la persona ve, y una fila-puerta que no cambia nada. No es rebuscado: cualquier persona con 4 o más deudas donde la más pequeña y la más cara coinciden dos veces (tarjetas pequeñas caras + préstamos grandes baratos, el caso tico típico) o con un préstamo en su última cuota.
Cómo arreglar (sugerencia): calcular los dos órdenes como los ejecuta el motor (o al menos `rank` de los dos) y buscar la **primera posición donde difieren**, no «la primera que no es `me`»: `nxPick` = esa deuda en el orden elegido, `nxOther` = esa deuda en el otro. Si no hay posición distinta con deudas vivas (C3/C4), tratarlo como `same` (sin fila-puerta, `wz4_why_same` o `wz4_why_then_tiny` sin ofrecer nada). Los textos `wz4_why_then_*` y `wz4_door_then` ya sirven con `{next}` = esa deuda. Para «la más pequeña» en C3/C4, o se dice con el saldo que el motor usa, o se cambia la primera frase cuando `me` no es `rank(...,'snowball')[0]` (decisión de Wilmer). Agregar C2 (y C3) a `v727test`.
Evidencia: `adv-c2-dos-coinciden-430-light.png`, `adv-c2-dos-coinciden-swap-430-light.png`, `adv-c3-ultima-cuota-430-light.png`, `adv-c4-minimos-430-light.png`; `adv2/adv2.json` → `c2_*`, `c3_*`, `c4_*` (incluye `rankS`, `rankA`, `tgS`, `tgA`, `diff`).

### MENOR
- **M6 · «Después da casi igual por cuál sigás» con dos deudas** (C3, C4): después de la primera no hay nada que elegir. Se resuelve con el arreglo de B2 (tratar como `same`).
- **M7 · El `eyebrow` del paso 4 mide 12 px**: viene de antes y es de toda la app (`.eyebrow{font-size:.75rem}`); no lo tocó este paso. Si Wilmer quiere la regla de 14 px en todo, es un cambio aparte con aprobación.
- M1–M5 de la verificación 1 siguen igual (decisión de Wilmer o para la unión).

## 5. Capturas (2×)
`adv-b1-nuevo-{430,320}-{light,dark}.png`, `adv-b1-swap-{430,320}-{light,dark}.png`, `adv-b1-nuevo-430-light-en.png`, `adv-c2-dos-coinciden-430-light.png`, `adv-c2-dos-coinciden-swap-430-light.png`, `adv-c3-ultima-cuota-430-light.png`, `adv-c4-minimos-430-light.png`. Miré `adv-b1-swap-320-dark.png` (título de dos líneas, botón, fila con subtítulo y «¿Cuál me conviene?» caben, nada cortado) y `adv-c2-dos-coinciden-swap-430-light.png` (la frase y la fila que describo arriba, tal cual).

Skills: ninguno aplicaba (revisión adversarial con Playwright e informe en Markdown para el orquestador; `code-review` lo corre la unión 6l E).
