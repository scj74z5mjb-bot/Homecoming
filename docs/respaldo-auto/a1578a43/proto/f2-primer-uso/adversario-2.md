# Adversario 2 · Carril 2, paso «F2 · Primer uso» (spec 6l A)

Worktree `/home/user/Homecoming/.claude/worktrees/carril-2`, rama `proto/carril-2`, HEAD `86f0b8a`. El paso va desde `3cf4bb1`; la ronda 1 del constructor es `5318fc2..86f0b8a` (5 commits). No toqué el worktree ni hice commits. Corrí todo en una copia (`adv2copy/`, sacada con `git archive 86f0b8a`; mismo md5 de `index.html` que el worktree: `216f8465…`). Al final el worktree sigue limpio y en el mismo HEAD.

## Veredicto

**No hay bloqueantes.**

- B1 quedó arreglado. Lo reproduje con mi sonda de la ronda 1 y con cuatro sondas nuevas.
- Las pruebas nuevas del recorrido fallan con `5318fc2` (8 casos) y pasan con HEAD.
- M2, M5 y M11 (`abajo_en_ingles`) también quedaron arreglados.
- M1 quedó a medias: la prueba ya tiene el nombre correcto, pero el spec 6e3 sigue diciendo lo contrario. Se escribe al unir.
- Los demás menores siguen igual, como dijo el constructor: casi todos esperan una decisión de Wilmer.
- Encontré cuatro menores nuevos (R2-1 a R2-4). Ninguno rompe nada. Dos vienen de antes de este paso.

## 1. Lo que marqué en la ronda 1

| | Estado en `86f0b8a` | Evidencia |
|---|---|---|
| **B1** Hacer lo que pide la tarjeta dejaba el recorrido a medias | **Arreglado** | Ver la lista de abajo. |
| **M1** Logo bloqueado durante el recorrido; la clave decía lo contrario | **A medias** | `hoytest` sale idéntica a la ronda 1, salvo el nombre: la verificación es la misma (`diff` con el nombre cambiado: vacío). El spec 6e3 (línea 121) sigue diciendo «cierra el recorrido si está abierto». El constructor dejó el texto propuesto. Tiene que entrar antes de `main` (regla 1). |
| **M2** Cambiar de idioma con el aviso de la pregunta 3 lo saltaba | **Arreglado** | Ver la lista de abajo. Queda el mismo efecto con el botón del tema (R2-2), que viene de antes. |
| **M3** «Más abajo» encima de texto en el 92 % de las pestañas | **Sin cambio** (decide Wilmer) | La ronda 1 no tocó `cueCheck` ni el CSS (`diff`), así que mi medición de 1,120 pantallas sigue valiendo. También se ve en los cuadros de la grabación de pantalla: queda sobre la barra de «Tus próximos pasos» a 430. |
| **M4** «Logro nuevo» encima de «Más abajo» | **Sin cambio** | — |
| **M5** `wiztest` fallaba al azar en paralelo | **Arreglado en la prueba** | Ver la lista de abajo. |
| **M6, M7, M8** | **Sin cambio** (decide Wilmer, o es de otro frente) | `f_salary` sigue diciendo «Salario neto al mes», y `brk_income`, «Take-home pay». |
| **M9** Un solo lugar para el paso guardado | **Sin cambio** | — |
| **M10** Con teclado se sale de la capa | **Sin cambio** | `r_keyboard_focus_walk` sigue llegando al logo, al tema, al engranaje y a las pestañas. |
| **M11** Pruebas que pasaban sin medir | **`abajo_en_ingles` arreglada**; `reel_*` sigue igual (no es de este carril) | Ahora exige «More below» a la vista, y pasa. |
| **M12** Spec sin escribir (`S.tourStep`, capa, logo, «Más abajo», y ahora la pausa por lo iluminado) | **Sin cambio** | El informe del constructor trae el texto para 6e3, 6e8 C, 6e8 E y 6l A. Tiene que escribirse antes de `main`. |
| **M13** «Más abajo» no sale en 10 de 1,120 pantallas | **Sin cambio** | Va con la decisión de M3. |

**Cómo comprobé B1:**

- **Mi sonda de la ronda 1, de nuevo, paso por paso** (`b1v2.py`, 390×844):
  - en el paso 3 toqué «Ver de dónde sale» y se abrió la hoja, con `step {today,3}`;
  - cerré la hoja: a los 300 ms todavía no hay recorrido; a los 800 ms sigue en el paso 4, «Tu plan está en Deudas»;
  - recargué dos veces: vuelve en el paso 4, ya no en el 3;
  - toqué Deudas iluminada: queda `toured:true`, `tips:{}`, y salen los consejos de Deudas (`tourTab debts`, `tourI 0`).
- **Anotar un pago de verdad desde «Ya pagué» iluminado** (`paytour.py`), en cuatro casos:
  - «el de siempre» a 320 de noche;
  - inglés a 390 de día;
  - una deuda propia que queda pagada entera, a 320 de noche y a 430 de día.

  En los cuatro: la hoja guarda el paso 3, y a los 500 ms el recorrido sigue en «Hasta que te paguen». Con «Siguiente» llega hasta «Listo», que deja `toured:true`. Al recargar no vuelve. Sin errores.
- **Atrás del navegador con la hoja abierta** (`edge.py`): cierra la hoja y el recorrido sigue en el paso 3. Un segundo atrás lo deja a medias (`tourHold`), y al recargar vuelve en el paso 3.
- **Las pruebas nuevas contra la versión de antes:** corrí `primerusotest` (SOLO=recorrido) contra la app de `5318fc2`. Fallan 8 casos: `recorrido_hoja_desde_lo_iluminado`, `…sigue_al_cerrar`, `…hoja_por_fuera_a_medias`, `…vuelve_tras_hoja`, `…toque_iluminado_guarda_siguiente`, `…no_repite_el_paso` y `…al_pie_de_la_letra_390/360`. Con HEAD pasan.

**Cómo comprobé M2** (`shots2.py`, en 430 y 320, de día y de noche): pregunta 3 con ₡100,000 → aviso → «English» → «See my hours». Las cuatro dan `[3, "You pay more than what reaches you…", "100000"]`, y el siguiente toque pasa a «Tus horas». En `primerusotest`, `q3_aviso_tras_idioma` da true.

**Cómo comprobé M5:**

- Corrí tres `wiztest` y un `journey` a la vez, mientras seguía la suite y con otros agentes cargando la máquina.
- Las cuatro corridas salen con exit 0. Las tres `wiztest` son idénticas a la corrida sola: el único `false` es `after.banner`, como en la línea base.
- La carrera no le pasa a una persona: la capa ataja el toque, y `tipsMaybe` revisa que siga en la misma pestaña antes de abrir los consejos.

## 2. Spec 6l A punto por punto (HEAD `86f0b8a`)

| Pide | Estado |
|---|---|
| La casa y su animación se quedan | **Está**. `v740test` en true (5,7 de diferencia media, igual que antes). |
| Español por defecto aunque el teléfono esté en inglés | **Está**. `onbtest` `en_lang`, `primerusotest` `idioma_*`. |
| Píldora «English»/«Español» arriba en la bienvenida y en las tres preguntas; después, el engranaje | **Está**. `idioma_320/360/390/430`, `idioma_despues_engranaje`, `idioma_no_en_arma_tu_plan`. Captura `adv-r2-06-*`: «Español» arriba en la pregunta 3. |
| «Más abajo» cuando la pantalla sigue; no tapa el último botón a 320 | **Está**, con M3 y M13 abiertos. `abajo_nunca_tapa`, `abajo_sale_donde_hace_falta` y `abajo_no_sale_si_cabe` en true. |
| El recorrido no se cierra al tocar una pestaña; la capa bloquea fuera de lo iluminado | **Está**. `recorrido_pestana_bloqueada_*` en 8 combinaciones. |
| «Saltar» y «Siguiente» pegados a lo que iluminan | **Está**. `recorrido_320…430_*` y `tour_never_covers`. |
| Si se cerró a medias, vuelve la próxima vez en su paso | **Está**. Tocar lo iluminado ya no cuenta como «a medias»: sigue en el paso siguiente (B1). |
| Pregunta 3: «¿Cuánto te llega al mes?» y «salario, pensión, alquileres o lo que sacás de tu negocio», sin «salario neto» ni «cargas sociales» | **Está**. «Salario neto» solo queda en Ajustes (M7). «Cargas sociales» solo queda en la frase `tip26`, que es otra cosa. |
| Los avisos de seguridad en una línea corta debajo | **Está** (SUPUESTO 5 del constructor). Captura `adv-r2-05-*`. |
| El nombre sale de la bienvenida; `S.nameAsked` queda para la tarjeta del carril 1 | **Está**. `nombre_fuera`, `nametest` 28/28 true. |
| Medir palabras antes y después | **Está**. Mi conteo de nuevo (`words.py`, a 390): de la bienvenida a la pregunta 3, **194 → 156** (−38). Igual que en la ronda 1, porque la ronda 1 no cambió textos. |
| Reglas: `(?<`, `esc()`, paridad I18N, 14 px | **Cumplen**. `(?<`: 0. I18N 828/828. La ronda 1 no agrega HTML con texto del usuario, ni claves, ni CSS. |

## 3. Pruebas que corrí

Todas en la copia, con `CHROME=chromium-1194`, una por una, leídas valor por valor.

| Prueba | Resultado leído |
|---|---|
| `onbtest.py` | Exit 0. Todo en true: `no_name_screen`, `q3_text`, `reveal_ok` (1,432 h = 1,432 h), `en_lang`, `en_pill_switches`. En `after`, «Todas mis deudas:12000000:400000» y `budget` 400000 = `sum` 400000. `after.onb` en false, que es lo esperado. `errors_*` vacíos. Idéntica a la ronda 1. |
| `journey.py` | Exit 0. 13 true y 0 false. `pay_gt_salary_warned` dice «Pagás más de lo que te llega. Si está bien, tocá «Ver mis horas» otra vez.». `toggle_failures` y `errors` vacíos. Idéntica. |
| `v729test.py` (recorrido) | Exit 0. 88 true y 0 false, con los 10 `errors_*` vacíos. Idéntica. |
| `nametest.py` (adaptada) | Exit 0, con assert. 28 claves en true, `layout` vacío y `errors_*` vacíos. Idéntica. |
| `v740test.py` | Exit 0. Las 8 verificaciones en true, `recompose_mean_diff` 5,7 y `errors_*` vacíos. Idéntica. |
| `invariantes.py` | Exit 0. i1–i6 e i8 en true, `i6_leaks` vacío e i18n 828 = 828. Deshacer de 6 a 5 (9,200,000). Confirmación `open True`. El recorrido va de «Tu deuda, en horas» a «Hasta que te paguen». `errors` vacío. |
| `botonestest.py` | Exit 0. `fuera` y `cortado` vacíos a 320, 360 y 390, de día y de noche. La única `columnas` es la permitida de Ajustes. **Idéntica a la ronda 1** (`diff` vacío). |
| `primerusotest.py` | Exit 0, con assert. **67 en true y 0 en false**, con todos los `*errores*` vacíos. Contra `5318fc2` fallan los 8 casos nuevos de recorrido (sección 1). |
| `hoytest.py` | Exit 0. Idéntica a la ronda 1, salvo el nombre `logo_blocked_during_tour`. `reel_*` sigue en `{reels:0}` (M11, no es de este carril). |
| `wiztest.py` | Exit 0. El único `false` es `after.banner`, como en la línea base. `layout_problems` y `errors_*` vacíos. En paralelo: 3 de 3 idénticas. |
| `v727test` / `v734test` / `v725test` | Exit 0. 98, 41 y 89 en true, y 0 false. Idénticas a la ronda 1. `v725test` es la de «la matemática cuadra en todas las pantallas»; el paso no toca `simulate`, `rank` ni `mins`. |
| Mis sondas | `b1v2.py`, `paytour.py`, `edge.py`, `shots2.py`, `flash.py`, `flash2.py`, `themewarn.py`, `frames.py`, `words.py` y `adv1.py` (SOLO=resume). Ninguna tiene errores de consola. Las salidas están en `adv2copy/out/`. |
| `/code-review` (bajo, `5318fc2..86f0b8a`, sin `--fix`) | Sin hallazgos. Dejó una duda: si `startTour(tb,i)` usa el segundo parámetro como paso de inicio. Lo leí en el código: sí (`at=from!=null?from:…`). |

## 4. Hallazgos nuevos

### BLOQUEA

Ninguno.

### MENOR

- **R2-1 · Al seguir el recorrido después de anotar un pago, el aviso del logro parpadea.**
  - **Pasos:** recorrido, paso 2 → «Ya pagué» iluminado → «Confirmar pago».
  - **Lo que pasa:** a los 300 ms sale «Pago registrado. 32 horas a casa.», a los 390 ms lo reemplaza «Logro nuevo: Primer pago anotado», y a los 500 ms el recorrido vuelve y lo esconde. Ese aviso sale otra vez después de «Listo».
  - **Evidencia:** `flash2.py`; las entradas de abajo son `[ms, visible, texto, tourI]`.
    - Con la ronda 1: `[301,true,"Pago registrado…",-1]`, `[388,true,"Logro nuevo…",-1]`, `[496,false,"Logro nuevo…",2]`, `[2507,true,"Logro nuevo…",-1]`.
    - Captura `adv-r2-08-*`.
  - **Arreglo posible:** que `tourBack` espere a que se apague el aviso (unos 2,6 s), o que meta el aviso en la cola antes de abrir el recorrido.
  - **Fuera de este paso, pero importa:** «Pago registrado. 32 horas a casa.» dura unos 70 ms cada vez que el pago trae un logro, y el primer pago siempre trae uno.
    - Pasa igual sin recorrido y en `3cf4bb1` (`baseapp-normal`: `[293,…"Pago registrado…"]`, `[351,…"Logro nuevo…"]`).
    - Es justo la frase que dice las horas, la cara del producto.
    - `toast()` tiene un solo lugar y no hace fila. Lo anoto para Wilmer; no es de este carril.
- **R2-2 · El mismo efecto de M2, pero con el botón del tema.** Viene de antes del paso.
  - **Pasos:** pregunta 3 con ₡100,000 → aviso → tocar el sol o la luna → el aviso se borra (`onbWarned` sigue en true) → «Ver mis horas» pasa sin mostrarlo.
  - **Evidencia:** `themewarn.py`, `despues`: `tras_tema ["", "100000", true]`, `siguiente_toque [4, null]`. Con `3cf4bb1` pasa igual (`antes`: `[5, null]`).
  - **Por qué lo anoto:** ahora la píldora está pegada al tema, y M2 se arregló solo para el idioma.
  - **Arreglo:** la misma línea en la acción del tema durante la bienvenida (`onbWarned=false`), o volver a pintar el aviso si `onbWarned`.
- **R2-3 · A 320×568, en el paso 3, «Ver de dónde sale ›» queda debajo de la tarjeta del recorrido** (es el N1 del constructor; lo confirmo).
  - **Lo que pasa:** la tarjeta dice «Tocalo para ver de dónde sale». En el centro de la parte visible del enlace, `elementFromPoint` da la tarjeta (`tour`), no `until`. La ventana termina en 195 y el enlace va de 213 a 257. Pasa de día y de noche, con «el de siempre» y con «Tarjeta cara».
  - **Evidencia:** captura `adv-r2-09-*-320-*`.
  - **No es regresión:** en `3cf4bb1` era peor. A 360 y más grande sí se toca, y `primerusotest` lo cubre a 360 y 390.
  - **Qué hace la persona:** la que sigue la tarjeta al pie de la letra a 320 toca el número iluminado y no pasa nada. Después toca «Siguiente».
  - **Arreglo de diseño:** que lo iluminado en el paso 3 sea la tarjeta entera y que se pueda tocar, o achicar la tarjeta del recorrido a 320.
- **R2-4 · Si cerrás la hoja y tocás otra pestaña antes de 400 ms, el recorrido no sigue en esa vez.**
  - **Lo que pasa:** `tourBack` ve otra pestaña y no lo retoma. Como `S.toured` sigue en false, en esa visita tampoco salen los consejos de Deudas. Al abrir la app otra vez vuelve en el paso 4, que es lo correcto para «a medias».
  - **Evidencia:** `edge.py`, A: `A_deudas {tourI -1, tips null}`, `A_hoy {tourI -1}`, `A_recarga {tourI 3, "Tu plan está en Deudas"}`.
  - Coherente con la regla, y poco probable.
- **N2 del constructor, confirmado:** los avisos que esperaban salen encima de la hoja que abre lo iluminado. Captura `adv-r2-01-tarjeta-cara-*-320-noche`: «Logro nuevo: Tu plan armado» encima de «Registrar el pago». Ya pasaba antes del paso.

## 5. ¿Debilitó pruebas?

No.

- **Conteo de `assert`:** igual en todas las pruebas que cambian desde `3cf4bb1`. `primerusotest` es nueva y su `assert` cubre cada clave en false y cada lista de errores con algo.
- **Claves de la ronda 1:**
  - `hoytest`: solo el nombre `logo_ends_tour` → `logo_blocked_during_tour`, con la misma expresión.
  - `primerusotest`:
    - `recorrido_hoja_a_medias` pasa a `recorrido_hoja_desde_lo_iluminado`. Ahora espera el paso siguiente, y es más estricta: falla con la versión de antes.
    - `recorrido_vuelve_paso_2` pasa a `recorrido_vuelve_tras_hoja`.
    - El caso «hoja por fuera, a medias» se mantiene con `shSettings()`.
    - Hay 9 claves nuevas.
  - `abajo_en_ingles` se volvió más estricta.
- **`wiztest`:** agrega una línea que marca `S.tips` como vistos. No quita ninguna verificación de Armá tu plan, y su salida es idéntica a la de la línea base.

## 6. Capturas (`adv-r2-*.png`, 2×, 37 en esta carpeta)

Las de 430×932 y 320×568, de día y de noche, con «el de siempre» y «Tarjeta cara» y reloj del 1 de octubre de 2026:

- `01`: hoja «Ya pagué» abierta desde el recorrido;
- `02`: el recorrido sigue en el paso 3 después del pago;
- `03` y `04` (solo 430, porque a 320 no se alcanza: R2-3): recibo abierto desde el recorrido, y después sigue en el paso 4;
- `05` y `06`: la pregunta 3 con aviso, y con el aviso otra vez después de «English».

Además:

- `08`: el aviso escondido al volver el recorrido;
- `09`: el paso 3 a 320;
- `10`: una deuda pagada entera, y el recorrido sigue.

Miré una por una:

- `01 tarjeta-cara 320 noche`;
- `02 tarjeta-cara 320 noche`;
- `02 siempre 430 noche`;
- `03 tarjeta-cara 430 noche`;
- `04 siempre 430 día` (el carrete de horas está a medio rodar: el recorrido vuelve a pintar Hoy, igual que antes);
- `06 320 noche`;
- `08`;
- `09 320 noche`;
- `10 320 noche`.

Una captura que tomé a los 330 ms del pago salió casi en blanco. Grabé la pantalla cuadro por cuadro (`frames.py`) y ningún cuadro sale en blanco: era un artefacto de la captura durante la transición, así que la borré.

## 7. Skills

- **Usé `code-review`** (bajo, sin `--fix`). No encontró nada; la duda que dejó la resolví leyendo el código. Comprobé que el worktree quedó igual: mismo HEAD y mismo md5.
- **No aplicaban:**
  - `artifact-design` ni los de documentos: el entregable es este Markdown que pidió el orquestador;
  - `dataviz`: no hay gráficos;
  - `run`: la app la levanté con mis sondas de Playwright.

## Cómo llegué aquí

- **Qué supuse.**
  - Que la ronda 1 había que verificarla contra lo que yo pedí y no contra lo que dice el informe del constructor. Por eso volví a correr mi sonda original y escribí otras que hacen lo que hace una persona: anotar el pago de verdad, usar atrás, tocar rápido otra pestaña.
  - Que «a medias» sigue siendo lo que dice la propuesta A.
- **Qué pesé más.**
  - Que las pruebas nuevas fallen con la versión anterior. Lo comprobé, y con eso la prueba vale.
  - Las salidas idénticas a la ronda 1 en las 13 pruebas.
- **Dónde tengo dudas.**
  - Los 400 ms de `tourBack` en un iPhone lento: si la hoja tarda más en cerrarse, el recorrido no sigue en esa vez, pero el paso queda guardado. No lo probé en Safari.
  - R2-3 a 320 es real, pero los teléfonos de 320 ya son raros. Lo dejé en menor porque no es regresión.
- **Sesgos.**
  - Soy el mismo modelo que el constructor y que la ronda 1. Tiendo a dar por bueno un arreglo que yo mismo propuse. Lo compensé buscando lo que el arreglo podía romper (avisos, atrás, pestaña rápida, deuda pagada entera) y comparando contra `3cf4bb1` antes de culpar al paso: así R2-1 (en parte) y R2-2 quedaron como cosas de antes.
  - Como adversario tiendo a inflar la gravedad. Por eso no hay bloqueantes donde solo hay efectos cosméticos o que vienen de antes.
