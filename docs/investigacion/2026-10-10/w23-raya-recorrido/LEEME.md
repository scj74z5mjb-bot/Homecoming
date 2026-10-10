# W23: la raya bajo el monto de «Tu plan» en el recorrido (arreglo listo para la app, 10 oct 2026)

Wilmer (10 oct): «w23 se arregla ya, es algo pequeño». Aquí queda el parche y su prueba. **Desde este chat no se empuja a la rama de la app** (`claude/dreamy-faraday-wt46rh`) **ni a `proto/*` ni a `beta-prueba`**: aplicarlo lo decide Wilmer.

## 1. La versión más nueva de la app

| Rama | `app/sw.js` | Último commit |
|---|---|---|
| **`origin/proto/v760`** | **`homecoming-v7.60`** | **`b4fff4e`, 8 oct 23:25 UTC** (la más nueva) |
| `origin/beta-prueba` | `homecoming-v7.59.1` | `d525276`, 8 oct 02:26 (otra línea: tiene 10 commits que v7.60 no tiene) |
| `origin/proto/v759` / `v758` | v7.59 / v7.58 | 8 oct / 7 oct |
| `origin/main` | v7.16 | 28 set |
| `origin/claude/dreamy-faraday-wt46rh` | v7.51 | 8 oct 20:35 (memoria y spec del otro chat; su `app/` es vieja) |

El parche se hizo contra **`proto/v760`** (`app/index.html`, md5 del archivo entero `03a0ed60d4541e65b5cb88713d167a18`). También aplica a `beta-prueba` (con un desplazamiento de 12 líneas): lo comprobé con `patch --dry-run`, sin aplicarlo en ninguna rama.

## 2. Lo que hallé (cambia el arreglo respecto a la maqueta O)

En la maqueta O el arreglo fue quitar `mark:'.big'` de los dos pasos 1 de Deudas, porque la maqueta sale de la v7.57, donde la forma por defecto era **A** (raya de 3 px, `.tour-mark.rs-A::after`). **En la v7.60 eso ya no es así:**

- `tourRs()` devuelve **D** si no hay nada guardado (spec 6l J: «sin valor, D; antes A: fuera del prototipo salía la raya»). D no dibuja raya: pone la etiqueta «Esto pagás al mes» a la derecha del monto.
- `mark:'.big'` en la v7.60 es lo que pone **la etiqueta D**. Quitarlo, como en O, **también quita la etiqueta** que Wilmer eligió y vio en su iPhone el 8 oct. No es el arreglo equivalente: es otro cambio de diseño.
- La raya (y el fondo B, el crecimiento C y los carretes E) solo salen si en ese navegador hay guardado `localStorage['homecoming.proto.resalte']` = A, B, C o E. No hay selector en la app: se guarda a mano o con las pruebas.
- Medido (`w23test.py`, Chromium 390 y 320, varias deudas y una sola): **con la v7.60 y nada guardado (o D), no hay raya** (8 de 8 casos pasan hoy); con A, B, C o E sí (16 de 16 fallan). La raya que Wilmer vio el 9 oct era de la maqueta O (base v7.57). Si la vio también en la app de su teléfono, lo que explica una raya es un valor guardado en ese teléfono; **no lo comprobé** (no tengo su iPhone).

Por eso el parche no quita la marca: **hace que la app ignore el valor guardado** y use siempre D. Con eso la raya es imposible en la app, se pierda o no lo guardado.

## 3. Qué cambia (una línea)

`tourRs()` en `app/index.html` pasa de leer `homecoming.proto.resalte` a devolver siempre `'D'`: el monto de «Tu plan» solo lleva la etiqueta, nunca raya, fondo ni crecimiento.

## 4. Cómo aplicarlo en la rama de la app

1. Desde la raíz del repo, en la rama de la app (después de que Wilmer lo autorice): `patch app/index.html < docs/investigacion/2026-10-10/w23-raya-recorrido/index.html.patch` (si `app/index.html` es la v7.60; contra otra versión, `patch --dry-run` primero). El parche trae el cambio de una línea; no toca la línea `const WEBP=`.
2. **Subir el caché** en `app/sw.js` un número (regla 3 de CLAUDE.md): `const CACHE='homecoming-v7.60'` pasa a la versión siguiente de esa rama (v7.61 si no hay otra más nueva). Sin eso los teléfonos siguen con la versión vieja.
3. **El spec necesita una línea antes que el código** (regla 1). Propuesta, para el punto 6l G donde dice «Las formas se eligen solo en el prototipo con `localStorage['homecoming.proto.resalte']`»: «**W23 (Wilmer, 10 oct):** en la app el monto de «Tu plan» solo lleva la forma D (la etiqueta); el valor guardado en `homecoming.proto.resalte` ya no se lee. A, B, C y E quedan descritas como historia.»
4. Probar: `python docs/investigacion/2026-10-10/w23-raya-recorrido/w23test.py --app app` (tiene que pasar).
5. **Pruebas de esa rama que hay que ajustar** (no las corrí): `pruebas/tourtest.py` (líneas 356, 401, 438 y 557 en v7.60) y `pruebas/etiquetadtest.py` guardan A, B, C o E y esperan esa forma; con el parche esas formas ya no salen y esas partes hay que quitar o cambiar. Es el costo de este arreglo: no es solo una línea si se corre la suite entera.

## 5. Alternativa (la literal de la maqueta O), si Wilmer quiere el monto sin ninguna marca

Quitar `mark:'.big'` de las dos entradas de `debts` en la lista de pasos del recorrido (una línea; las dos entradas están en la misma línea). Quita la raya y también la etiqueta «Esto pagás al mes» (y su texto `ct_debts1_tag` queda sin usar). No la preparé como parche ni la probé en la v7.60. Con ella `w23test.py` marcaría «falta la etiqueta D»: la prueba tendría que cambiar. Es decisión de Wilmer: ¿etiqueta sí o no?

## 6. Qué hay en esta carpeta y qué se comprobó

- `index.html.patch`: contra `proto/v760` **sin la línea `const WEBP=`** (en la copia de trabajo esa línea, la 504, se cambió por `const WEBP={};/*linea quitada*/` para no imprimirla; el mismo número de líneas, así que el parche sirve igual contra el archivo real). Comprobado con `patch --dry-run`; con `patch` y `cmp` contra la copia modificada (iguales); y sobre el `index.html` real de la rama (copia aparte; igual a la modificada salvo la línea 504).
- `w23test.py`: la prueba. Sin argumentos saca `app/` de `origin/proto/v760` (cambiá la rama con `REF=`), la prueba tal cual y con el parche, y sale con 0 solo si **hoy falla y con el parche pasa**. Con `--app DIR` prueba una carpeta. Mide el paso 1 de Deudas: clases del monto, `::before/::after` absolutos, subrayado, borde de abajo, y que la etiqueta «Esto pagás al mes» esté.
- Resultado (10 oct, Chromium, reloj fijo): hoy 16 de 24 casos con raya o marca (A, B, C, E en 320 y 390, una deuda y varias); con el parche 0 de 24. Dos minutos de corrida.
- **No comprobado:** Safari/iPhone; la suite completa de la rama de la app (`pruebas/*.py`); modo noche (no lo medí); cuál valor hay guardado en el teléfono de Wilmer.
- La suite del repo `python probar.py` de la página de pendientes no depende de esto.
