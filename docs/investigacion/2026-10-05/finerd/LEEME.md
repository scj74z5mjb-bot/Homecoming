# Investigación finerd.ai para Homecoming · 5–6 oct 2026

Encargo de Wilmer: `../encargo-finerd.md`. Rama: `claude/investigacion-finerd`. Nada se instaló ni se pagó; `app/`, `pruebas/`, `servidor/` y el spec no se tocaron; las maquetas viven en copias. **Nada comprobado en iPhone.** Marcas en todos los informes: [V] fuente primaria leída · [R] solo resumen del buscador · [I] inferencia · [NV] no verificado.

## Empezá por aquí
- `para-wilmer.md` — lo corto: una imagen por cosa con su pregunta. Cierra con «Cómo llegué aquí».
- `SINTESIS.md` — lo esencial de los cinco frentes, recomendaciones en orden, lo que no se sabe, errores de la investigación.
- `spec-borrador.md` — solo lo que ya está listo para que Wilmer decida (no toca el spec).
- `hosts-bloqueados.md` — todos los hosts que algún informe listó como bloqueados, por prioridad, y qué abre cada uno.

## Un informe por frente
| Frente | Informe | De qué sale |
|---|---|---|
| A · pagos que se anotan solos | `A-pagos-solos.md` (veredicto) | `A1-finerd-hechos.md`, `A2-iphone.md`, `A3-android.md`, `A4-bancos-ticos.md`, `capturas-wilmer/A-mecanismo.md` |
| B · qué más traer | `B-funciones.md` | `capturas-wilmer/B-funciones.md` |
| C · idiomas | `C1-idiomas-apps.md` (finerd y otras), `C2-idiomas-homecoming.md` (referencia para N idiomas) | — |
| D · ¿está al nivel? | `D-veredicto.md` | `D1-capturas-prototipo.md`, `D2-costa-rica.md`, `D3-europa-internacional.md`, `D4-sudamerica.md`, `capturas-wilmer/D-interfaz.md`, `capturas-wilmer/contraste.md`, `vanguardia/` |
| E · direcciones de interfaz | `E-direcciones.md` | `maquetas/` (brief, notas y scripts de E1, E2, E3), `imagenes/e1-*`, `e2-*`, `e3-*`, `e-comparar-*` |

## Escépticos (un intento de refutar por informe; sus correcciones ya están aplicadas, con nota al inicio de cada informe)
- `escepticos/`: A1, A2, A3, A4, B, C1, D2, D3, D4, D-veredicto, E-direcciones. (C2 y D1 no llevan escéptico por diseño: C2 es lectura de código y D1 son capturas.)
- `capturas-wilmer/esceptico.md`: sobre los tres análisis de tus capturas.
- `vanguardia/escepticos/`: uno por barrido.

## Vanguardia de UI/UX (lo que pediste el 6 oct: top de tiendas, tendencias, premios)
`vanguardia/1-apple-premios.md`, `2-google-premios.md`, `3-top-tiendas.md` (9 países; hallazgo: **Tabs**, app tica), `4-premios-diseno.md`, `5-sistemas-diseno.md`, `6-intuitivo-masivo.md` (WhatsApp, CGAP), `7-ilustracion-identidad.md` y `SINTESIS-vanguardia.md` (la síntesis y los escépticos que falten llegan del workflow; LEEME se actualiza al final). Escépticos en `vanguardia/escepticos/`, uno por barrido; cada barrido lleva arriba una nota con lo que se corrigió.

## Tus capturas del 5 oct
`capturas-wilmer/`: A (mecanismo), B (funciones), D (interfaz lado a lado), `contraste.md`, y el escéptico. Las copias ≤400 KB están en `imagenes/finerd-tienda-{1..4}-*.jpg`.

## Imágenes (`imagenes/`, todas ≤ 400 KB)
`homecoming-*` (22, v7.55 a 390, día y noche) · `e1-*`, `e2-*`, `e3-*`, `e-comparar-*` (maquetas) · `cr-*` (guías de bancos ticos) · `eu-*` (finerd y Fintonic) · `finerd-tienda-*` (tus capturas) · `van-*` (vanguardia) · `a2-camino-portapapeles.png`.

## Maquetas (`maquetas/`)
No están las copias enteras (5 MB cada una): están las **notas** de cada agente (`E1/NOTAS.md`, `E2/`, `E3/`), los scripts de edición de cada agente (no reproducen del todo E1 y E2: les faltan los arreglos finales y apuntan a rutas del scratchpad), **un parche por maqueta** (`E1/index.html.patch`, `E2/`, `E3/`) contra el `index.html` de la v7.55 (`git archive e6f8b37 app`) sin la línea `const WEBP=` (para rehacer una maqueta: sacar esa línea del `index.html` de la v7.55, aplicar el parche con `patch` y volver a meter la línea en el mismo lugar), el brief (`E-brief.md`), `shot.py` (capturas) y mis dos verificaciones: `verificar-maq.py` (tokens, línea del arte, paridad ES/EN, `sw.js`) y `medir-maq.py` (desbordes y botones a 320/360/390, día y noche; `--romper` demuestra que puede fallar).

## Lo que Wilmer tiene que hacer para cerrar lo abierto
1. Las 6 pruebas de `A-pagos-solos.md` §6 en su iPhone, con captura, y capturas de su automatización de finerd.
2. Capturas de la ficha de Tabs en su App Store (sin instalar).
3. Si quiere D2–D4 y vanguardia con imágenes: agregar al acceso a red del entorno `is1-ssl.mzstatic.com`, `play-lh.googleusercontent.com`, `support.apple.com`, `red-dot.org`, `ifdesign.com`, `dandad.org`, `fastcompany.com`, `ux-design-awards.com`, `webbyawards.com`, `awwwards.com`, `m3.material.io`.
4. Responder las preguntas de `para-wilmer.md`.

## Marcas y límites
[V] fuente primaria leída (incluye páginas que solo se pudieron leer por un resumen automático cuando el texto entero no bajaba; donde el informe lo sabe, lo dice) · [R] solo resumen del buscador · [I] inferencia · [NV] no verificado. `imagenes/a2-camino-portapapeles.png` rotula «automático» los pasos 1–3: léase «automático si el banco manda el dato» (el pie dice «No comprobado en iPhone»); el pie también nombra al asistente que lo dibujó. Las `finerd-tienda-*.jpg` son copias a 780 px de las capturas de Wilmer del carrusel de venta de finerd (fuente: App Store, 5 oct). Scripts chicos de las mediciones: `herramientas/` (contraste) y `maquetas/` (maquetas). Skills: revisados en cada entregable; ninguno aplica (documentos Markdown).

## Hosts bloqueados en esta sesión (no se rodeó ninguno)
Capturas de las tiendas (`is1-ssl.mzstatic.com`, `play-lh.googleusercontent.com`), `support.apple.com`, `apple.com`, `discussions.apple.com`, `github.com`, `blog.finerd.ai`, reddit, youtube, tasker, macrodroid, `support.google.com`, los sitios de premios (Red Dot, iF, D&AD, Fast Company, UX Design Awards, Webby, Awwwards), `m3.material.io`, `design.facebook.com`, `blog.whatsapp.com`, los sitios de Revolut, Monzo, N26, Nubank y Ualá, Lokalise, Crowdin, Phrase, `unicode.org`. Cada informe lista los suyos.
