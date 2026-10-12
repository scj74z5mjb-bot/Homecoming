# Medidas de la maqueta O, vueltas a correr (12 oct 2026)

Quién: agente de pruebas. Qué se midió: `maq-O` (v7.57 + `O/index.html.patch`) y `maq-O-pub` (la navegable), con los guiones de `maq-O-pub-guiones/`. Contra: `docs/investigacion/2026-10-05/finerd/maquetas/O/NOTAS.md` (§3, §7 y «Corridas completas de la ronda §9»). No se construyó nada ni se tocó la maqueta, los guiones, `app/`, `pruebas/`, `servidor/`, `arte/` ni `docs/`. Todo lo generado está en `scratchpad/pruebas-O-12oct/`.

## 0. Antes de correr: comprobaciones de la copia

| Qué | Resultado |
|---|---|
| `maq-O/index.sinwebp.html` | md5 `5dd3fea8…` (igual a NOTAS) |
| `maq-O/app/index.html` sin la línea WEBP | md5 `5dd3fea8…`, igual al sinwebp; 1 sola línea `const WEBP=` |
| `O/index.html.patch` aplicado a `maq-v757/index.sinwebp.html` | sale `5dd3fea8…` (el parche reproduce la maqueta) |
| `maq-N` no existía: se reconstruyó con `N/index.html.patch` (v757 → N) | sinwebp md5 `cc8afebd…` (igual a NOTAS de N); línea WEBP md5 `843b34cf` (igual a la de v757); 0 `(?<`. Script: `armar_N.py` |
| Chromium | `/opt/pw-browsers/chromium-1194`; Playwright 1.56.0 (no estaba: `pip install playwright==1.56.0`) |

## 1. Resultado, tal cual corre en este contenedor

**Este contenedor usa la fuente Inter** como `sans-serif` (la pila de la app es `-apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif`). Ver §3: cambia 4 números.

Tiempos aproximados: a veces corrieron dos guiones a la vez en 4 núcleos.

| Guion | Casos | Fallas | Lo que dice NOTAS | ¿Igual? | Consola | Tiempo |
|---|---|---|---|---|---|---|
| `o-desbordes.py` | 360 | 0 | 360 casos, 0 fallas | sí | ninguno | 267 s |
| `o-func.py` | 87 | 0 | 87 de 87 (14 de 14 en la matemática N/O) | sí | sin errores (4 comprobaciones de consola OK) | 101 s |
| `o-gap.py` | 64 cajitas | 0 (pasa, límite 14) | 12 px en las cuatro | **no: 11 px en las cuatro** (pasa igual) | n/a | 43 s |
| `o2-medidas.py` (1 a 4) | m1 30; m2 20 + 50 puertas; m3 20; m4 12 | 0 en las cuatro (`pasa: true`) | pasa; 0 px; 44 px; 320 una línea y 360–414 dos renglones; 390: 22 px | **parcial:** m1 y m2 iguales; m3 da 3 renglones a 360 (es y en); m4 da 18 px a 390 (no 22) | `errs: []` | 328 s |
| `o2-recorrido.py` | 8 | marco: contiene las dos piezas en 8 de 8; **diseño: `diseno_igual: false`** | diseño idéntico en 8 de 8 y marco con las dos piezas | **no en el diseño** (4 de 8 casos distintos); marco sí | `errs: []` | 32 s |
| `o3-duplicadas.py` | 72 | 0 | 72 casos, 0 fallas; 0 funciones repetidas | sí | ninguno | 58 s |
| `o3-subrayado.py` | 96 pasos | 0 | 96 pasos, 0 con raya | sí | ninguno | 228 s |
| `o3-barra.py` | 8 (2 anchos × render, pagar, cambia, entrar) | 0 | O: 0,75 en `render` y `pagar`; 0,75 → 0,88 en `cambia`; `entrar` en 0 | sí, valor por valor | `errs: []` | 25 s |
| `o3-medidas.py` | 164 | 0 | 164 casos, 0 fallas | sí | ninguno | 126 s |
| `probar_O.py` | 87 | 0 | 87 de 87; 5,97 MiB; Chromium y WebKit | sí (con WebKit instalado, ver §5); peso 6 263 479 bytes = 5,97 MiB | ninguno | 78 s |

Resumen: **10 de 10 guiones corrieron; 0 fallas de las medidas en los 10.** 6 coinciden con NOTAS en todo; 4 coinciden en pasa/falla pero con números distintos por la fuente: `o-gap`, `o2-medidas` (m3, m4) y `o2-recorrido` (diseño). Los números distintos desaparecen con otra fuente (§3).

### Detalle de lo que no coincide (fuente Inter)
- `o-gap.py`: `{"wkMini": 11, "dayMini": 11, "goalMini": 11, "logMini": 11}`; NOTAS: 12.
- `o2-medidas.py` m3, «faltan ₡600,000 · ago 2027» (Siguiente paso, ejemplo base): a 360 sale en **3 renglones** («faltan» / «₡600,000» / «ago 2027»; es y en); a 320, 1 renglón con «·»; a 384, 390 y 414, 2 renglones sin punto. NOTAS: 360 a 414 en dos renglones. La medida pasa porque solo falla si el «·» queda colgado o algo se sale; no cuenta renglones. Ver la captura `cap/ahorro-360.png` (Inter) contra `cap/lib/ahorro-360.png` (Liberation Sans): con Inter, «faltan» queda solo en su línea.
- `o2-medidas.py` m4, tamaño de «unos ₡9,000» / «19 días» a 390: **18 px los dos** (es y en); NOTAS: 22 px en español y 18 px en inglés. (Los dos quedan del mismo tamaño y nada se sale: pasa.)
- `o2-recorrido.py`: `diseno_igual: false` en 4 de 8 casos, todo en la vertical, nada en la horizontal. 320/base: `moneyCard` baja 25,5 px (205,9 → 231,4), `payOrder` 610 → 682 de alto; 320/tight: +25,5 px en las cuatro piezas; 360/base: `fundCard` 505,9 → 533 de alto; 390/base: `mnDuo` 139,1 → 134,1 de alto (−5 px). Salida completa: `o2-recorrido--completo.txt` (el guion corta lo que imprime a 3500 caracteres y se pierde `paso1_contiene_los_dos`; para verlo se corrió una copia sin ese corte, `fuentes/sincorte.py`, sin editar el guion: `true`).

## 2. Las mismas medidas con Liberation Sans (la fuente de NOTAS)

Para ver si la diferencia es de la fuente se repitió todo con `FONTCONFIG_FILE=fuentes/fc-LiberationSans.conf` (solo cambia qué fuente toma Chromium para `sans-serif`; nada más). Salidas en `liberation/`.

| Guion | Resultado con Liberation Sans | ¿Igual a NOTAS? | Tiempo |
|---|---|---|---|
| `o-desbordes.py` | 360 casos, 0 fallas, consola ninguno | sí | 301 s |
| `o-func.py` | 87 de 87 | sí | 109 s |
| `o-gap.py` | 12 px en las cuatro; `--romper`: 33 px (wkMini y goalMini) | **sí, exacto** (12 y 33) | 51 s |
| `o2-medidas.py` | m1 30 casos 0 px; m2 44 px y 50 puertas con raya; m3: 320 una línea, 360–414 dos renglones; m4: 22 px a 390 en es, 18 px en en, 20 px a 320; `errs: []` | **sí, exacto** | 341 s |
| `o2-recorrido.py` | `diseno_igual: true` (8 de 8), `paso1_contiene_los_dos: true`, `errs: []` | **sí, exacto** | 38 s |
| `o3-duplicadas.py` | 72 casos, 0 fallas | sí | 64 s |
| `o3-subrayado.py` | 96 pasos, 0 con raya | sí | 230 s |
| `o3-barra.py` | igual que arriba | sí | 25 s |
| `o3-medidas.py` | 164 casos, 0 fallas | sí | 126 s |
| `probar_O.py` | 87 de 87 | sí | 62 s |

Conclusión: **con Liberation Sans los 10 guiones dan exactamente lo que dice NOTAS**; las diferencias de §1 son de la fuente del contenedor (Inter, más ancha), no de la maqueta. Lo que no sé: con qué fuente se hicieron las corridas de NOTAS (lo deduzco de que `diseno-tuplata.json` guardado coincide al píxel solo con Liberation Sans).

## 3. ¿Cada guion puede fallar?

| Guion | Cómo se vio fallar | Casos con falla |
|---|---|---|
| `o-desbordes.py` | `--romper` (letra de 70 px, 11 px, puertas de 30 px) | **340 de 360**. Las 17 pantallas que incluyen lo roto fallan en los 20 casos (340 de 340); **«álbum» no falla en ningún caso (0 de 20): ese `--romper` no la toca**, así que el álbum no se vio fallar. NOTAS dice «160 de 160 en las ocho pantallas probadas»: consistente |
| `o-func.py` | `--romper` | **16 fallas** de 87: 14 de matemática N/O (7 ejemplos × 2) y 2 de «4b sin espacio de más» (es y en). NOTAS: «14 de 14 fallan» |
| `o-gap.py` | `--romper` | Inter: 32 px en 2 de 4 cajitas → FALLA. Liberation: 33 px (como NOTAS) |
| `o2-medidas.py` | no trae `--romper`: copias desechables con un arreglo quitado, solo en `pruebas-O-12oct/alt-*` (`armar_rotas.py`; las copias se borraron después de correr, el guion las rearma) | m1 sin `width:calc(100% + 24px)`: `peor_monto_der: 24`, `pasa: false` (NOTAS: 24 px). m2 contra N: `pasa: false`. m3 con `pxFitDuo` anulado: 16 fallos (punto colgado). m4 con `pxFitDuo` anulado: 36 fallos (se sale, tamaños distintos). **Ojo:** contra N, m3 y m4 pasan sin medir nada (no existen `#goalMini` ni `#wkMini`): faltar el elemento no cuenta como falla; y m1 contra N se cae con `pickRow is not defined` |
| `o2-recorrido.py` | corrido contra N (con `maq-O` apuntando a `maq-N`, sin tocar nada) | `diseno_igual: false` y `paso1_contiene_los_dos: false` (no hay `#mnDuo`) |
| `o3-duplicadas.py` | copia desechable con `pxMiniO`/`pxDuoO` vueltos a `pxMini`/`pxDuo` | **105 fallas** (NOTAS: 105): `funciones duplicadas: pxDuo, pxMini`, `Cannot read properties of undefined (reading 'next')`, hoja de ¿Y si…? sin cajitas |
| `o3-subrayado.py` | `APP=v757` | **16 de 96** pasos con raya (`div.big.tour-mark.rs-A «₡520,000»`, 3 px); igual a NOTAS |
| `o3-barra.py` | `APP=N` y `APP=v757` | las dos: **FALLA**, 6 de 6 (`render`, `pagar`, `cambia` a 320 y 390: mínimo 0 de 0,75); igual a NOTAS |
| `o3-medidas.py` | `APP=N` | **134 de 164** con falla, corriendo cada parte por separado (`o3-medidas--APP-N-<parte>.txt`): lista 100 de 100, runway 20 de 20, leyenda 8 de 16, meses 4 de 8, orden 2 de 20. Coincide con NOTAS (lista «100 de 100», «Agregué» vacía «8 de 16», orden «2 de 20») |
| `probar_O.py` | copia de `maq-O-pub` con `id="mqTight"` cambiado, corrida con una copia de `comun.py` y `probar_O.py` en otra carpeta (apunta a esa copia) | **FALLA** «el panel ofrece…» y la parte de datos se queda esperando el botón (`TimeoutError: Page.click: Timeout 30000ms`); igual a NOTAS |

Nota: el código de salida no sirve de alarma en todos. `o-desbordes.py` y `o-gap.py` terminan con `rc=0` aun cuando imprimen fallas (solo `o3-*` y `probar_O.py` salen con 1). Hay que leer la salida.

## 4. Lo que no se pudo correr o se dejó fuera

- **No se corrieron** `o2-capturas.py` ni `o3-capturas.py` (capturas, no medidas; las pidió el encargo solo si eran rápidas), ni `o-imagenes.py` (no estaba en la lista). **No se corrieron**, a propósito, `ed_o.py`, `parche-O.sh`, `armar_app.py` ni `armar_pub.py` (cambian archivos).
- **Primer intento de `probar_O.py` falló por el entorno**: el contenedor no tenía el WebKit de Playwright (`Executable doesn't exist at /opt/pw-browsers/webkit-2215/pw_run.sh`). Salida: `probar_O--sin-webkit.txt` (80 comprobaciones OK y se cae al llegar a WebKit). Se arregló solo el entorno: `playwright install webkit` a `scratchpad/pw-webkit/`, y `playwright install-deps webkit` (paquetes del sistema con apt; no cambió las fuentes: `fc-match sans-serif` sigue en Inter). Se invocó con `PLAYWRIGHT_BROWSERS_PATH=…/pw-webkit`. Con eso, 87 de 87.
- El WebKit de Playwright **no es Safari de iOS**.
- `o2-recorrido.py` corta su impresión a 3500 caracteres: el valor de `paso1_contiene_los_dos` no aparece en la corrida normal (queda en `o2-recorrido.txt` truncado). Se leyó con la copia sin corte (sin editar el guion).
- `o3-medidas.py` imprime solo las primeras 15 fallas; el desglose por parte se sacó corriendo cada parte sola.
- Los tiempos de §1 mezclan corridas en paralelo.

## 5. Observaciones para quien decida

1. **Las medidas dependen de la fuente instalada.** NOTAS se sostiene con Liberation Sans. Con Inter (más cercana en ancho a la de un iPhone que Liberation Sans, pero no es la del iPhone) hay 4 cambios de números y uno de aspecto: a 360 la cajita «Siguiente paso» queda en 3 renglones con «faltan» solo en su línea. Ninguna medida lo marca como falla.
2. **Medidas que no fallan si falta el elemento:** `o2-medidas.py` m3 y m4 pasan contra N por vacío. No es un problema con O, pero quien las use contra otra maqueta debe saberlo.
3. El «álbum» de `o-desbordes.py` no se ve fallar con su `--romper`.
4. Repo: `git -C /home/user/Homecoming status --short` quedó vacío al terminar; nada mío quedó suelto en el repo (a mitad de la corrida había archivos de `docs/investigacion/2026-10-12/` que no eran míos; después ya no aparecían). No se hizo commit ni push.

## 6. No comprobado en

**iPhone, Safari (ni de iOS ni de macOS) y visor de claude.ai.** Solo Chromium de Playwright (320, 360, 384, 390 y 414 de ancho; día y noche; es y en) y el WebKit de Playwright a 390, en un contenedor Linux, con el reloj fijo en 2026-10-05.

## 7. Qué quedó en `scratchpad/pruebas-O-12oct/`

- Salidas completas: `o-desbordes.txt`, `o-func.txt`, `o-gap.txt`, `o2-medidas.txt`, `o2-recorrido.txt` (y `o2-recorrido--completo.txt`), `o3-duplicadas.txt`, `o3-subrayado.txt`, `o3-barra.txt`, `o3-medidas.txt`, `probar_O.txt`; las variantes rotas (`*--romper.txt`, `*--APP-N.txt`, `*--APP-v757.txt`, `probar_O--rota.txt`, `probar_O--sin-webkit.txt`) y `salida-desbordes*.json`.
- `liberation/`: lo mismo con Liberation Sans, más las pruebas contra copias rotas (`o3-duplicadas--sin-A1.txt`, `o2-medidas--sin-*.txt`, `o2-recorrido--contra-N.txt`).
- `fuentes/` (configuraciones de fuente, `sincorte.py`, `quefuente.py`), `cap/` (4 capturas a 360 y 390 con las dos fuentes), `armar_N.py`, `armar_rotas.py`, `correr.sh` en `liberation/`.
- `maq-N/` (reconstruida) junto a `maq-O/`; `pw-webkit/` (WebKit descargado).
- Un descuido mío: al mirar `maq-O/webp.line.txt` imprimí sus primeros 60 caracteres (`const WEBP={"chair":{"day":"data:image/webp;base64,UklGRnDbA`). No se imprimió nada más de esa línea.
