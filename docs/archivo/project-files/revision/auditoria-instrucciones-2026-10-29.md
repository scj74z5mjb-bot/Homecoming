# Auditoría de las instrucciones · 29 oct 2026

Hilo Revisión. Solo leí; no cambié nada. Pedido: la directora, con el «Si» de Wil (16:35:09Z) a su propuesta de las 16:34:23Z.

Leí:
- las instrucciones del project (copia de la directora, `revision/insumos/instrucciones-project-2026-10-29.md`, 14,759 bytes; las preferencias de Wil quedan fuera);
- `CLAUDE.md`, `.claude/agents`, `.claude/skills`, `.claude/settings.json` y los hooks de las tres ramas:
  - App, `claude/dreamy-faraday-wt46rh` @ 38bb6ea2;
  - Diseño, `claude/investigacion-finerd` @ b363b996;
  - Tablero, `claude/tablero` @ 56056e5c;
- el registro de errores de `docs/ESTADO.md` §7b (App), que es la evidencia de «atrapó una falla real».

Clases: **(a)** atrapó o evita una falla real (cito la fila); **(b)** es para modelos viejos, ya no aplica o duplica otra regla; **(c)** no se sabe.

## 1. Tres hechos que cambian el cuadro

**1. En un hilo no corre nada de `.claude/`.** Esto vale para los agentes, las skills y los hooks.
- La línea 33 de las instrucciones decía «no comprobado en un hilo del project». Ya está comprobado.
- El hilo de App arrancó a las 09:36:14Z del 29 oct. Su evento `init` lista los agentes disponibles. Ahí no están `revisor-entrega` ni `revisor-iphone`, ni ninguna skill del repo (no hay `tdd`, `grill-me` ni nada parecido).
- Este hilo arrancó en `main` (3ab95358, 28 set), y ahí no existe la carpeta `.claude/`.
- Que los hooks tampoco corren es **inferido**, por la misma causa: sin `.claude/settings.json` al arrancar, no hay hooks. En los últimos 100 eventos de sistema del hilo de App no aparece ningún evento de hook.
- Consecuencia: los dos «candados» (`no-main.sh` y `enlace-de-wilmer.sh`), la memoria por hook, el latido y los avisos **no corren en ningún hilo**. ESTADO §7b, línea final, dice que son «candados (no dependen de Claude)». En el project, sí dependen de Claude.

**2. `main` no tiene protección en GitHub.**
- `list_branches` devuelve `"protected": false` para `main` (29 oct, ~16:40Z).
- En un hilo, lo único que cuida `main` es texto.
- Un candado real sería una regla de protección de rama en GitHub, para que nadie haga push a `main` directo. La pone Wil en GitHub, en Settings → Branches. Con eso, la regla de texto sobra como candado y queda como recordatorio.

**3. Dos reglas del texto chocan con lo que se hace.**
- La línea 70 dice «Fable solo como asesor… solo con su sí». Las líneas 77–78 dicen que el revisor es `general-purpose` con el grande, y que `revisor-entrega.md` lleva `model: opus`.
- La práctica es otra. La memoria del project dice: «REGLA 12: revisor-entrega con model "fable" y esfuerzo high escrito».
- §7b registra cuatro fallas que encontró el «revisor fable»: 21 oct, 27 oct y dos el 28 oct.
- Además, la regla 12 de `CLAUDE.md` pide «otro modelo» como revisor, y un revisor Opus de un autor Opus no es otro modelo. Por eso la práctica se movió a Fable.
- Hay que elegir una de las dos y escribir solo esa (sección 5).

## 2. Instrucciones del project, regla por regla

| Líneas | Regla | Clase | Evidencia | Propuesta |
|---|---|---|---|---|
| 4 | Qué es | se queda | contexto que un hilo nuevo no tiene | queda |
| 5 | Meta blanda 31 oct | (b) | fecha que ya no sirve; la meta vive en el mapa y en PENDIENTES | sale la fecha, queda el destino |
| 8–13 | Quién hace qué, ramas | (a) | 12 oct, «dos esfuerzos en lo mismo» (línea 14) | queda, más corta |
| 14 | Proponer el hilo y esperar el sí | (a) | 12 oct; regla de la memoria | queda; sale la razón del 13 oct (límite semanal) |
| 15–16 | «Move to project» y chats viejos | (b) | `docs/tablero/chats.md` (Tablero): «Jubilado el 20 oct 2026» | sale. **Si falla:** llega un «Move to project» y nadie sabe qué hacer. Se devuelve |
| 18–22 | Lista única | protegida | Wil 29 oct 15:35Z; `tools/pendientes-check.sh` existe en Tablero | queda igual |
| 24–30 | Salvaguardas 1–6 | protegidas | Wil 29 oct 15:44:55Z | quedan igual. La 6 se parece a «Fuentes únicas», pero no la duplica: una es de la directora y la otra de los archivos |
| 33 | `main` viejo, sin `.claude/` | (a) | medido hoy (sección 1) | queda, con «comprobado» y sin «no comprobado» |
| 34–36 | Pasos 1–3 del arranque | (a) | sin el paso 1, el hilo lee el `CLAUDE.md` del 27 set (v7.16) | quedan. Del paso 3 sale `avisos.md` (c: Diseño no lo toca desde el 17 oct; App sí, el 29 oct) |
| 37 | Paso 4: leer skills y decir cuáles | (b) | §7b no tiene ninguna falla que atrapara una skill; las skills no se cargan en un hilo | sale. Cambia una decisión de Wil (1 oct, regla 11): la decide la directora con la delegación de las 16:37Z, o se le pregunta. **Si falla:** una entrega sale peor en algo que una skill cubre (por ejemplo, una página sin `artifact-design`; la herramienta Artifact ya lo pide sola) |
| 38 | Si falta la rama, parar | (a) | evita adivinar | queda |
| 41 | Push y `pull --rebase` | (a) | | queda; sale «esas ramas no traen hooks», porque ninguna los trae en un hilo |
| 42 | Nunca `main`, `--force`, otra área | (a) | 1 oct, `proto/anillo` sin permiso | queda, y se dice que ningún hook lo cuida |
| 43 | No abrir PRs; PR #1 | (a) | PR #1 | queda |
| 44 | Un commit por cambio; sin nombres de modelo | (a) | 2 oct, 9187c9f; 15 oct, W53 | queda |
| 45 | Commit y push de lo que está a medias | (a) | ESTADO §7: el contenedor se corta solo | queda |
| 48–53 | Fuentes únicas | (a) | copias viejas en otras ramas | quedan, juntas |
| 54 | La memoria del project solo apunta | (a), pero no se cumple | MEMORY.md, el índice de la memoria del project, pesa 14.5 KB y copia decisiones y estado | queda. Aparte de esta auditoría: recortar MEMORY.md, que se carga entero en cada conversación de la directora |
| 55 | Hora CR y UTC | (a) | lección de la memoria | queda |
| 58 | «Sonnet construye» (13 oct) | (b) | la línea 59 dice «manda sobre la línea anterior» | sale; queda solo «el grande y el rápido» en git |
| 59 | Hilos en el grande, lo mecánico al rápido | se queda | Wil 14 y 26 oct | queda, corta |
| 60 | La matemática nueva la construye el grande | (a) | Wil 13 oct: «hemos visto errores de opus» | queda |
| 61–67 | Revisión independiente de la matemática (5 pasos) | (a) | la referencia sacada del spec encontró errores reales: los 5 pagos de `sample()` (26 oct) y las fallas de R3 y R4 del presupuesto (28 oct) | queda en un párrafo. El paso 4 (calculadoras de bancos) es (c): no vi ningún caso cargado |
| 68 | xhigh solo para la matemática y lo sensible | se queda | Wil 13 oct | queda |
| 69 | La directora le pide a Wil subir el esfuerzo en General | (b) | 29 oct 03:39Z: el hilo lo subió con `set_effort_level` a pedido de Wil | se cambia por `set_effort_level` |
| 70 | Fable solo como asesor | **choca** con la práctica | sección 1, hecho 3 | DECIDIR |
| 71–72 | D012: nada de esfuerzo ni modelo en `settings.json` | (b) histórico | ya se hizo el 13 oct | queda una línea con la regla, sin la historia |
| 75–76 | Revisión independiente; primero una prueba que pueda fallar | (a) | §7b: 2 oct (`echo 1>a`), 3 oct (v7.55, 8 errores) y otros | queda |
| 77 | El revisor como `general-purpose` con el texto del agente | (a) | medido hoy: el tipo de agente no existe en un hilo | queda |
| 78 | `revisor-entrega.md` lleva `model: opus` | **choca** | la práctica es Fable | depende de la decisión |
| 79 | El esfuerzo del revisor, escrito en la llamada | (c) | la razón («sin esfuerzo, el grande corre en medium») no está comprobada aquí; la regla es barata | queda, sin la razón |
| 80–81 | id `tool_use` y el control de la directora con `list_events` | (c) | la memoria tiene la lección «Control del revisor: tool_use id, hora, model, effort», pero no cita qué atrapó | queda. Sale «se propone un hook», porque un hook no corre en un hilo |
| 82 | Una prueba tiene que poder fallar | (b) duplica la 76 | | sale |
| 85, 89 | Voseo; «Cómo llegué aquí» | (b) en parte | las preferencias de Wil ya piden el idioma y «How I got here» corto | queda solo el voseo |
| 86–88 | 4 preguntas por tanda; prompts en el chat; capturas cuadro por cuadro | (a) | memoria: «una pregunta escrita como texto… se pierde» (28 oct) | quedan; se agrega «en tarjeta» |
| 90 | Kanban | (c) | Tablero copió el kanban el 29 oct, pero las decisiones de hoy salen por tarjetas del chat | sale. **Si falla:** un hilo no encuentra dónde contesta Wil. Se devuelve |
| 92–95 | «Esta semana: conviven…» (13–20 oct) y el latido | (b) | vencido; el latido es un hook y no corre en un hilo | sale. **Si falla:** un hilo obedece un aviso de «abrí un chat nuevo». Se devuelve la frase |
| 98 | Prohibido: WEBP, `.xlsx`, datos privados | (a) | 5 oct: se imprimieron 30 caracteres de la línea del arte | queda |

**Cuánto se va:** de 14,443 a 7,773 bytes, sin contar las preferencias. Se va el **46 %** (de 2,459 a 1,310 palabras). El texto recortado está en `auditoria-instrucciones-recortadas-2026-10-29.md`, al lado de este informe.

## 3. `CLAUDE.md` de las áreas (lo que cada hilo lee entero en el paso 2)

App pesa 27,998 bytes. Diseño y Tablero tienen el mismo archivo (md5 eb3a90ce), de 24,365 bytes. Diseño y Tablero son la misma base sin las pruebas nuevas de App.

| Sección (App) | Bytes | Clase | Evidencia | Propuesta |
|---|---|---|---|---|
| «Memoria entre sesiones» por hook | 885 | (b) | el hook no corre en un hilo; el paso 2 del project ya lo dice | sale; queda un renglón que apunta |
| Qué es | 378 | se queda | | queda |
| Con quién trabajás | 553 | (b) duplica | las instrucciones del project y las preferencias de Wil | sale |
| Estructura | 695 | se queda | | queda |
| Regla 1, spec antes que código | | (a) | 3 oct; 17 oct; 20 oct | queda; se agrega «detrás de un interruptor» (28 oct, v7.70.3) |
| Regla 2, un commit por cambio | | (a) | 2 oct; 21 oct; 28 oct | queda; se agrega `proto/vNNN-wip` (21 y 28 oct) |
| Regla 3, caché | | (a), un hecho del sistema | `v760test` s-01 lo vigila | queda |
| Regla 4, ediciones exactas | | (b) | la herramienta Edit ya falla si el texto aparece dos veces | sale. **Si falla:** un cambio cae en el lugar equivocado; las pruebas lo ven |
| Regla 5, sin lookbehind | | (a), un hecho de Safari | | queda. Mejor aún: un `grep '(?<'` en una prueba |
| Regla 6, `esc()` | | (a) | cri-03, v7.44–v7.46 | queda |
| Regla 7, I18N | | (a) | | queda |
| Reglas 8–10, arte, Chiquita, matemática | | (a) | 8 rondas; 26 oct carreta; 12 oct `mathcheck` | quedan; a la 8 se agrega «arte solo con el sí de Wil» y «grep de la clave WEBP» (26 oct) |
| Regla 11, skills | 412 | (b) | igual que el paso 4 | sale (misma decisión) |
| Regla 12, revisión | 990 | (a) | §7b, muchas filas | queda corta; el detalle vive en las instrucciones del project |
| Diseño (paletas y medidas) | 857 | (a) | decisiones de Wil | queda; se agrega 440 px (salvaguarda 4) |
| Lista de pruebas, 40 renglones | 7,846 | (b), y además hizo daño | 27 oct: `listatest` en rojo desde la v7.66.2 porque «se corrió una lista armada a mano»; 28 oct: la misma falla con 14 pruebas | se cambia por «todos los `*test.py` y `*check.py`» y el `comm -23` del 28 oct |
| Notas de pruebas (Chromium, dos letras, JSON) | 1,221 | (a) | 12 oct, dos letras | quedan cortas |
| «Estado (2026-10-01, v7.51)» | 7,278 | (b) | lo de hoy es la v7.80.1; está en MEMORIA-CORTA y en el spec | sale |
| Pendientes del 1 oct | 5,460 | (c) | varios ya se hicieron; otros siguen (tasa BCCR en enero 2027, contraste del rojo de noche) | **no se borra sin pasar antes por `PENDIENTES.md`** (salvaguarda 1). Tablero revisa renglón por renglón; después sale |

**Cuánto se va:** de 27,998 a 4,293 bytes, el **85 %**. Lo nuevo que agregué (interruptor, rama WIP, sí al arte, grep de la clave, 440 px, el `comm -23`) no lo inventé: son reglas que hoy viven solo en la tabla §7b y que cada una atrapó una falla real.
- La propuesta: `auditoria-claude-app-recortado-2026-10-29.md`.
- La aplica App en su rama, después del sí. Diseño y Tablero pueden usar la misma base sin la sección de pruebas.

## 4. Agentes, skills y hooks

| Pieza | Corre en un hilo | Clase | Propuesta |
|---|---|---|---|
| `revisor-entrega.md` | no como agente; se pega su texto | (a) | queda. Su `model: opus` choca con la práctica (hecho 3) |
| `revisor-iphone.md` | no como agente | (c) | queda; §7b, 13 oct: atrapó el «−» montado |
| 27 skills de Matt Pocock (Diseño y Tablero; App solo trae `handoff`) | no | (b) | los archivos pueden quedar; sale la obligación de leerlas |
| `LEEME.md` de las skills: «Siguen cargándose solos: `tdd`, `pr`…» | | (b), dice algo falso en un hilo | se corrige o sale |
| `no-main.sh` | no | era (a): 1 oct | lo reemplaza la protección de `main` en GitHub (hecho 2) |
| `enlace-de-wilmer.sh` | no | era (a): 2 oct, v4 y v5 | (c): no sé si los enlaces de esa lista se siguen usando. Si sí, la regla de texto «enlace de prueba aparte» es lo único que queda |
| `cargar-memoria.sh`, `avisos.sh`, `latido-tokens.sh`, `respaldo-antes-de-compactar.sh` | no | (b) en el project | pueden quedar para sesiones de Claude Code fuera del project; ninguna regla del project debería depender de ellos |

## 5. Esfuerzo medium y subagentes

No medí el gasto por hilo ni por subagente. Lo que sigue es una propuesta, con cómo veríamos si sale mal.

**Esfuerzo**
- Hoy todo corre en high (configuración del project, General), y Revisión en xhigh.
- El ajuste de General vale para todos los hilos. Un hilo cambia el suyo solo con `set_effort_level`, cuando Wil lo pide con sus palabras.
- Propuesta en dos pasos.
- **Paso 1, prueba de una semana: Tablero y la directora en medium.**
  - Es trabajo de lista, avisos, handoffs y pasar mensajes, y lo vigila `pendientes-check.sh`, que es una prueba que falla.
  - **Si falla:** el script falla, o la directora dice «hecho» sin evidencia (salvaguarda 6). Ahí se vuelve a high.
- **Paso 2, solo si el paso 1 sale bien: los subagentes mecánicos en medium.**
  - Son la galería de fotos, correr la suite y las conversiones.
  - **Si falla:** la galería trae fotos de más o de menos contra la lista sacada del código (salvaguarda 3).
- **No bajan:**
  - App cuando construye. §7b registra errores de constructores con la suite verde: 3 oct, v7.55, 8 errores.
  - El revisor de entregas.
  - La revisión de la matemática, que sigue en xhigh.
- **Cómo se mide:** el % semanal de Settings → Usage antes y después, con trabajo parecido, y cuántos hallazgos trae el revisor por versión. Si los hallazgos suben, el ahorro no vale.

**Subagentes**
- **Revisor de entregas: se queda antes de `beta-prueba` y antes de todo lo que Wil decide.**
  - §7b muestra que atrapa: 21 oct, 27 oct y dos veces el 28 oct.
  - La tarjeta del 28 oct que salió sin revisor tenía un hueco.
- **Sale el revisor en lo interno** (handoffs, memoria corta, avisos, filas de PENDIENTES), donde ya hay una prueba que falla (`pendientes-check.sh`). Inferido: probablemente ya se hace así.
- **Constructor del rápido para cambios chicos: sale.** El hilo los hace él mismo. Queda para tandas largas y mecánicas. No tengo una falla registrada que lo justifique ni una que lo culpe: es (c).
- **Fable.** Cuesta unas 2.5 veces lo que el grande, según la línea 70.
  - Mi recomendación: Fable como revisor **solo antes de subir a `beta-prueba`**, porque ahí están sus hallazgos registrados.
  - Para el resto, un revisor del grande en un contexto nuevo, con el texto de `revisor-entrega.md`.
  - Que el texto diga exactamente eso, y que `revisor-entrega.md` deje de decir solo `opus`.
  - Esto cambia la línea 70, que es palabra de Wil. Lo decide la directora con la delegación de las 16:37Z, o se le pregunta.
- **Revisión (este hilo)** queda para la matemática y lo sensible. Es lo que el artículo llama «una sesión nueva con el spec».

## 6. Lo que no pude comprobar

- Que los hooks no corren en un hilo es inferido (sección 1). Lo de los agentes y las skills sí lo medí.
- El gasto real de cada subagente y de cada esfuerzo.
- Si el kanban y los enlaces de `enlaces-de-wilmer.txt` se siguen usando.
- La cifra del artículo («más del 80 %») es del autor. No la comprobé y no la uso como prueba de nada.
- Si `/doctor prompt-audit` existe en un hilo. No lo usé.

## Cómo llegué aquí

- Supuse que una regla «atrapó una falla real» solo si §7b o la memoria citan la fecha. Eso castiga a las reglas que evitan fallas antes de que pasen. Por eso las reglas baratas que no tienen fila quedaron como (c) y se quedan.
- Pesé más lo medido hoy (el `init` del hilo de App y `main` sin protección) que lo que dicen los archivos sobre sí mismos.
- Dudas:
  - el corte del 85 % de `CLAUDE.md` depende de que `PENDIENTES.md` reciba los pendientes viejos antes;
  - Fable contra el grande es una decisión de costo que no puedo medir desde aquí.
- Sesgo posible: el texto de Wil empuja a cortar, y yo audito reglas que me piden trabajo a mí también. Para frenarlo, dejé las salvaguardas y la lista única intactas, y a cada corte dudoso le puse cómo se vería si falla.

**Fuentes**
- Instrucciones del project (copia de la directora): fuente primaria, pero es una copia; no la comparé con la configuración real.
- Archivos de git de las tres ramas: primaria.
- `docs/ESTADO.md` §7b: escrita por los mismos hilos. Puede faltar algo, porque solo registra lo que alguien anotó.
- Evento `init` del hilo de App (`list_events`, 29 oct 09:36Z): primaria.
- `list_branches` de GitHub: primaria.
- Las imágenes del artículo que pegó Wil: el autor no está confirmado (la directora tampoco lo pudo confirmar), y sus cifras no están comprobadas.
