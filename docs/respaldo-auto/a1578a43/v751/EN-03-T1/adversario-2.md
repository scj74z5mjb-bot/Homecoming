# EN-03-T1 · adversario 2 (ronda 2): APROBADO

Revisé el parche: `scratchpad/v751/EN-03-T1/parche.diff`. Son dos líneas en `app/index.html` (1281 y 1550) y el archivo nuevo `pruebas/v751/en-03-t1.py`.

Lo apliqué en el worktree `wf_781f4aea-675-73`, que arrancó en un commit viejo (f4146a1). Lo moví a `claude/dreamy-faraday-wt46rh` (9666926). Ahí `git apply --check` y `git apply` pasan limpios. Al terminar, la rama seguía en 9666926. El parche que guardé (`adversario-2.diff`) es idéntico byte a byte a `parche.diff` (`cmp`).

Cómo medí: armé dos espejos, `adv2/sin` (HEAD, v7.50) y `adv2/con` (con el parche), y corrí todo en los dos. Así cada diferencia se puede atribuir al parche.

## 1. ¿Arregla el hallazgo? Sí

- **La prueba nueva:**
  - Sin parche falla en «vuelta» con `{justPaid: True, extra: 0, focus: 0, tip: True, reels: 6}`. Es el hallazgo T1.
  - Con parche pasa en ES y en EN, con errores `[]` (`out/nueva-con.txt`).
- **El caso original, con mi propio script** (`bordes2.py`, caso A). En inglés, con datos de ejemplo: «I paid» en la primera fila, Confirm, y después Deudas → Tu plata → Progreso → Hoy:

| | con parche | sin parche |
|---|---|---|
| Hoy al volver | `extraApp 1, focus 1, tip false` | `extraApp 0, focus 0, tip true` |

## 2. ¿Rompe algo alrededor? No

Corrí 11 suites en los dos espejos y leí cada valor, no solo el código de salida. Las salidas con y sin parche son **idénticas**; en v729test solo cambia la ruta de un DeprecationWarning de Pillow.

- **hoytest:** todo true; `errors_*` `[]`.
- **v725test:** todo true. Horas 132 en las 5 pantallas, `undo_exact` y `rev_*` en true.
- **v727test y v729test:** 0 `false`, 0 Traceback.
- **v734test:** todo true; `errors_*` `[]`.
- **invariantes:** i1–i6 e i8 true, idioma 779 = 779, deshacer ok, errores `[]`.
- **achtest:** `reel_present 2`, `reveal_reels 3`, `drop_anim 4`, errores en 390, 360 y 320 `[]`.
- **journey:** todo true, `toggle_failures []`, `errors []`.
- **campostest:** sale con 0 (usa assert). Tiene 12 `false`, todos esperados: datos malos rechazados (`okShared false`, `malo false`, `dice_ya_anotaste false`). Salen igual sin parche.
- **synctest:** 0 `false`, `errors []`.
  - Sin parche falló la primera vez por `EADDRINUSE`: otro agente de la máquina tenía el puerto. Le puse otro puerto al azar y pasa igual que con parche.
  - Cambié el puerto fijo 8793 por uno al azar solo en las copias, no en el repo.
- **mathcheck:** 240 + 400 escenarios, 0 diferencias.

## 3. Reglas

- **Regla 5:** `grep -c '(?<'` da 0 en los cuatro `app/*.html`.
- **Regla 4:**
  - En v7.50, `lastTab=tab;document.documentElement.lang` y `closeSheet();justPaid=true;setTimeout` aparecen una vez cada uno.
  - Con el parche, cada línea nueva aparece una vez.
  - El diff tiene dos hunks, en las líneas 1281 y 1550.
- **Regla 7 y sin texto visible:** el diccionario I18N (líneas 383–1115) da el mismo md5 antes y después. No hay claves nuevas ni textos cambiados, y el idioma da 779 = 779. Lo único nuevo son comentarios `/* … */` en JS, fuera de los template literals.
- **Regla 6:** no hay texto de usuario nuevo en HTML.
- **Regla 10:** mathcheck pasa (ver arriba).
- **Código:** `for(const k in rolled)` sombrea la `const k` del pago, pero solo dentro del ciclo. Lo probé en node: la `k` de afuera queda igual (`[5, 0]`). El patrón `for(const … in …)` ya existe en la app (`for(const id in keep)`), así que Safari viejo no es un riesgo nuevo.
- **Caché:** `sw.js` sigue en `homecoming-v7.50`. Es correcto para un parche de la tanda; se sube al cerrar v7.51. Si este parche se publicara solo, habría que subirlo.

## 4. Casos borde (`bordes2.py`, con contra sin)

Todos los casos dan errores de consola `[]` en los dos espejos.

| caso | con parche | sin parche (v7.50) |
|---|---|---|
| A · el original en EN, 4 pestañas | tarjeta y «Extra» vuelven | no vuelven |
| B · noche a 320×568 | consejo tras el pago; al volver de Deudas, tarjeta con los dos botones; `scrollWidth 320`; nada fuera de pantalla | consejo pegado |
| C · reducir movimiento (360) | `reels 0` siempre; la tarjeta vuelve | consejo pegado |
| D · sin deudas | tarjeta de foco en Hoy, sin consejo, las 4 pestañas sin error | igual |
| E · la última deuda queda en cero | al volver: `focus 1`, `extraApp 0` (sin saldo no hay «Extra», es el diseño) | consejo pegado |
| F · datos de ejemplo después de pagar | Ajustes → ejemplo → Deudas → Hoy: tarjeta | consejo pegado |
| G · Borrar todo después de pagar, luego «ver ejemplo» | primer Hoy con consejo y sin tarjeta; vuelve al cambiar de pestaña | primer Hoy igual; nunca vuelve |
| H · atrás del navegador | con una hoja abierta, el atrás la cierra y el consejo se queda; de Deudas a Hoy vuelve la tarjeta; el adelante se ignora | consejo pegado |
| I · carretes | ver abajo | ver abajo |
| J · «Me cayó plata extra» desde la tarjeta que volvió | abre la hoja (`xAmt`, `xDate`), guarda (7 pagos) y Hoy rueda | el botón no existe |

**I · carretes:**

| momento | con parche | sin parche |
|---|---|---|
| tras el pago | Hoy 6 | Hoy 6 |
| tocar el tema en Hoy | 6 (vuelve a rodar) | 6 |
| Progreso, primera vez | 2 | 2 |
| Hoy otra vez | 0 | 6 |
| Progreso otra vez | 0 | 2 |

Miré las capturas de B (`adv2/shots/`): la tarjeta vuelve igual que antes del pago, y el consejo queda al final de Hoy.

**Cambio de comportamiento que sí hay:** los carretes ya no ruedan en cada visita después de un pago. Ahora ruedan una vez por pantalla y por pago, como dice el spec 6h («la primera vez que se abre cada pantalla en la sesión y después de cada pago»). El arreglador lo declara. Lo de antes venía del mismo bug.

## 5. Observaciones (no bloquean; ninguna es regresión)

1. **Si el plan cambia entero sin cambiar de pestaña, `justPaid` no baja.** Pasa con «Borrar todo», con restaurar un archivo y con unirse a otro teléfono (`tab='today'`). El primer Hoy del plan nuevo sale con el consejo de un pago que ya no existe, y sin «Lo que sigue».
   - Medí G: v7.50 hace lo mismo, pero ahí la tarjeta no volvía nunca. Con el parche, vuelve al cambiar de pestaña.
   - Se arregla con `justPaid=false` en esos tres caminos, sin texto nuevo. Es otro hallazgo y lleva su propia prueba.
2. **Quedarse en Hoy.** Si la persona paga y no cambia de pestaña, «Me cayó plata extra» no aparece. La PWA queda en memoria y no hay render al volver del fondo. Es lo que pide el spec 6b («la tarjeta sale»). La variante del LEEME («después del primer render») tampoco lo cubre. Si Wilmer quiere que la tarjeta vuelva antes, es decisión suya.
3. **«Me cayó plata extra» no vacía `rolled`.** Después de un pago extra, Progreso no rueda; v7.50 hacía lo mismo. El comentario del parche dice «después de cada pago»; en rigor es «después de cada Ya pagué».
4. **Tocar el tema (o que llegue el respaldo) en Hoy después de pagar vuelve a rodar los carretes de Hoy.** Pasa porque `justPaid` sigue en true. v7.50 hacía lo mismo (I, «tema»: 6 y 6).

## Skills

- **Usé `code-review`, nivel medio, sobre el diff en staged.** Solo leyó el código, no corrió nada. No encontró errores de lógica: confirmó que pagar solo se puede desde Hoy, que el tema y el respaldo no borran el consejo, que la `k` no choca y que los carretes ruedan una vez por pago. Su único hallazgo fue el caché de `sw.js`, y lo descarté para este parche. Dijo que `index.html` «ya se marca como v7.51», pero eso sale de los comentarios: la app no tiene marca de versión. El caché se sube al cerrar la tanda.
- **No aplicaban:** artifact-design, dataviz, docs y los demás. Esto es una revisión de un parche, no una página, un gráfico ni un documento para compartir.

## Archivos

Todos en `scratchpad/v751/EN-03-T1/`:
- **Mi script:** `adv2/bordes2.py`. Resultados en `adv2/out/bordes-con.txt` y `adv2/out/bordes-sin.txt`.
- **Suites:** `adv2/out/{con,sin}-<suite>.txt`. El synctest sin parche que pasó es `sin-synctest2.txt`.
- **Prueba nueva:** `adv2/out/nueva-{con,sin}.txt`.
- **Capturas:** `adv2/shots/`.
- **Parche guardado:** `adversario-2.diff`, idéntico a `parche.diff`.

## Cómo llegué aquí

- **Qué supuse.** Que este parche es uno de la tanda v7.51, y por eso el caché y la nota del spec se hacen al cerrar la tanda, como en v7.50. También supuse que el LEEME (sección 4) ya clasificó 03-T1 como arreglable sin cambio visible. Por eso no pedí decisión de Wilmer.
- **Qué pesé más.** La comparación con y sin parche en las mismas máquinas y con los mismos scripts, más que leer el código. Si una salida es idéntica, el parche no la tocó. Si difiere, puedo decir exactamente qué cambió.
- **Por qué no rechacé por la observación 1** (borrar todo, restaurar, unirse). Medí que v7.50 hace lo mismo en el primer Hoy, y que con el parche queda mejor. Rechazar por eso habría sido quisquilloso, aunque vale la pena arreglarlo aparte.
- **Dudas.**
  - En la máquina corrían suites de otros agentes. Hubo competencia por CPU y un puerto ocupado. Las pruebas pasaron igual, pero los tiempos de la animación no los medí en un iPhone.
  - Probé «el otro teléfono» con synctest y con `render(true)`. No armé dos teléfonos pagando a la vez.
- **Sesgos posibles.**
  - El adversario 1 propuso estas dos líneas, y yo pude leerlas con buenos ojos. Para compensar, escribí mis propios casos en vez de reusar la prueba del arreglador.
  - El revisor de código opinó a favor. No me apoyé en él: su único hallazgo resultó equivocado.
