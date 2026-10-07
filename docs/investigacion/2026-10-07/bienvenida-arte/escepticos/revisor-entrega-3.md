# Tercera revisión independiente del research del 7 oct: la verificación con los sitios que abrió Wilmer, ya aplicada (regla 12)

Revisor: `revisor-entrega`, tercera pasada. Solo leí y medí; no cambié nada del repo salvo este archivo. Mis descargas y scripts están en el scratchpad (`rev3/`), fuera del repo. No abrí ningún `.xlsx` ni toqué `app/`. No hice commit.

**Veredicto: no se entrega todavía.** Hay 3 bloqueos, cada uno de una o dos líneas. La aplicación a los informes F, a `cruces.md`, a `SINTESIS.md` y a `hosts-bloqueados.md` está bien hecha: de unas 40 filas que muestreé, todas están en el F que dicen y con la marca que dicen, y los choques entre archivos V se resolvieron a la vista. Lo que falla está en el resumen para Wilmer (`para-wilmer.md`) y en el generador de la página. Con eso arreglado, y diciendo lo de «No pude comprobar», se puede entregar.

---

## Bloquea

### BL1. `para-wilmer.md` l.17 y l.43: el orden del pago es falso para el BCR, y una suma del verificador va como [V]
- **Qué dice:** l.17: «los contratos de BAC y del BCR aplican el pago primero a cargos y comisiones, después a intereses y al final al principal, y el «abono al principal» del estado de cuenta de BAC incluye la «gestión de cobro» [V, verificado 7 oct]». l.43 (decisión 1): «en el estado de cuenta de BAC el «abono al principal» incluye la gestión de cobro, así que la persona copiaría un número que no es solo capital».
- **Orden, la fuente (leí los dos contratos con `curl` y `pdftotext`):**
  - BAC, contrato v03: «Los pagos se aplicarán en su orden así: cargos y comisiones, gastos de cobranza, intereses moratorios, intereses corrientes sobre saldo, intereses corrientes del período, adelantos de efectivo y por último principal». Bien.
  - BCR, contrato V7, cláusula 18: «aplicar sus pagos para satisfacer por su orden, gastos, intereses, comisiones y amortización». Los intereses van **antes** que las comisiones. Lo que BAC y BCR comparten es que el principal va último, no que las comisiones vayan primero.
  - El propio repo lo dice bien: `verificacion/VA-bancos-apps.md` VA-08 y `F3-pantallas.md` l.6 («BCR, «gastos, intereses, comisiones y amortización»»).
- **Copias mal resumidas:** `para-wilmer.md` l.17; `cruces.md` #23 (l.66: «cargos y comisiones, intereses, y por último el principal. BAC … y BCR coinciden»); `SINTESIS.md` l.32 y l.317; `F3-pantallas.md` l.416 («BAC y BCR aplican el pago así: cargos y comisiones, intereses y por último el principal [V]»). `SINTESIS.md` decisión 22 está bien («en BAC y BCR el principal se paga último»).
- **Marca de la suma:** «incluye la gestión de cobro» es la suma del verificador sobre un ejemplo que el folleto llama «ilustrativo». `VA` H1: «aritmética mía… sigue siendo inferencia mía: si el banco real agrupa distinto, la conclusión cae»; `F3` l.78: «suma mía [I], no una nota del banco»; `cruces` #23: «Esa suma la hizo el verificador»; `SINTESIS` 22: «puede traer». En `para-wilmer` va [V] y sin condicional. Rehice la cuenta mirando la imagen de la p. 14 del folleto de BAC (descargado y renderizado): cuadra al centavo (63 021,78 + 1 675,45 = 64 697,23; 3 907,30 + 54 263,15 + 81 052,02 = 139 222,47; total 203 919,70). La inferencia es fuerte, pero sigue siendo inferencia sobre un ejemplo.
- **Por qué bloquea:** es la decisión que toca la matemática (regla 10) y la primera de la lista de Wilmer.
- **Arreglo:** l.17: «…aplican el pago con el principal al final (BAC: primero cargos y comisiones; BCR: gastos, intereses, comisiones y amortización)…»; y «el «abono al principal» del ejemplo del estado de cuenta de BAC parece incluir la «gestión de cobro» [I: suma sobre el ejemplo del folleto, que cierra al centavo]». l.43: «puede traer». Igual en `cruces` #23, `SINTESIS` l.32 y l.317, `F3` l.416.

### BL2. `para-wilmer.md` l.70: cifras de resumen que no cuadran
- **«Abriste 52 sitios. La red deja pasar 47; los otros fallan desde el propio sitio.»** Ninguno de los dos números está en `VA` a `VG`, en `hosts-bloqueados.md`, en `LEEME.md` ni en la síntesis. `hosts-bloqueados.md` l.9–12 nombra 57 hosts en cuatro grupos (los conté con un script): 35 responden, 6 ponen reto o rechazan, 8 fallan desde el sitio y 8 más uno de Supabase «siguen cerrados en la red». Esos cerrados contradicen «los otros fallan desde el propio sitio» si estaban entre los de Wilmer; probé los 8 nombrados (`ayuda.baccredomatic.com`, `bienvenido.davivienda.cr`, `archivo.revistas.ucr.ac.cr`, `historico.semanariouniversidad.com`, `dotlottie.io`, `developers.lottiefiles.com`, `lottie.airbnb.tech`, `bytescale.mobbin.com`) y dan 000 hoy. Los únicos «52» y «47» que encontré en el repo son otras cuentas: `F5-arte-tico.md` l.1099 («52 entradas de host bloqueado») y `F8-captura.md` l.486 («47 hosts bloqueados»). Puede ser una confusión; no puedo saberlo sin el mensaje de Wilmer.
- **«unas 250 afirmaciones»:** son 242 filas (contadas con `grep`: 26 + 26 + 32 + 38 + 41 + 55 + 24, la última con el dato nuevo VG-24). `SINTESIS.md` l.316 dice 242.
- **«Más de la mitad subió»:** bien: 127 de 242 (52 %), que es lo que dice la síntesis (125 en las tablas más 2 «a medias» de VB).
- **«una docena resultó falsa»:** son 18. Conté las marcas en los siete archivos: VA 2, VB 5, VC 1, VD 0, VE 4 (T18, T20, T23, T35), VF 6, VG 0. `SINTESIS.md` l.316 dice «18 falsas como estaban escritas y 14 que bajan». «Una docena» contradice la propia síntesis.
- **Arreglo:** «Siete agentes revisaron 242 afirmaciones: 127 subieron a verificadas, 18 resultaron falsas como estaban escritas y 14 bajaron». Los 52 y los 47: sacarlos, o ponerlos con el mensaje de Wilmer a la vista. Si no, es el patrón del 3 oct (un número sin base).

### BL3. `pagina/build.py` ya no corre con el `para-wilmer.md` nuevo
- **Prueba:** `python3 -I docs/investigacion/2026-10-07/bienvenida-arte/pagina/build.py <salida en el scratchpad>` → `ValueError: not enough values to unpack (expected 2, got 1)` en la l.77 (`antes.split('\n## Sitios bloqueados', 1)`). El commit 023a9e9 cambió «## Sitios bloqueados» por «## Verificación con los sitios que abriste».
- **Efecto:** la página de claude.ai (la que Wilmer lee) se construyó a las 19:55 (commit d68104a), antes de la verificación. No pude abrir el enlace, pero esa construcción trae el `para-wilmer` viejo: «Hay 5 planificadores de deudas publicados por personas», «Google Play parece exigir… [R]» y la lista de 15 hosts para abrir (que Wilmer ya abrió). Hoy son falsas o viejas.
- **Arreglo probado en una copia (scratchpad):** quitar el `split('## Sitios bloqueados')` y la variable `sitios_pw` (l.77 y l.80). Con eso corre: 12 recomendaciones, 6 grupos, 1,29 MB. Reconstruir va primero a un enlace de prueba; el candado `enlace-de-wilmer.sh` pide su permiso para tocar el suyo.
- **Si la entrega no incluye la página,** este punto baja a «Arreglar», pero queda el aviso: el enlace que Wilmer usa tiene la versión previa.

---

## Arreglar

### A1. `para-wilmer.md` l.22 y l.53: la cita de la ley cambia, y la recomendación va sin marca
- l.22: «recolectarlos, guardarlos o transmitirlos **sin cumplir la ley** es falta gravísima (art. 31 a)». El art. 31 a) (leído en la copia de `bufetedecostarica.com`, la que usó VB) dice: «Recolectar, almacenar, transmitir o de cualquier otra forma emplear, por parte de personas físicas o jurídicas privadas, datos sensibles, según la definición prevista en el artículo 3 de esta ley». No tiene el «sin cumplir la ley». El art. 9.1 trae su propia lista de excepciones. Con la frase de `para-wilmer`, parece que cumpliendo hay manera, y eso es una lectura legal que ni VB ni yo hacemos. `SINTESIS.md` l.261 y `cruces` #25 lo citan bien.
- «**Por eso el abogado va antes de ofrecer el respaldo fuera de la beta cercana.**» es lectura de VB (H1, «[I, mía]») y de la síntesis («[I, mía; decide Wilmer; no es consejo legal]»). En `para-wilmer` va sin marca y sin la advertencia. Dicho así, parece que la beta cercana no necesita al abogado; la ley no distingue por tamaño y eso lo decide él.
- **Arreglo:** citar el art. 31 a) tal cual; agregar «[I]» y «No es consejo legal» a l.22 y l.53.

### A2. `cruces.md`: líneas viejas que contradicen las nuevas
- #18 (l.53) sigue diciendo «solo calza el corredor» sin tachar; #26 (l.69) dice «ni el corredor tiene base en la ley». `VB` fila 4 proponía reescribir el #18.
- #15 (l.48) sigue con «Es [R]»; #27 dice «El ítem 15 deja de ser [R]». Lo mismo con el #4 (Charlie, l.18): `VF` H3 propone suavizarlo y F2 y F6 ya lo hicieron; el #4 no.
- #32 (l.75) rotula «StatCounter (setiembre 2026, móvil, CR): … 414 (14,6 %) y 384–385 (14,1 %)». Esos porcentajes son los de 12 meses (set 2025 a set 2026); setiembre 2026 solo da 17,51 % y 13,33 %. `F4` l.140 lo dice bien.

### A3. `verificacion/VA-bancos-apps.md` l.35 (VA-15): el nombre de una persona que vende una app
- Dice dos veces el nombre de la persona. La regla es: sin nombres de personas vendedoras de apps. En los F y en la síntesis no está (la tabla de F7 ya los sacó; `F7` l.114).
- **Arreglo:** dejar «Debt Payoff Planner: Tracker (id 6744280524)» y quitar el nombre.

### A4. Marcas viejas que quedaron
- `F7-nativa.md` l.496: «Terceros sobre Play (12 testers durante 14 días; anuncio de julio de 2024): [R]». El 12 × 14 ya es [V] (l.141) y el anuncio es [NV] (l.8).
- `para-wilmer.md` l.72: «los folletos de Promerica, DAVIbank y Undebt.it». Undebt.it no es un folleto (es una página de «cómo funciona» que da 406), y falta Davivienda (la síntesis, l.320, dice «Undebt.it, Promerica, Davivienda y DAVIbank»). «El Registro Nacional no responde»: `www.rnpdigital.com` contesta 200 con «Request Rejected» (VB) y `www.registronacional.go.cr` da 000 o un error de certificado; la síntesis dice «rechaza al cliente».

### A5. `LEEME.md` sin la verificación
- No menciona `verificacion/` (siete archivos), ni la tercera revisión, ni que `para-wilmer.md` ahora trae «Verificación con los sitios que abriste». Dice «pasó dos veces por el revisor» y que lo falso lleva «[corregido: …]»; lo nuevo lleva «[verificado 7 oct: …]».

---

## Notas

1. **Los tres «corregidos que resultaron falsos» que se restauraron.** En los archivos son: «adultos» en lo de WhatsApp (`F4` l.124), el art. 7 a) de la Ley 7978 (`F6` l.139) y lo autónomo en Accesibilidad de Google (`F8` l.163). El 3,5 % de BAC no es una restauración: está tachado como falso para Costa Rica (`F3` l.77, 300, 317, 346; `cruces` #24; `SINTESIS` l.372) y coincide con VA-01. `SINTESIS` l.371 lista ocho «correcciones falsas», con «temporal» (`F8` l.159) y la ausencia de regla de notificaciones (`F8` l.148) también repuestas.
2. **`www.prodhab.go.cr`.** `hosts-bloqueados.md` l.9 dice «no se pudo cerrar el choque». Hoy se cierra: `curl` a `www.prodhab.go.cr` y a `prodhab.go.cr` da 200. Lo de VB («CONNECT rechazado») era de otra tanda. Con `sinalevi.go.cr` pasa algo parecido: VB lo anotó como «CONNECT 403»; hoy el túnel abre y el sitio contesta 403 desde su propio WAF. `www.pgrweb.go.cr` redirige a `sinalevi.go.cr`, que da 403: el reglamento sigue sin leerse.
3. **TikTok.** `SINTESIS` decisión 12 y `VC` dicen «44 % de sus usuarios tiene de 18 a 34 y 43 % de 35 a 54» (El Observador, 28 may 2026). Semanario (1 jun 2026) lo escribe al revés («43 % … entre 18 y 34 años y 44 % … entre 35 y 54»). Ninguno lo marcó. La conclusión («TikTok ya no es solo de jóvenes») no cambia.
4. **Regla 11.** `para-wilmer.md` no dice qué skills se usaron o no aplicaban; lo dicen los siete V. Lo tiene que decir el mensaje de entrega.
5. **Anchos de pantalla.** `para-wilmer` l.63 dice «los anchos más comunes son 414 y 384–385» sin decir que son de tráfico web (StatCounter, móvil) y no de personas; `F4` sí. Las pruebas del repo: `margenestest.py` mide 375, 390, 430 y 320; `botonestest.py`, 320, 360 y 390; `para-wilmer` dice «390, 360 y 320», que resume bien lo de CLAUDE.md.
6. **Voseo.** `F7-nativa.md` l.538: «y has usado Xcode o Android Studio» (tuteo, de un commit anterior, no de esta ronda). `para-wilmer` dice «¿Usaste Xcode…?».
7. **Mucho se resolvió bien, a la vista.** WhatsApp 98 % (2024) y 96 % (2025), 36 %/29 % (VC) contra «sin fuente» (VF), 43 % contra 65 %, los términos de Rive (VD sí, VG no), el colibrí «19.º» o «vigésimo», las máquinas de estado de dotLottie (VD fecha [NV], VG 14 sep 2023): cada uno está dicho en el F, con las dos fuentes.
8. **El aplicador tiene una lectura mejor que la de su fuente en un caso:** VF-7 dice «FALSA… la fecha 28 mar no se sostiene»; `F1` l.228 lo dice con más cuidado («falsa en el número»; el día «fue el 28 o antes»).

---

## Comprobé y está bien

**Repetido en la fuente (las tres que más pesan):**
- **Ley 8968, art. 3 e) y 31 a)** (copia de `bufetedecostarica.com`): «…condición socioeconómica…» está en el 3 e); el 31 a) es como lo cita VB. También 28 c) (multa de 15 a 30 salarios base «del cargo de auxiliar judicial I» y suspensión del fichero de 1 a 6 meses), 21, 33 (200 dólares), 14 y 2. Ver BL2 y A1 por la frase de `para-wilmer`.
- **Google Play:** «When creating your Play Console account, developers providing the following services must register as an Organization: … 1.1. Financial products and services, including but not limited to banking, loans, stock trading, investment funds, cryptocurrency software wallets, and cryptocurrency exchanges» en `answer/10788890` y en la política consolidada (`answer/17190352`, redirige a `18258653`; encabezado «effective September 30, 2026, unless otherwise stated»). La política consolidada no contiene «NotificationListener», «notification listener» ni «notification access» (0 coincidencias).
- **La Teja** (`…/chanchitos-de-barro…/JTX2ZEMAK5ABZDU2Q6G5N7KOSA`, 16 dic 2024): «El amarillo se pasa con brocha gorda y el rojo, verde o azul con pistola»; «Se le pasa una mano de amarillo como base y después los otros colores»; «Desde que llegó el SINPE comenzaron a bajar las ventas…»; «nueve tamaños»; «A partir de noviembre comienzan a quebrarlos». **Papudo** (`…/el-banco-central-busca-alcancias-con-historias/O6767JI4PRAJHN5Y6HBL2PNCZY`, 24 ago 2022): «Papudo es un chanchito experto en ahorro que trabaja en el Banco Central de Costa Rica y pronto se convertirá en la estrella de una exposición en uno de los museos de la institución».

**Otras que repetí:**
- **Anchos (StatCounter):** la página de la tienda da setiembre 2026 (414×896 17,51 %; 384×832 13,33 %; 390×844 6,91 %; 360×800 5,6 %). El CSV de 12 meses sale igual que `VE` T38 (414×896 14,59; 384×832 9,70; 390×844 8,08; 320×694 0,99). Las sumas de `para-wilmer` (384–385: 14,1 %; 360: 12,5 %) cuadran.
- **BAC, folleto p. 14:** las cifras del ejemplo (ver BL1). **Órdenes de pago de los contratos de BAC y BCR** (BL1).
- **Ley 7978:** art. 7 a) y g) y la frase del art. 3 («La naturaleza del producto o servicio… en ningún caso será obstáculo para registrarla»). **Ley 10.693:** el texto de la copia tiene art. 1 y 2; 0 coincidencias para «pared», «teja», «corredor», «grues», «lámina», «cemento».
- **WhatsApp (CRHoy, 17 jun 2024):** «encuesta representativa entre la población adulta que dispone de un teléfono celular», 98 %, «No hay diferencia estadística…». **El Observador y Semanario (2025):** 96 %, 58 %, 47 %, 80 %, 792 llamadas, ±3,5 puntos.
- **Accesibilidad de Google** (`answer/10964491`): «strictly prohibited» para lo autónomo y «This does not prohibit deterministic, rule-based automation…». **Blog de LottieFiles** del 14 sep 2023 («2.4.0 … supporting state machines»).
- **API de la App Store:** Puerquito, 29 calificaciones en CR, 2 927 en EE. UU., 1 339 en México, categoría «Utilities», v1.1.5 del 5 ago 2024; «Mi Alcancía: Alcanza tus metas» (id 6749067642), Finance, 14 en México, v1.4.4.

**Conteos:** las filas de los siete V suman 242; los totales por categoría de `SINTESIS.md` l.316 (127 + 32 + 4 + 60 + 19 = 242) coinciden con los recuentos de cada archivo.

**Aplicación a los F (muestreo, 3 o más filas por archivo V):**
- VA-01, 02, 14, 16, 17 y 19 → `F3` l.6, 35, 77, 78, 300, 317, 416; `F8` l.193 y 204; `SINTESIS` l.51; `cruces` #24.
- VB-03/04, 09/10, 18 y 22 → `F1` l.9, 227 y 248; `F6` l.139; `F7` l.160; `F8` l.241; `SINTESIS` l.28, 82 y 197.
- VC-01/03, 08, 11/12, 19, 23/24, 25/26/27, 29 y 31 → `F6` l.60, 74, 81, 85 y 96; `F4` l.121, 124, 133 y 147; `F1` l.236 y 464; `F5` l.80 y 133; `F2` l.116.
- VD-05, 06/07, 22, 30/31 y 36 → `F5` l.345 y 354; `F6` l.242; `F7` l.228, 320, 402, 412 y 538.
- VE T1, T9, T10, T12, T20, T21, T24–T30 y T33–T38 → `F7` l.8, 9, 123–125, 141, 142, 146; `F8` l.165, 185 y 238; `F4` l.121–148; `F6` l.136 y 146; `SINTESIS` l.104 y 260.
- VF-11, 16, 22, 25, 34/36, 51 y 54 → `F4` l.124; `F2` l.103, 141 y 241; `F6` l.107; `F8` l.254; `hosts-bloqueados.md` l.9.
- VG-03, 07, 12, 13, 18/19 y 24 → `F5` l.344–347; `F6` l.231; `F1` l.70 y 73; `F7` l.320; `SINTESIS` l.212 (Rive y la regla 8).

**`SINTESIS.md` contra la copia de `docs/investigacion/2026-10-05/finerd/reports/`:** `diff` da solo la cabecera de «Copia de» (2 líneas) y las rutas (7 bloques; imágenes, enlaces a `verificacion/` y los `[F1]`…`[sserv]`). Los 29 enlaces locales de cada archivo se resuelven. Sin consejo legal en la sección «Verificación del 7 oct» ni en las decisiones 50 a 54 (cada una dice «es para el abogado»); las decisiones 2, 9 a 13 y 22 salen de los V.

**Reglas:** sin nombres de modelos de IA en `para-wilmer`, `SINTESIS`, `cruces`, `hosts`, `LEEME`, F1–F8 ni V (solo «CLAUDE.md» y «claude.ai»; ChatGPT es el generador de imágenes); sin payload de `const WEBP=` (busqué `UklGR` y `base64,…`); sin `.xlsx` abierto (los de PRODHAB quedaron sin abrir); sin filas de `robots.txt` en los F, la síntesis ni `hosts` (queda en `VF` §3 como registro; Wilmer decidió que los agentes no lo lean y no lo cuento como error); `para-wilmer` en español de Costa Rica con voseo; marcas [V], [V*], [R], [I] y [NV] coherentes salvo lo de BL1 y A4; los V traen su línea de skills y su «no comprobado en iPhone».

---

## No pude comprobar

- **Los «52 sitios» y los «47».** Haría falta el mensaje de Wilmer con la lista (BL2). Si alguno de los hosts «cerrados en la red» estaba entre los 52, la frase «los otros fallan desde el propio sitio» es falsa.
- **Los «unos 110 planificadores» (VE T20).** No repetí las 14 búsquedas en tres tiendas (la API limita el ritmo). Consulté 4 fichas por id (arriba). El tipo de cuenta de los vendedores es inferencia por el nombre, y ni la API ni yo lo vemos.
- **Que la copia de `bufetedecostarica.com` coincida con el texto oficial** (SINALEVI da 403), ni que las leyes 7978 y 6683 no tengan reformas posteriores en los artículos citados.
- **El estado real de la página publicada en claude.ai.** No abrí el enlace; deduzco que es la de las 19:55 por el historial de `pagina/build.py` y por el commit. «No comprobado en el visor de claude.ai.»
- **UNESCO, PMC, Mobbin con cuenta, WIPO Brand Database y Registro Nacional:** retos o rechazos; no los resolví ni los rodeé. **El reglamento 37554-JP:** sigue en `sinalevi.go.cr` (403).
- **Lo que no muestreé:** unas 200 de las 242 filas, y no leí los ocho F completos. Los puntos de «Aplicación» salen de mirar cada fila en el F que dice, no de releer cada informe.
- **Nada en iPhone, Android ni con personas;** es documentación.
