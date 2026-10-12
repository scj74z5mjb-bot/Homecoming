# Encargo · maqueta P (PRO) sobre la O cerrada

Escrito el 12 oct por la coordinación del chat de diseño. Wilmer, 12 oct: «dale, armá P ya con la marca de O10». La primera P se perdió con el contenedor viejo: no quedó ni el encargo. Por eso este encargo vive en git.

## 0. Antes de empezar
- Leé `CLAUDE.md` (reglas 1–12), `docs/ESTADO.md` §7 y §7b (registro de errores) y `docs/investigacion/2026-10-05/finerd/maquetas/LENGUAJE.md` (todo; sobre todo 15, 16, 18, 23, 29, 32, 34).
- Repo: `/home/user/Homecoming`, rama `claude/investigacion-finerd`. Scratchpad (`SP`): `/tmp/claude-0/-home-user-Homecoming/26ae6732-9050-56e1-9810-eeb325124184/scratchpad`. Trabajá en `SP/maq-P/`.
- Chromium: `export CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`. WebKit de Playwright puede no estar instalado; si lo necesitás, decilo en el informe.

## 1. Objetivo
Una maqueta navegable **P**: la O cerrada con el PRO adentro, tal como lo eligió Wilmer el 9 y 10 oct. **Con el PRO apagado, P es la O cerrada sin un solo cambio.**
- 8c: el PRO anota lo gastado. Lo básico va partido en grupos, cada grupo con su monto planeado. Lo gastado se compara con lo planeado, por grupo.
- 9b: una pestaña «Quincenas» en el PRO con «Entra / Sale / Queda» por quincena, sin rojo. Cuando una quincena no alcanza, aparece «Pasá {amount} de la otra quincena.».
- 10b: «El mes» del PRO con una barra por grupo. Wilmer: «con menos px para las barras y que los colores matcheen los colores que tienen en el carrusel». Las barras miden 12 px y llevan los colores del carrusel de Deudas.
- 11b: una puerta en contexto, más la fila «Presupuesto PRO ›» en Ajustes (11a).
- S2a: en Tu plata, la cajita del PRO calcula con lo gastado. Wilmer: «s2a veo demasiado texto, no sé si con cajitas se puede simplificar. Siento que sí.» Va con cajitas y con menos texto.

## 2. Fuentes. Construí con lo que Wilmer vio, no con lo que vos imaginás
- Las maquetas que Wilmer eligió, con sus textos: `docs/investigacion/2026-10-08/presupuesto-rediseno/pagina/mockups.js` (`M['8c']`, `M['9b']`, `cardQuincena`, `M['10b']`, `listaMes`, `cabezaMes`, `M['11b']`) y `pagina/decisiones.json` (textos ES/EN de cada opción, notas). Página publicada: https://claude.ai/artifact/NXcC4Q7Tum8U1AKPwxK2kp.
- El informe: `docs/investigacion/2026-10-05/finerd/reports/Rediseño del presupuesto y Progreso.md`, decisiones 8–11 y la sección «El PRO: qué entra…». Incluye las siete reglas sin trampas y la regla de lo gratis (6e9 C).
- S2a: `docs/investigacion/2026-10-09/por-semana/build.py` (opción `('2','a')`: cuenta, cuatro reglas y textos ES/EN), `matematica.py` (`por_dia`, `mil`, `con_tope`, `S2a`) y `capturar.py` (cómo se veían la cajita y la hoja).
- La O cerrada: `docs/investigacion/2026-10-05/finerd/maquetas/O/NOTAS.md` (§6 y §10), `O/index.html.patch`, `O/pub/` y `O/pub/guiones/`.
- El PRO de hoy (6k, borrador, nunca aprobado): `docs/investigacion/2026-10-08/presupuesto-rediseno/pagina/datos/presupuesto-v760.html`. Sirve para copiar lógica (quincenas, grupos), nunca su diseño.

## 3. Cómo armar la base (O cerrada)
1. Sacá `app/` de `proto/l-cambiar` en 10ded26 (v7.57): `git fetch origin proto/l-cambiar` y luego `git archive 10ded26 app | tar -x -C SP/maq-v757/`, o `git worktree`.
2. Hacé la copia sin la línea WEBP: `grep -v '^const WEBP=' index.html > index.sinwebp.html`. Su md5 tiene que dar `fab0cd3a…`.
3. Aplicá `O/index.html.patch`. La copia sin WEBP tiene que dar md5 `cbee521a…`. Aplicado sobre el `index.html` con WEBP, tiene que dar la O completa.
4. Si un md5 no cuadra, parás y lo decís. No sigas sobre una base distinta.
5. **La línea `const WEBP=` nunca se imprime: ni `head`, ni `cut`, ni 60 caracteres.** Solo se comprueba con `md5sum` y `wc -c`. Buscá siempre sobre la copia sin WEBP. Ningún `.xlsx`.

## 4. Qué construir

### 4.1 Interruptor del PRO (solo maqueta)
- En el panel de la barra (`barra-P.html`, copia de `O/pub/barra-O.html`) va un grupo «PRO» con «Apagado» y «Encendido». Se recuerda en ese navegador.
- Arranca en «Apagado».
- Con «Apagado», toda medida vieja de O tiene que pasar igual (ver §6).
- Los datos de la app siguen en `homecoming.v7.maqM`, la llave de O, a propósito: así Wilmer tiene sus datos.
- Lo del PRO (grupos, gastos, quincenas) va en una llave aparte, `homecoming.v7.maqP.pro`, para no tocar los datos de O.
- «Cargar datos de ejemplo» también carga un ejemplo del PRO: grupos que suman lo básico del ejemplo y unos 6 gastos en el período. Para las quincenas, usá el ejemplo de 9b de `mockups.js` (800,000 y 650,000).

### 4.2 Dónde se entra (11a + 11b)
- **Ajustes:** fila «Presupuesto PRO ›», sin ícono, con la flechita en la línea de 347 a 390 (LENGUAJE 11). Con el PRO encendido abre la pantalla del PRO. Con el PRO apagado abre la oferta.
- **Hoja «Lo básico»:** última fila «Partir lo básico en grupos ›» (EN «Split your essentials into groups ›»). Abre la oferta.
- **La fila de «Lo básico» no sale en estos casos:**
  - con el PRO encendido;
  - si «Tu mes» dice «No alcanza»;
  - si la hoja se abrió desde la puerta de 6b («Revisar lo básico ›»);
  - con una deuda atrasada.
- **Oferta:** el título y las tres líneas de `M['11b']`. El precio va en una **caja punteada** («El precio todavía no existe», como en la página). Dos botones del mismo tamaño, peso y color: «Ver el PRO» y «Ahora no». Nada marcado de antemano y sin relojes.
  - En la maqueta, «Ver el PRO» enciende el PRO y abre su pantalla. No cobra nada.
  - «Ahora no» cierra la oferta.
  - La oferta sale una vez por toque, nunca sola.

### 4.3 Pantalla del PRO
- Pantalla completa, como Ajustes, con «‹ Atrás» arriba.
- Pestañas «Armar / El mes / Quincenas / 6 meses», como en `M['9b']`.
- «6 meses» queda fuera de esta ronda. Va una caja punteada «6 meses: en otra ronda» (texto de maqueta, sin inglés, como el panel).
- La pareja queda fuera de esta ronda. Anotalo en dudas.
- **Armar:** cada grupo con su monto planeado, más «Cambiar» al campo exacto. Los grupos y sus nombres ES/EN están en el informe, 8b («Los nombres son propuesta sin fuente»). Si `M['8c']` muestra menos grupos, mandan los de la maqueta.
  - **Decisión de la coordinación (va como duda para Wilmer):** los grupos no cambian lo básico. Si suman menos, sale una fila «Sin grupo» con lo que falta. Si suman más, sale un aviso sin rojo. Así el PRO no toca la matemática de lo gratis (regla 6e9 C).
- **El mes:** cabeza como `cabezaMes()` y lista como `listaMes(true)`.
  - Una sola barra por grupo, nunca dos. Mide 12 px, con los colores del carrusel de Deudas tomados del CSS de O (`--` tokens). No inventes colores.
  - El monto en colones va a la derecha, con el % chico al lado, nunca solo (10b).
  - 8c y 10b caen en la misma barra. La barra muestra **lo gastado contra lo planeado** (8c). En el panel va un interruptor «Barra de cada grupo: Lo gastado / Parte de lo que entra» para que Wilmer vea las dos lecturas.
  - Botón azul «Anotar un gasto» (no albaricoque: LENGUAJE 15 deja albaricoque solo en «Ya pagué», «Ya lo pagué» y «Anotar el pago»).
  - **Hoja «Anotar un gasto»:** monto, grupo en fichas (los grupos y «Otro», que es lo de fuera de lo básico) y fecha (hoy). En 3 o 4 toques. Al tocar un grupo «›» se ven sus gastos del período, cada uno con «Quitar» y Deshacer.
- **Quincenas:** como `cardQuincena(true)`. Dos bloques, «Del 1 al 15» y «Del 16 al fin de mes», con Entra / Sale / Queda. Sin rojo en ningún caso. Si una quincena queda negativa, sale «Pasá {amount} de la otra quincena.». Copiá la lógica de reparto de `mockups.js`. Si no alcanza, copiala de `presupuesto-v760.html` y decí de dónde salió.

### 4.4 Tu plata con el PRO encendido (S2a)
La cajita «Por día» de la O pasa a ser la cajita S2a. Con el PRO apagado sigue la de O.

**Cuenta. Solo maqueta: depende de O10.**
- `Q` = lo que te queda en el mes. Es el número de «Tu mes» de O: no cambies su función.
- `p_g` = lo planeado del grupo g.
- `s_g` = lo gastado del grupo g en el período. El período va de un día de pago al siguiente: los mismos días que la cajita «Hasta que te paguen».
- `s_o` = lo gastado en «Otro».
- Te queda hoy: `H = Q − Σ max(0, s_g − p_g) − s_o`. Lo gastado dentro de lo planeado ya está restado en `Q`. Solo resta lo que se pasa del plan y lo de fuera de lo básico. Es la regla 1 de S2a, llevada a grupos.
- `d` = días que faltan, los mismos de «Hasta que te paguen».

**Qué muestra la cajita:**
- **Si `H ≤ 0`:** no hay «por semana». Va la frase sin rojo de siempre (regla 3 de S2a).
- **Si `d < 7`:** el rótulo es «Hasta el {día}», con `con_tope` de `matematica.py` (regla 2).
- **En cualquier otro caso:** `mil(7 × por_dia(H, d))`, hacia abajo al millar, con la línea chica «con lo anotado» (regla 4).

**Hoja:** cajitas en vez de frases. Por ejemplo «Te queda hoy», «Lo gastado que anotaste» y «Días que faltan», más una sola línea. Más un botón «Anotar un gasto». Usá los textos de S2a que Wilmer vio en la página «Por semana»; lo que acortes o cambies es texto nuevo y se marca así.

**Marca O10:**
- En NOTAS y en el panel («Cuentas de maqueta: dependen de O10»; solo en el panel, nunca en la app) queda dicho que lo gratis cuenta «por día» con los días del ciclo, y que el PRO cuenta «por semana» con los días que faltan.
- Pregunta a Wilmer: ¿el PRO también «por día»? No lo cambies vos.

### 4.5 Matemática
- Escribí un modelo aparte en Python (`pub/guiones/p-cuentas.py`) desde las reglas de §4.4 y `matematica.py`, **sin leer tu JS**.
- Comparalo con lo que muestra la maqueta en el navegador en 200 o más escenarios al azar (semilla fija). Incluí:
  - `d` igual a 1, 6, 7 y 31;
  - `H` negativo, cero y justo en el millar;
  - gastos en «Otro»;
  - grupos que suman más o menos que lo básico;
  - dólares.
- Agregá `--romper`: cambia `H` por `Q − Σ s_g` (contar dos veces lo básico) y tiene que dar diferencias. Si no las da, la prueba no sirve.
- Quincenas: el mismo método. Comprobá que Entra − Sale = Queda en cada bloque, y que la suma de los dos bloques cuadra con «El mes».

## 5. Reglas que no se rompen
- **Regla 1:** nada de esto va al spec ni a `app/`. No toques `app/`, `pruebas/`, `servidor/`, `arte/` ni el spec.
- **Regla 4:** ediciones exactas: cada texto a reemplazar aparece una sola vez (como `O/pub/guiones/ed_o4.py`). Las ediciones viven en `pub/guiones/ed_p.py`, repetible desde la O cerrada.
- **Regla 5:** cero `(?<`.
- **Regla 6:** `esc()` en todo lo que escribe el usuario (nombres de gasto, si los hay).
- **Regla 7:** toda frase visible va en el diccionario I18N, ES y EN, 1 a 1 y con los mismos `{marcadores}`. Nada armado con pedazos. Cada texto nuevo va en una tabla «Clave · Español · Inglés · ¿Aprobado?». Aprobado = Wilmer lo vio en una página o captura (decí cuál). Lo demás dice «texto nuevo, lo aprueba Wilmer».
- **Regla 8:** el código no dibuja arte.
- **LENGUAJE:** cajitas celestes (29), arte chico en hojas (16), barras de avance a 18 px menos las de «El mes» del PRO, que van a 12 (32-10b), flechitas a 347 (11), menos texto (19). Funciona de día y de noche, y nada se sale de la pantalla a 320, 360, 390 y 414.
- **Las medidas de pantalla en iPhone instalado** llevan las áreas seguras (`:root{padding-top:47px!important} nav.tabs{padding-bottom:calc(6px + 34px)}`). Las capturas sin eso se rotulan así.
- **Fuente:** el contenedor dibuja con Inter y el iPhone con otra fuente. Las medidas de texto dicen «en Chromium del contenedor».
- **Skills (regla 11):** cargá `dataviz` antes de pintar las barras y validá los colores con su script. Decí qué skills usaste y cuáles no aplicaban.
- **Sin nombres de modelos** en archivos del repo.

## 6. Pruebas (cada una se ve fallar una vez; si no puede fallar, no cuenta)
- **PRO apagado = O cerrada:** corré las medidas de O sobre P con el PRO apagado: `probar_O.py` (87 de 87), `o-func.py` (87 de 87), `o4-medidas.py` (0 fallas), `o4-pordia.py` (11 de 11), `o-desbordes.py` (0), `o3-duplicadas.py` (0), `o3-subrayado.py` (0 con raya) y `o2-recorrido.py`. Adaptá solo las rutas.
- **Nuevas (`pub/guiones/p-*.py`):**
  - la oferta: dónde sale y dónde no, con los cuatro casos de §4.2; los botones iguales al px en alto, ancho, peso y color;
  - las pestañas;
  - anotar un gasto y Deshacer;
  - Quitar;
  - las barras (12 px, colores del carrusel, % nunca solo);
  - la cajita S2a en sus tres casos;
  - Quincenas sin rojo;
  - nada fuera de pantalla (320/360/390/414 × día/noche × es/en);
  - paridad del diccionario.
- **Humo:** una prueba que abre **todas** las pantallas y hojas de la app con el PRO apagado y encendido. Falla con cualquier error de página, error de consola o «undefined»/«NaN» visible (error del 9 oct).
- **Funciones duplicadas:** ninguna después de las ediciones.
- **Capturas** antes (O) y después (P) a 390, día y noche: Ajustes, hoja Lo básico, oferta, Armar, El mes (las dos lecturas de la barra), Anotar un gasto, Quincenas (una que alcanza y otra que no), Tu plata con la cajita S2a y su hoja, y el caso `d < 7`. Van en `docs/investigacion/2026-10-05/finerd/imagenes/p-<cosa>-<antes|despues>-<dia|noche>.jpg` (780 px, calidad 80). Miralas una por una.

## 7. Entrega
- **En el repo**, en `docs/investigacion/2026-10-05/finerd/maquetas/P/`:
  - `index.html.patch`: de la O cerrada sin WEBP (`cbee521a`) a P sin WEBP. Comprobá con `patch --dry-run`, con `cmp` y sobre la O con WEBP.
  - `NOTAS.md` con la estructura de O §10: qué se construyó y de dónde, textos, medidas antes y después, dudas para Wilmer (con las decisiones de la coordinación de este encargo), corridas, «No comprobado en: iPhone, Safari de iOS, visor de claude.ai» y skills.
  - `pub/` (`armar_pub.py`, `barra-P.html`, `probar_P.py`) y `pub/guiones/`.
  - El `<title>` de la navegable es «Homecoming maqueta P».
- **Navegable armada** en `SP/maq-P-pub/` (`index.html`, `stk/`, `icons/`), lista para publicar. **No publiques todavía**: primero la revisa `revisor-entrega` y después te aviso.
- **Commits:** uno por cambio, en español, terminados con estas dos líneas:
  ```
  Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
  Claude-Session: https://claude.ai/code/session_018s9qsLi3RdSA7qL2qUr8qq
  ```
  Después de cada commit, `git push -u origin claude/investigacion-finerd` (nunca `--force`, nunca otra rama): la P anterior se perdió porque quedó solo en el contenedor. Antes de cada commit, `git status` en la raíz: nada suelto (capturas, `.py`) fuera de su carpeta. Mientras trabajás, la coordinación no hace commits en la rama.
- **Informe final** (40 líneas como máximo):
  - qué hiciste;
  - los md5;
  - cuántas pruebas pasan y cómo se vio fallar cada una;
  - dudas para Wilmer;
  - qué no pudiste;
  - qué no comprobaste.

  Nada de «listo» sin el número que lo muestra.
