# Enseñar a ahorrar en el ahorro de emergencia · propuesta

6 nov 2026 (5 nov de noche en CR). Pedido de Wil, 6 nov 05:14:09Z: «estaba pensando que a las personas les debemos de explicar como ahorrar con el apartado de ahorro de emergencia, como se puede hacer esto dentro de nuestro app con toda la información y research que tenemos».

Estado: **propuesta, sin código.** Nada entra al spec ni a la app sin el sí de Wil. Base: proto/v7105 (c56b46c8). Versión 2: corregida con la revisión independiente (11 hallazgos; abajo, sección 7).

## 1. Qué ya tiene la app (leído en proto/v7105)

- Tarjeta «Ahorro de emergencia» en Progreso: monto, meses de lo básico, barra con 1, 2 y 3 meses, «Agregué», «Usé», «Siguiente paso» y «Entradas y salidas».
- Escalones (`savNext`): una semana de lo básico, un mes, dos, tres; después «la siguiente meta son 6».
- Frases sueltas que salen al azar: `tip37`, `tip53`, `tip07`, `tip28`, `tip50`; la bajada `sh_fund_use_sub` «Para eso está.»; el paso 3 de Armá tu plan (`wz3_b`).
- El orden aprobado de Tu plata y del recordatorio del día de pago (`rem_pay_desc`): **primero lo básico y las deudas, después lo que apartás.**

Lo que falta: un solo lugar que lo diga en orden y con los números de la persona.

## 2. Lo que dice la investigación que ya tenemos

Fuente: `docs/investigacion/2026-09-28/2-metodos-de-presupuesto.md` y `verificacion/2-metodos.md` (rama `claude/investigacion-finerd`).

| Paso | Evidencia | Cuidado |
|---|---|---|
| Apartar cuando te pagan | «Pagate primero»: la regla que más gente llama importante y menos cumple (CFPB 2016, grupos focales). Fuerte cuando es automático (Thaler y Benartzi 2004) | La app no aparta sola. Y el orden aprobado pone primero lo básico y las deudas: apartar antes de la cuota puede dejar a alguien en mora |
| Guardarlo aparte | Dos sobres: +72 % de ahorro (Soman y Cheema 2011, 146 jornaleros, India) | Eran sobres de efectivo sellados. Además, un ahorro que no se puede sacar (como la cuenta de SEED) no sirve para emergencias: por eso «que podás sacar el mismo día» |
| Una meta a la vez | Metas en una app suben el ahorro, sobre todo en quien menos ahorraba (Gargano y Rossi 2024) | Solo el resumen; los datos los puso la misma app (posible conflicto de interés) |
| Usarlo no es fallar | La gente pide crédito caro antes de tocar un ahorro con destino (Sussman y O'Brien 2016) | Solo el resumen |
| Sin porcentajes | Con «ahorrá el 10 %», algunos que no llegaban dejaron de ahorrar (CFPB 2016) | Cualitativo; no mide cuántos |
| Costa Rica | 55 % no ahorró en 12 meses (CAF/OCF/SUGEF 2023) | No se volvió a verificar; la OCF es del sector financiero |

Casi todos los estudios son de EE. UU. o India. Ninguno se hizo en Costa Rica.

## 3. Opción A (recomendada): hoja «Cómo ahorrar»

**Dónde:** una fila «Cómo ahorrar ›» al final de la tarjeta del ahorro en Progreso (foto A1).

**Qué abre:** una hoja con cinco pasos en filas, sin cajitas. Arriba el chanchito y «Cualquier monto cuenta.» (ya existe). Abajo el botón «Agregué» (ya existe) para hacerlo ahí mismo (fotos A2 y A3).

| # | Fila (ES) | Línea chica (ES) | A la derecha | EN para ver |
|---|---|---|---|---|
| 1 | Apartalo cuando te pagan | Después de lo básico y tus deudas, antes de gastar en lo demás. | lo que apartás al mes | Set it aside when you get paid · After your essentials and debts, before spending on anything else. |
| 1 sin ahorro al mes | Apartalo cuando te pagan › (abre Ajustes en «Ahorro al mes», como `mv_fund`) | Elegí cuánto, aunque sea poco. | — | Choose how much, even a little. |
| 2 | Guardalo aparte | En otra cuenta que podás sacar el mismo día. | — | Keep it separate · In another account you can withdraw from the same day. |
| 3 | Anotalo aquí | Tocá «Agregué» y la barra sube. | — | Record it here · Tap “I added” and the bar goes up. |
| 4 | Una meta a la vez | Primero una semana de lo básico. Después 1, 2 y 3 meses. | — | One goal at a time · First one week of your essentials. Then 1, 2 and 3 months. |
| 5 | Usarlo no es fallar | Para eso está: cuando algo se rompe o alguien se enferma. | — | Using it isn’t a failure · That is what it is for: when something breaks or someone gets sick. |

Textos nuevos: 12 claves en español y en inglés (título, 5 filas, 5 líneas chicas y la de «sin ahorro al mes»). Los números «1.» a «5.» van dentro de cada clave, no pegados. **Ninguno entra sin el sí de Wil, palabra por palabra.**

**Matemática:** ninguna nueva. La fila 1 muestra el ahorro al mes que la persona ya escribió. La fila 4 no muestra montos: los montos de cada escalón ya están arriba, en «Siguiente paso», y repetirlos sería la misma repetición que Wil sacó el 30 oct. La app no sugiere cuánto ahorrar.

**Lo que A sí repite:** los ₡60,000 de la fila 1 también salen en «Tu mes» (otra pestaña). Si molesta, la fila 1 puede ir sin número.

**Quincena:** «cuando te pagan» no dice cuál día. Quien cobra dos veces lo decide. No hay variante «sin día de pago»: la app siempre tiene un día de pago.

## 4. Opción B (no recomendada): un paso a la vez dentro de la tarjeta

Una línea debajo de «Agregué» y «Usé» que cambia según el estado: «Paso de hoy: apartá ₡60,000 antes de gastar y anotalo con «Agregué».» (foto B1).

Por qué no: repite la fila «Por apartar / Apartado ✓» de Tu plata, y Wil eligió el 30 oct «todo a Progreso» para que el ahorro no saliera repetido (P060). Necesita reglas nuevas para decidir qué paso toca. Y su texto dice «antes de gastar» sin el orden de lo básico y las deudas.

## 5. Preguntas para Wil

1. ¿A o B? (recomendada: A)
2. ¿Entra en la beta o después? (recomendada: después; son 12 textos nuevos ES+EN, una hoja y su prueba, y la beta va la semana del 10 nov)
3. ¿Aprobás los textos tal cual, o cambiás alguno?
4. Para otra tanda: ¿querés que la app sugiera cuánto apartar? Es matemática nueva y pasa por Revisión.

Idea aparte, sin pregunta todavía: el aguinaldo llega del 1 al 20 de diciembre y la app ya sugiere mandar una parte al ahorro. Una sexta fila podría recordarlo en noviembre y diciembre.

## 6. Lo que no está comprobado

- Las fotos son una maqueta: la fila y la hoja se inyectan con JavaScript sobre la app real (proto/v7105, Chromium). **No comprobado en iPhone.**
- Medido en 25 fotos (440 día y noche; 390, 360 y 320 de día; español e inglés): 0 elementos fuera de pantalla por los lados, 0 errores de consola, y la fila «Cómo ahorrar» no queda tapada por las pestañas. Esa última medida se vio fallar con la posición vieja de la foto a 320 («fila tapada por pestañas»).
- El recorrido de Progreso no se corrió con la fila puesta. Por el spec (6az.3) el paso 3 ilumina hasta «Agregué» y «Usé», y la fila queda fuera; falta comprobarlo al construir.
- No revisé productos de bancos ticos. El paso 2 no nombra ninguno.
- `mn_o_fund_s` («En otra cuenta o en un bolsillo de tu banco») está en el diccionario pero ya no sale en pantalla (spec 6n.4 f). Esta versión no la usa.

## 7. Lo que cambió con la revisión

Revisor independiente (agente del grande, esfuerzo high, contexto nuevo, solo lectura), 6 nov ~05:40Z. Cambios: el paso 1 ahora sigue el orden aprobado (lo básico y deudas primero); el paso 2 pide que se pueda sacar el mismo día y deja de decir «bolsillo»; la fila 4 ya no repite montos; sale `tip28` (decía «personas» donde la fuente dice «hogares», y «la única» en femenino); inglés con comillas “ ” e «isn’t a failure»; la fila «sin ahorro al mes» lleva «›»; fotos en inglés y a 390 y 360; dos advertencias más en la evidencia.

## Archivos

Fotos en esta carpeta: `A1-tarjeta-*`, `A2-hoja-*`, `A3-hoja-sin-ahorro-*`, `B1-tarjeta-*`. Guion: `maqueta.py`.
