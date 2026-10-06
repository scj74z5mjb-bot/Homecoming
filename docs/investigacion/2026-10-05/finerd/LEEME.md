# Investigación finerd.ai para Homecoming · 5–6 oct 2026

Encargo de Wilmer: `../encargo-finerd.md`. Rama: `claude/investigacion-finerd`. Nada se instaló ni se pagó; `app/`, `pruebas/`, `servidor/` y el spec no se tocaron; las maquetas viven en copias. **Nada comprobado en iPhone ni en Android** (no hay teléfonos en el entorno). Los toques se cuentan siempre con el de confirmar. Marcas en todos los informes: [V] fuente primaria leída · [R] solo resumen del buscador · [I] inferencia · [NV] no verificado.

## Empezá por aquí
- **`servidor/SINTESIS-servidor.md`** (6 oct): la app tendrá servidor; qué construir y en qué orden, once escenarios (`servidor/escenarios.json`, que lee la página), fases, costo y 13 decisiones. Detrás: `servidor/S1-buzon-sellado.md` (con prototipo), `S2-atajos-iphone.md`, `S3-correo-reenviado.md`, `S4-avisos-push.md`, `S5-producto-ley-costo.md`, `S6-automatizar-reenvio.md`, cada uno con su escéptico del modelo grande en `servidor/escepticos/`, y la revisión final `servidor/escepticos/revisor-sintesis.md`. Prototipos en el scratchpad de la sesión (`servidor-proto/`), no en git.
- **`A5-camino-por-correo.md`** (6 oct, noche): después de que Wilmer dijo que el servidor sí se puede usar; qué camino mirar con su criterio (fruto seguro, una sola configuración) y qué decidir sobre privacidad.
- `para-wilmer.md` — lo corto: una imagen por cosa con su pregunta. Cierra con «Cómo llegué aquí».
- `SINTESIS.md` — lo esencial de los cinco frentes, recomendaciones en orden, lo que no se sabe, errores de la investigación.
- `spec-borrador.md` — solo lo que ya está listo para que Wilmer decida (no toca el spec).
- `hosts-bloqueados.md` — todos los hosts que algún informe listó como bloqueados, por prioridad, y qué abre cada uno.
- `A2-apple-verificado.md`, `A3-google-verificado.md`, `C1-blog-finerd-verificado.md` — verificaciones del 6 oct, con los hosts que Wilmer abrió, contra la guía de Atajos de Apple, la ayuda de Google y el blog de finerd: afirmación por afirmación, marca vieja y nueva; sus correcciones ya están aplicadas en A2, A3, A-pagos-solos, C1 y A1 (nota en cursiva en cada uno).

## Un informe por frente
| Frente | Informe | De qué sale |
|---|---|---|
| A · pagos que se anotan solos | `A-pagos-solos.md` (veredicto) | `A1-finerd-hechos.md`, `A2-iphone.md`, `A3-android.md`, `A4-bancos-ticos.md`, `capturas-wilmer/A-mecanismo.md` |
| B · qué más traer | `B-funciones.md` | `capturas-wilmer/B-funciones.md` |
| C · idiomas | `C1-idiomas-apps.md` (finerd y otras), `C2-idiomas-homecoming.md` (referencia para N idiomas) | — |
| D · ¿está al nivel? | `D-veredicto.md` | `D1-capturas-prototipo.md`, `D2-costa-rica.md`, `D3-europa-internacional.md`, `D4-sudamerica.md` (los tres con una sección «Con capturas (6 oct)», con las capturas de venta de las tiendas), `capturas-wilmer/D-interfaz.md`, `capturas-wilmer/contraste.md`, `vanguardia/` |
| E · direcciones de interfaz | `E-direcciones.md` | `maquetas/` (brief, notas y scripts de E1, E2, E3), `imagenes/e1-*`, `e2-*`, `e3-*`, `e-comparar-*` |

## Escépticos (un intento de refutar por informe; sus correcciones ya están aplicadas, con nota al inicio de cada informe)
- `escepticos/`: A1, A2, A3, A4, B, C1, D2, D3, D4, D-veredicto, E-direcciones; y del 6 oct, sobre las secciones «Con capturas» de D2–D4: `D2-capturas.md`, `D3-capturas.md`, `D4-capturas.md`; `revisor-entrega-1.md` a `-5.md` (cinco pasadas del revisor independiente; la quinta, sobre la página del artefacto `pagina/`: 0 bloquea, 5 arreglar y 6 notas, aplicadas; la tercera dejó 0 que bloquean, 7 por arreglar y 10 notas, todo aplicado; la cuarta, 0, 4 y 8: los 4 aplicados, y de las notas quedan sin cambiar la 2 (el esquema PNG sigue rotulado «automático»; lo aclara su pie), la 7 (copias del hook en `docs/respaldo-auto/`) y la 8 (§1 de `para-wilmer.md` con unas 340 palabras)). (C2 y D1 no llevan escéptico por diseño: C2 es lectura de código y D1 son capturas.)
- `capturas-wilmer/esceptico.md`: sobre los tres análisis de tus capturas.
- `vanguardia/escepticos/`: uno por barrido.

## Vanguardia de UI/UX (lo que pediste el 6 oct: top de tiendas, tendencias, premios)
`vanguardia/1-apple-premios.md`, `2-google-premios.md`, `3-top-tiendas.md` (9 países; hallazgo: **Tabs**, app tica), `4-premios-diseno.md`, `5-sistemas-diseno.md`, `6-intuitivo-masivo.md` (WhatsApp, CGAP), `7-ilustracion-identidad.md` y `SINTESIS-vanguardia.md` (10 patrones que duran, dónde está Homecoming: 4 ya, 5 a medias, 1 no; 8 «qué traer»; qué no traer; qué cambia en E; con 7 capturas de venta vistas el 6 oct). Escépticos en `vanguardia/escepticos/`, los siete aplicados; cada barrido lleva arriba una nota con lo que se corrigió.

## Tus capturas del 5 oct
`capturas-wilmer/`: A (mecanismo), B (funciones), D (interfaz lado a lado), `contraste.md`, y el escéptico. Las copias ≤400 KB están en `imagenes/finerd-tienda-{1..4}-*.jpg`.

## Imágenes (`imagenes/`, todas ≤ 400 KB)
`homecoming-*` (22, v7.55 a 390, día y noche) · `e1-*`, `e2-*`, `e3-*`, `e-comparar-*` (cuatro teléfonos; chicos en un iPhone) y `e-par-hoy-390-dia-1/2` (dos teléfonos) (maquetas) · `cr-*` (guías de bancos ticos) · `eu-*` (finerd y Fintonic) · `finerd-tienda-*` (tus capturas) · `van-*` (vanguardia; `van-tabs-*` son capturas de venta de Tabs) · `cap-cr-*`, `cap-eu-*`, `cap-la-*` (capturas de venta de las tiendas, 6 oct; recortes ≤420 px, con URL en D2–D4) · `a2-camino-portapapeles.png`. **Todas las 128 se muestran dentro de los informes** (incrustadas el 6 oct, debajo del texto o la tabla que las cita: D1 22, D2 22, D3 16, D4 17, E 28, D 12, SINTESIS 4, vanguardia 21, capturas-wilmer 11, para-wilmer 10, A2 1). En GitHub se ven en el mismo archivo; en el visor de la app de Claude no está comprobado.

## Maquetas (`maquetas/`)
No están las copias enteras (5 MB cada una): están las **notas** de cada agente (`E1/NOTAS.md`, `E2/`, `E3/`), los scripts de edición de cada agente (no reproducen del todo E1 y E2: les faltan los arreglos finales y apuntan a rutas del scratchpad), **un parche por maqueta** (`E1/index.html.patch`, `E2/`, `E3/`) contra el `index.html` de la v7.55 (`git archive e6f8b37 app`) sin la línea `const WEBP=` (para rehacer una maqueta: sacar esa línea del `index.html` de la v7.55, aplicar el parche con `patch`, y volver a meter la línea entre `const ART=` y `const JAR_LV=`; el revisor lo hizo y el md5 coincide en las tres). `verificar-maq.py` y `medir-maq.py` esperan las copias en `copia/app` y `maq-E1/app`, `maq-E2/app`, `maq-E3/app` junto a ellos (así estaban en el scratchpad), el brief (`E-brief.md`) y `shot.py` (capturas). Los dos scripts son `verificar-maq.py` (tokens, línea del arte, paridad ES/EN, `sw.js`) y `medir-maq.py` (desbordes y botones a 320/360/390, día y noche; `--romper` demuestra que puede fallar).

## Lo que Wilmer tiene que hacer para cerrar lo abierto
1. Las pruebas 1, 2 y 4 de `A-pagos-solos.md` §6 en su iPhone (3 minutos, con captura) y capturas de su automatización de finerd; las 3, 5 y 6 piden algo más (pagar con Apple Pay; una página de prueba que hay que construir; mirar finerd).
2. (Ya no hace falta: con los hosts abiertos el 6 oct se bajaron 3 capturas de Tabs, `imagenes/van-tabs-*`.) Si la instala, lo útil es ver qué pasa al tocar una deuda y el «¿y si…?».
3. (Hecho el 6 oct: abrió los hosts de `hosts-bloqueados.md` §1; D2–D4 ya tienen capturas y A2, A3 y C1 se verificaron contra Apple, Google y el blog de finerd.) Para vanguardia siguen cerrados los de §2 (premios, Monzo, Nubank, Material): abrirlos solo si quiere esos [R] en [V].
4. Responder las preguntas de `para-wilmer.md`.
5. Si quiere ayudar con cinco capturas o grabaciones de 10 s (WhatsApp al borrar, su banco, Tabs, una hoja que sube, Homecoming con el texto del iPhone al máximo): `vanguardia/SINTESIS-vanguardia.md` §6.

## Marcas y límites
[V] fuente primaria leída (incluye páginas que solo se pudieron leer por un resumen automático cuando el texto entero no bajaba; donde el informe lo sabe, lo dice) · [R] solo resumen del buscador · [I] inferencia · [NV] no verificado. `imagenes/a2-camino-portapapeles.png` rotula «automático» los pasos 1–3: léase «automático si el banco manda el dato» (el pie dice «No comprobado en iPhone»); el pie también nombra al asistente que lo dibujó. Las `finerd-tienda-*.jpg` son copias a 780 px de las capturas de Wilmer del carrusel de venta de finerd (fuente: App Store, 5 oct). `herramientas/contraste.py` cubre solo las capturas de Wilmer; las mediciones de contraste y los conteos de palabras de D2–D4 salieron de scripts del scratchpad que no están en git y no se pueden repetir. Los scripts de las maquetas están en `maquetas/`. Skills: revisados en cada entregable; ninguno aplica (documentos Markdown).

**Fechas.** Las fechas de los informes son las del reloj del contenedor, en UTC. Las verificaciones con los hosts que abrió Wilmer se hicieron el 6 oct entre las 03:00 y las 04:45 UTC: en Costa Rica era la noche del 5 de octubre. Hasta el cierre decían «7 oct» por error del autor (nunca fue 7); se corrigieron en 21 archivos de una sola pasada (`7 oct` → `6 oct`), sin tocar los informes del revisor; los tres escépticos de capturas se restauraron (ver abajo).

**Modelos.** Decisión de Wilmer (6 oct 2026, por el consumo; niveles como en la regla de modelos del 2 oct, sin nombres en el repo): «volvemos a [el grande] comandando y [el rápido] haciendo». Desde ahora el grande dirige (decide, da los briefs, lee el diff y hace la revisión final) y el rápido ejecuta (escribe, edita, verifica). Reemplaza la regla del 3 oct «cuando la sesión corre con el más grande». La revisión independiente (regla 12) sigue siendo de otro modelo que el autor del texto: lo que escribe el rápido lo revisa el grande, y lo que escribe el grande lo revisa el rápido (`revisor-entrega`, como hasta hoy); esto último es lectura del autor para no romper la regla 12 y Wilmer la confirma. La sesión ya abierta sigue con el modelo con que se abrió (el más grande) hasta que Wilmer lo cambie en la app.

## Nota del autor sobre los informes de revisión
Los escépticos y el revisor escribieron sus informes mientras el autor seguía corrigiendo; cada uno dice en qué commit leyó. El commit `4cd561b` incluyó cambios en `escepticos/revisor-entrega-1.md` porque el agente revisor siguió editando su archivo después de que el autor lo subió por primera vez y el autor lo volvió a subir con `git add -A`; el autor no cambió ese texto. La segunda pasada (`revisor-entrega-2.md`) lo trata como edición del autor: queda dicho aquí.

Tres cosas más sobre esos informes:
1. En `escepticos/revisor-entrega-1.md` y en `revisor-entrega-3.md` el autor cambió una sola cita, la misma, por «[nombre de modelo]» (regla de modelos de ESTADO §7: nombres fuera del repo); nada más.
2. Los tres escépticos de las capturas (`escepticos/D2-capturas.md`, `D3-capturas.md` y `D4-capturas.md`) se restauraron a su texto original del commit `a87e5f8`: dicen «7 oct» porque el encargo que recibieron lo decía; la fecha real es 6 oct UTC (noche del 5 en Costa Rica).
3. `escepticos/D4-capturas.md` no trae «Fuentes evaluadas»; sus fuentes son las URL de la tabla «Con capturas» de `D4-sudamerica.md`.

## Hosts bloqueados en esta sesión (no se rodeó ninguno)
Esta lista vale hasta que Wilmer abrió los de `hosts-bloqueados.md` §1, el 6 oct ~03:00 UTC; después respondieron `is1-ssl.mzstatic.com`, `play-lh.googleusercontent.com` y `lh3.googleusercontent.com`, `support.apple.com`, `discussions.apple.com`, `github.com`, `blog.finerd.ai` y `support.google.com`; los demás siguen bloqueados: ver `hosts-bloqueados.md` §2.

Capturas de las tiendas (`is1-ssl`, `is2-ssl`, `is5-ssl.mzstatic.com`, `play-lh` y `lh3.googleusercontent.com`), `support.apple.com`, `www.apple.com`, `discussions.apple.com`, `github.com`, `blog.finerd.ai`, reddit, youtube, tasker, macrodroid, `support.google.com`, los sitios de premios (`www.red-dot.org`, `ifdesign.com`, `www.dandad.org`, `www.fastcompany.com`, `ux-design-awards.com`, `www.webbyawards.com`, `www.awwwards.com`), `m3.material.io`, `design.facebook.com`, `blog.whatsapp.com`, los sitios de Revolut, Monzo, N26, Nubank y Ualá, Lokalise, Crowdin, Phrase, `unicode.org`. Cada informe lista los suyos.
