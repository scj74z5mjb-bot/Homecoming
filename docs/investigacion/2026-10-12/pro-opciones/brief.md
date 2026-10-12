# Encargo · página de opciones del PRO (PF1, PF2, PF3, PF4, PF6), 12 oct

Escrito por la coordinación del chat de diseño. Wilmer vio la maqueta P (https://claude.ai/artifact/HAQonpgCrsLSvKrkt6cg1r) y no la quiere así: «no me gusta como se ve con el pro, la versión digamos "sin pro" se ve la diferencia, ajá pero es demasiado largo, no veo ni siquiera una opción que diga que esto activa el pro y que me salga el pop up o la ventana de pro». Eligió «Página de opciones»: cada tema con opciones lado a lado y una caja para comentar (W37). El 12 oct, 12:58 p. m., dio el «dale» (libro P1, PF1–PF6).

## 0. Antes de empezar
- Leé `CLAUDE.md` (reglas 1–12), `docs/ESTADO.md` §7 y §7b, `docs/DECISIONES.md` filas P1 y PF1–PF6 (con las palabras de Wilmer), `docs/investigacion/2026-10-05/finerd/maquetas/LENGUAJE.md` (todo), `maquetas/P/NOTAS.md` (todo), `docs/investigacion/2026-10-12/captura-gastos/INFORME.md` y `VERIFICACION.md` (la verificación corrige el informe: manda la verificación).
- Repo: `/home/user/Homecoming`, rama `claude/investigacion-finerd`. Scratchpad: `SP=/tmp/claude-0/-home-user-Homecoming/21817c03-12c2-5ba5-803a-2edb769f21bb/scratchpad`. Trabajá solo en `SP/pro-op/`. Otro agente trabaja al mismo tiempo en `SP/oa/` (la O con la hoja del ingreso A): no toques esa carpeta.
- `export CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`.
- **La línea `const WEBP=` nunca se imprime**: ni `head`, ni `cut`, ni `grep` sin `-v`. Solo `md5sum` y `wc -c`. Buscá siempre en la copia sin WEBP. Ningún `.xlsx`. Nada de `(?<`. Sin nombres de modelos en archivos.
- Skills (regla 11): cargá `artifact-design` antes de escribir la página y `dataviz` antes de dibujar barras. Decí cuáles usaste.
- **No hagas commits ni publiques.** La coordinación commitea y te dice cuándo publicar.

## 1. Base
1. `git fetch origin proto/l-cambiar`; `app/` de 10ded26 a `SP/pro-op/maq-v757/`; copia sin WEBP md5 `fab0cd3a…`.
2. `maquetas/O/index.html.patch` → O cerrada, md5 `cbee521a…`. Después `maquetas/P/index.html.patch` → P, md5 `1179a92a…`. Si un md5 no cuadra, parás y lo decís.
3. Las variantes salen de la P con el PRO encendido (clase `pp-on`) y el «Ejemplo del PRO». Cada variante en su propia copia o detrás de un selector de maqueta, como en `hoja-ingreso/` (`INGV`).

## 2. Qué va en la página. Solo esto: nada que Wilmer no pidió (error del 12 oct, §7b)
Cada tema: sus palabras arriba, las opciones lado a lado (captura a 390 de día; «De noche» se abre al tocar), lo que cambia en tres puntos, los textos nuevos de esa opción (español e inglés; «los aprobás vos»), la recomendada marcada y una caja de comentario por opción. Las opciones de abajo son el diseño de la coordinación; si al construir una no funciona, decilo y proponé el cambio, no lo inventes en silencio.

### PF1 · Entrada al PRO
Wilmer: «no veo ni siquiera una opción que diga que esto activa el pro y que me salga el pop up o la ventana de pro».
En las tres, la entrada abre la **misma hoja del PRO**: título «Presupuesto PRO», tres líneas de lo que trae, el precio en caja punteada («por definir»), y dos botones del mismo tamaño, peso y color: **«Activar el PRO»** y **«Ahora no»**. Nada marcado de antemano. Con el PRO encendido, la entrada dice que está activo y la hoja trae «Apagar el PRO».
- **A (recomendada):** fila «Presupuesto PRO ›» en Ajustes (11a) **y** una fila al final de Tu plata, visible sin buscarla («Anotá lo que gastás · PRO ›»).
- **B:** solo la fila en Ajustes.
- **C:** solo la fila en Tu plata.
Capturas: Ajustes y Tu plata (donde está la entrada) y la hoja abierta.

### PF2 · Lo gastado, sin «Gasto de hoy»
Wilmer: «eso de gasto de hoy se complica, por que nadie va a tener el hábito de estarlo metiendo a diario… como lo manejan otras apps»; «si es casi que imposible en este momento, lo podemos dejar en metas flexibles».
Arriba, una línea: hoy (app web) se puede **pegar lo del banco** (el aviso o el mensaje que te llega); **meta flexible:** que llegue solo (atajo del iPhone, app nativa). El campo «Gasto de hoy» sale en todas.
- **Pregunta 2a · ¿Cuenta de una o espera tu toque?**
  - **A (recomendada) · «Cuenta de una»:** al pegar, el gasto ya cuenta; lo abierto es el grupo («Sin grupo» si no tocás). Así lo hacen YNAB (lo liquidado) y PayShare (Apple Pay): `VERIFICACION.md`.
  - **B · «Por confirmar»** (lo del 6 oct): queda en una lista «Por confirmar» y no cuenta hasta que tocás.
  Captura de cada una: la hoja después de pegar un aviso (comercio, monto, 3 a 5 grupos para tocar; el último grupo de ese comercio ya marcado).
- **Pregunta 2c · ¿Cómo llega el gasto?** (agregada el 12 oct, ~3:16 p. m., por un aviso del chat Tablero con el «dale» de Wilmer: «dale, avisale a Diseño lo del servidor ya»; `docs/tablero/prompts/aviso-diseno-servidor.md` de la rama `claude/tablero`). Va antes de 2a. Cada ruta en tres pasos cortos (texto o un dibujo simple; no hace falta captura de lo que no existe), con su costo y si entra en la beta:
  - **1 (recomendada para la beta) · Pegar:** te llega el aviso del banco, lo copiás y lo pegás en Homecoming. Hoy, sin servidor. El efectivo, a mano.
  - **2 · Con servidor (buzón):** el atajo del iPhone manda cada pago a un buzón; la app lo baja a la lista y cuenta de una. Es lo más parecido a finerd (`INFORME.md` §4 b). **Costo:** el servidor ve comercio y monto, y eso cambia la promesa del respaldo («no la podemos abrir», spec 6j) salvo que el atajo lo cifre (sin verificar); en Android no sirve sin app nativa; depende de W50 (el servidor) y de las pruebas de Wilmer en su iPhone (T6). **Meta flexible.**
  - **3 · App nativa:** llega sola (atajos de Apple y aviso de Google Wallet en Android). Después de la beta (la app nativa está fuera de la beta, libro BETA). Ni así es seguro: «Apple's automations do not always run» (PayShare, `VERIFICACION.md`).
- **Pregunta 2b · ¿Cómo se ve lo gastado en Tu plata?** (`INFORME.md` §5, corregido por `VERIFICACION.md`)
  - **1 (recomendada) · «Una línea»:** debajo de las cajitas, «Esta semana anotaste ₡18,000» (y «2 sin grupo» si hay); tocarla abre la lista con «Cambiar» y «Quitar».
  - **2 · «Barra de la semana»:** la misma cifra como barra delgada contra «por semana». Decí en la página que solo cuenta lo anotado.
  - **3 · «Cuadre de la semana»:** una vez por semana, «¿Cuánto tenés hoy en la cuenta?» y la app dice cuánto gastaste. Marcala como **idea nuestra, sin una app que lo haga así** y **solo maqueta: toca el motor**.
Para pegar en la maqueta: un botón de maqueta que pega un aviso de ejemplo inventado (comercio y monto inventados, sin datos de nadie).

### PF3 · «Por quincena»
Wilmer: «la tabla de por quincena está larga y confusa. rediseño aquí también».
Mismas cuentas de la P (`ppQuin…`, §4 de P/NOTAS: comprobadas); solo cambia cómo se ven.
- **A (recomendada):** dos cajitas lado a lado, «Del 1 al 15» y «Del 16 al fin de mes», cada una con lo que queda en grande; tocar abre el detalle (entra, sale, queda). «Pasá ₡X de la otra quincena.» en una línea debajo, solo si hace falta. Sin rojo.
- **B:** una fila en «Tu mes», «Por quincena · ₡X y ₡Y ›», que abre la misma hoja de detalle.
- **C:** una barra partida en dos (cada mitad, una quincena; pintado, lo que sale), con los montos en texto al lado (dataviz: el color nunca va solo).

### PF4 · Tu plata más corta
Wilmer: «no sé si hay que rediseñar tu plata la verdad. vamos bien pero esto de hoy me perdió un poco. hay tanta cosa en tu plata que creo que el sabías que, sobra».
En las tres sale el consejo «¿Sabías que…?» de Tu plata. Medí el alto de Tu plata con el PRO y el «Ejemplo del PRO» a 390 × 844 con las áreas seguras (47 px arriba y 34 abajo; ESTADO §7b, 7 oct) y poné el número en cada opción, junto al de la P de hoy.
- **A:** solo sale el consejo.
- **B (recomendada, salvo que lo medido diga otra cosa):** sale el consejo y lo del PRO va junto en «Tu mes»: las barras ahí, y lo gastado y la quincena como filas con «›» dentro de esa tarjeta.
- **C:** B más «Ahorro de emergencia» y «Gastos del año» como filas cortas con «›».
Las variantes de PF4 usan lo recomendado de PF2 (1) y PF3 (A), y lo dicen.

### PF6 · «Ya pagué»: las cajitas se llenan solas (ya decidido)
Wilmer: «Se llenan solas (Recommended)». No es pregunta: va como «Así quedaría», con una sola captura y su caja de comentario.
- Al escribir el monto, «Bajó la deuda» y «Horas a casa» se llenan solos, con el interés estimado de la v7.59 (W43a, opción A).
- **Matemática:** copiá `estInterest`, `payInt` y `payIntText` de la v7.60 (`git fetch origin proto/v760`, `app/index.html`, alrededor de la línea 2160 de la copia sin WEBP) **sin cambiarlas**. Probá con un guion aparte que dan lo mismo que la v7.60 en al menos 30 casos (tarjeta y préstamo, ₡ y $, tasa «No la sé», monto menor que el interés, póliza), y velo fallar cambiando una cifra.

## 3. La página
- Partí de `hoja-ingreso/plantilla.html`, `build.py` y `probar.py` (tokens de la app, día y noche, barra fija «Copiar mis respuestas (n)», cajas de texto de 16 px, se recuerda al recargar).
- **Las capturas van como archivos aparte**, no en base64: el HTML debajo de 200 KB (memoria corta, «Publicar maquetas y páginas»). Carpeta `SP/pro-op/pagina/` con `index.html` y `img/`.
- Título corto: «El PRO, en opciones». Le habla de vos; no dice «Wilmer».
- Lo que se copia, por ejemplo: «PF1: A — … / PF2a: A / PF2b: 1 — … / PF3: A / PF4: B / PF6: — …».
- `probar.py` con sus sabotajes vistos fallar: desborde a 320, 360 y 390 con todo abierto, botones de 44 px, letra de 14 px o más, consola, imágenes cargadas, copiar exacto, recordar al recargar, día y noche, sin recursos externos, sin WEBP, peso, y que la página no trae preguntas fuera de las de §2.

## 4. Medidas de las maquetas (cada una vista fallar)
- Desbordes de cada variante: 320, 360, 390 × día y noche × es y en (la función de `P/pub/guiones/p-desbordes.py`).
- Con el PRO apagado, la O no cambia (`p-igual.py`).
- Prueba de humo: todas las pestañas y hojas, sin errores de página ni «undefined» visible.
- La matemática de PF6 (§2) y que PF3 y PF4 dan los mismos montos que la P.
- Las capturas, miradas una por una.

## 5. Entrega (en el repo, sin commit)
- `docs/investigacion/2026-10-12/pro-opciones/`: `NOTAS.md` (qué se armó, medidas con su falla vista, textos nuevos ES/EN, dudas con tu recomendación, «No comprobado en: iPhone, Safari de iOS, visor de claude.ai»), guiones, `build.py`, `plantilla.html`, `probar.py`, `imagenes/`, y el parche de cada variante si sirve para rearmar.
- En tu respuesta final, 15 líneas como máximo: qué opciones quedaron, medidas, dudas y archivos.
