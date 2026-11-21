Hola, Kimi. Esta es la tanda 6 de la app de finanzas personales de Costa Rica. En esta tanda **sí construís** en la app. Trabajás al mismo tiempo que el constructor de la v8, y por eso cada uno tiene sus archivos (ver «Archivos»). Todo está en este repo, `scj74z5mjb-bot/jubilant-fishstick`.

**Rama nueva: `kimi/tanda6`.** Sale de la base que te pasa el hilo de Kimi: es la unión de tu tanda 4 con la v8 (Homecoming `cfb8a11e`, filtrada como siempre). No sale de `kimi/tanda4` ni de `kimi/tanda5`. Si la tanda 5 no terminó, terminala primero (es la garantía, K063). Si Revisión te pide un arreglo de la tanda 4 o de la 5, ese arreglo va primero, en su rama.

**Piezas cerradas, de la más importante a la menos.** Terminá una pieza, hacé su commit y su push, y recién entonces empezá la siguiente. Si se corta a la mitad, lo que ya subiste sirve igual. La pieza que quede a medias lleva «INCOMPLETO» en la primera línea de su informe y dice qué falta.

## Reglas de toda la tanda

1. **El spec manda y no lo cambiás.** Cada pieza cita su sección. Si el spec no alcanza para decidir, no decidís: lo anotás en el informe con la línea del spec y seguís con lo demás.
2. **Sin texto nuevo.** No agregás claves al diccionario (`I18N`) ni frases visibles. Mover una clave que ya existe o borrar una que quedó muerta sí se puede. La paridad ES/EN 1:1 sigue (la mide `invariantes.py`).
3. **La matemática no se toca.** Nada de `simulate`, `rank`, ni de la cuenta de ninguna cifra. Si un cambio tuyo mueve una cifra visible, paralo y anotalo: es un error.
4. **Archivos.** Solo cambiás los de la lista «Tuyos». Los «Del constructor» no se tocan, ni siquiera para un arreglo chico: si hace falta, dejás el cambio como `kimi-h/parches/<nombre>.diff`, sin aplicar, y lo explicás.
5. **La capa v8 se arma, no se edita.** Las fuentes están en `v8/js/` y `v8/css/`. Después de cambiar una, `python3 herramientas/armar_v8.py` y `python3 herramientas/armar_v8.py --comprobar` (tiene que salir 0). El código base de `app/index.html` (fuera de los marcadores `/*v8:…*/`) se edita directo, con la regla 4 de `CLAUDE.md` (el texto a reemplazar aparece una sola vez).
6. **Cada prueba nueva tiene que poder fallar.** Control en verde y al menos un mutante que la pone en roja. «X de Y» en cada corrida, con las Y nombradas. «Todas pasan» no sirve. Los mutantes van en una copia (`app/mutante-<algo>.html`), que se borra al terminar aunque falle (`finally`).
7. **Pruebas que ya existen:** solo cambiás las que nombra cada pieza, y sin bajar la vara: lo que medían lo siguen midiendo, y sus mutantes siguen fallando. Si algo ya no se puede medir, decí por qué.
8. **Un commit por pieza**, con mensaje en español que diga qué y por qué. Push a `kimi/tanda6` y a ninguna otra rama; nunca `--force`.
9. **Una prueba de navegador a la vez.** Solo Chromium. Nada de servicios de afuera; no agregás `.circleci/` ni `.github/`.
10. Ningún archivo lleva el nombre de un modelo de IA. Todo en español. Sin datos personales.
11. No subís el caché (`app/sw.js`) ni `APP_V`: los sube el constructor al unir. Tus líneas para la lista de pruebas de `CLAUDE.md` van en `kimi-h/CLAUDE-lineas.md`; el constructor las pega.

## Archivos

**Tuyos:** `v8/js/60-pantalla-pro.js`, `v8/js/69-pro-beta.js`, una capa nueva `v8/js/83-lo-que-viene.js` con su `v8/css/83-lo-que-viene.css`, el código base de `app/index.html`, `app/index.html` armado, y en `pruebas/`: las carpetas nuevas que abras (`k6/`, `k6pro/`, `v8/respaldo49/`), `v8/k101.cjs`, `v8/k106.cjs`, `v8/viene48.cjs`, `rev761/ronda3|4|5/ysi_azar.py`, `v7116/h9_mas.py`, `v765/t65-wi.py`, `v8/sinpro.cjs`, `v760test.py` (solo m-02), `qtest.py` (solo K076) y las demás que nombre una pieza. Informes en `kimi-h/`.

**Del constructor (no se tocan):** `docs/` (el spec), `CLAUDE.md`, `app/sw.js`, `app/privacidad.html`, `app/privacy.html`, `servidor/`, `netlify/`, y en `v8/js/` y `v8/css/` todo lo que no está en «Tuyos». En especial `51-legal.js`, `72-respaldo-textos.js`, las capas nuevas del respaldo que salgan esta semana, `05-recorrido-franja.js`, `58-recorrido-pasos.js`, `59-recorrido-ajuste.js`, `67-ajustes-vista.js` y `82-donar.js`.

# Parte 0 · Lo que pidió Revisión de tu tanda 4

Revisión miró la unión (21 nov 16:23Z). El informe completo va a `/mnt/project-files/revision/2026-11-21-kimi-tanda4-cierre/`. Si trae algo más para vos, va en esta parte. Lo que ya adelantó:

- **0a.** `pruebas/v8/k101.cjs` y `pruebas/v8/k106.cjs` no están en ninguna rama. Solo existen como parches: `kimi-f/cierre3/k101.parche.diff` y `kimi-b/k106/parche.diff`. Traelas como archivos y corré cada una normal y con `MUTANTE=1`, con «X de Y».
- **0b.** `pruebas/rev761/ronda3/ysi_azar.py`, `ronda4/ysi_azar.py` y `ronda5/ysi_azar.py` siguen guardando seguido con 150 ms en la misma página. Es el mismo problema que tu F4 arregló en los otros 6 archivos: aplicá el mismo arreglo y mostrá corridas verdes seguidas.
- **0c.** `pruebas/v7116/h9_mas.py` solo tiene montos enteros o con ,5, y así no atrapa dos errores posibles: M con `Math.ceil`, y «Para vos» con la mitad hacia arriba. Agregá casos como ₡1,000,004 al 10 %, ₡450,000.50 al 3 %, $1,000.12 al 10 % y ₡1,000,049 al 1 %, con la cuenta hecha desde el spec. Agregá también dos mutantes (`Math.ceil` y la mitad hacia arriba) que tienen que fallar.

Informe `kimi-h/0.md`.

# Parte A · «Lo que viene» al pie de Ajustes (P180, spec 6v8.48)

Leé el spec 6v8.48 entero (puntos 1 a 8 y «Cuándo»). Resumen: en la pantalla principal de Ajustes, debajo de «Ayuda» y arriba de la línea de donar (`.dn-pie`, capa 82), un botón cerrado «Lo que viene» con flechita; al tocarlo se abren ahí mismo tres viñetas (`pp_v_resp`, `pp_v_tel`, `pp_v_par`).

- Va en una capa propia, `83-lo-que-viene.js` y su `.css`, que mira la pantalla de Ajustes. No toca la capa 67 (lo dice el spec) ni la 82: para que la línea de donar se acomode, usá el evento `resize`, como la maqueta (punto 5).
- Sin texto nuevo: las cuatro claves (`pp_next_t`, `pp_v_resp`, `pp_v_tel`, `pp_v_par`) ya existen en la capa 60 (punto 7). Si en la Parte B sale la capa 60, pasan a la 83.
- La maqueta de Diseño está en `/mnt/project-files/diseno/v8-piloto/semana-16nov/viene2/maqueta/maqueta2.js` (`__maqPie`). Si no la podés leer, seguí el spec, que trae las medidas.
- Prueba `pruebas/v8/viene48.cjs`. Mide cada punto del spec: lugar en el orden de la pantalla, 44 px, `aria-expanded` y `aria-controls`, la flecha y su giro, las tres viñetas en su orden y sin `pp_v_ysi`, letra y aire, que siempre empiece cerrado (al abrir Ajustes, al volver de una de sus pantallas y al recargar), que no se guarde en los datos, y las medidas del punto 6 con la línea de donar. Corré a 440, 390 y 320, de día y de noche, en ES y en EN. Mutantes: al menos «empieza abierto», «se guarda en los datos» y «la línea de donar no se acomoda».
- Corré también, sin cambiarlas: `v8/ajustes45/medir.cjs` (`ANCHO=440 ESTADOS=base` basta) y `v8/donar.cjs`. Ojo: `ajustes45` ya tiene 2 fallas en «una-pantalla-440x956» (958 > 956, la línea de donar); esas no son tuyas y no se cambian. Anotá si cambia el número.
- Punto de unión con el constructor: cuando el respaldo se prenda (spec 6v8.49 punto 6), la viñeta `pp_v_resp` sale. Eso lo hace el constructor después; vos dejala.

Informe `kimi-h/A.md`.

# Parte B · El código muerto del PRO (spec 6v8.45)

Desde «Sin PRO» (Wil, 19 nov) todo lo que era del PRO es de todos, la capa 69 lo prende siempre y la palabra «PRO» no sale en pantalla. Quedó código que ya no se alcanza.

1. **Primero probá que está muerto.** Para cada cosa, mostrá con una sonda que no se alcanza por ningún camino de la persona (toques, recarga, un archivo, un respaldo, datos de una versión vieja). Candidatos que ya vio el constructor: `shPro` y la hoja del PRO (sin entrada), `data-action="pf-toggle"`, las claves `pf_on`, `pf_off`, `pf_tag` y `pp_off_t`, las ramas de `S.pro.on === false` y la capa 60 (`60-pantalla-pro.js`). Si una cosa sí se alcanza, no la borrés: anotala.
2. **No borrés la capa 69.** Es la que prende el PRO en los datos nuevos, viejos y de archivo; `v8/sinpro.cjs` la mide (caso A-bienvenida y `MUTANTE=1`). Solo quitás de ella lo que el paso 1 probó muerto.
3. **Borrá lo muerto**, con las claves en ES y EN a la vez.
4. **Igual antes y después.** Escribí `pruebas/k6pro/igual.cjs`: con la app de antes (la base de esta tanda, sacala con `git worktree`) y la tuya, en los datos de ejemplo y en al menos 20 estados tuyos (con grupos y sin grupos, colones y dólares, PRO guardado apagado, sin la marca, un archivo viejo), compará el texto visible de las 4 pestañas y de cada hoja que se abre con un toque, y lo guardado en `localStorage`. Tiene que dar todo igual. Mutante: una copia que vuelve a enseñar algo del PRO, o que deja de prenderlo, tiene que fallar.
5. Corré `v8/sinpro.cjs` (648 de 648 en la base), `invariantes.py`, `v8/nombre-grupo.cjs` y `v780test.py`, y anotá «X de Y» antes y después. Los casos viejos por «Sin PRO» (la lista está en `CLAUDE.md`, «Casos viejos por "Sin PRO"») no cuentan.

Informe `kimi-h/B.md`, con la lista de lo borrado, la sonda que lo probó muerto y lo que no se borró.

# Parte C · Armá tu plan, paso 4, el botón lleno (K097)

Con el plan sin armar, si tocás el camino que no es el sugerido y volvés a revisar, el botón lleno vuelve al sugerido. El spec 6l S D5 dice «Al revisar, el botón lleno es el tuyo». La causa, según Tablero: `wiz.pick` se calcula como el sugerido mientras `needsPlan()`, sin mirar `wiz.method`, que fija `wiz-choose`. Buscalo en el código base de hoy (las líneas cambiaron) y confirmalo antes de arreglar.

- Arreglo en el código base, sin texto nuevo y sin tocar qué camino sugiere la app (eso es matemática).
- Prueba `pruebas/k6/k097.py`: elegir el que no es el sugerido, ir y volver, recargar a mitad del paso, y el control (sin elegir, el lleno es el sugerido). Bola de nieve y avalancha, ES y EN, 390 y 320. Mutante: la línea de antes.
- Corré `wiztest.py`, `v758test.py` (`SOLO=p05` y lo del paso 4) y `v761rev.py` (`IDIOMAS=es`), «X de Y» antes y después.

Informe `kimi-h/C.md`.

# Parte D · Dos pruebas con referencias viejas (K077 y K076)

- **K077.** `v760test.py` m-02 vigila el sha256 de `app/presupuesto.html`, que desde la v7.113 está en `borradores/presupuesto.html`. Que mida el archivo de hoy, con el mismo sha que tenía, y que falle si el archivo cambia (mutante: un byte distinto en una copia).
- **K076.** Hay nombres de modelo de IA escritos en el repo. Buscalos en `pruebas/` (por ejemplo `qtest.py`) y cambialos por el papel («el revisor», «otro agente») sin cambiar lo que la prueba mide. Los que estén en `docs/` o en `CLAUDE.md` no los tocás: los listás en el informe con archivo y línea, para el constructor.

Informe `kimi-h/D.md`.

# Parte E · Pruebas del respaldo, escritas desde el spec (6v8.49)

El constructor construye esta semana lo que falta del respaldo cifrado. Vos escribís las pruebas **solo desde el spec**, sin leer su código, para que la revisión sea independiente. Leé el spec 6v8.49 entero, y 6j donde lo cite.

- Carpeta `pruebas/v8/respaldo49/`, un archivo por punto del spec que se vea en la app: las pantallas del punto 3 (sin «Conectar otro teléfono»; «Traer tus datos» solo con la clave de rescate), los textos del punto 4 letra por letra en ES y EN, «Borrar todo» con los 8 días (2 g), «Lo que viene» del punto 6 y el interruptor del punto 8 (escondido sin `window.HC_RESPALDO===true`). Levantá el servidor con `servidor/local.mjs`, como `synctest.py`.
- El servidor ya tiene su prueba (`v8/boveda49.mjs`, 51 casos); no la repitas. Lo tuyo es lo que se ve y lo que la app manda.
- Con la base de hoy, varias van a fallar porque todavía no está construido. Está bien: cada una dice «no construido» en su salida y tiene un control que pasa hoy (por ejemplo, con `HC_RESPALDO` apagado no se ve nada). Lo que sí tiene que poder pasar es un mutante que falle por la razón que el caso dice.
- Si el spec deja algo sin decir, no lo inventés: anotalo como pregunta para el constructor.

Informe `kimi-h/E.md`, con cada caso, la línea del spec que lo pide y lo que da hoy.

# Parte F · Dónde queda la palabra «PRO» (solo medir)

Tu tanda 4 contó 504 apariciones de «PRO» y 190 de «cobr…». Hacé el inventario de las que están en `pruebas/`, en `app/` (fuera de comentarios) y en las cadenas de `I18N`. Separalas en: (1) se ve en pantalla hoy, (2) una prueba que exige el PRO apagado (las «viejas» ya listadas cuentan aparte), (3) comentario o historia. No cambiés nada en esta parte. Lo de `docs/` lo lista el constructor.

Informe `kimi-h/F.md`.

# Parte G · `t65-wi` al día con «¿Y si…?» de la v8 (si te alcanza)

Revisión: no la retirés. Sus 212 fallas ya estaban, una por una, en la v8 de antes de tu unión. Pero es la única prueba que lee en pantalla las tres cajitas de «Me entra más». Poné al día esas 212 para la forma de la fila 33 («Deslizar y ver»: `v8/ysi.cjs` dice cómo se ve hoy), sin cambiar las cifras que espera. Si tu Parte B de la tanda 5 ya agrupó esas fallas, partí de ahí. Corré antes y después, con «X de Y», y con un mutante que mueva una cifra de una cajita.

Informe `kimi-h/G.md`.

# Cómo subís

Al terminar cada pieza: commit, push a `kimi/tanda6` y una línea en `kimi-h/INFORME.md` con la pieza, el commit y «X de Y». Si se te acaba el uso, lo último que subiste es la entrega.

**Puntos de unión con el constructor**, para que los tengás presentes: el constructor arma la capa otra vez al unir, así que no te preocupés por el orden de `app/index.html`; si los dos tocamos el código base en el mismo renglón, gana tu versión en lo del PRO y la del constructor en lo demás; el caché y `CLAUDE.md` los pone el constructor.
