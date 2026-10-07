# Encargo M: juntar I, J, K y L en una sola copia y aplicar lo que Wilmer decidió (7 oct)

## Lo que dijo Wilmer
Las decisiones están en `LENGUAJE.md` (misma carpeta), puntos 15 a 21, con sus palabras. **Leelo entero primero.** «Ya podemos movernos con todo y accionar.» Igual, sé económico:
- un solo agente;
- sin subagentes;
- capturas solo las pedidas.

## Regla de esta ronda (aprendida en la ronda F)
Construí solo lo que dicen este encargo y `LENGUAJE.md`. Lo demás va como pregunta en NOTAS.

## Base
- **Scratchpad:** `/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad`.
- **Copia de trabajo:** `scratchpad/maq-M/` = `cp -r scratchpad/maq-I scratchpad/maq-M`. La ronda I ya está encima de la v7.57, con el velo de Tu plata arreglado.
- **Las otras tres rondas** se juntan encima. Las tres están hechas contra la v7.57 sin la línea WEBP (`scratchpad/maq-v757/index.sinwebp.html`):
  - `docs/investigacion/2026-10-05/finerd/maquetas/J/index.html.patch`;
  - `.../K/index.html.patch`;
  - `.../L/index.html.patch`.
  - **Choques conocidos:** K choca con I en el trozo de CSS y en `vSavings`. Puede haber más. Juntá a mano, entendiendo lo que hace cada lado; no elijas uno a ciegas.
  - **Para ver cada ronda armada:** las copias de cada una están en `scratchpad/maq-J`, `maq-K` y `maq-L`, y sus notas en `maquetas/J|K|L/NOTAS.md`.
- **La línea `const WEBP=` nunca se imprime.**
  - Buscá solo en copias sin esa línea: `grep -v '^const WEBP=' maq-M/app/index.html > maq-M/index.sinwebp.html`.
  - **Nunca** uses `grep`, `sed -n`, `cat` ni `head` sobre `app/index.html`.
  - Para editar: Python, con reemplazos exactos (cada texto aparece una vez).
  - Si juntás con `patch`, aplicá sobre la copia sin la línea y después volvé a poner la línea WEBP **igual**, con el mismo md5. Comprobalo.

## Qué queda puesto (sin variantes)
1. **Menos texto en todas las pantallas de J, K y L** (punto 19). La clase `menos-texto` queda siempre prendida. **Excepción:** «¿Cuál me conviene?» (`shWhy`) vuelve exacto a la v7.57.
2. **«Ya pagué» en albaricoque en toda la app** (punto 15). En Hoy ya lo está. También las pastillas de «Pagos de este mes» (la variante `yp-alba` de J, ahora fija) y cualquier otro botón que diga «Ya pagué».
   - «Ya lo pagué» de un gasto del año y «Anotar el pago» quedan **azules**. Van como pregunta.
3. **Arte chico en todas las hojas** (punto 16). La clase `hoja-franja` no se usa nunca más.
4. **Franja en Deudas** (punto 17). La tarjeta «Debés en total» lleva su dibujo (el reloj de arena) en franja, como «Lo que te queda» en Tu plata (`.e3-hero.e3-mesa`), con el velo lleno donde empieza el texto.
   - **Medí el contraste del rótulo y del monto** contra lo que tienen debajo, píxel por píxel, de día y de noche, a 390, 360 y 320. Hay un guion que ya lo hace para Tu plata: `scratchpad/rev-I/contraste3b.py`. En Tu plata falló con 4,23:1 hasta que el velo llegó lleno: **tiene que dar 4,5:1 o más.**
5. **Cajitas** (punto 18):
   - Quedan las del historial de una deuda (J), las de entradas y salidas (K) y las de «¿Y si…?» (L, que iban con `menos-texto`).
   - **Nuevo:** «Sus datos» de un gasto del año (`shYearlyView`) pasa a cajitas 2 × 2: monto, mes, ¿cada cuánto? y apartá al mes. «Cambiar» sigue a la vista, como ahora, y el bloque sube, sin franja arriba.
   - En las hojas, las cajitas son celestes, como las de J.
6. **Ajustes en una sola página** (punto 20). Ajustes ya es una pantalla en la v7.57. Lo que hoy está en «Más» va adentro, en secciones:
   - **Tus datos:** nombre, lo que te llega, horas, lo básico, día de pago y ahorro. Cada fila abre su hojita para escribir el valor, como ahora: eso es interacción directa.
   - **Cómo se ve:** idioma, tema y moneda, como opciones tocables en la misma página, sin hoja.
   - **Tu respaldo:** el estado y el botón principal en la página. El flujo de activar y el de «Tengo un código o una clave» siguen en hoja.
   - **Datos de ejemplo:** la lista en la página, con su aviso del respaldo.
   - **Archivos:** exportar e importar.
   - **El recorrido.**
   - **Borrar todo:** al final, con su confirmación, como ahora.
   
   Usá los textos que ya existen. Si hace falta uno nuevo, va con clave `px_` en español y en inglés. Explicá en NOTAS qué dejaste en hoja y por qué.

## Qué va con variantes (para mostrar)
7. **La hoja «Ya pagué»** (`shPay`, punto 21): «hay algo que no me cierra… intentemoslo y si no lo dejamos como tal».
   - **Hacé 2 o 3 rediseños:** `yp-1`, `yp-2` y `yp-3` en `<body>`. El de hoy queda por defecto.
   - **Ideas, no órdenes:**
     - el monto grande y editable arriba;
     - cajitas que se actualizan mientras escribís (pagás, intereses, baja la deuda, horas a casa), como en el historial;
     - intereses y fecha a un toque («Cambiar intereses o fecha»), porque casi siempre quedan igual.
   - **No se pierde información:** «Homecoming nunca mueve plata», qué pasa con los intereses y la fecha. Se puede mover, no borrar.
   - En los rediseños, el botón de anotar puede ir en albaricoque, por ser la misma acción que «Ya pagué»; decilo como pregunta.
8. **Frases para cambiar «el resto»** (`pay_hint`: «Tu comprobante los muestra. Solo el resto baja la deuda y trae horas a casa.»). Wilmer: «en vez de resto usa algo como añadiendo extra o añadiendo más… probemos frases».
   - Probá estas 4, con clave `px_` en español y en inglés, y mostralas en una imagen. Podés mejorar la redacción sin cambiar la idea:
     - F1 «Pagaste {total}: {interes} de intereses y {baja} que bajan tu deuda.» (con los números del momento; es una sola frase con marcadores, no pedazos pegados);
     - F2 «Los intereses se van al banco. Lo demás baja tu deuda y trae horas a casa.»;
     - F3 «Lo que pagás por encima de los intereses baja tu deuda y trae horas a casa.»;
     - F4 «Tu comprobante dice cuánto fue de intereses. Eso no baja la deuda; lo demás, sí.»
   - Cada rediseño usa una de las frases.
9. **Barras de avance:** Wilmer preguntó «18 px es bien, tal vez a 14 o queda rara?». Dejá 14 por defecto y hacé una imagen de comparación con 12, 14 y 18 en el camino, el ahorro de Tu plata y el álbum, de día.

## No tocar
- **La bienvenida:** quedan las 3 opciones de L tal cual (`bienv-1..3`), apagadas. Espera el research.
- El tarrito y el arte del camino: también esperan el research.
- `:root` sin colores nuevos.
- Sin arte nuevo ni dibujado con código.
- Sin `(?<`.
- `esc()` en todo lo del usuario.
- La matemática.
- `app/`, `pruebas/`, `servidor/` y el spec del repo.
- Sin commit ni push.
- Sin nombres de modelos.
- No abras ningún `.xlsx`.

## Medidas (que puedan fallar: mostralo una vez)
- **Desbordes, letra de 14 px o más y botones de 44 px o más:** en Hoy, Deudas, Tu plata, Progreso, Ajustes y las hojas tocadas; a 320, 360 y 390; de día y de noche; con las variantes de «Ya pagué».
- **Flechitas:** terminan en 347 a 390 de ancho.
- **Contraste de la franja de Deudas** (punto 4).
- **Hoy con las barras del iPhone:** `:root{padding-top:47px!important} nav.tabs{padding-bottom:calc(6px + 34px)}`, inyectado a 390 × 844. Ojo: con `html{…}` y sin `!important` no mueve nada.
- **Paridad del diccionario:** cada clave nueva está en español y en inglés.
- **Toques:** cada fila de Ajustes abre lo que abría antes, y las acciones del respaldo siguen funcionando, con sus confirmaciones.
- **Sin errores de consola.**
- **WebKit corre en el contenedor** (`/opt/pw-browsers/webkit-2359`): hacé una captura de control de Ajustes y de «Ya pagué».

## Entrega
1. **Imágenes `m-*.jpg`** en `docs/investigacion/2026-10-05/finerd/imagenes/`, con antes y después y máximo 3 columnas:
   - `m-deudas.jpg`;
   - `m-gasto-anio.jpg`;
   - `m-ajustes.jpg` (página entera, se puede partir);
   - `m-yapague-opciones.jpg` (la de hoy y los rediseños);
   - `m-yapague-frases.jpg`;
   - `m-barras.jpg`;
   - `m-pagos-mes.jpg`;
   - `m-noche.jpg` (Deudas, Ajustes y un rediseño de «Ya pagué», de noche).
   - Miralas una por una.
2. **`docs/investigacion/2026-10-05/finerd/maquetas/M/NOTAS.md`**, con este orden:
   1. qué es;
   2. cómo se juntaron I, J, K y L, y cada choque resuelto;
   3. lo que quedó puesto;
   4. las variantes;
   5. medidas;
   6. textos nuevos (tabla);
   7. lo que no se pudo;
   8. preguntas para Wilmer;
   9. no comprobado en iPhone ni en Safari de iOS.
   
   Al lado, `index.html.patch` contra `maq-v757/index.sinwebp.html`, comprobado con `patch --dry-run` y `cmp`.
3. **Resumen final** de 20 líneas como máximo.
