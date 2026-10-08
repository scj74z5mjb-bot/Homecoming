> **Quién la escribió:** el agente `revisor-entrega` (el grande), unos 29 pasos (se cortó una vez por el límite de gasto de la organización y retomó). No escribe archivos: la coordinación la guardó tal cual.

# Revisión de la página de decisiones (8 oct 2026)

**Retomé después del corte por el límite de gasto y terminé la revisión.** Usé unos 29 pasos. No cambié ningún archivo y no hice commits. Mis guiones y capturas quedaron en `/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad/rev-presu-pagina/`.

## Resumen
1. La página arranca bien dentro del esqueleto del visor (doctype, charset, `viewport-fit=cover`, `body{margin:0}`). La miré a 320, 390 y 414 px, de día y de noche: no da errores de consola, nada se sale y pesa 0,91 MiB.
2. «Copiar mis decisiones» funciona en Chromium y en WebKit de Playwright. Copia «1b · 2b · …» y una línea con los nombres cortos, y lo elegido se mantiene al recargar.
3. Corrí `probar.py` con todo, sabotajes incluidos: las 13 pruebas pasan y cada sabotaje falla como debe. Lo que dice el constructor sobre las pruebas es cierto.
4. Las 15 recomendadas coinciden con la línea del informe. No se cuela ninguna tachadura ni «[corregido…]» en lo que ve Wilmer. La página no nombra a Wilmer, no trae rutas ni nombres de modelos, y la línea `const WEBP=` no está (0 líneas).
5. **Hay una cuenta que no cuadra en 6c.** La lista resta ₡450,000 y ₡243,000 a ₡650,000, pone «Imprevistos ₡30,000» sin «−» y termina en «No alcanza por ₡13,000». Así el colchón suma como si fuera plata que entra.
6. **9b está dibujado con otro ejemplo que 9a.** 9a usa dos pagos iguales. 9b usa un solo pago al mes, y entonces muestra «Entra ₡0» y «Pasá ₡677,104 de la otra quincena». La recomendada se ve rota.
7. En 10c, dos montos iguales de ₡300,000 salen con 21 % y 20 %.
8. En 11c no se ve el «No lo recomiendo» del informe: está en `dibuja`, y la página no muestra ese campo.
9. Tres cosas que dijo el constructor no son exactas: la caja punteada del precio en 11b no es la única (9c tiene otra), la escala a 320 es 0,615 y la letra va de 7,5 a 10,5 px, no «unos 9».
10. Nada está comprobado en un iPhone, en Safari real ni en el visor de claude.ai.

## Veredicto
**Se puede publicar después de arreglar 6c y 9b.** Son arreglos de minutos en la maqueta o en la nota. Si se publica sin arreglarlos, hay que decirle a Wilmer, en la nota de cada una, qué muestra esa cuenta. Además, decir: «no comprobado en iPhone, Safari ni el visor de claude.ai».

## Bloquea
- **6c: la cuenta que se ve no cuadra (regla 10).**
  - Lo que se ve: «Te llega al mes ₡650,000 · Lo básico −₡450,000 · Tus deudas −₡243,000 · Apartá tu ahorro: lo que puedas · Imprevistos ₡30,000 · No alcanza por ₡13,000». El número grande de arriba también dice ₡13,000.
  - Si Imprevistos es una salida, la lista da −₡73,000. Si «se come el colchón», vuelve a −₡43,000.
  - El ₡13,000 solo sale sumando el colchón como si entrara. El informe no da ese número: dice «"No alcanza" sale solo cuando se pasa de él», y el monto queda abierto.
  - Dónde: `mockups.js:150` (`M['6c']`) y la nota en `decisiones.json:576`.
  - La prueba «cuentas» no mira 6c: revisa 2b, 9a, 8b y 10a–c.
  - Arreglo: mostrar ₡43,000 con «−₡30,000», o decir en la nota que el número depende de una regla del motor que todavía no existe.

## Arreglar
1. **9b (recomendada)** — `mockups.js:238`, `decisiones.json:842`.
   - La primera quincena dice «Entra ₡0 · Sale −₡677,104 · Queda −₡677,104 · Pasá ₡677,104 de la otra quincena». La segunda dice «Entra ₡1,450,000 … Queda ₡718,396».
   - Es el ejemplo con un solo pago al mes (el 24), mientras 9a usa dos pagos de ₡725,000. Además, pasar plata del 16 al 15 del mismo mes es imposible en el tiempo.
   - La nota de 9b está vacía. Hay que usar el ejemplo de 9a con una quincena que no alcance, o decirlo en la nota.
2. **10c** — `mockups.js:38` (`lrRound`) y `:281`.
   - «Casa ₡300,000 · 21 %» y «Resto de lo básico ₡300,000 · 20 %» en la misma leyenda. Es el reparto que hace que los porcentajes sumen 100, pero se ve como un error.
   - Además, la pantalla de atrás no muestra la lista de 10a, aunque la opción es «10a más la dona».
3. **11c** — `decisiones.json:1076`.
   - El «No se recomienda: es la trampa suave que más pega en este público» está solo en `dibuja`, y `optHTML` (`plantilla.html:289`) no pinta ese campo. Wilmer ve 11c sin la advertencia. Pasarla a `nota`.
   - Lo mismo pasa con «Cambia el motor» de 6c y con el tamaño del cambio de 9a.
4. **8a** — `mockups.js:176`, `decisiones.json:648`.
   - «6 MESES · nov ₡1,450,000 ₡41,292 · dic ₡1,450,000 ₡41,292»: iguales, y el informe dice «con diciembre y enero distintos».
   - Encima, la pareja (Ana ₡425,000 por quincena y Luis ₡620,000 al mes) suma ₡1,470,000, no ₡1,450,000.
5. **5c** — `mockups.js:125`.
   - Las filas no tienen flechitas, y el informe dice «Las flechitas siguen pegadas al nombre (punto 29)».
   - Nunca se ve «Pagado ✓», que el informe nombra como estado.
   - Las filas ocupan más o menos la mitad del ancho y «Tarjeta BAC» se parte en dos renglones (captura a 390).
6. **14b** — `decisiones.json:1242`. El sticker que se pone en el pago es «Una semana de trabajo», que es de horas, no uno de deuda pagada. La nota dice que es ilustrativo, pero puede confundir. Mejor un sticker de deuda o decirlo.
7. **Lo que dice el constructor, al revés de lo que se ve:**
   - «La única caja punteada es el precio en 11b» es falso: 9c tiene otra («Sin cambios: la quincena espera a la beta», `caja()` en `mockups.js:32`).
   - «Escala 0,6, unos 9 px»: medí 0,615. La letra dentro de los teléfonos a 320 px es casi toda de 10,5 px, con 236 textos de 8,5 px y un mínimo de 7,5 px (sin contar SVG).
8. **12c** lleva la etiqueta «Rediseño» (`decisiones.json:1137`), pero el informe solo llama rediseño a 1b, 1c, 2b, 2c, 3b, 4b, 4c, 5c, 6b, 6c, 7b y 7c (l. 32). Es dudoso; o se quita o se dice el criterio.
9. **No se puede rearmar desde el repo.**
   - `build.py:242` busca `datos-app.json` en la carpeta del repo, y ese archivo no está ahí: vive en el scratchpad.
   - Lo mismo `presu-v760.html`, `diccionario.json`, `presu-pro-v760.html` y la captura de noche del PRO (`presu-antes-extra/`).
   - El encargo pide «si la revisión cambia algo, se toca solo el JSON». Si se borra el scratchpad, ya no se puede rearmar.
10. **Menores:**
    - `decisiones.json:3` dice «commit ca2311f» y el informe va en 6bfc17e. No se ve en pantalla, pero la frase «corregido tras la revisión» queda dentro del HTML.
    - `decisiones.json:7` dice «la pantalla de la app v7.60», pero lleva encima `lenguaje.css` de N.
    - **13b y 13c, dudoso:** las dos dejan «homecoming No. 12». El informe en 13a separa el «número de sticker» como otro elemento, y 13c dice «sin número».
    - `plantilla.html:104` usa `rgba(20,22,30,.5)` para oscurecer detrás de las hojas. Es el único color de la página que no está en la app (la app usa `rgba(12,15,24,.62)`).

## Comprobé y está bien
- **Las opciones contra su texto en el informe.** Revisé 1a, 1b, 1c, 2c, 3b, 4b, 5a, 5b, 5c, 6a, 6b, 6c, 7b, 8a, 8b, 8c, 9a, 9b, 9c, 10a, 10b, 10c, 11a, 11b, 11c, 12b, 12c, 13b, 13c, 14b, 14c, 15a, 15b y 15c.
  - Fuera de lo de arriba, dibujan lo que el informe describe.
  - 11b: puerta dentro de «Lo básico», precio en caja punteada, «Ver el PRO» y «Ahora no» del mismo tamaño y color, y la condición «No alcanza / desde 6b» dicha.
  - 12b: «Faltan 115 h para Un mes de trabajo.» y la barra dentro de la fila.
  - 13b: «faltan ₡600,000», sin línea en la marca del tarrito.
  - 13c: sin «8 de 26».
  - 15a–c: lugar del «?».
- **Etiquetas.** «Recomendada» coincide con la línea del informe. «Cambia texto» calza con el informe. Los textos que inventó la maqueta (8c, 10c, 11b) llevan «Texto de la maqueta». Donde falta el inglés, la página dice «El informe no trae el inglés.»
- **Regla 8.** El único SVG que dibujan los guiones es la dona de 10c: círculos con `stroke-dasharray` que salen de los datos, con la misma geometría que el anillo de la app. La franja, la mesa, el tarrito y los stickers son imágenes y marcado de la app v7.60. No encontré figuras dibujadas con código que imiten objetos.
- **Privacidad.** No hay `.xlsx`, ni «Wilmer», ni rutas `/tmp`, `/home` o del scratchpad, ni nombres de modelos: las 7 veces que aparece «GPT» están dentro de base64. Los montos inventados (grupos de 8b que suman ₡800,000, lo gastado en 8c, el colchón de 6c) están dichos en su nota. La pareja Ana y Luis (₡425,000 y ₡620,000) sale del ejemplo de `presupuesto.html` v7.60: lo verifiqué.
- **El visor imitado.**
  - Chromium a 320, 390 y 414, día y noche: el ancho de la página es igual al de la pantalla, ningún teléfono se sale, los botones fuera de los teléfonos miden 44 × 44 o más, las 34 imágenes cargan y no hay errores.
  - WebKit a 320 y 390, día y noche: sin errores, y copiar muestra «Copiado».
  - Las capturas «antes» van en una tira que se desliza de lado (`overflow-x:auto`). Es a propósito y no rompe la página.
- **Lectura.** Miré a 390 de día y a 320 de noche, de cerca: se lee bien, también de noche.
- **`lenguaje.css`.** Sale de `extraer_lenguaje.py`, que toma de N solo las reglas con prefijos fijos (franja, cajitas, barras de 18 px, «?», flechitas) y dice «Nada se escribe a mano». En `lenguaje.css` no hay colores escritos a mano: todo son tokens de la app.
- **`git status`** limpio. Nada nuevo dentro de `app/`.

## No pude comprobar
- **iPhone, Safari real y el visor de claude.ai.** WebKit de Playwright no es un iPhone. Dentro del iframe del visor el portapapeles puede estar bloqueado: el respaldo que deja el texto seleccionado lo prueba `probar.py` en Chromium, no en el visor.
- **Que `lenguaje.css` sea LENGUAJE.md «y nada más».** No comparé contra la maqueta N misma, porque no la abrí. LENGUAJE.md se titula «borrador, 7 oct».
- **Que ningún monto se parezca a los del Excel.** Por regla no se abre.
- **Que la página no le atribuya a Wilmer algo que no dijo.** Solo vi que no aparece su nombre. No leí las 15 líneas «Ya está decidido» una por una contra sus palabras.

## Cómo llegué aquí
- **Supuestos:** que el informe vigente es el de 6bfc17e y que el HTML del scratchpad (20:32) es lo que se va a publicar.
- **Qué pesé más:** comparar el texto de cada teléfono, sacado de la página, contra el informe, y mirar con mis propios ojos 12 opciones de día y de noche, más que confiar en las pruebas del autor. Volví a correr sus sabotajes: lo que dice de las pruebas es cierto, pero «cuentas» solo mira seis maquetas y no ve 6c, 9b ni 8a.
- **Dudas:** 6c depende de una regla del motor que el informe deja abierta. Puede que el autor la interpretara de buena fe. Lo marco como «bloquea» porque lo que se ve no cuadra.
- **Sesgos posibles:** como revisor busco errores y puedo inflar cosas chicas. Por eso 12c, 13b–c y el color de las hojas van como menores o dudosos.
