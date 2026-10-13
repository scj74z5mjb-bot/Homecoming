# Estado de App (síntesis para el Project) · 13 oct 2026

Leído en `origin/claude/dreamy-faraday-wt46rh` @ 80114c8 (13 oct, 07:21 UTC) más `git ls-remote` de las ramas. Fuentes cortas: MC = `docs/MEMORIA-CORTA.md`, ES = `docs/ESTADO.md` (líneas de la versión de esa rama), HO = `docs/handoff/2026-10-12-app-noche2.md`, AV = `docs/avisos.md`, SP = `docs/HOMECOMING-v7-SPEC.md`, AR = `docs/ARRANQUE-CHAT-NUEVO.md`. El clon es superficial: `git log` de esa rama solo muestra 80114c8, así que los commits de abajo salen de los textos y de `git log` de `proto/v760` y `beta-prueba`.
Ojo: ES §1–§10 (líneas 22–258) están desfasadas desde el 2 oct (ES l.24); lo vigente es el encabezado de ES (l.3–18), MC y HO. Lo viejo va marcado.

## 1. Qué es esta rama y qué toca
- Chat de **App**: código, spec, versiones y Netlify (MC l.6). Rama propia `claude/dreamy-faraday-wt46rh` (80114c8). Nadie escribe en la rama de otro chat (MC l.9).
- Ramas que App escribe, según `git ls-remote origin`:
  - `proto/v760` @ 498ff53: la v7.60 en construcción. Es la única viva. (MC l.13 dice b4fff4e y HO dice de7990f: ya están viejos.)
  - `beta-prueba` @ d525276: la v7.59.1 publicada en Netlify (`sw.js` dice `homecoming-v7.59.1`). Se sube una vez por versión terminada (MC l.28).
  - `beta`: **no existe** (ls-remote; SP l.1301 «Todavía no existe»). Nace de `beta-prueba` solo con el sí de Wilmer (SP l.1300–1302).
  - `proto/anillo`, `l-cambiar`, `r-tumes`, `t-txt`, `t-ui`, `tour`, `union`, `v756`, `v758`, `v759`: historia ya unida (ES l.45–49, l.4). Hoy no se tocan.
  - `main` @ 3ab9535 = v7.16, producción. **Nunca** (candado `.claude/hooks/no-main.sh`; MC l.28). PR #1 existe: nunca mergearlo (ES l.52).
  - `claude/keen-newton-oi0v5e`: «No es de esta sesión. No tocar» (ES l.49). Dos ramas más de pruebas del pase (`claude/latido-pase-prueba` y otra `claude/prueba-pase-…`) existen en el remoto; no encontrado qué son.
- Las otras dos ramas son de otros chats: Diseño `claude/investigacion-finerd` (libro `docs/DECISIONES.md`) y Tablero `claude/tablero` (director, kanban) (MC l.5–9).
- **Cambio en marcha:** T028 y T029 (Tablero, 13 oct, ~1:25 y 1:30 a. m.): todo pasa a un Project de Claude Code; los hilos de App y Diseño siguen en su rama; Tablero arma `docs/project/` y avisa cuándo pasar; hasta entonces «no muevan nada» (AV de `claude/tablero`). **T028 y T029 no están en `docs/avisos-vistos.txt` de App** (la lista llega hasta T027, D012, D013): App todavía no los marcó como vistos.

## 2. Versión publicada, en curso, y qué falta
- **Publicada:** v7.59.1 en `beta-prueba` @ d525276 (doble toque 94c47e6 + flecha d525276; Wilmer: «ya revisé, arreglado», 8 oct; ES l.4). Antes: v7.59 bee9a6e, v7.58 f54e81c. Producción `main` sigue en v7.16.
- **En curso:** v7.60 (miles al escribir, P8 b en todas las monedas, `.btn` centrado, y lo decidido en el cierre del 8 oct) en `proto/v760` @ 498ff53, `sw.js` en `homecoming-v7.60`, 45 archivos distintos de `beta-prueba`.
- Dentro de proto/v760 (git log): cierre de v7.60b (de7990f), arreglos por la letra (ca5ee9c Progreso, ec20890 y 3143652 Tu plata, f68fba2 etiqueta del recorrido, 9a91560 pruebas con dos letras, 0c36693 y 65737ef u14, 498ff53 CLAUDE.md con `letratest.py`). Spec: «arreglos por la letra», puntos 18 a 22 (SP l.1259–1264).
- **Qué falta para subirla** (HO foco 2; ES l.5, l.9, l.15–16; AV A017–A020):
  1. Suite completa de la v7.60 **con** los arreglos de la letra, solo Chromium (`MOTORES=chromium`), con las dos letras (SP l.1263). Corría en un contenedor que el chat nuevo no puede leer (AV A020). Resultado: no encontrado. La corrida anterior (sin los arreglos): 46 de 51 limpias y 5 en rojo iguales en la v7.59.1 (`docs/investigacion/2026-10-13/suite760/LEEME.md`).
  2. Revisión de los arreglos nuevos (`revisor-entrega`, y `revisor-iphone` por lo visible). 3143652 y 65737ef dicen «revisión del 13 oct», pero no encontré el informe.
  3. Unión local sobre `beta-prueba`: la de 3a2a69b era sobre de7990f y nunca se subió; hay que rehacerla con 498ff53. Choques conocidos: `app/sw.js` (queda v7.60) y `CLAUDE.md` (51 líneas de pruebas); `index.html` idéntico al de proto/v760; sin `presupuesto.html`; `netlify.toml` sin cambios (HO foco 2).
  4. Aviso «para: Tablero» antes de subir; después `curl`: versión en `sw.js`, `x-robots-tag`, `presupuesto.html` 404, `x-hc-boveda` (MC l.28; HO).
  5. Wilmer: «B» (9:12 p. m., no subir hasta arreglar la letra; ES l.15) y «hagamos la A recomendada, dale» (11:26 p. m.). p12 «A»: subir apenas la suite salga limpia (ES l.9). La letra de la etiqueta del recorrido «lo último lo mira Wilmer en su iPhone» (SP l.1263); SF Pro nunca se probó.
- **v7.61** (no empezar sin leer avisos de Tablero, HO foco 4): SP l.1233 (Tu plan opción 1, dos frases), fecha de fin quieta (cambia la regla 4 de v7.59; `mathcheck.py` baja el saldo de lo pagado), empate solo con el ahorro, W23, W22, N58-5, pegar sobre «0», marco del recorrido, «twice a month», punto 17 (frases «pasan a» del motor). La matemática la construye el modelo grande; lo demás, el rápido (p11 A; ES l.9).

## 3. Orden de versiones hasta la beta (SP l.1938–1960, «A» de Wilmer, 12 oct)
Cada versión sube primero a `beta-prueba`, Wilmer la ve, y con su sí pasa a `beta`. Si algo falla en la revisión, la beta espera.
- v7.60 M: en curso (sección 2).
- v7.61 Tu plan: frena N60-9 (el consejo «el mes en que terminás» se le muestra una vez con foto) y el spec de p10.
- v7.62 No perder datos (U3 + respaldo apagado): frena los pasos de iOS (X4) y la prueba de WhatsApp (X2).
- v7.63 Piel: frena P1 y P2 del plan de Diseño y el formato de montos.
- v7.64 Pantallas: frena PM2 a PM5, PM7, PM11, PM15, W10, W11, W41. Aquí van las cajitas de ¿Y si…? (P22) y Tu plan en tarjeta nueva (C25).
- v7.65 Textos: frena PM6 (C18 contestada; **C19, la frase F3, abierta en Diseño**, bloquea P33), PM10, PM12, PM13, O10, T10.
- v7.66 Tu mes: frena H1 y el spec de S1b.
- v7.67 Ingreso sin día fijo (U5): frena las respuestas del barbero (X3) y PM9.
- v7.68 ¿Ya pagaste?: frena el issue 03 del tablero.
- v7.69 Horas (U6): sin freno.
- v7.70 PRO (PF1 a PF4 y matemática del presupuesto 6k): frena PF1 a PF4 (sobre todo PF2).
- v7.72 Bienvenida viva: frena el arte de Wilmer (T1b, W14 a W16).
- v7.73 Dólares (flexible): frena las 10 decisiones y los términos del BCCR; si no está listo, se salta.
- v7.74 Lista para la beta (U4): todo lo anterior. Luego **Ensayo** de Wilmer en su iPhone (más un Android prestado) y **Beta** con 5 a 8 personas. No hay v7.71.
- Antes de pasar algo a `main`: `BETA=false` y quitar el `noindex` (SP l.1971). La tasa «No la sé» se actualiza en enero 2027; una prueba falla sola si pasa la fecha (SP l.1975).

## 4. Decisiones de Wilmer que esperan
Lo único que ES/HO ponen en «Espera a Wilmer» para App (HO sección «Espera a Wilmer»):
- **p13** (kanban, B «no entiendo, explicame»): falta una tarjeta nueva, id nuevo `app-p15-…`, que explique «Faltan de anotar» y cómo decirlo. Se contesta en el kanban.
- **W34** (lo que se ve de la v7.51): faltan las fotos; la pregunta está en `docs/investigacion/2026-10-12/pagina-preguntas/tanda3-para-kanban.md` punto 5. Kanban.
- **p10 leída como A** («¿Y si…?» dice lo que pasa al anotarlo, como la v7.58): falta escribirla en el spec como punto propio, con la prueba «lo que dice ¿Y si…? = lo que pasa al anotarlo». Nota de Wilmer: «prefiero que diga lo que hace pero explicado sencillo en cajas» (ES l.9).
- **De Diseño que tocan a App** (se contestan en el chat/kanban de Diseño y Tablero, no aquí): **O10** (los 13 textos con « %», SP l.1255 punto 16), **C19** (frase F3 de «Ya pagué», bloquea P33), el formato de montos antes de la v7.63 (HO).
- **Esfuerzo:** quitar `CLAUDE_CODE_EFFORT_LEVEL` de `.claude/settings.json`: App espera que Wilmer lo diga en el chat App (AV A020, T026).
- **Pase al Project:** esperar el aviso de Tablero (T028).
- **Sin código y viejas** (ES §6 del 2 oct, CLAUDE.md «Pendientes»; sin confirmar si siguen): D1–D11 del prototipo, «Faltan de anotar» vs. aviso K-5, texto de 6e5 C, tasas, peso de 5,3 MB, contraste del rojo de noche, respaldo 6j paquetes 3–4.
- Contestadas, no se preguntan otra vez: N60-6, N60-7, N60-9 (el consejo se queda), p11 A, p12 A, tanda 2 (A, A, A), W36 «septiembre» (SP l.1973).
- Dónde se contestan: **kanban** (https://claude.ai/artifact/66DCi7Eqmaq4UVhErgvzX7; formato en `claude/tablero:docs/tablero/kanban/FORMATO.md`; respuestas con `query` de `respuestas` donde `chat == "App"`, última leída 2026-10-12T23:17:04.037Z; MC l.17) y el **chat de App**. La página «Tu turno» ya no recibe tandas (T008; MC l.18).

## 5. Reglas propias de App que no están en CLAUDE.md
- **Tablero dirige:** antes de empezar algo, `git fetch origin claude/tablero`, leer sus avisos para App; si no dice nada, avisarle «para: Tablero» y seguir solo con lo decidido (Wilmer, 12 oct 4:08 p. m.; MC l.25; ES l.11).
- **Solo lo de la app** en este chat; coordinación y kanban son de Tablero (MC l.26).
- **Avisos** (MC l.24; ES l.13; AV l.3–5): una línea por aviso, código A, solo llegan con commit y push; cada decisión de Wilmer se anota el mismo turno con sus palabras y hora, al menos «para: Diseño»; lo que se le avise a Wilmer va «para: Tablero»; un aviso no es orden de Wilmer. Códigos leídos en `docs/avisos-vistos.txt`. Hook `.claude/hooks/avisos.sh`.
- **Preguntas a Wilmer** van como tarjetas del kanban (T008; ES l.12). Una foto por opción, con pregunta y letra dentro de la foto; contesta con una letra; prompts listos para copiar (MC l.33; ES l.146).
- **Netlify** (sitio `nacatamal`): `beta-prueba` una subida por versión; `beta` solo tras ver Wilmer todo; `main` nunca; verificar con curl; un aviso que pide push no autoriza subir (MC l.28–29). «Si los créditos bajan de 40, no se sube nada» (MC l.28): no encontré 40 de qué.
- **Matemática solo en xhigh:** `effortLevel` y `CLAUDE_CODE_EFFORT_LEVEL` en xhigh, push, y un chat aparte; al terminar vuelven a high (Wilmer 12 oct; MC l.31). Después de T029 el Project pone la matemática en xhigh (AV de tablero).
- **Modelos:** el rápido construye, el grande revisa; la matemática de la v7.61 la construye el grande (p11 A) (MC l.32; ES l.143–146). **Sin nombres de modelos en archivos del repo**, salvo `.claude/settings.json` y `model:` de `.claude/agents/*.md` (ES l.152).
- **Medidas de diseño** corren en ES y EN (SP l.1291) y con dos letras (Inter del contenedor y `FONTCONFIG_FILE=$PWD/letra-angosta.conf`; SP l.1263). No hay WebKit en el contenedor: decir «no comprobado en WebKit ni en iPhone» (ES l.5).
- **Toda condición que no esté en el spec** va marcada «supuesto mío» y se pregunta o se quita (ES l.193).
- **Montos siempre con coma de miles** (Wilmer, T024; SP l.58).
- **No escribirle (SendMessage) a un agente de un workflow que corre** (ES l.172; MC l.30).
- **Lenguaje con Wilmer:** todo en español, también los avances; menos palabras (ES l.140, l.144). Montos que él pasa no son privados; el Excel nunca se abre (ES l.156–157).
- **Git:** commits con `git commit -F` si el mensaje nombra «main» (ES l.153); trailer de sesión; push solo a la rama propia.
- **Pase de chat:** a más de 300 mil tokens el latido pide el pase; pasos en AR (MC l.35). App estaba en ~440 mil el 13 oct y esperaba un punto estable (AV A020).
- **Gasto:** pruebas y revisores sí, repetir corridas no; la suite completa una vez por versión (MC l.34).

## 6. Enlaces (candado = pide permiso de Wilmer; lista `.claude/enlaces-de-wilmer.txt`, hook `enlace-de-wilmer.sh`)
- Netlify, sitio `nacatamal`: https://beta-prueba--nacatamal.netlify.app (activo, v7.59.1; sin candado de hook, pero «una subida por versión»). https://beta--nacatamal.netlify.app: **no existe todavía**. Producción (`main`, v7.16): URL no encontrada. `presupuesto.html` en `beta-prueba` tiene que dar 404 (SP l.1306).
- **Con candado:** prototipo de Wilmer CK7ei7Vd3XkQqp75rb82nx; resultados del prototipo BZButdaEDYUjUm6kB3gnjf; abanico 6bbHrxc6VnHYDEmVcHSuRe; voces del presupuesto 6ppsezodMUVsdcLKcfsiYF; página de maquetas del presupuesto HnxC8zC8eRqSoAMxddMeC8 (la nombra `docs/investigacion/2026-09-29/presupuesto-donde-SINTESIS.md`). Prefijo `https://claude.ai/artifact/`.
- **Sin candado en el hook**, pero de Wilmer: «Tu turno» Fdiw4S8Bb7A8jd4fkR4bqe (versión 2, tandas 1 y 2; Wilmer pidió avisarle antes de volver a publicar, AR). Kanban 66DCi7Eqmaq4UVhErgvzX7 (lo mantiene Tablero; App escribe tarjetas con `update` y la `version`).
- **Enlace de prueba del prototipo:** Pq23PKGVgP7S62pxtwghxU (v5, 1ab6204, v7.56; ES l.77). Está viejo: no es la v7.60.
- El repo tiene PR #1 abierto (ES l.52) y `main` solo lo toca Wilmer.

## 7. A medias, y qué se pierde si el chat se cierra hoy
Git-seguro (en `origin`): proto/v760 @ 498ff53, esta rama @ 80114c8, handoff, spec, informes de `docs/investigacion/2026-10-13/` (suite760, tres-fallas-fuente). HO dice «Nada sin commit».
**Se pierde o no se pudo comprobar:**
- La **suite de la v7.60 con los arreglos de la letra**: corre en un contenedor aparte (AV A020); si se corta, hay que rehacerla (~64 min, ES l.162). Su resultado no está en git.
- La **unión local `beta-prueba` @ 3a2a69b** (worktree del scratchpad): nunca se subió, y ya es vieja.
- Las **tarjetas de p13 y W34** no están hechas (HO foco 3 y «En curso»); el borrador de W34 está en `tanda3-para-kanban.md`.
- Spec de **p10** sin escribir; **T028 y T029** sin marcar vistos y sin aviso de vuelta.
- Sin revisar: con solo cuotas y lo de más guardado, el paso 5 dice «Al mes, en total ₡100,000» y «Este mes pagás ₡70,000» (HO «En curso»).
- **Paso 10 del buzón** (hook de avisos al primer mensaje de Wilmer): estado no encontrado; A015 dice que con HEAD separado el hook no escribe `avisos-ultima-vez`.
- Pase de chat pendiente (App en ~440 mil, A020). Latido a 300 mil ya copiado.
- Workflows corriendo: no encontré ninguno registrado en ES.

## 8. Errores vigentes (ES §7b, líneas 193–220) y su regla
1. 12 oct · ¿Y si…? con cuotas dice «no cambia» y el plan baja de 3 a 2 meses (desde v7.59; ES l.219). El filtro de P2 b está en el reparto de `simulate`, que también usa el pago de una vez. Regla: al cambiar `simulate`, listar quién lo llama y la regla de cada uno; el modelo de `mathcheck.py` sale del spec y lleva pagos de una vez.
2. 12 oct · un dato con 3 decimales («99.999») se leía ×1000 en varias hojas (también en la v7.59.1; ES l.214). Regla: pruebas de ida y vuelta con datos importados raros (3 decimales, 0.07, 20 cifras) en todas las hojas que releen.
3. 8 oct · vuelve el acercamiento con doble toque en el recorrido (ES l.196, causa no confirmada). Regla: `zoomtest.py`; si vuelve, pedir grabación; decir «hipótesis» si no se comprueba.
4. 12 oct · frases que nombran la deuda «siguiente» con `rank` en vez del reparto del motor (ES l.215; SP punto 17). Regla: toda frase que dice a dónde va la plata sale del motor (`hits`, `target`).
5. 8 oct · teclado que compone los dígitos duplicaba el número (ES l.194). Regla: `v760fix.py` con composición (CDP); no comprobado en teclado real.
6. 8 oct · el guion limitó P8 b a colones sin que Wilmer lo dijera (ES l.193). Regla: «supuesto mío» o se quita.
7. 12 oct · D1 incompleto: no se buscó «primero/pasa a/siguiente» en todo el diccionario (ES l.213). Regla: `grep` en ES y EN, una fila por clave, y abrir Hoy, Tu plata, Progreso, consejos y recorridos.
8. 12 oct · pruebas que no miden lo que dicen: `margenestest`/`botonestest` medían el paso 4 como «wiz:5»; `v760b.py` copiaba lo que muestra la app como control (ES l.216–217). Regla: comprobar `wiz.step`; el control «queda como hoy» sale del motor.
9. 7 oct · `beta-prueba` mostraba la raya A y no la etiqueta D porque una opción solo del prototipo escondía el fallo (ES l.197). Regla: lo que sale sin elegir nada es lo decidido; `tourRs()` en origen limpio da D (W23 lo cierra en v7.61).
10. 13 oct · relancé la suite creyéndola muerta; dos corridas pisaron los mismos archivos (ES l.220). Regla: antes de relanzar, `ps -eo pid,lstart,cmd | grep -E '…'` y mirar la hora de la última salida.
Otros errores del registro (candados, enlaces de Wilmer, estimaciones de tiempo, código antes que spec) siguen vigentes en ES l.176–222; los candados: `no-main.sh` y `enlace-de-wilmer.sh`.
