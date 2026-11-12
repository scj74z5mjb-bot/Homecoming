# 01-bienvenida · crítico (v7.49, 2026-09-30)

Carpeta: `scratchpad/en/01-bienvenida/crit/` (scripts `c.py`, `t.py`, `u.py`; salidas `c.json`, `u.json`; capturas `*.png`).
Chromium 1194, locale `en-US` (y `es-CR` para comparar), service worker bloqueado, servidor http en puerto al azar (apagado). Reloj fijo `2026-10-02T10:00:00-06:00` en todo. Cero errores de página.

## Lo que el tester no miró

1. **Dólares.** La bienvenida no deja elegir moneda y dice «Amount (₡)». Probó `$1,200 → 1200` y lo marcó «bien»: no lo es.
2. **El recorrido en un teléfono bajo (320×568).** Solo miró el paso 1 y a 844 px de alto.
3. **Números que no cuadran entre sí:** un pago mayor que la deuda (lo típico cuando se invierten las dos preguntas). Solo probó salario menor que el pago.
4. También probé (sin hallazgo): deuda de 14 dígitos a 320 de noche (sin desborde; «173,000,000,000 h», el tope es R8-10); nombre de 29 letras + emoji (el `maxlength=30` bota el emoji entero, no deja medio carácter); los 4 pasos del recorrido en inglés (textos bien, sin desborde a 320/390); atrás del navegador después de «Come in» (sale de la app desde la raíz, normal).

## Hallazgos

### 01-bienvenida-C1 · media · CONFIRMADO — Quien gana en dólares escribe «$» y la app lo guarda en colones y le dice que su salario está mal
- **Dónde:** bienvenida pasos 1–3 (`app/index.html:1266` etiqueta `Amount (₡)`; `num()` `:1529` borra `$`; `onbNext` `:1272` umbral `₡500/h`; `onbFinish` `:1273` guarda `cur:'₡'`).
- **Repro (`crit/u.py`):** inglés → Begin → Skip → `$5,000` → `$300` → `$2,000`.
- **Evidencia:** aviso «With that salary, one hour of your work would be worth ₡12. Check the number; if it is right, tap “See my hours” again.» (`crit/U-warn-dollars.png`). Revelación «433 h · ₡5,000 · ₡12 an hour» (`crit/U-reveal-dollars.png`). Estado: `cur:'₡', salary:2000, budget:300, balance:5000`.
- **Por qué importa en inglés:** el público angloparlante en Costa Rica (call centers, servicios) cobra seguido en dólares. La persona escribió «$» a propósito; la app lo borra en silencio, le dice que revise un número que está bien y la manda a una pantalla en colones. Las horas salen bien (es una razón), pero todo lo demás dice ₡ hasta que encuentre la moneda en Ajustes, que nadie le menciona.
- **Arreglo (decide Wilmer, cambia comportamiento):** (a) si el texto trae `$`, poner `S.cur='$'` para toda la bienvenida y cambiar la etiqueta; o (b) chips ₡/$ en el paso 1; mínimo (c) si trae `$` y la moneda es ₡, mostrar un error en vez de botarlo. No es R8-01 (allí se divide entre mil; aquí el número queda igual pero en otra moneda).

### 01-bienvenida-C2 · media · CONFIRMADO — A 320×568 el primer paso del recorrido ilumina «Your debt in hours» pero las horas quedan bajo la barra de pestañas
- **Dónde:** `tourPlace()` `app/index.html:1479`; prueba `pruebas/v729test.py:219–230` (solo pide hueco ≥ 20 px y que no se tape con la ventana, con datos de ejemplo).
- **Repro (`crit/t.py`):** 320×568, persona recién llegada (deuda 2,500,000, pago 150,000, salario 600,000) → «Come in».
- **Evidencia (medido):** paso 1 `#hoursCard` va de 413 a 613 px, la barra empieza en 490: se ve el 38 % (solo el título «YOUR DEBT IN HOURS OF YOUR LIFE», no el «721 h»); `crit/E-320-tour-0.png`. Paso 3 `#untilCard` 50 % en inglés (`crit/E-320-tour-2.png`), 23 % en español. En español paso 1 = 42 %: no es solo del inglés. A 375×667 todo se ve al 100 %.
- **Por qué importa:** el consejo dice «It is what you owe, counted in hours of your work» y el número no está en pantalla. CLAUDE.md pide el recorrido «sin tapar a 320/360/390».
- **Arreglo:** en `tourPlace`, desplazar para que lo iluminado quepa entre la ventana y la barra (o poner la ventana abajo cuando no cabe arriba); en `v729test` medir que se vea ≥ 90 % del elemento y correrlo también con la persona recién llegada, no solo con el ejemplo.

### 01-bienvenida-C3 · baja · CONFIRMADO (la falta de aviso) / PLAUSIBLE (que la gente invierta los campos) — Un pago al mes mayor que toda la deuda pasa sin decir nada
- **Dónde:** `onbNext` `app/index.html:1272` (solo avisa pago > salario y hora baja).
- **Repro (`crit/c.py`, bloque A):** deuda `100000`, pago `500000`, salario `800000`.
- **Evidencia:** revelación «22 h · ₡100,000 · ₡4,624 an hour», sin aviso; queda `budget:500000`, `min:500000` para una deuda de ₡100,000. Today: «This month you have paid ₡0 of ₡101,667» (la app lo recorta bien).
- **Por qué importa:** «How much do you owe» y «How much do you pay each month» son dos pasos seguidos y se confunden; si se invierten, la primera pantalla muestra muy pocas horas y la persona no sabe por qué.
- **Arreglo (decide Wilmer, texto nuevo en ES y EN):** en el paso 2, si pago > deuda, un aviso del mismo tipo que `ob_warn_pay` («Your monthly payment is more than all you owe…»), que pasa con el segundo toque.

## Cómo llegué aquí
- **Supuse** que el angloparlante en Costa Rica no es un turista sino alguien que trabaja en inglés, y que muchos cobran en dólares; por eso el «$» me pareció la brecha más grande. No tengo datos de cuántos: eso es PLAUSIBLE, el comportamiento sí está medido.
- **Pesé más** lo que cambia la primera impresión (moneda, horas visibles en el recorrido) sobre textos.
- **Dudas:** C2 pasa también en español y 320×568 es un teléfono viejo (iPhone SE de primera generación) o uno con letra grande; puede que Wilmer lo baje a baja. C3 roza gusto: la app no se rompe.
- **Sesgos:** buscaba lo que el tester no vio, así que pude inflar C1 porque él lo marcó como «bien». Leí los títulos de R1–R10 antes; ninguno trata la moneda en la bienvenida ni el alto del recorrido.
