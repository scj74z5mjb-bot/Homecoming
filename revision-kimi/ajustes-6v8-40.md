# Revisión de Ajustes 6v8.40

Revisión solo de `fuentes/spec-v8.md`; no se ejecutó ni consultó código de la app.

## Contradicciones y huecos

1. **Pago al mes desaparece del inventario.** La fila 24 de 6v8.1 incluía en «Tus números» «salario, pago al mes, horas, lo básico y ahorro». El punto 1 de 6v8.40 enumera seis datos y omite pago al mes: «lo que te llega al mes (`sal`), lo básico (`ess`), ahorro (`fund`), horas (`hrs`), día de pago (`pay`) y «Cómo te llamo»». Esto choca con el punto 6: «No se pierde nada». El texto no dice dónde queda esa acción.
2. **“Sin texto nuevo” no demuestra inventario de claves.** El punto 5 afirma «Todos los rótulos ya existen en español y en inglés», pero no lista las claves de las cinco filas de Tus datos ni las tres de Ayuda. La existencia puede comprobarse en el spec; la ausencia de texto nuevo también exige comparar lo renderizado.
3. **El punto 6 necesita una base concreta.** «Todo lo que Ajustes enseña hoy» depende del estado (respaldo, presupuesto, ejemplos, datos propios o vacío). Sin inventario y estados de referencia, dos revisores pueden contar cosas distintas.
4. **El comportamiento del gesto queda abierto.** El punto 4 exige dos Atrás que vuelvan a Ajustes, pero el cierre dice «el gesto de atrás del iPhone no se probó». Falta confirmar gesto y atrás del navegador, no solo los botones.
5. **Tema visual por decidir.** «Aparte, sin decidir: en la v8, Ajustes es oscuro también con el tema claro». No hay una expectativa aprobada para el fondo con tema claro; las pruebas pueden medir contraste y consistencia, pero no decidir ese color.

## Lo prometido que no se puede medir tal como está escrito

- **1204 de 1204 no es evidencia de la app:** son pruebas de la maqueta, no del comportamiento integrado ni de iPhone.
- **360 px no figura en la medida final citada:** se mencionan 440, 390 y 320, aunque 360 es el punto exacto donde cambia la disposición.
- **724/842 px no prueban por sí solos ausencia de desborde:** hacen falta cifras máximas, nombre largo, inglés, errores y contenido de las tres pantallas.
- **“Mismo botón” y “mismo data-action” requieren una comparación previa:** sin ese inventario no se puede afirmar paridad solo mirando la nueva pantalla.
- **440 × 956 “cabe sin deslizar” no cubre los demás tamaños:** a 390/360/320 hay que medir el recorrido completo y el acceso a los Atrás inferiores.

## Comprobaciones para la app

Ejecutar cada elemento de `ajustes-6v8-40.json` a **440, 390, 360 y 320 px**, en **claro y oscuro**, **ES y EN**. Incluir datos cortos, máximos, nombre largo, valores vacíos y los estados de ejemplo/propio/vacío. El campo `anchos` indica dónde aplica cada caso; los cambios de tema e idioma se repiten en cada ancho.

Cada fila JSON define qué se mira, el resultado esperado y el punto 1–7 que la origina. En particular:

- **Puntos 1–3:** orden, acciones, tipografía, disposición y repliegue por contenido.
- **Punto 4:** contenido de las tres pantallas, acciones y cuatro formas de regreso.
- **Punto 5:** paridad ES/EN y ausencia de claves visibles.
- **Punto 6:** inventario anterior contra nuevo, incluyendo explícitamente pago al mes.
- **Punto 7:** Ajustes como hoja sin cambios en bienvenida y Armá tu plan.

No se propone una solución para las contradicciones: requieren decisión del spec.
