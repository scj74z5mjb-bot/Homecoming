# Encargo: maqueta O, Tu plata y Progreso con lo que eligió Wilmer (9 oct 2026)

## Lo que decidió Wilmer
Sus elecciones y sus palabras están en `../../2026-10-05/finerd/maquetas/LENGUAJE.md`, punto 32, con sus respuestas a las dudas. **Leelo entero.**

El detalle de cada opción está en el informe `../../2026-10-05/finerd/reports/Rediseño del presupuesto y Progreso.md`, sección «Decisiones para Wilmer». Así se ve cada opción en la página de decisiones (sin animar): `pagina/` y https://claude.ai/artifact/NXcC4Q7Tum8U1AKPwxK2kp.

**Alcance** (Wilmer, 9 oct: «Opcion uno y el abogado puede esperar al final»): **Tu plata y Progreso ahora. El PRO (8c, 9b, 10b, 11b) después del domingo 12 de octubre**, cuando se renueva su plan. Le quedan 30 USD de saldo extra: **cuidá los pasos.**

## Base
- Copiá `scratchpad/maq-N` a `scratchpad/maq-O`. No toqués `maq-N`.
  - `SP=/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad`.
  - N ya trae el lenguaje de diseño y lo que Wilmer eligió en N (LENGUAJE 29).
- **Para buscar:** solo en `grep -v '^const WEBP=' maq-O/app/index.html > maq-O/index.sinwebp.html`. **La línea `const WEBP=` nunca se imprime.**
- **Para editar:** Python, con reemplazos exactos (cada texto aparece una vez).

## Qué construir
**Tu plata:**
- **1b.** La tarjeta «Lo que te queda» con la franja de arte y, debajo, dos cajitas 2 × 2: «Por semana» y «Hasta que te paguen», cada una con «›». La frase `mn_week` sale de la tarjeta. La hoja chica de «Por semana» lleva el texto del informe.
- **2c.** Cada salida de «Tu mes» lleva su estado en vez de la bajada: «Pagadas {n} de {m}», «Apartado ✓», «Por pagar».
  - La fila «Apartá tu ahorro de emergencia» pasa a **«Ahorro de emergencia»**. Wilmer aprobó este texto; inglés: «Emergency savings».
- **3a.** Los rótulos siguen en mayúscula. No cambia nada.
- **4b, con lo que respondió Wilmer:**
  - ₡1,800,000 grande, «2.2 meses de lo básico» y la barra de 18 px;
  - **«Agregué» y «Usé» suben, justo debajo de la barra**;
  - debajo, dos cajitas: «Siguiente paso ›», con **₡2,400,000** y una línea **«faltan ₡600,000 · ago 2027»**, y «Entradas y salidas ›», con su número;
  - **sin espacio de más arriba del monto en la cajita.** Wilmer dijo: «ese siguiente paso y los 2,4M se ven muy abajo, mucho espacio arribita del monto principal».
- **5c, la hoja «Pagos de este mes»:**
  - cada deuda es una fila con su estado («toca pagar el 5», «Por pagar», «Pagado ✓»);
  - **tocar la fila la selecciona**;
  - **la flechita pegada al nombre abre la hoja de esa deuda**;
  - un solo botón albaricoque «Ya pagué», para la fila elegida (al abrir, la que toca primero);
  - **el botón del calendario y el dibujo se quedan.**

  Además, **«Ya lo pagué» del gasto del año y «Anotar el pago» de la hoja de «Ya pagué» van los dos en albaricoque.**
- **6b.** Cuando no alcanza, el consejo se vuelve tres puertas que abren una hoja «Qué podés mover»:
  - bajar el ahorro del mes;
  - bajar lo de más;
  - revisar lo básico.

  Usá el texto del informe. Para verlo hace falta el ejemplo «justo» de la app (el que no alcanza).
- **7c.** En la hoja del ingreso: el aguinaldo (7b) más una fila opcional «Salario escolar (llega en enero)». Inglés: «Salario escolar (January bonus)».
  - **La matemática no cambia en la maqueta.** Anotá en NOTAS que el motor y el spec quedan pendientes.

**Progreso:**
- **12b.** La frase del tarrito dice solo lo que falta: «Faltan {n} h para {name}.» o «Falta 1 h para {name}.». La barra de 18 px va dentro de la fila «Cuánto del camino llevás».
- **13b.** Bajo cada sticker que sigue: «falta 1 pago», «faltan ₡600,000» o «faltan 23 h», **en minúscula**.
  - El sticker que es la misma meta del tarrito no lleva línea.
  - **La tira de stickers se sigue deslizando de lado (carrusel).**
- **14b.** «Deshacer el último pago» pasa al final de la tarjeta, como fila con flechita y la misma confirmación de hoy. **Sin stickers en los pagos** (Wilmer: «sin stickers»).
- **15a.** «¿Cómo funciona esta pantalla?» al final de Tu plata y de Progreso, con el «?».

**Textos nuevos:** con clave `px_`, en español y en inglés, con voseo, y paridad en el diccionario. Los dice el informe.

**No tocar:**
- la matemática de la app;
- `:root` (sin colores nuevos);
- el arte (regla 8);
- `app/`, `pruebas/`, `servidor/`, `arte/` ni el spec.

Sin commit, sin nombres de modelos de IA y sin abrir ningún `.xlsx`.

## Medidas (cada una tiene que poder fallar; mostralo una vez)
- **Desbordes, letra de 14 px o más y botones de 44 × 44 o más:**
  - en Tu plata (con el ejemplo base y con el «justo»), Progreso, «Pagos de este mes», la hoja del ingreso, «Qué podés mover» y la hoja del ahorro;
  - a 320, 360, 384, 390 y 414 px, de día y de noche.
- **Matemática:** con los mismos datos, los montos de Tu plata y de Progreso son iguales en N y en O.
- **Paridad del diccionario y consola sin errores.**
- **Capturas antes y después**, miradas una por una con Read, a 390 de día y de noche.

## La maqueta navegable
- Adaptá `../../2026-10-05/finerd/maquetas/N/pub/armar_pub.py` y `probar_N.py` (copiá a `maquetas/O/pub/`).
  - Barra «Maqueta O · no es tu app».
  - Misma llave de datos que M y N.
  - Panel con «Cargar datos de ejemplo» y **«Ejemplo que no alcanza»**, para ver 6b.
- Armá en `scratchpad/maq-O-pub/` (solo `index.html`, `stk/` e `icons/`, sin capturas) y corré la prueba.

## Entrega
- `docs/investigacion/2026-10-05/finerd/maquetas/O/NOTAS.md`: qué se construyó, punto por punto; medidas; textos nuevos; qué no se pudo; «No comprobado en iPhone ni en Safari de iOS».
- `index.html.patch` contra `maq-v757/index.sinwebp.html`, comprobado con `patch --dry-run` y `cmp`, y el md5 de la línea WEBP igual.
- `pub/` con los guiones.
- **Tope: unos 120 pasos.** Si se acaban, cerrá con lo que tengas y decí qué faltó.
- Resumen final de 15 líneas como máximo.
