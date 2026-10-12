# Memoria corta de Homecoming (la carga el hook en cada sesión; tope del hook: 10,000 caracteres)

**Antes de hacer nada: leé enteros, con Read, `docs/ESTADO.md` y `docs/DECISIONES.md`.** La bitácora (`docs/BITACORA.md`) solo cuando haga falta historia. El resumen de un compactado no reemplaza esos archivos. Esta hoja se actualiza en cada hito (la coordinación la mantiene corta).

## Dos chats, dos ramas, trabajos separados (Wilmer, 10 oct)
- **App** (código, spec, versiones): chat de la rama `claude/dreamy-faraday-wt46rh`. La app más nueva es `origin/proto/v760` (v7.60).
- **Diseño e investigación** (maquetas, páginas de decisión): chat de la rama `claude/investigacion-finerd`.
- Ninguno escribe en la rama del otro. Cada uno lee la memoria del otro (`git show origin/<rama>:docs/ESTADO.md`). Cuando un chat se pone muy largo, se cierra (ESTADO, bitácora y libro al día, commit, push) y se abre uno nuevo en un punto natural.

## Dónde estamos (10 oct)
- **Libro de decisiones** `docs/DECISIONES.md`: fuente única de lo que espera a Wilmer. Se actualiza en el mismo turno en que él contesta, con sus palabras. Los códigos no se renumeran.
- **Maqueta O** (Tu plata y Progreso) versión 2: https://claude.ai/artifact/7XPmSz1Tq3Vy8ocBWuza6k. Respuestas (LENGUAJE 33): O1a y O5a ya están en la maqueta; O3c, O4c y O6c por aplicar el lunes.
- **«Por semana»:** eligió S1b (por día, gratis) y S2a (PRO con lo gastado) (LENGUAJE 34). S1b choca con 6e9 B y con el recibo (₡1,376): spec primero. «Redondeado» en vez de «hacia abajo a la centena». S2a con cajitas, en la maqueta del PRO.
- **Página de pendientes** con cajas de texto y barra «Copiar»: https://claude.ai/artifact/1RhHXg8HNn2xSGNs8Tb6AW. **No volver a publicarla sin avisarle y esperar su «dale».** Las contestadas no se borran: quedan plegadas.
- **W23** (raya bajo el monto del recorrido): parche y prueba en `docs/investigacion/2026-10-10/w23-raya-recorrido/`; en la v7.60 la raya solo sale con una forma guardada vieja. Wilmer (10 oct): «maqueta, la raya se va con la etiqueta»: queda «Esto pagás al mes» sin raya. El parche se le pasa al otro chat; en la maqueta O, el lunes, poner esa etiqueta.
- **La memoria no se cargaba** (hasta el 10 oct): el hook imprimía 270 KB y el sistema solo pasa 2,000 caracteres de vista previa si se pasa de 10,000. Arreglado con esta hoja.

## Lo último (11 oct, cierre del chat viejo)
- Latido de tokens (`.claude/hooks/latido-tokens.sh`, 24 pruebas): avisa en amarillo y rojo; en el celular Wilmer no ve el aviso del sistema, así que el chat se lo dice en una línea. En rojo, «Pase automático» de `docs/ARRANQUE-CHAT-NUEVO.md`.
- Prompt Fixer: Wilmer quiere usarlo («Sí súmalo, el plugin»), pero **no está instalado**: el botón de instalar no le salió en el celular. Instalarlo desde claude.ai en una computadora.
- Instrucciones personales nuevas de Wilmer (llevar la contraria con la opción de más confianza, «How I got here» corto, sin la línea de Sonnet): se las di para pegar en claude.ai; la prueba con Sonnet pasó con el texto nuevo y falló con el viejo.
- Compu: Mac (Xcode), Mac mini o MacBook Air, 16 GB o más; GitHub Pro no urge (W54).
- El chat viejo (`session_019RneYDSAYs98XyRqCZuzyd`) quedó cerrado el 11 oct; lo que sigue va en este chat de diseño.

## Programado
- **Lunes 12 oct, 7:30 a. m. Costa Rica (media hora después del reinicio del límite):** el recordatorio `trig_01ETzjbMqttFRPWjSTF9LUAr` le escribe al **chat nuevo de diseño ya abierto** (`session_01Ji4mBPuEw9zsZC5VddVTLb`, «Homecoming · diseño · desde el lunes 12 oct», el más grande como modelo, rama `claude/investigacion-finerd`); su encargo es `docs/investigacion/2026-10-12/arranque-lunes.md`. Wilmer revisa antes que el esfuerzo de ese chat esté en xhigh. Este chat viejo ya no hace nada el lunes.
- **Además el lunes (respuestas del 10 oct, `docs/mensajes-wilmer/2026-10-10-respuestas-pendientes.md`):** el resultado del día va en un resumen gráfico con caja para comentar cada cambio (W37); el más grande decide con la coordinación si se borra `docs/respaldo-auto/8abb48eb/` (W52); proponer en el spec el tipo de cambio diario del BCCR (X1; ojo: la app no tiene servidor propio salvo la función del respaldo); prompts de la casa con vecinos, calle, acera y cables, de lado y de frente (T1); mandarle al otro chat el parche W23, el hook de memoria y el espacio de más en «36 %» (N58-5).

## Reglas que más se olvidan
- Usar siempre las guías de Anthropic para gastar menos tokens y escribir mejores encargos (Wilmer, 10 oct).
- **Prompt Fixer** (plugin de la comunidad, Wilmer 11 oct: «Sí súmalo, el plugin»): antes de una tarea grande, usarlo para aclarar el pedido con pocas preguntas. Solo si está instalado (revisar con ListPlugins); para lo chico no se usa (gasta una vuelta más).
- No ser complaciente: si algo rompe la matemática o lo decidido, decirlo antes, con el número. Llevar la contraria eligiendo la opción con más confianza, exponerla y discutirla.
- **Handoff (12 oct, Wilmer: «usemos lo que handoff da para tapar nuestras falencias»):** el pase escribe `docs/handoff/AAAA-MM-DD-tema.md` (skill de Matt Pocock en `.claude/skills/handoff/`, se lee con Read) con foco, en curso, descartado, espera a Wilmer y una **auditoría de sus decisiones contra el libro**. Sin probar en vivo.
- **Chats nuevos (Wilmer, 12 oct):** «que los próximos chat sean con opus» y, sobre el esfuerzo, «dale con xhigh todo bien, vos sabes mas que yo». Desde el 12 oct `.claude/settings.json` fija `model`, `effortLevel: xhigh` y la variable `CLAUDE_CODE_EFFORT_LEVEL=xhigh` para todo chat de esta rama (con solo `effortLevel` la prueba salió en medium: la nube lo pisa) («quiero que esté automatico, solo si digo que quiero un cambio»). No se cambia sin que Wilmer lo pida.
- **Pase automático:** con más de 500 mil tokens, el hook `Stop` del latido frena una vez el cierre de la respuesta y manda abrir el chat nuevo (`create_session`, sin `model`) y marcarlo con el comando que trae el aviso; pasos en `docs/ARRANQUE-CHAT-NUEVO.md` (Wilmer, 11 y 12 oct). Probado en vivo el 12 oct con un chat de prueba: funciona.
- «Cómo llegué aquí» corto; sesgos o conflictos solo si son pesados; en logística, una línea o nada (Wilmer, 10 oct).
- Modelos (Wilmer, 10 oct, W53): «el director y organizador - fable / el que construye lo pesado y complejo - opus / y para programatico, repetitivo y código que luego opus va a revisar - sonnet». Haiku fuera. Esfuerzo xhigh si hay saldo. Según Anthropic (`docs/investigacion/2026-10-10/orquestacion-anthropic.md`): el director es el modelo del chat; el revisor arranca sin contexto y marca solo lo que rompe la corrección o lo pedido; un arreglo chico lo hace un solo agente.
- **Prompts siempre en el chat, listos para copiar** (Wilmer: «dame los prompts siempre para copiar, soy vago y no voy al md si uso el gui»). Nunca solo la ruta del archivo.
- **Resultados en resumen gráfico con espacio para comentar cada cambio** (W37: «dámelo en un resumen gráfico como este que tenga espacio para poder comentar los cambios»).
- Regla 12: revisión independiente antes de entregar; prueba de humo que abra todas las pantallas; lo que reporta Wilmer se vuelve medida.
- Fechas con el día de la semana sacado de `TZ=America/Costa_Rica date`.
- La línea `const WEBP=` nunca se imprime. Ningún `.xlsx`. Sin nombres de modelos en archivos del repo. Push solo a la rama propia, nunca `main`.
