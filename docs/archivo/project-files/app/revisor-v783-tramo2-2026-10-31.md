Revisor: Claude Opus 5.5 (segundo revisor independiente), esfuerzo de esta sesión (`revisor-entrega.md` pide alto); solo leí y corrí pruebas, no toqué ningún repo ni worktree. Escribí mis hallazgos antes de leer el informe del primer revisor.

# Revisión de entrega · v7.83 (proto/v783 @ 5d9c45b9; beta-prueba @ d027bcc4) · 31 oct 2026

**Qué revisé:** el delta `5442cb81..5d9c45b9` (app/index.html 25 líneas, sw.js, spec 6z y notas, CLAUDE.md, 15 pruebas), las dos uniones (15bd6ab7 y d027bcc4), lo publicado en beta-prueba, el código contra 6z.1, las 14 pruebas adaptadas, el control de k15, y capturas propias de Tu plata y Progreso a 320/390/440, día y noche, ES y EN.

## Veredicto

**Se puede entregar diciendo:** (1) que el primer consejo del recorrido de Tu plata sigue diciendo «Tu ahorro de emergencia está abajo.» / «Your emergency savings are further down.», y desde la v7.83 la tarjeta del ahorro ya no está en Tu plata: es un texto que Wilmer decidió (6p.6) y que ahora decide otra vez; (2) que la guía del tester (`guia.html`) también dice que el ahorro está en Tu plata; (3) nada comprobado en iPhone ni en Safari (todo Chromium).

El código hace lo de 6z.1, las dos uniones no perdieron nada y lo publicado es esto. Nada bloquea.

## Lo que comprobé y está bien

| Punto | Prueba |
|---|---|
| **6z.1 en el código** | `vSavings` (index.html:2410) ya no pinta la tarjeta; `fundProgHTML` (2435–2440) pone `art('piggy')` primero, rótulo, saldo, meses, barra con marcas (o `sav_need_ess` + `until_add_ess` sin lo básico), `#fundBtns` con «Agregué»/«Usé», y las cajitas. Es el mismo orden y el mismo marcado que la tarjeta de Tu plata de la v7.81 (9716d742, líneas 2371–2374). La fila de «Tu mes» usa `fAct='data-action="tab" data-tab="progress" data-scroll="fundProg"'` en las dos formas (una fila y las dos de 6t.1, 2366 y 2373). `sav_lead` nuevo en ES y EN; `sav_how` fuera de los dos diccionarios. Sale el CSS de `#fundCard` y `#savHow`. Nada más cambia en index.html (ni cuentas, ni hojas, ni logros, ni próximos pasos). |
| **Nada apunta a lo viejo en el código** | `grep` de `fundCard`, `savHow`, `sav_how`, «Cómo va tu ahorro», «How your savings»: 0 en código (queda una mención en un comentario CSS, 538). Los `data-scroll` que quedan apuntan a `payOrder`, `fundProg`, `yearlyCard`, `bgCard`, `tuLista`, todos existen. `TIPS` (2541–2546) no usa selectores del ahorro. El próximo paso `st_fund` abre `data-action="fund" data-k="add"` (hoja, sirve desde cualquier pestaña). **Pero los textos del recorrido sí apuntan: hallazgo 1.** |
| **Unión beta-prueba d027bcc4** | Lo propio de beta-prueba (`git diff 5442cb81 be996b40` contra `git diff 5d9c45b9 d027bcc4`): los mismos 9 archivos y las mismas líneas (presupuesto.html quitado, netlify.toml, sync.mjs, bovedatest.mjs, CLAUDE.md, presupuestocheck/test, v750-1/3). Lo de la v7.83 entró igual (`git diff 5442cb81 5d9c45b9` = `git diff be996b40 d027bcc4`). |
| **Caché y publicado** | `app/sw.js:2` `CACHE='homecoming-v7.83'` en cbc1decd, junto con v760b, v760test y q24. Bajé https://beta-prueba--nacatamal.netlify.app/ hoy: index md5 `57405dbcdb84e06dd4db35d30e9fcc31` (igual a los dos worktrees), sw.js igual (`homecoming-v7.83`), `presupuesto.html` da 404. `guia.html` publicado difiere del repo solo en el enlace `encuesta.html` → `/encuesta` (lo reescribe Netlify; no es de esta entrega). |
| **k15 (5d9c45b9): bajar el piso de 120 a 100 es honesto** | Corrí el mismo recorrido de k15 (sus `vistas()` e `IMGS_JS`, importados del archivo) contando imágenes por vista: v7.82.1 **154**, v7.83 **118**, de día. La diferencia es solo el chanchito: 38 vistas lo pierden (`pestana:savings`, `pestana:savings:abajo` y las 36 hojas, que k15 abre con `tab='savings'` y cuenta lo que queda debajo de la hoja) y 2 lo ganan (`pestana:progress` y `:abajo`): 38 − 2 = 36. Ninguna otra imagen cambia (la única otra diferencia es el puerto del servidor en la URL del sticker). El log de k15 tras 5d9c45b9 (`/tmp/claude-0/m783x/k15.log`) da 118 de día y de noche y PASA; 100 deja margen de 18. |
| **Las 14 pruebas adaptadas (61f03ec4) no se debilitaron** | Leí cada cambio. La mayoría solo cambia la pestaña donde se toca «Agregué»/«Usé» (`savings` → `progress`: campostest a12, v725test, v734test, v750-4, v758test, t65-p25, t65-p27i, rtest rc1/rc2) o el selector (`fundCard` → `fundProg`: t65-p26, t65-p26a, t70-c04), o el texto de `sav_lead` (t65-p26/c04). Las que cambian lo que se pide: **q17** cambia «botones en Tu plata» y «fila Cómo va» por «Tu plata sin tarjeta» (busca la tarjeta por el rótulo, no por id), «sin Agregué ni Usé» (por texto) y «Agregué/Usé debajo de la barra y arriba de las cajitas» en Progreso; **v782 c18** pide que no estén la fila, el saldo, «Agregué» ni «Usé» en Tu plata, y el control ahora es que el mismo detector **sí** los ve en Progreso (así lo negativo no pasa vacío); **rtest r06** cambia «la página baja en Tu plata» por «pasa a Progreso, sin hoja, con ₡1,800,000 entre el encabezado y las pestañas»; **p11** mide `eb_fund` en Progreso. En `/tmp/claude-0/m783x/s783-b2/` (las adaptadas contra la v7.82.1) hay 13 logs y fallan 12: p11 pasa con las dos (mide mayúsculas), y campostest, v725test y v734test fallan porque no encuentran «Agregué» en Progreso; v758test no está. Corrí yo r05, r06, rc1, rc2, c18 y q17 con la v7.83: pasan, sin errores de consola. |
| **v783test (de otro agente, desde 6z.2)** | La corrí con las dos: v7.83 865 comprobaciones, 0 fallan, 185 controles bien; v7.82.1 390 fallan y **ningún control** falla. Puede fallar y no se valida a sí misma. |
| **Notas del spec (9c4b3908)** | 6l R (línea 976) «desde la v7.83, 6z.1: lleva a Progreso, a la tarjeta del ahorro» es cierto (`fAct`). 6w.7 (3936, 3938): «[Reemplazado por 6z…]» y «esta es la única tarjeta del ahorro: lleva además el chanchito, «Agregué» y «Usé»» son ciertos. La carpeta citada en 6z existe con el informe y 7 fotos. Lo que 6z.1 dice que «no cambia» del recorrido es lo que falla (hallazgo 1). |
| **Lo que se ve (mis capturas)** | 320/390/440 × día/noche × ES/EN, Tu plata y Progreso, más Progreso sin lo básico: Tu plata sin tarjeta del ahorro y con el subtítulo nuevo; Progreso con una tarjeta, chanchito arriba a la derecha (del tema), saldo, meses, barra con marcas, «Agregué»/«Usé» (en columna a 320, lado a lado a 390 y 440), «Siguiente paso» y «Entradas y salidas»; sin lo básico, la frase y «Anotar lo básico» antes de los botones. `scrollWidth == clientWidth` en las 36 vistas, sin errores de consola. A 320 el rótulo «AHORRO DE EMERGENCIA» va en dos renglones junto al chanchito (igual que la tarjeta de Tu plata en la v7.81). |
| **Atrás, recargar, hojas** | Medí en las dos versiones: «Agregué» en Progreso abre la hoja, el atrás del navegador la cierra y deja Progreso en la misma altura; recargar vuelve a Hoy (igual en la v7.82.1). Ver la nota 5 sobre el atrás después de la fila de «Tu mes». |
| Reglas de CLAUDE.md | Spec antes que código (5441ca32 → cbc1decd); caché en el commit del código; sin `(?<` (0); paridad 1072 = 1072 sin `sav_how` (v783test c06); sin texto del usuario nuevo en pantalla (`esc()` no aplica); `simulate` no cambia (mathcheck no aplica); `git status` limpio en los dos worktrees (los `.png` de `pruebas/` están en `.gitignore`). |

## Hallazgos (del más grave al menos grave)

### 1. conviene antes de la beta (decide Wilmer) · El recorrido de Tu plata dice que el ahorro «está abajo», y ya no está en Tu plata
- **Dónde:** `app/index.html:1083` (`ct_mn1_b`, `ct_mn1n_b`) y `1494` (inglés); `1201` y `1612` (`pp_ct_mn1_b`, con el PRO). El primer paso de `TIPS.savings` (2546) usa una de las tres según haya lo básico y el PRO.
- **Texto:** «Es lo que te queda del mes para lo que no está en lo básico, y cuánto es por día. Tu ahorro de emergencia está abajo.» / «… Your emergency savings are further down.»
- **Por qué está mal:** con 6z.1 la tarjeta del ahorro (saldo, meses, «Agregué», «Usé») se fue a Progreso. En Tu plata solo queda la fila «Ahorro de emergencia · Por apartar −₡60,000» de «Tu mes», que es lo del mes, no el ahorro. El spec 6z.1 dice «No cambia: … el recorrido (ningún paso apunta a la tarjeta del ahorro)»: es cierto de los selectores, no del texto. Esa oración la decidió Wilmer (6p.6, 21 oct 08:51:44Z: «Tu ahorro de emergencia, está abajo - si») y 6r.2 (3207) dice expresamente que no se quita. El informe de diseño de 6z vio que el subtítulo dejaba de ser cierto, pero no esta oración.
- **Quién lo ve:** toda persona nueva, la primera vez que abre Tu plata (el consejo sale solo), y quien toque «¿Cómo funciona esta pantalla?».
- **Cómo reproducir:** con los datos de ejemplo y `S.tips={today:1,debts:1,progress:1}`, tocar la pestaña Tu plata: a los ~2 s sale «1 de 2 · Lo que te queda» con la oración (captura en `/tmp/claude-0/-home-user-Homecoming/0eba196e-fdd3-5797-a57c-dd20704efd35/scratchpad/cap/tour_es.png`).
- **Por qué ninguna prueba lo vio:** tourtest y ttxttest comparan el texto con el diccionario, y v783test lee 6z.1, que dice que el recorrido no cambia.
- **Opciones para Wilmer (texto nuevo, regla 7):** quitar la oración, o «Tu ahorro de emergencia está en Progreso.» / «Your emergency savings are in Progress.». Primero el spec (6z.1 «No cambia» y 6p.6).

### 2. nota · La guía del tester dice que el ahorro está en Tu plata
- **Dónde:** `app/guia.html:9`: «**Tu plata:** lo que te queda del mes y cuánto es por semana, … y, más abajo, tu ahorro de emergencia, los gastos que vienen una vez al año y el aguinaldo.» Está publicada en beta-prueba. «Progreso» no menciona el ahorro.
- Ya estaba vieja en otras cosas («por semana» salió en la v7.66). Si la guía se manda a los testers, conviene ponerla al día junto con el hallazgo 1.

### 3. nota · Hoy sigue mostrando los mismos tres renglones del ahorro en una cajita
- **Dónde:** `hoyCajitas` (`app/index.html:2006`): `cajita('fundMini','fund-log','',t('eb_fund'),money(f),…sav_months…)` → «Ahorro de emergencia · ₡1,800,000 · 2.2 meses de lo básico».
- 6z.2 pide «El saldo grande del ahorro sale una sola vez en toda la app fuera de las hojas»; v783test lo cumple contando como «grande» solo desde 26 px (la cajita de Hoy es de 22 px) y lo dice en su docstring. Es una lectura razonable y 6z.1 no toca Hoy. Pero son los mismos tres renglones que Wilmer llamó «dos cajas iguales». No es error de esta entrega; vale decírselo para que no lo encuentre él.

### 4. nota · Restos y textos de prueba
- `app/index.html:537`: el comentario «v7.64 · spec P21 … las dos cajitas del ahorro en color papel» quedó sin regla debajo (se borró `#fundCard .cajitas`), y el de 538 nombra «Cómo va tu ahorro». Solo comentarios.
- `pruebas/v760b.py:1056` y `pruebas/v760test.py:1196` describen el caché `homecoming-v7.83` como «(spec 6y; …)»; es 6z. `pruebas/v764/q24.py:96` comprueba `v7.83` con la llave `ok_cache_homecoming_v7811`. Cosmético.
- `rtest.py` r06: el docstring dice que el saldo queda a la vista «con «Agregué»», pero eso se guarda como `info_agregue_a_la_vista`, no como `ok_` (no puede fallar). Con la v7.83 da `true`.

### 5. nota · Lo que el autor da por hecho
- Las 14 pruebas viejas las adaptó quien construyó (regla 12). Está compensado: v783test es de otro agente, falla 390 veces con la v7.82.1 y cubre lo mismo; y las adaptadas fallan con la v7.82.1 (12 de 14; ver la tabla).
- El atrás del navegador después de tocar la fila del ahorro de «Tu mes» lleva a **Hoy**, no a Tu plata (medido; en la v7.82.1 la fila «Cómo va tu ahorro ›» hacía lo mismo: las pestañas no son pasos del historial). No es regresión, pero desde la v7.83 el camino de cada día al ahorro cruza de pestaña, y con el gesto del iPhone la persona no vuelve a Tu plata. No comprobado en iPhone.
- Memoria: `docs/ESTADO.md`, `BITACORA.md` y `MEMORIA-CORTA.md` no existen en `proto/v783` (igual que en la v7.82.1); desde aquí no se puede saber si se actualizaron.

## Lo que no pude revisar
- **iPhone y Safari:** todo es Chromium 1243. La fuente SF Pro, el gesto atrás y cómo se ve el chanchito en el iPhone de Wilmer: no comprobado en iPhone.
- **flechatest:** necesita WebKit y no está en el contenedor (`/opt/pw-browsers/webkit-2370` no existe); no se corrió en la pasada completa ni aquí. No toca lo de 6z.
- **La pasada completa:** no la repetí. Corrí v783test (las dos versiones), rtest r05/r06/rc1/rc2, v782 c18, q17 y mi conteo de k15; para el resto me apoyé en `/tmp/claude-0/m783/` (logs de las 22:00–00:46, con el index final, md5 57405dbc) y `/tmp/claude-0/m783x/` (las adaptadas, después de 61f03ec4). En `/tmp/claude-0/m783/` fallan v782test, v725test, campostest, v751test, v764test, v763test, rtest y v765test: todas por los casos que después se adaptaron y que en `m783x/w783/` pasan; v7662test falla solo por el piso de k15 (120), que se cambió en 5d9c45b9.
- **Letra angosta:** no la corrí yo; hay logs `*-angosta.log` en `/tmp/claude-0/m783/`.

## Cómo llegué aquí
- **Supuse** que `/tmp/claude-0/w7821/app` (md5 848db203) es la v7.82.1 base; lo es por md5 y por `CACHE='homecoming-v7.82.1'`. Lo publicado sí lo bajé y comparé por md5.
- **Pesé más** lo que no dependía de los logs ajenos: las dos uniones en las dos direcciones, el conteo propio de k15 por vista, correr v783test con las dos versiones y buscar en el diccionario toda frase que hable de dónde está el ahorro. El hallazgo 1 salió de ahí, y después encontré que el spec (6p.6 y 6r.2) ya había fijado esa oración con Wilmer.
- **Dudas:** que «está abajo» sea un error es mi lectura; la fila de «Tu mes» sí está abajo, y Wilmer puede preferir dejarla. Las notas 3 y 5 (la cajita de Hoy, el atrás) son cosas que vienen de antes; las pongo porque 6z cambia cuánto pesan, no porque esta entrega las rompa.
- **Sesgo posible:** el código, v783test, las pruebas adaptadas y las notas del spec salen del mismo texto 6z; si 6z dijera algo distinto de lo que Wilmer quiso, todos estaríamos de acuerdo. Lo mitiga que las citas de Wilmer están con hora y que la revisión de diseño proponía justo la opción A.
- **Skills:** revisé la lista; ninguno es para revisar código y pruebas de este repo (los de diseño y QA son para producir diseño o probar sitios ajenos). No cargué ninguno.

## En qué coincido y en qué no con el primer revisor
(Leí `/mnt/project-files/app/revisor-v783-2026-10-30.md` después de escribir todo lo de arriba. Él revisó 61f03ec4; yo, 5d9c45b9, que suma 9c4b3908 y 5d9c45b9.)

**Coincidimos:**
- El hallazgo principal es el mismo: el consejo «Tu ahorro de emergencia está abajo.» (`ct_mn1_b`, `ct_mn1n_b`, `pp_ct_mn1_b`, ES y EN), «conviene», lo decide Wilmer, y 6z.1 se equivoca al decir que el recorrido no cambia. Yo agrego que esa oración la fijó Wilmer en 6p.6 (21 oct) y que 6r.2 dice que no se quita: por eso hay que llevársela a él, no solo «proponer».
- Código igual a 6z.1, unión 15bd6ab7 sin pérdidas (mismo método, mismo resultado), caché en el commit del código, paridad, sin `(?<`, v783test que falla con la v7.82.1 sin que fallen controles, las adaptadas no se debilitaron, p11 pasa con las dos versiones, memoria ausente en la rama, nada comprobado en iPhone.
- La pasada `m783` tiene `exit=1` que son de antes de adaptar las pruebas; con las adaptadas (`m783x/w783`) pasan.

**Lo que él señaló y ya está resuelto en 5d9c45b9:**
- Su hallazgo 4 (6l R y 6w.7 sin nota): 9c4b3908 agregó las dos notas; las comprobé contra el código y son ciertas.
- Su nota del nombre del archivo del informe de diseño en el spec: 9c4b3908 lo quitó (queda la carpeta).

**Diferencias:**
- **flechatest:** él dice que no arranca Chromium («Looks like Playwright was just installed»). En `/tmp/claude-0/m783/flechatest.log` el error es `BrowserType.launch: Executable doesn't exist at /opt/pw-browsers/webkit-2370/pw_run.sh`: Chromium arranca y lo que falta es WebKit (flechatest.py:27–28 corre los dos motores). Coincidimos en que no es de la v7.83.
- **k15 y beta-prueba:** él no los revisó (no estaban en su tramo). Yo medí el conteo de k15 por vista (154 → 118, solo el chanchito) y la unión d027bcc4 y lo publicado.
- **Lo que yo vi y él no:** `guia.html` (hallazgo 2), la cajita del ahorro de Hoy con los mismos tres renglones (nota 3), el atrás después de la fila de «Tu mes» que lleva a Hoy (nota 5), restos de comentarios y descripciones de caché «spec 6y» (nota 4).
- **Lo que él vio y yo no puse:** el toast de `loadDemo` que tapa «Siguiente paso» a 320 en las capturas (también me salió; es de las capturas, no de la app en uso), y que las fotos de la carpeta de diseño son del «antes».
