# Punto 4 · Revisión escéptica de «Contanos, y la guía y la encuesta al día»

Fecha: 2026-10-06. Revisé `p4-contanos.md` contra el código de v7.56 (`.claude/worktrees/l-cambiar/app/`: `index.html`, `sw.js`, `guia.html`, `encuesta.html`), el spec 6l (A, F2, T) de `docs/HOMECOMING-v7-SPEC.md` y `PLAN-PRUEBAS-BETA.md`. No toqué el informe original ni el repo.

## Veredicto en corto

El informe aguanta en lo grueso. Casi todo lo que dice del código es cierto. La recomendación (A, WhatsApp, una fila en Ajustes, solo en la beta) es razonable. Pero tiene **un error de hecho**, **una promesa falsa en un texto visible**, **un riesgo de iPhone más grande del que dice**, y dos fuentes de Netlify que no se pudieron abrir (tampoco desde aquí). Hay que arreglarlo antes de llevárselo a Wilmer.

---

## 1. Refutado o mal dicho

**R1 · E9: «la más cara» no sale «en un solo lugar».** Falso. En v7.56 sale en unas 24 claves del diccionario: el paso 4 (`wz4_why_snow`, `wz4_why_snow_costs`, `wz4_why_snow_cuo`, `wz4_why_gen_aval`, `wz4_door_gen_aval`, `wz4_why_then_snow`…), la comparación (`cmp_first`, `cmp_aval_saves`, `cmp_equal`, `cmp_equal_cuo`…), Tu plan (`plan_aval`: «Primero {name}, la más cara…»), los ejemplos (`demo_base_b`) y la regla (`why_rule`, `why_rule_nosal`). T1 A quita `why_rule` y `why_rule_nosal`; el resto queda. Comprobado con `grep -o '[a-z0-9_]*:"[^"]*la más cara[^"]*"'`. La conclusión (mantener la pregunta 8) sigue en pie; la nota «sale en un solo lugar» se borra. Ojo: que la palabra salga en muchos lugares hace la pregunta 8 **más** importante, no menos.

**R2 · `fb_auto` promete algo que la línea no cumple.** El texto dice «para saber **en qué pantalla lo viste**». Pero «Contanos» está en Ajustes: la línea solo puede decir la pestaña desde donde se abrió Ajustes (`tab`), no la hoja, el paso de Armá tu plan, la bienvenida ni el recorrido donde la persona se trabó. Lo que más falló con la tester (idioma, recorrido, primer uso) pasa **antes** de que haya pestaña. Eso rompe la regla de honestidad del producto y además le da a Wilmer un dato engañoso en P13 («en qué pantallas»). Arreglo: o cambiar el texto («…para saber desde qué pestaña escribís» / «…so we know which tab you wrote from»), o que la línea no diga pantalla y la persona la cuente con sus palabras. Agregar en la pregunta de la hoja: «¿En qué pantalla fue?» (ES/EN).

**R3 · E1: `encuesta.html?v=7.57` no tiene por dónde llegar.** El informe mismo dice que la app no enlaza la encuesta (cierto: 0 apariciones de `encuesta.html` y de `guia.html` en `index.html`) y vota contra poner una puerta a la encuesta en «Contanos». Entonces nadie abre la encuesta con `?v=`: siempre diría «beta». Opciones honestas: (a) que el enlace que Wilmer manda por WhatsApp lleve el `?v=`; o (b) que la encuesta lea la versión del caché del service worker (`caches.keys()` en el mismo origen; daría `homecoming-v7.57`). (b) no está probado.

**R4 · «Es lo mismo que ya hace la encuesta» (sección 0, punto 1).** Medio cierto. La encuesta usa `wa.me` (comprobado), pero se abre en Safari, desde la guía. «Contanos» se abriría desde la app **instalada**, que es otro caso en iPhone. El precedente no sirve de prueba.

**R5 · G6: «Con una sola deuda, este paso no sale».** Incompleto. El código (`wizChoice`, línea 2151) salta el paso 4 cuando hay menos de **dos deudas con interés y con saldo**: las compras a cuotas no cuentan. Con una tarjeta y dos compras a cuotas, tampoco sale. La guía debería decir «Si tenés una sola deuda con intereses, este paso no sale».

**R6 · Fecha del cambio de Netlify Forms.** El informe dice que los envíos son gratis y sin límite «en los planes con créditos (desde setiembre de 2025)». Un buscador me da el mismo «free and unlimited» para planes con créditos, pero una fuente secundaria (netli.fyi, 2026) habla de **abril de 2026** para lo de los formularios. No pude abrir la página de Netlify. La fecha queda **no comprobada**; lo que importa (gratis en planes con créditos; en el plan viejo, con límite) coincide en las dos.

## 2. Comprobado (el informe tiene razón)

- 0 apariciones de «mínimos y cuotas» y «Total al mes» en v7.56. «Tus pagos» (5), «Lo de más» (5), «Al mes, en total» (2), «Tu mes» (6) sí están.
- `mn_order_eb` («Cuando te pagan, en este orden») está en el diccionario y no se usa en el código (0 llamadas). `mn_o_hint` sí se usa.
- `sw.js` línea 10: `if(r.method!=='GET'||…)return`. Un `POST` no pasa por la caché.
- No hay `Content-Security-Policy` en `index.html` ni en `netlify.toml` (no hay `_headers` en `app/`).
- Caché `homecoming-v7.56`; ninguna `APP_V`; la versión no se ve en pantalla (los «7.5x» del archivo están en comentarios).
- `ob_privacy`: «No necesitás cuenta. Tus datos financieros se quedan con vos.» Ajustes: filas de datos, «Tu respaldo», «Más» (`set_more_sub`: «Moneda, ejemplos, archivos y recorrido»); «Descargar respaldo» y «Borrar todo y empezar de cero» van dentro de Más (línea 2563).
- Encuesta: «alpha 6.15», PRO a US$2.99, «las respuestas se mandan solas», «¿Cómo te pagan?» con 4 opciones, casillas «Presupuesto», «¿Te alcanza?» y «Explorar», 14 claves en `LABELS`, «Copiar las respuestas», solo español. Todo cierto.
- Guía: «nadie más los ve», «horas de tu vida», «además de los mínimos», «máximo tres cosas a la vez», «Ajustes → Borrar todo». Cierto. Falta en G7: la guía dice **«Son 4 pasos»** y ya son 5 (o 4 cuando no sale el paso 4). Hay que cambiar ese número también.
- Paso 2 (E10): `wz2_h` = «¿Cuánto más podés pagar cada mes, además de esos {mins}?». Calza.
- Cuenta de la encuesta: 14 − PRO − «¿Cómo te pagan?» + 12 nuevas + E15 (2) + E16 (1) = **27**. Cuadra.
- Sin lookbehind en la propuesta. `encodeURIComponent` para el enlace y `esc()` si se muestra: bien con la regla 6.
- Netlify Forms guarda `ip`, `user_agent`, `referrer` y `created_at` con cada envío: un hilo del foro oficial de Netlify (answers.netlify.com/t/11192) lo confirma por el extracto del buscador. Mejor fuente que el issue de GitHub que cita el informe; cambiarla.

## 3. Riesgos que el informe achica

**K1 · `wa.me` desde la app instalada en iPhone.** El informe lo marca «no comprobado», bien. Pero lo que encontré apunta a que **falla**: en modo instalado, iOS abre los dominios de afuera en un navegador dentro de la app, y ahí `wa.me` suele quedar en la página de WhatsApp en vez de abrir la app (fuentes secundarias, sección 6; no comprobado en iPhone). Por eso el plan B del informe (`whatsapp://send?phone=…&text=…`) debería ser el **primero** a probar, con «Copiar» siempre visible al lado. Y el texto `fb_wa_note` («Se abre WhatsApp con tu mensaje») no se puede publicar hasta probarlo en el iPhone de Wilmer, instalada desde el enlace de beta.

**K2 · Se puede perder lo escrito.** Si iOS cierra la app instalada al saltar a WhatsApp, el texto de la hoja se pierde y la persona no vuelve a escribir. Falta: guardar el borrador mientras escribe (la app ya tiene la idea de «borrador» en otros lados) y borrarlo solo cuando toca «Abrir WhatsApp» o «Copiar».

**K3 · Largo del mensaje.** No dice tope. Un enlace muy largo puede fallar o cortarse (no comprobado el límite de `wa.me`). La app ya tiene topes de texto con sacudida (v7.5x): poner uno (por ejemplo 1.000 caracteres; cifra mía, sin fuente) y probar en iPhone.

**K4 · Simpleza de la hoja.** La hoja A tiene 7 piezas: pregunta, ayuda, cuadro, línea técnica, «Quitar esta línea», dos botones y una nota de 3 frases. Para gente sin educación financiera es mucho. Propongo recortar: `fb_wa_note` a una frase («Lo revisás en WhatsApp y lo mandás vos.» / «You check it in WhatsApp and send it yourself.») y que «con tu número» vaya en la guía y en lo que Wilmer dice en la sesión.

**K5 · Opción B: el aviso dice menos de lo que pasa.** `fb_net_note` dice que Netlify guarda «desde qué conexión». También guarda el navegador y la página, y lo pasa por Akismet. Si se elige B, el texto tiene que decirlo o decir algo general y cierto («Netlify guarda datos técnicos de tu conexión»).

**K6 · «Solo en la beta» por la dirección.** Si Wilmer después usa `beta.sudominio.com` (Branch subdomains, informe del punto 1), `beta--` no calza y la fila desaparece sin aviso. El informe lo dice a medias; yo iría directo a la constante, con una prueba que falle si la fila sale en producción.

## 4. Lo que falta

- **El número de Wilmer en `index.html`.** Hoy ya es público en `encuesta.html`. Ponerlo en la app lo copia a todos los teléfonos con la app guardada. Decirlo en la decisión 2.
- **Datos personales.** Con A, Wilmer recibe nombre, número y lo que la persona escribe (a veces montos). El plan de pruebas ya tiene consentimiento (sección 4) y dónde se borra (sección 11, P11). No revisé si la ley de datos de Costa Rica (Ley 8968) pide algo más para una beta así: **no comprobado**; pregunta para el abogado que ya está en la lista.
- **Paridad ES/EN de la línea técnica.** Bien que vaya al diccionario. Falta decir que la prueba de paridad tiene que cubrir `fb_inst`, `fb_web`, `fb_day`, `fb_night`.
- **Desde dónde se llega.** Si Ajustes no se abre durante Armá tu plan o la bienvenida (no lo comprobé), lo que se traba ahí no llega por «Contanos». La guía (G17) y el cierre (P14) deberían decir: «Si te trabaste, escribile a Wilmer igual».
- **Spec.** El informe dice «6m o 6l U». T7 punto 4 ya lo nombra: va como 6l U (o donde Wilmer diga), antes del código.

## 5. Reglas de CLAUDE.md

- Regla 7: el informe lo vio con la línea técnica. Lo mantengo como duda para Wilmer.
- Regla 8 (arte): nada de esto dibuja.
- Regla 10 (matemática): no toca el motor.
- Regla 12: la prueba de la URL hecha por otro agente está bien. Agregar que tiene que **verse fallar** (con un dato de ejemplo que meta un monto en la línea) antes de darla por buena.

## 6. Fuentes

| Fuente | Quién | Fecha | ¿Primaria? | Lo que pude comprobar |
|---|---|---|---|---|
| [Forms usage and billing](https://docs.netlify.com/manage/forms/usage-and-billing/) | Netlify | sin fecha | Sí | **Bloqueada** aquí también. Solo extracto del buscador: «free and unlimited» en planes con créditos. |
| [Netli.fyi, precios y límites 2026](https://netli.fyi/blog/netlify-pricing-and-limits) | Blog de terceros | 2026 | No | Por el buscador: formularios gratis desde abril de 2026; 300 créditos al mes en el plan Free. Choca con «setiembre de 2025» del informe. Débil. |
| [Foro de Netlify: CSV con ip, user_agent, referrer](https://answers.netlify.com/t/download-csv-forms-without-ip-user-agent-referrer-created-at/11192) | Foro oficial de Netlify | ~2020 | Casi | Por el extracto: Netlify agrega `ip`, `user_agent`, `referrer`, `created_at` a cada envío. Mejor que el issue de GitHub. Bloqueado para abrir. |
| [firt.dev, PWA tips](https://firt.dev/pwa-design-tips/) | M. Firtman | sin fecha clara | Secundaria buena | Por el extracto: iOS abre los enlaces de la app instalada en Safari o en un navegador propio. Bloqueado para abrir. |
| [u2l.ai, enlace de WhatsApp abre en el navegador](https://u2l.ai/blog/whatsapp-link-opens-in-browser) | Empresa que vende enlaces | sin fecha | No | Dice que `wa.me` desde navegadores dentro de apps cae en la página de WhatsApp. Tiene interés comercial. Solo como señal de riesgo. |
| `index.html`, `sw.js`, `guia.html`, `encuesta.html` (v7.56) y spec 6l | Repo | 2026-10 | Sí | Leídos con grep y sed por partes. El número de teléfono no lo copié. |

Ninguna página de Netlify ni de WhatsApp abrió desde este contenedor (403 del proxy). Todo lo de Netlify sigue **no comprobado** contra la fuente.

## Cómo llegué aquí

- **Qué supuse.** Que v7.56 en `l-cambiar` es la base y que la sección T del spec de la rama principal es la vigente (el spec dentro de `l-cambiar` no tiene Q–T).
- **Qué pesé más.** Las afirmaciones que se pueden comprobar con grep. Ahí salió R1. Después, lo que la persona ve escrito (R2, K4, K5): un texto que promete de más es peor que uno que falta.
- **Dónde tengo dudas.** El comportamiento de `wa.me` y `whatsapp://` en la app instalada: solo fuentes secundarias, no comprobado en iPhone. Si Ajustes se abre durante Armá tu plan: no lo medí. El tope de 1.000 caracteres es mío, sin fuente.
- **Sesgos posibles.** Me pidieron refutar, así que busqué fallas y puedo pesar de más las chicas. Soy el mismo tipo de modelo que escribió el informe.
