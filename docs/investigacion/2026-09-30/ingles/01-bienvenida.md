# 01-bienvenida · síntesis y verificación (app en inglés, v7.49, 2026-09-30)

Lo que volví a correr yo: `sint/s.py` → `sint/s.json` y capturas `sint/*.png`. Chromium 1194, locale en-US (y es-CR en C2), service worker bloqueado, servidor http en puerto al azar (apagado), reloj fijo `2026-10-02T10:00:00-06:00`. Cero errores de página.

## Lo que reproduje
- **T1 (25k, 1.2M, 25 mil, 1e6):** medido `onbData.debt` = 25 / 1.2 / 25 / 16, sin error, avanza al paso siguiente. Con 25k/10k/500k el aviso del salario dice «With that salary, one hour of your work would be worth ₡3…»: el aviso de salario salta, pero la deuda leída como ₡25 pasa sin nada. CONFIRMADO. No es R8-01 (el arreglo de R8-01 no cubre letras); conviene arreglar `num()` una sola vez para los dos.
- **C1 ($):** `$5,000` / `$300` / `$2,000` → aviso «With that salary, one hour of your work would be worth ₡12. Check the number; if it is right, tap “See my hours” again.»; revelación «433 h · ₡5,000 · ₡12 an hour»; estado final `cur:'₡', salary:2000, budget:300` (`sint/C1-warn.png`, `sint/C1-reveal.png`). CONFIRMADO.
- **C2 (recorrido a 320×568):** paso 1, `#hoursCard` 413–613 px, barra de pestañas desde 490 → se ve el 38 %, solo el título «YOUR DEBT IN HOURS OF YOUR LIFE», no las horas (`sint/C2-en-US-320-0.png`). Paso 3: 50 % en inglés, 23 % en español; paso 1 en español 42 %. A 375×667: 100 %. Hay 90 px libres entre la ventana y la tarjeta, así que un desplazamiento lo arregla. CONFIRMADO; pasa en los dos idiomas.
- **T4 (tema borra el aviso):** aviso de pago mayor que salario → tocar tema → `#onbErr` vacío, `onbWarned=true` → el siguiente toque entra a la revelación (`onbStep` 5). CONFIRMADO.
- **C3 (pago mayor que la deuda):** 100000 / 500000 / 800000 → pasa a la revelación sin aviso. CONFIRMADO lo técnico; que la gente invierta los campos sigue siendo suposición.
- T2, T3, T5, T6: no los volví a correr (baja y tester y adversario coinciden en los hechos).

## Deduplicación
- T2 = R6-01 (aria-label «Tema»/«Ajustes»). DESCARTADO como nuevo.
- T3 = R6-03 (datos de ejemplo con nombres en español). DESCARTADO como nuevo.
- T1 roza R8-01 pero no es lo mismo; se mantiene y se recomienda un solo arreglo de `num()`.
- T4 no es R7-02 (allá se pierde lo escrito en Ajustes; acá el aviso en la bienvenida).

## Tabla final
| id | título | sev. | estado | ¿lo corrí? | Wilmer |
|---|---|---|---|---|---|
| 01-bienvenida-T1 | «25k», «1.2M», «25 mil» se leen como ₡25 / ₡1.2 sin aviso | media | CONFIRMADO | sí | sí |
| 01-bienvenida-C1 | Escribir «$» guarda colones y dice que el salario está mal | media | CONFIRMADO | sí | sí |
| 01-bienvenida-C2 | A 320×568 el recorrido ilumina las horas pero quedan bajo la barra | media | CONFIRMADO | sí | no |
| 01-bienvenida-T4 | Tocar el tema borra el aviso y el siguiente toque pasa sin él | baja | CONFIRMADO | sí | no |
| 01-bienvenida-C3 | Pago al mes mayor que la deuda pasa sin aviso | baja | CONFIRMADO | sí | sí |
| 01-bienvenida-T5 | «me» y «we» en la misma pantalla del nombre | baja | CONFIRMADO | no | sí |
| 01-bienvenida-T6 | Revelación sin «at» y Today con «at» | baja | CONFIRMADO | no | sí |
| 01-bienvenida-T2 | aria-label en español (= R6-01) | baja | DESCARTADO (duplicado) | no | sí |
| 01-bienvenida-T3 | ejemplo con nombres en español (= R6-03) | baja | DESCARTADO (duplicado) | no | sí |

## Cómo llegué aquí
- **Supuse** que los scripts del tester, adversario y crítico podían tener errores de medida, así que volví a medir los tres de severidad media y los dos de baja que eran baratos (T4, C3) con un solo script propio.
- **Pesé más** lo medido en la página (valores de `onbData`, `S`, rectángulos) que lo que decían los informes.
- **Dudas:** C2 pasa en un teléfono de 568 px de alto (iPhone SE viejo o letra grande); puede que Wilmer lo baje a baja. En C1, cuántas personas escriben «$» es suposición; el comportamiento sí está medido. Mi medida del paso 4 del recorrido (la barra misma) da 0 % por cómo calculé, no es un problema real.
- **Sesgos:** acepté los duplicados del adversario después de comprobar solo los títulos de R6; no releí el cuerpo completo de R6-01 y R6-03.
