# Encargo · maqueta Q del PRO (13 oct)

Lo escribe la coordinación del chat de diseño. Paso 15 del mapa del Tablero («PRO: maqueta Q»). Wilmer contestó todas las tarjetas del PRO (libro `docs/DECISIONES.md`, filas PF1–PF6 y PF-TXT, con sus palabras) y dijo: «Dale a lo que tengas que hacer». La Q es **una sola maqueta navegable con lo que eligió, sin selector de opciones del PRO** (salvo el de §3.4). Se publica en un enlace nuevo de prueba después de la revisión; vos no publicás.

## 0. Antes de empezar
- Leé `CLAUDE.md` (reglas 1–12), `docs/ESTADO.md` §7 y §7b, `docs/DECISIONES.md` filas P1, PF1–PF6, PF-TXT, H1 y N58-5, y en `docs/investigacion/2026-10-12/pro-opciones/`: `NOTAS.md` (todo), `REVISION.md` (todo) y `brief.md` (de dónde viene cada variante).
- Repo: `/home/user/Homecoming`, rama `claude/investigacion-finerd`. `SP=/tmp/claude-0/-home-user-Homecoming/ed0c53c7-7d6f-58e0-9b01-b1c432a76c92/scratchpad`. Trabajá solo en `SP/q/`. Las rutas del scratchpad escritas en los guiones viejos (`21817c03…`) ya no existen: cambialas por variables o argumentos, no a mano en cada archivo.
- `export CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`.
- **La línea `const WEBP=` nunca se imprime**: ni `head`, ni `cut`, ni `grep` sin `-v`, ni 10 caracteres. Para ubicarla: `grep -n '^const WEBP=' archivo | cut -d: -f1` (solo el número). Comprobala solo con `md5sum` y `wc -c`. Buscá y editá siempre en la copia sin WEBP y volvé a ponerla al final con el mismo md5. Ningún `.xlsx`. Nada de `(?<`. Sin nombres de modelos en archivos. Todo texto que escribe el usuario pasa por `esc()` antes de ir como HTML.
- Ediciones exactas (regla 4): cada texto que reemplazás aparece una sola vez; si no, parás y revisás.
- **No hagas commits ni publiques.** Al final, `git status` en la raíz del repo no tiene archivos sueltos tuyos.
- Skills (regla 11): `artifact-design` no aplica (no hacés página nueva, es la app); `dataviz` si tocás barras. Decí cuáles usaste.

## 1. Base (si un md5 no cuadra, parás y lo decís)
1. `git fetch origin proto/l-cambiar`; `app/` de `10ded26` a `SP/q/maq-v757/`; copia sin WEBP md5 `fab0cd3a…`.
2. La O cerrada sin la hoja A sale de `git show 3b6f36d:docs/investigacion/2026-10-05/finerd/maquetas/O/index.html.patch` → md5 `cbee521a…`. La O con la hoja A sale del parche de hoy (`maquetas/O/index.html.patch`) → `ffa287ee…`.
3. Sobre `cbee521a`: `maquetas/P/index.html.patch` → P `1179a92a…`; `pro-opciones/index.html.patch` → PF `8fb70f06…`.
4. **La hoja A va encima de PF:** el cambio de `cbee521a` a `ffa287ee` se lleva a PF con `git merge-file` (tres vías: PF, `cbee521a`, `ffa287ee`). Si hay choques, los resolvés a mano conservando las dos cosas y los anotás uno por uno. Comprobá que la hoja A funciona igual que en `ffa287ee` (las medidas de `hoja-ingreso/` y la parte de `o-func.py` que la toca) y que lo de PF sigue igual (las medidas de `pro-opciones/guiones/`).

## 2. Lo que eligió Wilmer (fijo en la Q)
| Código | Elección | Qué queda |
|---|---|---|
| PF1 C | Solo la fila al final de Tu plata, antes de «¿Cómo funciona esta pantalla?»; Ajustes sin fila del PRO | La puerta 11b de «Lo básico» sigue y abre la misma hoja. Con el PRO encendido, la fila dice que está activo y la hoja trae «Apagar el PRO». «Activar el PRO» en la maqueta solo lo prende (nada se cobra). |
| pf1b A | Sello «PRO» dorado dibujado por ChatGPT/Astra | **El código no dibuja el sello (regla 8).** Va una caja punteada del tamaño del sello con el texto «Sello PRO · arte por llegar», en dos lugares: la fila de Tu plata (44 × 44 px a la izquierda del texto) y arriba de la hoja del PRO (72 × 72 px, centrada). Sin color dorado en botones ni en tokens. Dejá un solo lugar en el código donde se cambia la caja por la imagen cuando llegue. |
| PF2c A + pf2c-b A | Pegar lo del banco; cada gasto guarda de dónde vino | Cada gasto de `S.pro` guarda `src:'pegado'` (y el ejemplo del PRO, `src:'ejemplo'`). No se muestra en pantalla. Que el respaldo y los datos de ejemplo no se rompan con el campo nuevo (`reset`, `loadDemo`, `restoreFromFile`, `syncJoin`: patrón del 5 oct, ESTADO §7b). |
| PF2a A | Cuenta de una; lo abierto es el grupo | Como `PFV c=a`. |
| PF2b A | Una línea «Esta semana anotaste ₡12,000 · 1 sin grupo ›» | Como `PFV w=1`. |
| PF3 A | Dos cajitas con lo que queda de cada quincena | Ver §3.4: choca con PF4 B. |
| PF4 B | Se quita «¿Sabías que…?» de Tu plata y lo del PRO va junto en «Tu mes» | Como `PFV t=b`. |
| pf4b B | El consejo «¿Sabías que…?» va **siempre, al final de Hoy, arriba de «¿Cómo funciona esta pantalla?»** | El mismo consejo que rotaba en Tu plata (`moneyTip`), con el mismo estilo. Medí que no empuja el pago ni «Ya pagué» (va al final) a 320/360/390. |
| PF6 + nota | Las cajitas de «Ya pagué» se llenan solas; la frase «Este pago no alcanza…» **a la vista**, no dentro de «Cambiar intereses o fecha» | Como `PFV y=si`, más la frase fuera del `details`, debajo de las cajitas, solo cuando el pago no alcanza. «Los números siempre con comas»: todo monto que se ve en «Ya pagué» y en el PRO va con coma de miles (hoy sale «₡100000» en yp-3: `REVISION.md` hallazgo 7). Si el campo de monto al escribir pide portar las reglas M de la v7.60 y eso es grande, no lo hagas: anotalo como pendiente. |
| PF-TXT A | Los 32 textos `pf_` y los 14 de la P, aprobados | No cambies ninguno. Si un texto aprobado ya no calza con lo elegido, no lo cambies: anotalo en dudas. Ya se sabe uno: «Anotá lo que gastás» (fila del PRO y `pp_off_1`) contra pegar (PF2c A). |
| H1 | Hoja del ingreso A | La que trae `ffa287ee`, con «Paid twice a month: add both. If it changes, use a slow month.» en `px_ob_h3note` (aprobada el 12 oct; `REVISION.md` hallazgo 6: PF todavía decía «every two weeks»). |

## 3. Cuidados
1. **Sin selector de variantes del PRO.** `PFV` queda fijo en lo de §2 (o se quita, si es más limpio y las medidas lo prueban). El panel de la maqueta sigue con «Cargar datos de ejemplo», «Ejemplo que no alcanza» y el «Ejemplo del PRO».
2. **Matemática:** no se toca. Ni `simulate`, `weekAmount`, `freeCash`, `paydays`, ni las `pp*` ni las `pf*`. Si algo de §2 pide cambiar una cuenta, parás y lo anotás.
3. Con el PRO apagado, Tu plata tiene que ser la de la O cerrada con la hoja A más la fila de PF1 C (medilo como en `pf-igual.py`).
4. **Choque PF3 A con PF4 B.** PF4 B pone la quincena como fila dentro de «Tu mes»; PF3 A son dos cajitas. Lo que hacés: las **dos cajitas de PF3 A dentro de «Tu mes»**, donde PF4 B ponía la fila, y tocar cualquiera abre el mismo detalle. Además, `?q=fila` en la dirección (y un botón en el panel, «Quincena como fila») muestra la fila de PF4 B tal cual, para que Wilmer compare. Las dos medidas a 320/360/390, de día y de noche.
5. **Medidas que pueden fallar** (regla 12): cada una vista fallar con la versión de antes o con un sabotaje, y lo anotás. Mínimo: PF1 C (fila solo en Tu plata, ninguna en Ajustes aj-1 y aj-2, flechita en 347 a 390); las cajas punteadas del sello en los dos lugares; `src` en los gastos pegados y del ejemplo, y que sobrevive a restaurar un respaldo; el consejo al final de Hoy y fuera de Tu plata; las cajitas de la quincena dentro de «Tu mes» y la variante fila; la frase de PF6 a la vista solo cuando no alcanza; todos los montos con coma en yp-3 y en el PRO; `px_ob_h3note` en inglés; paridad ES/EN del diccionario.
6. **Prueba de humo** (error del 9 oct): abrir **todas** las pantallas y hojas, con el PRO apagado y encendido, en español e inglés, día y noche: cero errores de página y ningún «undefined» ni «NaN» visible.
7. **Desbordes:** nada fuera de pantalla a 320, 360 y 390, de día y de noche (como `pf-desbordes.py`). Si medís «sin bajar» en iPhone instalado: `:root{padding-top:47px!important} nav.tabs{padding-bottom:calc(6px + 34px)}` (áreas seguras, ESTADO §7b, 7 oct).
8. Reloj fijo, como en `pro-opciones` (lunes 5 oct 2026, 15:00), salvo que una medida pida otro día; si es así, decilo.

## 4. Entrega
- En el repo, `docs/investigacion/2026-10-13/Q/`: `NOTAS.md` (base y md5 de cada paso, qué se hizo por fila de §2, choques del merge, medidas con su «vista fallar», dudas con tu recomendación, textos nuevos si hubo —no debería—, skills, y «No comprobado en: iPhone, Safari de iOS, visor de claude.ai»), `index.html.patch` (de PF `8fb70f06` a la Q), `guiones/` (los que armaste o ajustaste) e `imagenes/` (capturas a 390, JPG 80, 780 px de ancho: Tu plata sin PRO, Tu plata con PRO, la hoja del PRO, la quincena en cajitas y en fila, «Ya pagué» con un pago que no alcanza, el final de Hoy con el consejo; de día y de noche; miralas una por una).
- En `SP/q/`: `maq-Q/` con `index.html` (con WEBP, md5 anotado), `index.sinwebp.html` y `app/` armada como las anteriores, lista para publicar.
- Al final, un resumen corto: qué quedó, qué no, dudas y la lista de medidas con su resultado.
