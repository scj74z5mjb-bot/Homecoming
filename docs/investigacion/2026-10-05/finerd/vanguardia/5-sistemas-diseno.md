# Vanguardia 5 · Sistemas de diseño de fintechs y bancos

Fecha: 2026-10-06. Barrido 5 de «vanguardia de UI/UX».

*Corregido el 6 oct con el veredicto del escéptico (`escepticos/sistemas-diseno.md`): 30 cambios aplicados (lo de fondo: la cifra de ~34 px de Homecoming es el título grande de Apple, no está por debajo; los 40–56 px son de kits web; lo chiquito son las horas; «reducir movimiento» en Wise y Apple cambia el deslizamiento por un fundido y Homecoming apaga todo; la letra fija de 16 px probablemente no sigue el tamaño de letra del iPhone (no comprobado); faltaba Coinbase, el sistema de fintech más al día, con un número que rueda y texto para el lector de pantalla; el verde lima y la letra propia de Wise son de 2022, no moda; fecha del paquete de Wise corregida; qué versión de Homecoming se comparó: la copia v7.55 del scratchpad, no `app/` v7.51).*

Marcas: [V] fuente primaria leída · [R] solo resumen del buscador · [I] inferencia mía · [NV] no verificado.

Revisé 15 marcas: Nubank, Monzo, Revolut, Wise, Cash App, Robinhood, Chime, N26, Mercado Libre/Mercado Pago, Rappi, Ualá, Nequi, BBVA, Santander e Itaú. Faltó Coinbase, que publica su sistema al día, con piezas para teléfono (ver escéptico).
No instalé ninguna app ni abrí cuentas. **Nada de esto está comprobado en iPhone.**
**No hay imágenes.** Ninguna página con capturas respondió. Los paquetes de código no traen capturas.

---

## Lo esencial (1 minuto)

1. **Solo tres se pudieron leer por dentro:** Wise, Revolut y Mercado Libre (Andes). Leí el código que publican: tamaños, colores, tiempos y cómo escriben montos [V]. Las otras doce tienen el sitio bloqueado. De ellas solo hay resúmenes [R] y la ficha de la App Store [V].
2. **Lo que casi todos comparten:** colores con nombre de uso, no de tono («texto secundario», no «gris 50»), siempre en claro y oscuro. Una letra sobria para leer, cuerpo de 14 a 16 px. Un color fuerte de marca y lo demás neutro. Animaciones cortas, de 0,1 a 0,45 s. Botón principal de 48 a 52 px de alto. [V Wise y Revolut · de Andes solo colores y letra · R los demás]
3. **Los montos:** Wise no pone decimales si el monto es redondo [V]. Revolut pone los decimales más chicos que el número entero [V]. Nubank mandó a hacer una letra propia (Nu Sans, 2026) con números del mismo ancho, para que las columnas calcen [R]. **Homecoming ya hace las dos cosas que importan:** redondea a colones y alinea las cifras con `tabular-nums` [V].
4. **El rojo:** casi todos lo guardan para error o para «bajó». Revolut tiene un modo «accesible» con el rojo más oscuro; el rojo normal no llega a 4,5:1 [V + I cálculo]. **El rojo de Homecoming pasa en claro y en oscuro** (5,8:1 y 6,3:1) [I cálculo]. Falla solo el botón rojo de noche con letra blanca: 2,4:1. Ya estaba en Pendientes.
5. **Accesibilidad dicha:** de 15 fichas de la App Store (Nubank Brasil y Nu México/Colombia aparte; la de Santander no la bajé), solo 3 declaran funciones: Revolut, Robinhood y Mercado Pago [V]. Los sistemas dicen que la traen «de serie» [R], pero casi nadie lo declara.
6. **Tono escrito:** Monzo tiene la guía más citada (tres principios, voz activa, primero lo que te afecta) [R]. BBVA y Cash App dicen tener reglas de tono en su sistema [R]. Homecoming tiene reglas escritas en el spec: voseo, sin jerga, palabras prohibidas, «sugiere, no ordena» [V]. Le falta juntarlas en una guía corta con ejemplos [I].
7. **Moda de 2024–2026:** letra propia (Nu Sans, Chime Saans, Capsule Sans de Robinhood, Cash Sans) y verdes eléctricos (Robinhood, Cash App [R]; Wise lo usa desde 2022 [V]: ya no es de este año). Cuesta mucho y es pura marca. A Homecoming no le hace falta [I].

---

## Cómo lo hice

- **Wise (Neptune):** bajé de `registry.npmjs.org` los paquetes que publica Wise (usuario `npn_ci_wise`): `@transferwise/neptune-tokens` 8.26.0 (19 jun 2026; el 5 oct salió una versión experimental), `neptune-css` 14.29.4, `components` 46.165.2 y `formatting` 2.14.1 [V]. Leí tokens, estilos y componentes.
- **Revolut (UI Kit):** `@revolut/ui-kit` 14.16.2 (24 feb 2025, licencia Apache-2.0) [V]. Es la última versión completa pública: la 15.0.0, del día siguiente, dice «Public shim of `@revolut-internal/ui-kit`» y viene vacía [V]. **Ojo: tiene año y medio.** La app de hoy puede ser distinta [NV].
- **Mercado Libre (Andes UI):** la versión oficial actual es AndesUI 3.169.0 en CocoaPods (MIT, «By Mercado Libre») [V]. Su código está en un servidor de Mercado Libre bloqueado. Leí **copias públicas viejas** en GitHub: la de iOS va por la 3.24.0 y la de Android por la 2.12.0 [V]. Busqué los nombres de archivo con el listado de jsDelivr y leí el contenido en `raw.githubusercontent.com`. **Son datos de hace años** [I por las versiones].
- **Fichas de la App Store** de Wise, Cash App, Robinhood, Chime, Itaú, BBVA México, Nubank y Monzo, bajadas con curl el 6 oct [V]. Las demás (Revolut, N26, Nu MX/CO, Mercado Pago, Rappi, Ualá, Nequi) ya estaban en D3 y D4.
- Todo lo demás: buscador [R]. Los sitios de marca y los blogs de diseño están bloqueados (lista al final).
- Calculé el contraste con la fórmula WCAG sobre los colores del código [I].
- Los tokens de Homecoming los leí de la copia (`copia/app/index.html`, v7.55, líneas 17–32, sin la línea del arte). Los colores son idénticos a los de `app/index.html` (v7.51) [V, comparados]. Los tres tamaños de letra (14, 17 y 22 px) solo están en la copia v7.55, que vive en el scratchpad y no en git.

---

## 1. Los tres que pude leer por dentro

### 1.1 Wise · Neptune

**Quién y cuánto:** Wise mueve plata entre países. App Store EE. UU. 4,6 con 111 mil calificaciones; Reino Unido 4,8 con 169 mil [V]. El paquete de tokens existe desde junio de 2020 [V npm].

**Tipografía** [V]
- Dos letras: **Inter** para todo el texto y **Wise Sans** (gruesa) solo para titulares grandes.
- Escala en pasos de 2 px: 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32.
- Títulos semibold: pantalla 30 px, sección 26, subsección 22, bloque 18, grupo 14. Letra un poco apretada en los títulos (−0,02 em).
- **Cuerpo normal: 14 px**, con interlineado 155 %. Cuerpo grande: 16 px.
- **Número de pantalla: 40 px**, semibold, interlineado 110 %.

**Color** [V]
- Dos capas: colores base y colores «de uso» (`content-primary`, `interactive-accent`, `sentiment-negative`…). El README pide usar los de uso, porque los base tienen «a higher risk of deprecation».
- Tema personal: texto casi negro `#0e0f0c`, botón verde bosque `#163300`, acento verde brillante `#9fe870`.
- **Rojo** (`sentiment-negative`): `#cb272f` en claro, 5,4:1 sobre blanco [I cálculo]. De noche cambia a rosado claro `#ffa8ad` sobre `#121511`: 10:1 [I cálculo].
- Cinco «sentimientos» con su capa: negativo, positivo, aviso, neutro y «propuesta». Cada uno en claro, oscuro, normal y elevado.
- **Oscuro:** fondo `#121511`, casi negro con un tinte verde, no negro puro. Tarjetas `#1e211d`.
- Hay 13 temas: personal, empresas, plataforma y variantes verde bosque, verde brillante y oscuro.

**Movimiento** [V]
- Cambios de color: 0,15 s. Fundidos: 0,35 s. Paneles que entran: 0,2 s. Hojas que se deslizan: 350 ms.
- Al escribir un monto, cada cifra aparece con un zoom y un fundido de 0,3 s. Si el número crece y no cabe, la letra se achica en 0,4 s.
- Con «reducir movimiento», la cifra aparece sin animación (0 s) y la hoja de abajo cambia el deslizamiento por un fundido de 300 ms. Es lo que pide Apple [V HIG].

**Números** [V, código de `formatting`]
- `formatMoney(1234.56, 'EUR')` → «1,234.56 EUR»: el código de la moneda va después.
- **Si el monto es redondo, no pone decimales**, salvo que se pida lo contrario (`alwaysShowDecimals`).
- Tiene una lista de monedas sin decimales (yen, forinto húngaro, peso chileno, won…). El colón no está, así que usa 2 decimales cuando el monto no es redondo [V código · I para CRC].
- El CSS no usa `tabular-nums` (0 apariciones) [V]. No sé si Inter trae números del mismo ancho por defecto en su app [NV].

**Accesibilidad** [V código · I cálculo]
- Botón grande: letra de 16 px × 1,5 más 12 px arriba y abajo = **48 px de alto** [I, calculado del código].
- Estilos de foco para teclado (`focus-visible`).
- Ficha de la App Store: «The developer has not yet indicated which accessibility features this app supports», en EE. UU. y en Reino Unido [V].

**Tono:** está en `wise.design`, bloqueado [NV].

**¿Le sirve a Homecoming?**
- **Dura:** colores de uso en claro y oscuro, montos sin decimales cuando son redondos, número de pantalla grande, animaciones cortas que con «reducir movimiento» cambian el deslizamiento por un fundido.
- **Moda o marca:** Wise Sans gruesa y el verde lima. Es la cara de Wise, no una regla para otros.
- **No calza:** cuerpo de 14 px. El público de Homecoming lee mejor más grande [I]. Homecoming ya usa 17 px.

### 1.2 Revolut · UI Kit (versión de febrero 2025)

**Quién y cuánto:** banco digital. App Store Reino Unido 4,9 con 1,1 millones de calificaciones (D3) [V]. El paquete existe desde febrero de 2019 [V npm].

**Tipografía** [V]
- **Inter** como letra de marca, con la del sistema de respaldo. **Aeonik Pro** solo para mercadeo, en mayúsculas y peso 900.
- Escala: número gigante 56 px y 44 px; títulos 32, 24 y 20; énfasis 16, 14, 12 y 11; cuerpo 16, 14 y 12.

**Color** [V código · I cálculo]
- Claro: fondo blanco, texto `#191c1f`. **Oscuro: fondo negro puro `#000`** (elevado `#111112`). El kit trae selectores para elegir claro, oscuro o el del sistema, y un fondo de noche teñido (azul, verde, morado, «holo») [V código · NV si la app los muestra].
- **8 acentos extra** además del normal, por atributo: morado, rosado, naranja, «invest», turquesa, azul profundo, azul de antes y rosado profundo [V]. Uno se llama «invest»: parece que van por sección del producto, no por gusto del usuario [I]. No sé si el usuario los elige [NV].
- **Rojo:** «danger» `#e23b4a` da 4,2:1 sobre blanco; «red» `#f54c3e` da 3,5:1. Los dos quedan **bajo 4,5:1** para texto chico.
- **Tiene un modo «accesible»** (`data-theme-accessible`). Oscurece el rojo a `#e91f0c` (4,5:1) y el gris a `#505a63` (7,0:1, antes 4,9:1). También el verde y el acento. El rojo de error («danger») no cambia: sigue en 4,2:1. Además, el modo accesible engruesa toda la letra (cuerpo 500, títulos 800) [V].

**Movimiento** [V]
- Cinco duraciones con nombre: 100, 200, 300, 450 y 900 ms.
- Curva normal `cubic-bezier(0.15, 0.5, 0.5, 1)`. Los avisos («toast») rebotan al entrar.
- En esta versión no hay nada para «reducir movimiento», ni en el CSS ni en el JS (0 apariciones) [V]. Puede que la app nativa sí lo maneje [NV].

**Números: el componente `Balance`** [V]
- El entero va grande; **la coma y los decimales van en letra más chica**.
- Si el saldo cambia, **solo se animan las cifras que cambiaron**.
- Al cambiar, el número parpadea 1 s: hacia el color de acento si sube, **hacia rosado si baja** (no rojo).
- `Hideable`: el saldo se puede **difuminar para esconderlo**.
- `FitText`: si el número no cabe, la letra se achica hasta caber.

**Accesibilidad** [V]
- Botones de 52 px (mediano), 40 px (chico) y 30 px (mínimo).
- Ficha de la App Store: declara 7 funciones (D3) [V].

**Algo que se parece a Homecoming:** tiene un componente `RewardSticker`, «sticker de premio» [V]. Es una tarjeta de 289 × 362 px con una imagen de fondo y un degradado oscuro abajo. No es un sticker recortado como los de Homecoming. El kit también trae `Sticker`, `Story` y `StorySwitcher`: historias con barra de tiempo, como Instagram [V].

**¿Le sirve a Homecoming?**
- **Dura:** decimales más chicos o ninguno, animar solo lo que cambió, modo de alto contraste, tiempos con nombre.
- **Moda (o no):** negro puro de noche; parece el oscuro del propio iPhone, no una moda [I] (gasta menos batería en pantallas OLED, pero cansa la vista con texto blanco [I]). Un acento por sección: le sirve a un banco con muchos productos; Homecoming tiene uno solo [I].
- **Idea [I]:** esconder los montos con un toque, como `Hideable`, para enseñarle la app a alguien sin mostrar las deudas. **No comprobado que la gente lo quiera.**

### 1.3 Mercado Libre y Mercado Pago · Andes UI (copias viejas)

**Quién y cuánto:** Andes es «the design language used at Mercado Libre» [V CocoaPods]. El código trae también los colores de Mercado Pago [V]. La versión oficial va por la 3.169.0 [V]. Lo que leí es de la 3.24 (iOS) y la 2.12 (Android) [V], de hace años [I].

**Tipografía** [V, copias viejas]
- **La letra del sistema** (San Francisco en iPhone).
- Títulos semibold: 32, 28, 24, 20 y 18. Cuerpo normal: 18, 16, 14 y 12. `lineSpacing` 1,25 (en iOS son puntos extra, no 125 %) [I]. Tamaños fijos: no siguen el tamaño de letra del iPhone [V].

**Color** [V código · I cálculo]
- Tres capas en el código: paleta, intermedia y de uso. Azul de Mercado Libre, azul de Mercado Pago, amarillo de Mercado Libre.
- Verde `#00A650` (3,2:1 sobre blanco), naranja `#FF7733`, **rojo `#F23D4F` (3,8:1 sobre blanco)**. Para texto chico, los dos quedan cortos [I].
- **Regla dura:** un título solo puede ir en el color de texto principal o en blanco. Si alguien usa otro, **la app se cae a propósito** con «You must use an allowed color» [V]. El cuerpo admite cuatro colores: principal, secundario, blanco y apagado.

**Movimiento** [V]
- Avisos de abajo («snackbar»): 3, 6 o 10 s. Las demás duraciones no las encontré [NV].

**Accesibilidad**
- Mercado Pago es la única de las 10 fichas de D4 que declara funciones en la App Store: VoiceOver, Control por voz y «diferenciación no solo con color» [V, D4]. Su página dice que trabaja con WCAG 2.2 y admite que cumple «de modo parcial» (D4).

**¿Le sirve a Homecoming?**
- **Dura:** títulos de un solo color y pocos colores de texto. Homecoming ya lo hace (texto, `--muted`, `--faint`) [V].
- **Ojo:** los verdes y rojos «de marca» de Andes no pasan 4,5:1 en texto chico. No hay que copiarlos [I].

---

## 2. Los que solo vi por resúmenes

Para cada uno: lo que dice el buscador [R], la ficha de la App Store [V] y si le sirve a Homecoming [I].

**Nubank (NuDS y Nu Sans)**
- NuDS: más de 100 componentes; el 80 % de las pantallas lo cumple al 100 %; hecho en Figma con tokens y temas [R, caso de Figma].
- Accesibilidad «como requisito obligatorio» [R, D4]. Una revisión de colores dice que «el 100 % de las combinaciones de tokens de uso» cumple el contraste mínimo [R]. El modo oscuro se diseñó para cumplir el contraste mínimo [R, blog de Nubank].
- **Nu Sans** (marzo 2026 [R]): 14 meses de trabajo con Blackletra; 32 variantes; dos tamaños ópticos (Display para títulos, Text para leer); portugués, español e inglés. **Números del mismo ancho** para que las columnas calcen. **La negrita y la fina ocupan el mismo espacio**, para que la pantalla no «salte» al resaltar algo. Midió igual que la letra anterior, para cambiarla sin mover nada [R].
- Un análisis independiente con TalkBack encontró fallas [R, D4].
- Ficha Brasil: 4,8 con 1,6 millones; sin funciones declaradas [V].
- **Para Homecoming:** lo útil son las reglas: números del mismo ancho y negrita sin brincos. Homecoming lo logra con CSS (`tabular-nums`) y la letra del sistema [V], sin pagar una letra propia [I].

**Monzo (guía de tono)**
- Guía pública en `monzo.com/tone-of-voice` (bloqueado). Actualizada en marzo de 2020 [I, por la fecha del hilo que la anunció].
- Tres principios: «Straightforward Kindness», «Everyday Magic» y «Warm Wit» [R].
- Reglas: hablar como habla la gente; **primero cómo te afecta, después el porqué**; voz activa («We've decided to…», no «a decision has been made»); el humor como «una pizca»; los emojis no reemplazan palabras [R].
- Ficha Reino Unido: 4,9 con 359 mil; sin funciones declaradas [V].
- **Para Homecoming:** lo que dura es tener la guía escrita. «Primero cómo te afecta» calza con el público [I].

**Cash App**
- Sitio de diseño `design.cash.app` (bloqueado), con color, movimiento, letra, ilustración, voz y tono [R].
- Letra Cash Sans, verde de marca, sistema de ilustración 3D «Evergreen» hecho con el estudio BUCK en 2023–2024 [R]. Algunos datos vienen de sitios que reconstruyen marcas con IA: peso bajo [R débil].
- **El nombre «Arcade» no lo pude confirmar** [NV]. Lo que aparece es «Evergreen».
- Ficha EE. UU.: 4,8 con **8,7 millones** de calificaciones; sin funciones declaradas [V]. Wikipedia: 57 millones de usuarios en 2024 [V secundaria].
- **Para Homecoming:** ilustración propia como parte del sistema, igual que Homecoming. El 3D es moda [I].

**Robinhood**
- Cambio de marca en 2024 con el estudio COLLINS: **Capsule Sans** (de Maison Neue, ajustada para pantallas chicas) y una serif de apoyo; verde eléctrico [R]. Los resúmenes no coinciden en los nombres de otras letras [R contradictorio].
- **Ficha EE. UU.: 4,3 con 4,9 millones. Declara 6 funciones:** VoiceOver, texto más grande (al 200 % o más), interfaz oscura, «diferenciar sin usar solo el color», contraste suficiente y reducir movimiento [V].
- **Para Homecoming:** esa lista de seis es una buena meta para probar y decir en palabras simples (D3, oportunidad 6) [I].

**Chime**
- Cambio de marca en agosto de 2024 con la agencia JKR. Letra «Saans» de Displaay con retoques y una serif de Colophon. Verde más suave. Sistema interno «ChimeKit» [R].
- Ficha EE. UU.: 4,8 con 1,6 millones; sin funciones declaradas [V].
- **Para Homecoming:** sans + serif, como Homecoming (sistema + Georgia). Chime lo hace en la marca; no sé si dentro de la app [NV].

**N26**
- Escribió cómo lanzó el modo oscuro (Medium, equipo de N26) y cómo actualizó su sistema de color (blog) [R]. D3 ya anotó: grises oscuros, no negro.
- Letras propias «N26» y «N26-Extended» [R débil: sitio que reconstruye marcas].
- Ficha Alemania: 4,8 con 189 mil; sin funciones (D3) [V].

**Rappi**
- Armó un equipo de sistema de diseño porque unos 90 ingenieros de iOS hacían la misma vista de formas distintas: espacios, letras y colores que no calzaban [R, blog de ingeniería]. El nombre no lo encontré [NV].
- Sin funciones declaradas (D4) [V].

**Ualá**
- Sistema llamado «Fare» [R, Behance del equipo]. Rediseño «v1.1» en 2026: navegación más simple, transiciones más fluidas, jerarquía nueva [R, prensa argentina].
- Sin funciones declaradas (D4) [V].

**Nequi (Bancolombia)**
- Cambio de marca en 2023 con el estudio Vasava. El punto como símbolo; íconos e ilustraciones nuevos. Se mantienen magenta («Orchid») y lila («Grape»); «Guanábana» para fondos [R].
- Sin funciones declaradas (D4) [V].
- **Para Homecoming:** nombres de color locales («Guanábana») y dibujos propios. Es la misma idea del arte tico [I].

**BBVA · BBVA Experience**
- Desde mayo de 2018 en Latinoamérica; global en 2019. Bibliotecas de diseño, guías y código: colores, letras, código **y guías editoriales y de tono**. Dicen reusar hasta el 80 % de los componentes [R]. Sitio `design.bbvaexperience.com` bloqueado.
- Ficha México: 4,8 con **5,1 millones**; sin funciones declaradas [V].

**Santander · Flame**
- Documentación pública desde el 6 de octubre de 2020 [R + I por la fecha del tuit]. Más de 1.780 componentes, íconos, «ilustrador automático», plantillas, paletas y **guías de accesibilidad detalladas** [R].
- La ficha no la pude bajar (no di con el número de la app) [NV].

**Itaú**
- No encontré un sistema público oficial [NV]. Hay un repositorio de un tercero que reconstruye tokens desde itau.com.br: **no es oficial, no lo usé**.
- Ficha Brasil: 4,7 con 3,2 millones; sin funciones declaradas [V].

---

## 3. Lado a lado

| | Letra | Cuerpo | Cifra grande | Rojo sobre fondo claro | Oscuro | Tiempos | Botón | Montos | Tono escrito |
|---|---|---|---|---|---|---|---|---|---|
| **Wise** [V] | Inter + Wise Sans | 14 px (16 grande) | 40 px | 5,4:1 | casi negro verde | 0,15–0,35 s; reducido = fundido (hoja) o 0 (cifra) | 48 px [I] | sin decimales si es redondo | sí, bloqueado [NV] |
| **Revolut** [V, 2025] | Inter (+ Aeonik en mercadeo) | 16 / 14 px | 44–56 px | danger 4,2:1 (no cambia); red 3,5:1 (4,5:1 en modo accesible) | negro puro | 100–900 ms; sin reducido en CSS ni JS | 52 px | decimales chicos; anima solo lo que cambia; se puede esconder | [NV] |
| **Andes** [V viejo] | del sistema | 16 px (18 grande) | 32 px (título) | 3,8:1 | [NV] | avisos 3/6/10 s | [NV] | [NV] | [NV] |
| **Nubank** [R] | Nu Sans (2026) | [NV] | [NV] | «100 % cumple» [R] | sí, con contraste [R] | [NV] | [NV] | números del mismo ancho | [NV] |
| **Monzo** [R] | [NV] | [NV] | [NV] | [NV] | sí (D3) | [NV] | [NV] | [NV] | **sí, pública** |
| **Homecoming** [V] | del sistema + Georgia en títulos | 17 px lectura y cuerpo (v7.55; `app/` v7.51 usa 15 px) | ~34 px (D-interfaz) | **5,8:1** | azul tinta `#202532` | 0,26–0,45 s; festejos 0,5–0,85 s; carretes 0,9–1,8 s; reducido en 15 lugares (apaga todo, también fundidos) | 50 px | ₡ y coma de miles, redondeado, `tabular-nums` | reglas en el spec, sin guía aparte |

Contrastes calculados por mí con los colores del código [I]. «Reducido» = respeta «reducir movimiento».

---

## 4. Vanguardia que dura y moda de este año

### Vanguardia que dura (3+ años y sigue)

| Patrón | Desde cuándo y quién | ¿Le sirve a Homecoming? |
|---|---|---|
| Colores con nombre de uso, en claro y oscuro | Wise jun 2020 [V], Revolut ene 2021 (en 2019 nombraba por tono) [V], BBVA 2018 [R], Andes [V]; NuDS [R] | Sí. Ya lo tiene [V] |
| Letra sobria de texto; letra de marca solo en títulos | Wise, Revolut, Chime [V/R] | Sí. Ya lo hace: sistema + Georgia [V] |
| Cuerpo de 14 a 16 px | Wise, Revolut, Andes [V] | Homecoming usa 17 px: el tamaño por defecto de Apple en iPhone [V HIG]. Los 14–16 px son de kits web. |
| Cifra grande y rótulo chico | Wise 40 px, Revolut 44–56 px [V]; D3 | Sí. La cifra de Homecoming mide ~34 px, como el título grande de Apple (34 pt) [V HIG]. Los 40–56 px de Wise y Revolut son de sus kits web. |
| Rojo solo para error o «bajó», con versión de alto contraste | Revolut, Wise [V] | Sí. Homecoming ya pasa; falta el botón rojo de noche |
| Montos sin decimales o con decimales chicos | Wise, Revolut [V] | Sí. Ya redondea a colones [V] |
| Números del mismo ancho | Nubank 2026 [R]; CSS de Homecoming [V] | Sí. Ya lo usa en recibo y columnas |
| Animaciones de 0,1 a 0,45 s; con «reducir movimiento», fundido en vez de deslizar | Wise, Coinbase y Apple [V]; Revolut no lo tiene en su kit [V] | Sí. Ya está en ese rango [V] |
| Botón de 48 a 52 px | Wise, Revolut [V] | Sí. 50 px [V] |
| Guía de tono escrita y pública | Monzo desde 2016–2020 [R]; BBVA [R] | Sí. Falta una guía corta [I] |
| Estado con palabra o forma, no solo color | Robinhood y Mercado Pago lo declaran [V] | Sí. Ya lo hace (D-interfaz) [V] |

### Moda de 2024–2026

| Patrón | Quién | ¿Le sirve? |
|---|---|---|
| Letra propia hecha a la medida | Nubank 2026, Chime 2024, Robinhood 2024, Cash App [R]; Wise desde dic 2022 [V]. Es práctica de marca de años, no moda | No. Cuesta y es marca [I] |
| Verde eléctrico de marca | Robinhood, Cash App [R]. (Wise lo usa desde nov 2022 [V]: ya no es de este año) | No. Homecoming tiene su paleta aprobada |
| Negro puro de noche | Revolut [V], que usa los colores de noche del iPhone [I] | No es moda: parece lo de Apple. A Homecoming no le cambia nada: sigue en azul tinta |
| Ilustración 3D | Cash App «Evergreen» [R] | No. Homecoming usa arte 2D propio (regla 8) |
| Un color de acento por sección (o a elección [NV]) | Revolut [V] | No. Homecoming tiene un solo producto [I] |

---

## 5. Lo que casi todos comparten en 2026

1. **Colores con nombre de uso** (texto principal, secundario, negativo…), en claro y oscuro. Los colores base se esconden [V Wise, Revolut, Andes · R Nubank, BBVA].
2. **Pocos colores de texto.** Andes obliga por código: títulos solo en un color [V].
3. **Una letra para leer** (Inter o la del sistema) y, a veces, una de marca para titulares y cifras [V/R].
4. **Cuerpo de 14 a 16 px.** Títulos de 18 a 32. Cifra principal de 40 a 56 [V].
5. **Un color fuerte de marca y lo demás neutro.** El rojo para error o para «bajó» [V/R].
6. **Animaciones cortas:** de 0,1 a 0,45 s en lo de todos los días. Lo largo (0,9 s o más) solo para festejar o para números que cambian [V].
7. **Botón principal de 48 a 52 px** [V].
8. **Montos limpios:** sin decimales si es redondo (Wise), decimales chicos (Revolut), cifras del mismo ancho (Nubank) [V/R].
9. **Accesibilidad «en el sistema», pero casi nadie la declara:** 3 de 15 fichas [V]. Entre Wise y Revolut, solo Wise responde a «reducir movimiento»: cambia el deslizamiento de la hoja por un fundido y quita la animación de la cifra; Revolut tiene modo de alto contraste [V]. En Andes no lo revisé [NV].
10. **Tono escrito:** Monzo lo publica; BBVA y Cash App dicen tenerlo [R].

---

## 6. Dónde Homecoming ya está igual o mejor

Con los tokens de la copia (líneas 17–32) y lo que medí en su CSS [V]. Contrastes calculados por mí [I]. **No comprobado en iPhone.**

**Igual o mejor**
1. **Colores con nombre de uso, claro y oscuro.** Unos 30 tokens: `--ink`, `--card`, `--text`, `--muted`, `--faint`, `--accent`, `--cta`/`--on-cta`, `--green`/`--on-green`, `--red`, `--apricot`, `--hero`… [V]. **Y además tokens para pasar el arte a noche** (`--ill-ink`, `--ill-paper`, `--ill-shadow`…) [V]. Ninguno de los tres sistemas leídos tiene algo así para ilustraciones [V, por lo que leí].
2. **Noche en azul tinta** (`#202532`), no en negro. Igual que Wise (`#121511`) y lo que N26 recomienda; distinto de Revolut (negro puro) [V/R].
3. **Contraste:** texto 12,6:1 de día y 13,6:1 de noche. Gris secundario 6,2:1 y 10,1:1. Gris tenue 5,3:1 de día y 7,9:1 sobre tarjeta de noche. Botón índigo 6,5:1; de noche 8,2:1 [I]. **Mejor que Revolut y Andes, parejo con Wise.**
4. **Rojo:** `#B3261E` de día da 5,8:1 sobre el papel; `#F08A82` de noche da 6,3:1 [I]. Mejor que el rojo normal de Revolut (4,2:1) y que el de Andes (3,8:1) [I].
5. **Letra de lectura más grande:** `--t-lectura` 17 px para todo lo que se lee (prototipo v7.55; `app/` v7.51 todavía usa 15 px). Es el tamaño por defecto de Apple en iPhone [V HIG]. Para gente que no lee finanzas, eso suma [I].
6. **Montos:** «₡» con coma de miles, redondeados a colones (spec §4) [V]. Tan limpio como Wise. **Cifras del mismo ancho con `tabular-nums` en 12 lugares** (recibo, columnas, álbum) [V]. Wise y Revolut no lo ponen en su CSS (0 y 0) [V]; Nubank necesitó una letra nueva para eso [R].
7. **Animaciones:** hojas en 0,3–0,32 s, pasos en 0,34 s, fundidos de 0,26 a 0,45 s [V]. Igual que Wise y Revolut. Carretes de 0,9 a 1,8 s, como el 900 ms de Revolut para lo especial [V].
8. **«Reducir movimiento»:** 7 reglas en el CSS y 8 revisiones en el código [V]. Más que el kit de Revolut (0). Pero Homecoming apaga todo, también los fundidos (línea 239). Wise y Apple cambian el deslizamiento por un fundido [V].
9. **Botón principal de 50 px** (`.btn`); botones chicos y filas de 44 a 48 px [V]. Entre Wise (48) y Revolut (52).
10. **Pocos colores de texto** (texto, `--muted`, `--faint`) y estado con palabra o ✓, no solo color [V, D-interfaz]. Es lo que Robinhood y Mercado Pago declaran.
11. **Reglas de tono escritas:** voseo, sin jerga, lista de palabras prohibidas («reserva», «día de pago», «índice», «saldo vinculado»), «la app sugiere, no ordena» [V spec §4 y 6e9]. De las 15 marcas, solo vi algo así publicado por Monzo [R] [I].
12. **La cifra principal mide ~34 px**, contra 40 (Wise) y 44–56 (Revolut) en sus kits web. Es el título grande de Apple (34 pt) [V HIG]. D-interfaz la pone por encima («una cifra que manda»); lo «chiquito» de D-interfaz son las horas a 17 px.

**Por debajo**
1. **Botón rojo de noche con letra blanca: 2,4:1** [I]. Ya estaba en Pendientes. Cambiar el token necesita tu aprobación.
2. **El tono vive en líneas sueltas del spec**, no en una guía con principios y ejemplos, como la de Monzo [I].
3. **No hay tokens de tiempo** (las duraciones están escritas a mano en el CSS) y solo hay 3 tokens de letra (`--t-rotulo`, `--t-lectura`, `--t-titulo`) [V]. No se ve en pantalla; ayuda a no desordenarse [I].
4. **No hay modo de alto contraste** como el de Revolut [V]. Hoy no hace falta: todo pasa 4,5:1 salvo el botón rojo [I].
5. **El tamaño de letra del iPhone:** la raíz está fija en 16 px y no usa `-apple-system-body` [V]; probablemente no sigue el «Tamaño del texto» del teléfono [I, no comprobado en iPhone]. Robinhood y Coinbase declaran «texto más grande» [V].

---

## 7. Ideas para el spec (no son cambios; regla 1: spec primero y vos decidís)

1. **Guía de tono de una página.** Juntar lo que ya está escrito (voseo, palabras prohibidas, «sugiere, no ordena») con 3 principios y 10 ejemplos de antes y después. Inspiración: Monzo, «primero cómo te afecta». Sin cambio visible.
2. **Tokens de tiempo y de letra** en el CSS (corta, media, larga; rótulo, lectura, título, cifra). Sin cambio visible; ordena el código.
3. **Revisar el tamaño de las horas** (17 px en Hoy, D-interfaz §6), no el de la cifra, que ya va al nivel de Apple [I]. Necesita tu visto bueno.
4. **Arreglar el botón rojo de noche** (letra oscura sobre el rojo, o rojo más oscuro con letra blanca). Necesita tu visto bueno.
5. **Esconder los montos con un toque** (como `Hideable` de Revolut), para enseñar la app sin mostrar las deudas. Idea sin probar; preguntar a las 5 personas de la beta.
6. **Respetar el tamaño de letra del iPhone** o dar un control propio de 100 a 200 %, como pide Apple [V HIG]. Probar antes en iPhone. Necesita tu visto bueno.
7. **Con «reducir movimiento», fundido en vez de nada** (hojas, pasos, pestañas), como Wise, Coinbase y Apple [V]. Necesita tu visto bueno.

---

## Fuentes evaluadas

| # | Fuente | Qué es · quién la publica | Sesgo o interés | ¿Primaria? | ¿La abrí? |
|---|---|---|---|---|---|
| 1 | `@transferwise/neptune-tokens` 8.26.0 (npm) | Tokens de color, letra y tamaño de Wise | Ninguno de venta; es su código. Licencia «UNLICENSED»: leí y cité números, no copié | Sí | Sí, completo [V] |
| 2 | `@transferwise/neptune-css` 14.29.4 (npm, MIT) | Estilos de Wise | Es web; la app nativa puede variar | Sí | Sí [V] |
| 3 | `@transferwise/components` 46.165.2 (npm, Apache-2.0) | Componentes de Wise (botón, montos, tipografía) | Ídem | Sí | Sí, partes [V] |
| 4 | `@transferwise/formatting` 2.14.1 (npm, Apache-2.0) | Cómo Wise escribe montos | Ninguno | Sí | Sí [V] |
| 5 | `@revolut/ui-kit` 14.16.2 (npm, Apache-2.0) | Kit web de Revolut, febrero 2025 | Tiene año y medio; es web | Sí | Sí, partes [V] |
| 6 | `@revolut/ui-kit` 15.0.0 (npm) | Aviso de que el kit pasó a privado | Ninguno | Sí | Sí [V] |
| 7 | CocoaPods: AndesUI 3.169.0 y su podspec | Ficha oficial de la librería de Mercado Libre | Ninguno | Sí | Sí [V] |
| 8 | Copias de Andes en GitHub (`nrostanml/fury_andesui-ios`, `lmadrazo/fury_andesui-android`, rama develop) | Copias públicas de versiones viejas (3.24 y 2.12) | Viejas; las subió otra persona | Casi (copia del original) | Sí, por raw [V] |
| 9 | jsDelivr (listado de carpetas de esas copias) | CDN que refleja repositorios públicos | Ninguno | No (solo para los nombres de archivo) | Sí |
| 10 | Fichas de la App Store: Wise (EE. UU., Reino Unido), Cash App, Robinhood, Chime (EE. UU.), Itaú y Nubank (Brasil), BBVA (México), Monzo (Reino Unido) | Calificaciones y etiqueta de accesibilidad | La etiqueta es voluntaria y la llena la empresa | Sí | Sí, con curl [V] |
| 11 | D3 y D4 de esta carpeta | Fichas ya leídas de Revolut, N26, Nu, Mercado Pago, Rappi, Ualá, Nequi | Heredan sus límites | Sí (fichas) | Sí |
| 12 | Wikipedia (Cash App) | Enciclopedia | Puede quedar atrás | No | Sí [V secundaria] |
| 13 | Caso de Figma sobre NuDS | Figma cuenta un caso de cliente | Figma vende su producto | No | No [R] |
| 14 | Blog de Nubank y comunidad Nubank (Nu Sans, modo oscuro) | Nubank | Propio, marketing | Sí | No, bloqueado [R] |
| 15 | B9, Portal Publicitário, Alta Renda Blog (Nu Sans) | Prensa brasileña | Repiten la nota de prensa | No | No [R] |
| 16 | Medium de Blackletra (Nu Sans) | La fundidora que hizo la letra | Promueve su trabajo | Casi | No, bloqueado [R] |
| 17 | Revisión de colores de NuDS (zezorzan.com) | Portafolio de un diseñador | Promueve su trabajo | No | No [R] |
| 18 | `monzo.com/tone-of-voice` | Guía de tono de Monzo | Propia | Sí | No, bloqueado [R] |
| 19 | Copystyleguide, Fountn, Slab, nickparker.co.uk, uxinthebath, hilo de @MakingMonzo | Terceros que resumen la guía de Monzo | Algunos venden plantillas | No | No [R] |
| 20 | `design.cash.app`, BUCK, Behance, Standards | Sistema de Cash App y su estudio | El estudio promueve su trabajo | Sí (Cash App) / No | No [R] |
| 21 | shadcn.io, oh-my-design.kr, explainx, designbycurio | Sitios que reconstruyen «sistemas de diseño» de marcas, a veces con IA | **No oficiales; pueden inventar.** Peso mínimo | No | No [R débil] |
| 22 | Newsroom de Robinhood, COLLINS, Porto Rocha, The Brand Identity | Cambio de marca 2024 | Estudios que se promueven | Sí (newsroom) / No | No [R] |
| 23 | Creative Bloq, Fintech Marketing Hub, Logos-World (Chime) | Prensa de diseño | Repiten la nota | No | No [R] |
| 24 | Medium de N26 y blog de N26 | N26 | Propio | Casi | No, bloqueado [R] |
| 25 | Blog de ingeniería de Rappi | Rappi | Propio | Sí | No, bloqueado [R] |
| 26 | Behance del equipo de Ualá; iProUP | Ualá y prensa argentina | Propio / prensa | Sí / No | No [R] |
| 27 | Vasava y Brandemia (Nequi) | Estudio que hizo la marca y prensa | El estudio se promueve | Casi | No [R] |
| 28 | bbva.com y Finextra (BBVA Experience) | BBVA y prensa financiera | Propio / prensa | Sí / No | No [R] |
| 29 | santander.com, tuit de @bancosantander, Innovaspain (Flame) | Santander y prensa | Propio / prensa | Sí / No | No [R] |
| 30 | Repositorio de un tercero sobre Itaú | Persona ajena a Itaú | No oficial | No | No; descartado |

## Hosts bloqueados

- **Sitios de marca:** `monzo.com`, `community.monzo.com`, `design.cash.app`, `nubank.com.br`, `blog.nubank.com.br`, `building.nu.com`, `building.nubank.com`, `comunidade.nubank.com.br`, `n26.com`, `www.bbva.com`, `www.bbva.es`, `design.bbvaexperience.com`, `www.santander.com`, `flame.santander.com`, `www.ua.la`, `newsroom.aboutrobinhood.com`, `engineering.rappi.com`, `wise.design`, `andes-ui.mercadolibre.com`, `artifacts.mercadolibre.com` (403), `bancolombia.github.io`.
- **Diseño y prensa:** `medium.com`, `www.figma.com`, `www.awwwards.com`, `buck.co`, `standards.site`, `designsystems.surf`, `www.designsystemcookbooks.com`, `fountn.design`, `www.copystyleguide.com`, `slab.com`, `nickparker.co.uk`, `threadreaderapp.com`, `www.uxinthebath.com`, `adactio.com`, `www.b9.com.br`, `portalpublicitario.com.br`, `altarendablog.com.br`, `estudioarnold.cc`, `zezorzan.com`, `polar.ltda`, `www.creativebloq.com`, `the-brandidentity.com`, `www.portorocha.com`, `www.rebrand.gallery`, `www.fintechmarketinghub.com`, `finance.yahoo.com`, `www.vasava.es`, `brandemia.org`, `www.finextra.com`, `www.innovaspain.com`, `designsystemsbrasileiros.com`, `remenezes.com.br`, `www.iproup.com`, `mvnrepository.com`.
- **Código:** `github.com` (403), `api.github.com` (403), `www.npmjs.com` (403), `data.jsdelivr.com` (no devolvió datos).
- **Respondieron:** `registry.npmjs.org`, `cdn.jsdelivr.net`, `raw.githubusercontent.com`, `cocoapods.org`, `apps.apple.com`, `en.wikipedia.org`.
- No pude ver el estado del proxy: el permiso fue denegado. No lo intenté por otra vía.

## Lo que no sé

- **Cómo se ven hoy estas apps en el teléfono.** No vi ni una captura. Todo es código, fichas y resúmenes.
- Si los números de Revolut (febrero 2025) y de Andes (versiones viejas) siguen iguales. Andes va por la 3.169; leí la 3.24.
- Si las apps nativas (iPhone, Android) usan los mismos tamaños que los kits web de Wise y Revolut. Los kits son para web [V]; las apps pueden variar [NV].
- Las reglas de tono de Wise, Cash App, BBVA y Nubank: existen según los resúmenes, pero no las leí.
- Si el sistema de Cash App se llama «Arcade». No lo encontré.
- Cuánto miden los botones y el contraste dentro de las apps de Nubank, Monzo, N26, Chime, Rappi, Ualá y Nequi.
- Si las etiquetas de accesibilidad vacías significan que la app es mala o solo que no llenaron el formulario.
- **Homecoming no está comprobado en iPhone** para nada de esto: los contrastes son cálculos sobre los tokens y los tamaños salen del CSS, no de la pantalla.

## Cómo llegué aquí

- **Supuestos:** que el código que una empresa publica en npm o CocoaPods refleja cómo diseña. Es más confiable que su marketing, pero es la versión web y puede ir atrás de la app. Supuse que la copia de Homecoming (v7.55) tiene los mismos tokens de color que `app/` (v7.51): lo comprobé y son idénticos; los tamaños de letra (14, 17, 22 px) solo están en la v7.55.
- **Lo que pesé más:** el código leído (Wise, Revolut, Andes) y las fichas de la App Store, porque son primarios. Pesé poco los resúmenes y nada los sitios que «reconstruyen» marcas con IA.
- **Dudas:** Wise y Revolut salen con mucho detalle y los demás con poco. No es que sean mejores: su código se puede leer. Robinhood sale bien en accesibilidad solo por lo que declaró en la tienda; no lo probé.
- **Sesgos:** busqué lo que le sirve a Homecoming (contraste, letra grande, montos claros, tono), no lo que cada empresa quiere lograr. Revolut y Wise son bancos de millones de clientes en muchos países: algunas de sus reglas (9 acentos, 13 temas) resuelven problemas que Homecoming no tiene. También pude favorecer a Homecoming al compararlo con kits web y con versiones viejas.
- **Skills:** ninguno aplicaba a un informe en Markdown con ruta fija (el de documentos es para Claude Docs; los de artefactos, para páginas). **No pasó por `revisor-entrega`:** queda para el cierre del workflow (tarea 6).
- No copié código ni imágenes de terceros a Homecoming. Las citas en inglés son textuales y cortas.
