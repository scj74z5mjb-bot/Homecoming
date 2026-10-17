# Pruebas de la v7.63 («Piel»): informe

17 oct 2026. Las pruebas salen del plan de Diseño (Fase 1, P7 a P17, y 6m) y de LENGUAJE.md. No leí cómo se va a construir.

## Archivos (worktree `w763`, rama `proto/v763` @ 9d6ad5e, sin commit)

- `pruebas/v763test.py`: el corredor. Acepta `SOLO=p07,p15` y la carpeta de la app como argumento o con `APP=`.
- `pruebas/v763/_v763.py`: lo que comparten. Trae el estado EST, abrir hojas, el detector de cajitas por forma, colores y contraste.
- `pruebas/v763/p07.py` a `p17.py`: un caso por punto. Cada uno corre solo.
- Fuera del repo:
  - `scratchpad/v763x/armar_copias.py` arma la copia y las mutaciones (`v763x/copias/`).
  - Las salidas están en `v763x/actual_*.txt`, `copia_*.txt` y `mut_m*.txt`.

Cómo se corrió: con `CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`, con la letra del contenedor (Inter) y con `FONTCONFIG_FILE=$PWD/letra-angosta.conf`.

## Resultado

| Caso | v7.62, Inter | v7.62, angosta | Copia (las dos letras) | Mutación (Inter) |
|---|---|---|---|---|
| p07 barras de 18 px | FALLA 6/24 | FALLA 6/24 | PASA | m07, barra de 16: FALLA 6 |
| p08 flechitas | FALLA 21/96 | FALLA 21/96 | PASA (117 claves) | m08, meta a ancho − 41: FALLA 21 |
| p09 monedas de 44 | FALLA 6/28 | FALLA 6/28 | PASA | m09, ancho mínimo de 42: FALLA 6 |
| p10 albaricoque | FALLA 16/54 | FALLA 16/54 | PASA | m10, solo el de Hoy: FALLA 12 |
| p11 rótulos | FALLA 4/56 | FALLA 4/56 | PASA | m11, cajitas en mayúscula: FALLA 2 |
| p12 íconos | FALLA 8/29 | FALLA 8/29 | PASA | m12, ★ en las filas de deudas: FALLA 6 |
| p13 «¿Cómo funciona…?» al final | FALLA 16/56 | FALLA 16/56 | PASA | m13, antes de la última tarjeta: FALLA 16 |
| p14 arte de las hojas | **PASA** 0/160 | **PASA** | PASA | m14, arte en franja: FALLA 108 |
| p15 densidad | FALLA 14/30 | FALLA 14/30 | PASA | m15, se decide en cada resize: FALLA 4. m15b, letra de 13 px en compacta: FALLA 4 |
| p16 cajita | FALLA 1/2 (no hay cajitas) | igual | PASA (72 claves) | m16, en columna a 390: FALLA 6 |
| p17 «‹ Atrás» arriba | FALLA 8/16 | FALLA 8/16 | PASA | m17, sin el de arriba: FALLA 8 |

En todas las corridas, cada falla es una clave `ok_*` de lo que se busca. No falló ningún `ok_control_*`, no hubo excepciones ni errores de consola. Las dos letras dan lo mismo en las 11.

## Caso por caso

**p07 · barras.** Mide el alto del riel y de la parte llena. Son tres barras: la del ahorro (Tu plata), la de la hoja del camino y la del álbum. Se mide a 390×844 y a 320×568.
- Hoy: 8, 8 y 6 px.
- Supuestos:
  - la barra es `.bar`, `[role=progressbar]` o `<progress>`, de 100 px de ancho o más;
  - las barras del carrusel de Deudas no se miden (PM13);
  - si Progreso trae una barra (llega en la v7.64), también tiene que medir 18.

**p08 · flechitas.** Cada «›» es el último carácter de su texto, y se mide su caja con un Range. Se mide a 390, 360 y 320, en las 4 pestañas, en Ajustes, en «Más» y en 7 hojas.
- Fuera de una cajita, la flechita termina en ancho − 43, con 1 px de tolerancia.
- En una cajita, todas las flechitas del grupo quedan a la misma distancia de su borde, y la de la derecha termina en ancho − 43.
- En «Pagos de este mes», la flechita va de −1 a 9 px de la última letra del nombre, en el mismo renglón.
- Hoy fallan:
  - «¿Cómo funciona…?» y todas las filas de Ajustes, en ancho − 20 (370 a 390);
  - las filas de las hojas («Debés en total», «Más»), en ancho − 23 (367);
  - «Cuánto va a cada deuda», en 332;
  - «Cuánto del camino llevás», en 351.
- **Ya se cumple:** en «Pagos de este mes» la flechita va a 4,8 px del nombre.
- Supuestos:
  - una «›» puesta con ::before o ::after no se puede medir, y se marca;
  - las filas de Ajustes también tienen que ir a − 43 (LENGUAJE 11: «las filas que no están dentro de una tarjeta se meten hasta esa línea»).

**p09 · monedas.** Mide `data-action=currency` a 390, 360 y 320, en ES y EN. Cada moneda tiene que medir 44 × 44 o más, estar dentro de la pantalla y no cortar su texto. Tocar «$» la deja elegida.
- Hoy: ₡ 38, $ 37, € 37 y £ 36 px de ancho. MX$ ya mide 64.
- Supuesto: se buscan en Ajustes y, si no están ahí, en «Más».

**p10 · albaricoque.** Mide de día y de noche. Los botones son los que dicen exactamente «Ya pagué»: en Hoy, 3 en «Pagos de este mes», y en Deudas o en la hoja de una deuda si aparecen. También «Ya lo pagué» y «Anotar el pago».
- Cada uno tiene que tener el fondo calculado de `var(--apricot)` y la letra de `var(--on-apricot)`, con un contraste medido de 4,5 o más.
- «Anotar el pago extra» y los dos «Guardar» siguen en `--cta`, y los tokens siguen siendo #F1B38C y #252B3A.
- **Ya se cumple:** los azules siguen azules, el token no cambió y el contraste de los botones de hoy (azules) pasa.
- Hoy no hay «Ya pagué» en Deudas ni en la hoja de una deuda. Si aparece uno, se exige igual.

**p11 · rótulos.** Lee el texto como se ve (innerText), en ES y EN.
- En mayúscula: `eb_next` y las tarjetas (`eb_total`, `plan_h`, `plan_split_h`, `mn_left_eb`, `mn_month`, `eb_fund`, `st_year_t`, `agui_t`, `dv_eb` y `history`). Todos pasan hoy.
- Como en el diccionario: los rótulos de cada cajita encontrada.
- **Supuesto fuerte:** `eb_hours` («Tu deuda, en horas de trabajo») y `eb_until` también se exigen sin mayúsculas desde la v7.63, porque LENGUAJE 8 los nombra como cajitas. Son las únicas 4 fallas de hoy. Si van en mayúscula hasta P18, se quitan las claves `ok_*_horas_*` y `ok_*_hasta_*`.

**p12 · íconos.** Primero cuenta: **0 de 46 filas llevan ícono hoy, en 8 pantallas.** Eso ya se cumple. Lo que falla es que la fila de `ct_help` no tiene su «?» en ninguna de las 4 pestañas.
- Qué cuenta como ícono: svg, img, canvas o i; un ::before o ::after con texto o con url(); un fondo con url(); un signo suelto («?», «+», «★»…); o un emoji.
- Qué no cuenta: el «✓», los números 01/02, la «—», los puntos de color y lo que va dentro de una barra.
- Supuesto: el «?» es un ícono aparte del texto (LENGUAJE 10: «solo dejale el signo»; 6m.11: «con el «?»»). Un svg o img en esa fila se acepta como el «?».

**p13 · al final.** Se mide en las 4 pestañas, a 390 y 320, en ES y EN.
- La fila `ct_help` está una sola vez, nada visible termina más abajo y nada viene después en el documento. Tocarla abre el recorrido.
- Hoy está arriba, debajo del título.

**p14 · arte en las hojas.** Mide el `<img>` o el url() de fondo en 11 hojas, a 390 y 320, de día y de noche. Tiene que medir ≤ 128 × 100, no puede ser una franja (≥ 60 % del ancho y 1,8 veces más ancho que alto) y su centro va en la mitad derecha.
- **Ya se cumple:** 96 × 72 a la derecha en 9 hojas.
- Supuestos:
  - «chico» no tiene número en el plan, así que usé el tamaño de hoy con margen;
  - el álbum y los stickers no se miden, y un svg no es arte.

**p15 · densidad.** Mide el «relleno» de Hoy y de Tu plata: la suma de padding, margin vertical y gap de lo que se ve. Compacta = 8 px menos que la referencia de 390×844, o cajitas en columna. La letra tiene que ser la misma, elemento por elemento.
- Al abrir:
  - normal a 390×700 y 375×844;
  - compacta a 390×699, 374×844, 320×568 y 844×390.
- Al girar: 390×844 → 844×390 → 390×844, con resize, orientationchange y el change de screen.orientation.
- Al bajar:
  - con scrollTo 400 no cambia;
  - con solo el alto (844↔664, como las barras de Safari) tampoco cambia.
- Hoy no hay densidad: fallan las 14 de compacta. Pasan las de normal y las de letra.
- Supuestos:
  - «pantalla» = innerWidth × innerHeight, como en H2;
  - «no al bajar» = no cambia cuando cambia solo el alto. Son las claves `*_barras_*`; H2 hacía eso mismo.
- La m15b primero no tumbó nada con `font-size:94%` en `.card`, porque ningún texto heredaba ese tamaño. Con 13 px en `p` y `small` sí falla.

**p16 · cajita.** Busca las cajitas por su forma: un grupo de 2 a 4 cajas iguales con letras y un número. Se busca en 4 pestañas y 5 hojas, a 390 (día y noche), 360, 359 y 320. Exige:
- un botón entero, sin enlace adentro;
- una sola «›», arriba a la derecha;
- de 0 a 14 px entre el rótulo y el número;
- 44 px de alto o más, y el texto adentro;
- el grupo cabe en su caja y en la pantalla;
- de a dos por fila desde 360, y en columna debajo;
- fondo `--card` en las pestañas y `--accent-soft` en las hojas;
- los mismos grupos en cada ancho.

**Hoy no hay ninguna cajita en la app**, así que el caso falla solo por `ok_hay_cajitas`. Ver «Para decidir».

**p17 · respaldo.** Con `HC_RESPALDO=true`, a 390 y 320, en ES y EN, se abre Ajustes › «Tu respaldo». Tiene que haber un «‹ Atrás» (`‹` + `ob_back`) que se pueda tocar, que termine antes del título y que quede a 120 px o menos del borde de arriba de la hoja. Tocarlo vuelve a Ajustes.
- Hoy el único «Atrás» de la hoja está abajo (y = 770 a 390). El «‹ Atrás» de Ajustes queda tapado por la hoja y no cuenta.

## La copia (solo para probar las pruebas; no es la solución)

`armar_copias.py` copia `app/` y le agrega un `<style>` y un `<script>` al final. El CSS cubre:
- las barras de 18 px;
- las monedas de 44;
- la clase albaricoque;
- el «?» con ::before;
- el relleno compacto;
- las cajitas.

Donde el CSS no alcanza, va un poco de JS:
- marcar los botones por su texto;
- quitar las mayúsculas de horas y «Hasta…»;
- mover `ct_help` al final;
- empujar cada «›» hasta ancho − 43;
- poner 4 cajitas en Hoy y 2 en la hoja de una deuda;
- agregar el «‹ Atrás» arriba en el respaldo;
- la densidad, que se decide al abrir y cuando cambia el ancho.

La copia sirvió también para probar las pruebas. Tenía dos errores propios y las pruebas los encontraron:
- leía `window.S` y por eso no cambiaba nada en inglés;
- sus cajitas se salían de la pantalla a 375 y 360.

Con eso endurecí el detector de cajitas, que ahora no se salta un grupo que se desborda, y agregué a p16 que se encuentren los mismos grupos en cada ancho.

## Para decidir (coordinación)

1. **p16, y en parte p11 y p08:** la pieza no se ve en ninguna pantalla de la v7.62.
   - Si la v7.63 trae solo el CSS sin usarlo, p16 va a seguir fallando hasta la v7.64 (P18 y P22).
   - Opciones: que la v7.63 use la pieza en una hoja de 6m.2, o correr la v7.63 con `SOLO` sin p16.
2. **p11:** ¿horas y «Hasta…» van en minúscula ya en la v7.63, o esperan a ser cajitas?
3. **p08:** las filas de Ajustes también pasan a ancho − 43. Lo leí de LENGUAJE 11, pero Ajustes se rediseña en P24.
4. **p12:** el «?» como ícono separado del texto. Si Wilmer quería decir el signo del texto, el caso pasa hoy sin las claves `*_lleva_su_signo` y `*_solo_el_signo`.

## Supuestos generales y no comprobado

- Todo en Chromium de Playwright. **No comprobado en iPhone ni en Safari**: el contraste, el giro de pantalla de verdad, el cambio de alto de Safari al bajar y la letra SF Pro.
- Las mutaciones se corrieron solo con Inter. La copia entera, con las dos letras.
- No pasó por `revisor-entrega` ni `revisor-iphone`: desde aquí no lanzo agentes.
- Skills (regla 11): no cargué ninguno.
  - `testing-with-discernment` y los demás de `backend-design` son para código de servidor.
  - Los de `snagly` (visual-regression, accessibility-audit) manejan su propio navegador y reportes, y esto es una suite Playwright del repo.
  - Lo que sí tomé de ese criterio: que cada prueba pueda fallar, con controles y mutaciones.
