# Encargo: ocho lecturas dudosas de «Tu plata» (v8), cada una con su arreglo dibujado

14 nov 2026. Quien encarga: el hilo de diseño de la v8. Solo maqueta: nada de esto va a git ni a la app.

## Qué pasó
Un lector sin contexto (otro agente, no una persona real) leyó capturas de «Tu plata» de la v8 con la capa «Barritas con porcentaje». Encontró siete lecturas dudosas en textos que YA existen en la v8 (no son de la capa). Wil (dueño del producto) va a votar el arreglo de cada una. Wil pidió hoy: «recuerda simplificar, innovar, tomar riesgos y rediseñar todo». Criterio: guías de Apple, orden, poco texto, la simpleza es el secreto del producto. Público: personas sin educación financiera, Costa Rica, voseo.

## Las lecturas
1. «Por día ₡1,300 · del mes, parejo» junto a «13 días»: se leen como dos cuentas distintas.
2. «Lo de más» se lee como «lo demás».
3. «pagado el 6» no dice de qué mes.
4. «Tus pagos ₡435,500» y «Al mes ₡520,000» parecen contradecirse.
5. La nota del ✓ (clave `ct_mn2_b`: «Lo que te llega, menos lo que sale, es lo que te queda. El ✓ aparece solo…») sale aunque no haya ningún ✓ en la lista.
6. «Tus deudas» dos veces («Pagado ✓» y «Por pagar») parece dos deudas. Además, con el porcentaje, 36 % pasa a 14 % + 21 %.
7. «Gastos del año −₡28,708» no dice si el monto es del año o del mes.
8. «Ahorro al mes ₡0» tiene dos lecturas (no apartás nada, o ya apartaste todo).

## Qué entregás, por cada lectura
a. DÓNDE sale de verdad: pantalla u hoja, estado, y la clave del diccionario con su texto en español y en inglés. Si no la encontrás tal cual, decilo; no la inventés.
b. UNA propuesta de arreglo (dos solo si de verdad hay dos caminos). Orden de preferencia: quitar; reordenar; usar una frase que el diccionario ya tiene; texto nuevo al final. Todo texto nuevo va en español Y en inglés, y decís que es nuevo. Ninguna frase armada pegando pedazos. Ninguna cifra nueva sin decir de dónde sale. Si el arreglo cambia una cuenta, no lo propongás: anotalo aparte.
c. UNA imagen: «como está» arriba y la propuesta abajo, mismo recorte, rótulo grande dentro de la imagen (banda oscura para «Como está: …», banda índigo para la propuesta). Nombre `l-N-<corto>.png` en esta carpeta.
d. Una línea de por qué, y lo que NO comprobaste.

Para la 6, probá también esta idea arriesgada: UNA sola fila «Tus deudas» con UNA barrita de dos tonos (la parte pagada y la parte por pagar), un solo porcentaje («36 %») y debajo «Pagado ✓ ₡210,000 · Por pagar ₡310,000» en dos datos separados (no una frase pegada). Decí con honestidad si se lee mejor o peor.

## Con qué
- Arnés: `/mnt/project-files/diseno/v8-piloto/tanda5/reacomodo-tu-plata/h.js` (estados base, gastos, pro, pro-gastos, sin-anual, cero, negativo, sin-ahorro, sin-deudas, largo, pro-largo; reloj fijo). Modelo a copiar: `/mnt/project-files/diseno/v8-piloto/tanda5/pagina-tu-plata/ver-dudas.js` (pone la capa, retoca la pantalla con `POST` y captura; imprime la posición de las filas). Copialo a `ver-lecturas.js` en esta carpeta y usá el puerto 8144 (no el 8141, 8142 ni 8143).
- Capa: `reacomodo-tu-plata/reac.js` y `reac.css` con `data-reac="barritas"` y `data-reac-pct="1"`. NO cambiés la capa ni ningún archivo fuera de esta carpeta.
- Diccionario y código de la v8 para leer: `$HC_SCRATCH/idx-v8-leer.html` (HC_SCRATCH=/tmp/claude-0/-home-user/ed6fd163-376d-57e1-9393-593cb13c290f/scratchpad). NUNCA leás ni imprimás la línea `const WEBP=` de `app/index.html`, ni líneas `@font-face` con base64, ni el `outerHTML` de algo con `<img src="data:…">`.
- Imágenes: `python3 /mnt/project-files/diseno/v8-piloto/tanda5/pagina-y-si/herramientas/paneles.py salida.png "Rótulo|a|captura.png|y0,y1"` (a = banda oscura, d = banda índigo; y en px de CSS) y la función `apila` de `/mnt/project-files/diseno/v8-piloto/tanda5/pagina-dudas/imagenes.sh`.
- Teléfono: 440×956, de día. Montos creíbles (salario de ₡1,450,000 o menos). Sin marcas reales en los datos (cambiá «Popular» por «Préstamo personal», como hace `ver-dudas.js`).

## Reglas de la máquina
- NO uses `pkill` ni `killall`: otros agentes comparten Chromium, node y python. Cerrá solo lo que vos abriste.
- `/mnt/project-files/` es una red: rutas absolutas, barra al final en carpetas, no busqués en toda la carpeta, no hagás `cd` ahí en un script largo (corré desde `/home/user`), esperá unos 10 s antes de releer un archivo recién escrito. No hagás `cat` de páginas `.html` armadas.
- Mirá cada imagen con Read antes de darla por buena: que el rótulo calce con lo que se ve, que nada se corte, que no quede nada a menos de 8 px de otra cosa.
- Lo que no probaste se escribe «no probado», nunca como hecho. Sin commits.

## Al terminar
Escribí `NOTAS-lecturas.md` en esta carpeta: una sección por lectura con a, b, c y d; al final, la lista de textos nuevos (ES y EN) y la lista de lo no comprobado. Tu respuesta final: una tabla corta (lectura, dónde sale, propuesta, imagen, texto nuevo sí o no) y cualquier lectura que NO pudiste reproducir.
