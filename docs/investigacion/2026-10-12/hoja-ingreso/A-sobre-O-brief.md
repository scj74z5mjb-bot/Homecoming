# Encargo · la hoja del ingreso A sobre la O cerrada (12 oct)

Escrito por la coordinación del chat de diseño. Wilmer, 12 oct (libro H1): «Hoja del ingreso: A (cajitas y Cambiar) / Textos que salen: salen los dos»; después «solo cambiemos el every two weeks por biweekly» y, ante la contraria, «1 sí» a «twice a month», «2 sí» a las otras 9 frases y «3 dale» a aplicar A sobre la O de prueba.

## 0. Antes de empezar
- Leé `CLAUDE.md` (reglas 1–12), `docs/ESTADO.md` §7 y §7b, `docs/investigacion/2026-10-12/hoja-ingreso/NOTAS.md` (todo) y `docs/investigacion/2026-10-05/finerd/maquetas/O/NOTAS.md` §6 y §10.
- Repo: `/home/user/Homecoming`, rama `claude/investigacion-finerd`. Scratchpad: `SP=/tmp/claude-0/-home-user-Homecoming/21817c03-12c2-5ba5-803a-2edb769f21bb/scratchpad`. Trabajá solo en `SP/oa/`. Otro agente trabaja al mismo tiempo en `SP/pro-op/`: no toques esa carpeta.
- `export CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`. WebKit de Playwright puede no estar; si lo instalás, decilo.
- **La línea `const WEBP=` nunca se imprime**: ni `head`, ni `cut`, ni `grep` sin `-v`. Solo `md5sum` y `wc -c`. Buscá siempre en la copia sin WEBP. Ningún `.xlsx`. Nada de `(?<` en expresiones regulares. Sin nombres de modelos en archivos.
- **No hagas commits ni publiques.** La coordinación commitea y te dice cuándo publicar.

## 1. Base
1. `git fetch origin proto/l-cambiar` y sacá `app/` de 10ded26 (v7.57) a `SP/oa/maq-v757/`. Copia sin WEBP: md5 `fab0cd3a…`.
2. Aplicá `docs/investigacion/2026-10-05/finerd/maquetas/O/index.html.patch`: la copia sin WEBP tiene que dar md5 `cbee521a…` (la O cerrada). Con WEBP, la O completa. Esa es `SP/oa/maq-O/`.
3. Si un md5 no cuadra, parás y lo decís en tu respuesta.

## 2. Qué construir (`SP/oa/maq-OA/`, copia de `maq-O`)
- **La hoja del ingreso pasa a ser A** en toda la navegable: todas las entradas de `shSetField('sal')` (NOTAS §1). Partí de `hoja-ingreso/guiones/ed_ing.py` y `index.html.patch`, que se hicieron sobre la O del 9 oct (`5dd3fea8`); la O cerrada cambió, así que adaptalos. Edición exacta: cada texto a reemplazar aparece una vez; si no, parás y lo revisás.
- **Solo A.** B, C y la hoja de hoy no quedan en la navegable. Si separar A de B y C cuesta más que dejarlas apagadas sin forma de prenderlas, dejalas apagadas y decilo.
- **Textos (aprobados por Wilmer):** las 10 claves `ing_` de NOTAS §5, con un cambio: `ing_quin` en inglés pasa a «If you are paid twice a month, add both.». Salen de la hoja l.513 («Si lo que te entra cambia…») y l.554 («Diciembre también es para vivir.»), y en A «Llega a más tardar el 20 de diciembre…».
- **El mismo error en la bienvenida:** `ob_h3note` en inglés dice «If you are paid every two weeks, add both. If it changes, use a slow month.». Cambialo a «If you are paid twice a month, add both. If it changes, use a slow month.» (la quincena son 24 pagos al año; «every two weeks» son 26; Wilmer aprobó «twice a month»). Solo el inglés. Decilo en NOTAS.
- **La cuenta no cambia.** Ni `simulate`, ni `freeCash`, ni `paydays`, ni `weekAmount`, ni `aguiPlan`, ni `setSave`, ni las demás de la medida «intactas».

## 3. Medidas (cada una vista fallar)
- Corré `hoja-ingreso/guiones/medir.py` completo, adaptado a A sola sobre la O cerrada: desbordes (320, 360, 384, 390, 414 × día y noche × es y en, con los datos base y de estrés), consola, menos, valores, guardar, flujo, flechitas, diccionario, intactas. Y `--romper`: cada una tiene que fallar.
- Las medidas viejas de la O, sin cambiarlas, sobre la O con A: `O/pub/guiones/` (`o-desbordes`, `o-func`, `o4-medidas`, `o4-pordia`, `o4-etiqueta`, `o3-subrayado` y las demás que corran). Lo que cambie por A, explicalo uno por uno; lo demás tiene que dar igual.
- Prueba de humo: abrir **todas** las pestañas y hojas de la navegable (no solo la del ingreso) y fallar con cualquier error de página o «undefined» visible (error del 9 oct, §7b).
- Capturas a 390 (`hoja-ingreso/imagenes/oa-*.jpg`, JPG 80, 780 px): la hoja A de día, de noche, A abierta con «Cambiar», y A con la quincena en inglés. Miralas una por una.

## 4. Navegable
- Rearmá la navegable con `O/pub/armar_pub.py` (en una copia de los guiones dentro de `SP/oa/`; deriva rutas de su ubicación) en `SP/oa/maq-O-pub/` y corré `O/pub/probar_O.py`. Chromium a 320, 360 y 390; WebKit a 390 si está.
- No la publiques. Cuando la coordinación te diga, se publica en el enlace de prueba de la O: https://claude.ai/artifact/GqTeETmvDhNEdukXnhDh9P (nunca en https://claude.ai/artifact/7XPmSz1Tq3Vy8ocBWuza6k, que es de Wilmer).

## 5. Entrega (archivos en el repo, sin commit)
- `docs/investigacion/2026-10-05/finerd/maquetas/O/index.html.patch` regenerado: de v7.57 sin WEBP a la O con A (comprobado con `patch --dry-run`, `patch` + `cmp`, y con WEBP; md5 de la línea WEBP igual: `196524d9` con su salto). Guardá el md5 nuevo.
- `O/NOTAS.md`: sección nueva «§11 · La hoja del ingreso A (12 oct)» (qué cambió, medidas con su falla vista, md5, lo que no se comprobó).
- `hoja-ingreso/NOTAS.md`: sección «§10 · A sobre la O cerrada» con lo mismo en corto.
- Guiones nuevos o ajustados en `hoja-ingreso/guiones/` o `O/pub/guiones/`.
- **No comprobado en: iPhone, Safari de iOS, visor de claude.ai.**

En tu respuesta final, en 15 líneas como máximo: md5 de la base y del resultado, cada medida con su resultado y su falla vista, lo que cambió en las medidas viejas, dudas, y la lista de archivos tocados.
