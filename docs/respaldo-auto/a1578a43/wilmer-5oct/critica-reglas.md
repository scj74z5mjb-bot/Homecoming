# Crítica de reglas y de verdad · propuestas del 5 oct

Leí las siete propuestas (`videos`, `textos`, `ajustes`, `tour`, `recibo`, `tarrito`, `faltan`), sus maquetas y el código.
Comparé con el spec 6l completo (rama de trabajo @ 86b80be: A, F, G, K–S), ESTADO y CLAUDE.md.
El código lo revisé en dos versiones: e6f8b37, la que probó Wilmer, y la v7.56 (`proto/l-cambiar` @ 1ab6204), que es la base para construir.
Para comprobar corrí la app en Chromium 1194 y en **WebKit 2359**. WebKit quedó instalado el 5 oct a las 22:22, después de que los agentes terminaran.
Mis scripts están en `wilmer-5oct/critica-reglas/`: `busca2.py`, `caso.py`, `wk.py`, `wk2.py`.
**No comprobado en iPhone, en Safari de iOS ni en el visor de claude.ai.** El WebKit de aquí es el de escritorio para Linux, sin dedo: solo sirve para probar la rueda, los clics y el historial.
No toqué `/home/user/Homecoming`.

---

## Lo que bloquea o es falso (arreglar antes de mostrarlo a Wilmer)

### 1. Textos A: «pagás menos en total» es falso en casos que pasan de verdad (regla 10)
- La línea propuesta dice: «**La más cara primero** (la que cobra más intereses): pagás menos en total.» La opción C dice «Pagás menos».
- El motor tiene casos en que la más pequeña primero cobra menos intereses. La app misma lo dice en esas claves:
  - Deudas: `cmp_snow_saves`.
  - Paso 4: `wz4_why_snow_cheaper`, `wz4_why_aval_costs`, `wz4_why_gen_snow_cheaper` y `wz4_why_then_snow_cheaper`.
- **Reproducido en la v7.56** (`caso.py`):
  - Deudas: préstamo de ₡1,880,000 al 36 % con cuota de ₡79,000; préstamo de ₡59,000 al 12 % con cuota de ₡7,000 y póliza de ₡13,000; compra a cuotas de ₡929,000 con cuota de ₡112,000.
  - Pago al mes: ₡279,000.
  - Intereses: ₡455,370 si se empieza por la más cara y ₡445,337 si se empieza por la más pequeña.
  - En la misma pantalla, Deudas dice «Si pagás primero la más pequeña, pagás ₡10,033 menos de intereses en total.» La hoja «¿Por qué este orden?» dice «La más cara primero: menos intereses».
- Es justo la contradicción que molestó a Wilmer. Ya existe hoy, y A la conserva.
- Frecuencia: en 1,266 escenarios al azar con préstamos, pólizas y compras a cuotas salieron 5 casos (`busca2.py`). Con solo tarjetas y préstamos sin póliza no salió ninguno en 4,000.
- La opción B también falla: «No te ahorra nada» es falso cuando empezar por la más cara cuesta más.
- **Arreglo:** decir «casi siempre pagás menos» / «you usually pay less», o quitar la promesa y dejar que la última línea diga el caso propio.

### 2. Dos candados contrarios para la misma causa, sin probarlos juntos
- **Ajustes** descarta fijar el `body` («la causa típica de "saltó arriba"»). Usa `html{overflow:hidden}` más un **guardia de `touchmove` con `preventDefault`**, «como el del recorrido». Escribe: «La guardia del dedo funciona en cualquier versión.»
- **El recorrido** fija el `body` justamente porque ese mismo `touchmove` con `preventDefault` (`tourTM`, en `window`, `passive:false`) **no frenó la página en el iPhone de Wilmer**: es E03, visto en su video.
- O sea, el arreglo de Ajustes se apoya en el mismo mecanismo que, según los otros dos frentes, falló en su teléfono.
- Nadie probó los dos candados juntos. El caso existe: en el paso 2 del recorrido, tocar «Ya pagué» abre una hoja con el recorrido abierto.
- **Antes de construir hay que elegir una sola pieza.**

### 3. Los diagnósticos «comprobados» de E05, E06 y E08 solo valen en Chromium
- **E06** (`wk2.py`, rueda sobre Ajustes, versión e6f8b37, 440×724):
  - En Chromium la página de atrás va de 0 a 875 px.
  - En **WebKit va de 0 a 0**: WebKit sí frena con `contain`, al menos con la rueda.
  - Por eso «Safari le pasa el dedo a Progreso porque la hoja cabe» es una explicación de Chromium. En el iPhone el efecto se ve en el video, pero la causa no está probada.
- **E05 y E08** (`wk.py`):
  - En WebKit, cerrar Ajustes con el atrás del navegador o con `closeSheet()` deja la página en 520 → 520.
  - «Saltar» se desliza en unos 250 ms.
  - La hipótesis «Safari pone la posición guardada al hacer `history.go(-1)`» no se cumple en el motor WebKit. Si pasa, es del iPhone o del visor.
- Una frase de HALLAZGOS ya no vale: «No hay WebKit (la instalación falló)». Ahora sí hay.
- La versión de diagnóstico para el iPhone, recomendada por el frente de videos, sigue siendo lo correcto.

### 4. Recibo, opción A: cambia más de lo que dice
- **a) Choca con 6l R1 a**, que dice: «"Tu mes" nombra un solo lugar… ni pestaña, ni hoja, **ni enlace «Ver tu mes ›»**».
  - A convierte «Ver de dónde sale ›» en un enlace a «Tu mes».
  - La propuesta solo cita la línea «el recibo de Hoy conserva…». Hay que decirle a Wilmer que también cambia R1.
- **b) Atrás pierde el lugar.** «Atrás» vuelve a Hoy arriba, no a la tarjeta. Hoy, cerrar el recibo te deja donde estabas. Eso va contra «volver a donde estabas» (6e8) y contra el brinco que arregla 6l S 7.
- **c) El inglés corto rompe 6l F.** La versión corta en inglés dice «lower your savings **or the extra**». 6l F fija «lo de más» como «what you add on top», no «extra», y 6e7 A reserva «extra» para «Me cayó plata extra».
- **d) No probado con el recorrido.** El paso 3 dice «Tocá «Ver de dónde sale»». Con A, ese toque cambia de pestaña en medio del recorrido. Nadie lo probó.

### 5. Ajustes en pantalla completa tapa el logo y no es «como Armá tu plan»
- `.setpage{position:fixed;inset:0;z-index:19}` cubre el encabezado: el logo, la luna y el engranaje. La maqueta 15 lo muestra.
- Armá tu plan sí conserva el encabezado (se ve en la maqueta 3 de textos).
- Rompe lo que Wilmer decidió en 6l N: el logo lleva a Hoy desde cualquier lugar.
- Cambia lo decidido en 6l A F5 y 6l Q 16a (Ajustes como hoja) y no lo dice. Va primero al spec (regla 1).

### 6. Recorrido: cambia 6l G sin decirlo, y presenta como hecho algo sin probar
- **Duración.** El viaje pasa a 450–700 ms. 6l G pide 250–350 ms. La propuesta lo llama «lo pedido», pero Wilmer pidió que la página se mueva sola, no un tiempo. Primero va al spec 6l G, y `tourtest` cambia en el mismo commit.
- **«Volvió sola».** A Wilmer se le dice «Después volvió sola» (paso 1).
  - El frente de videos lee esos mismos segundos como otro gesto del dedo.
  - `mov-tour.txt` muestra tres tramos de ida y vuelta entre 2,27 y 3,13 s que paran de golpe en el fondo de la página.
  - Ninguna de las dos lecturas está probada. Hay que decir «no sé».

---

## Medio

7. **E12 de videos es falso.** `rem_hint` en inglés dice «**Adds** a reminder…», y `why_mine` dice «With your debts, **it starts** with…». Las dos frases van en tercera persona, no en «tú». Cambiar a «Agregá» cambia el sentido y rompe la paridad con el inglés (regla 7). Si la frase se lee ambigua, hay que reescribirla en los dos idiomas.
8. **E10 de videos se equivoca de nivel.**
   - La tabla dice «Sí (está en el arte)», pero su propio detalle y el frente del tarrito dicen que la causa es la conversión a noche.
   - Dice que es el nivel 70 (`JAR_LV` 0,697). En la captura de Wilmer la boca está tapada y la nariz libre: es el nivel 63 % (`jarL5`), como prueba el tarrito.
   - Su propio `tarro-nivel-70-night.png` tiene la nariz tapada.
9. **Textos, compra a cuotas.**
   - La frase (a) reemplaza una línea que 6l A (Minicuotas) cita palabra por palabra. Va primero al spec, y la propuesta solo lo dice para «¿Cuál me conviene?».
   - Esto no tiene fuente: «tasa cero, minicuotas, Credix casi siempre vienen dentro de una tarjeta».
10. **Textos, `plan_aval`.**
    - La versión propuesta conserva «la que cobra más intereses». Con 3 deudas o más, empate arriba y órdenes distintos, eso es falso: está anotado en 6l S como A-2 y su texto espera en la tanda 3 (11b), sobre `topUnclear`, que ya está en la v7.56. Hay que coordinarlo con 11b.
    - «Sin lo que te llega al mes» no calza con lo que propone D3/`SW_NEUTRO`: «Sin ingreso» / «With no income».
11. **Ajustes, el dato en blanco y el último botón.**
    - Cambiar el color del dato cambia cómo se ve la «puerta única» (6l A F4). Va al spec.
    - De día el dato queda tinta, no blanco: Wilmer dijo «blanco» y tiene que confirmarlo.
    - «Atrás» debajo de «Borrar todo» va contra 6l A F5 y B.4, que piden «Borrar todo» de último.
12. **Base vieja.** Todo se hizo sobre e6f8b37, pero se construye sobre la v7.56.
    - Revisé y no cambiaron: `closeSheet`, `navSync`, `navLevels`, `startTour`, `endTour`, `tourGo`, `tourScroll`, `transition`, `payConfirm`, `shWhy`, `vToday` y `moneyTop`.
    - Sí cambiaron `TIPS.savings` (6l R: el paso 2 ilumina `#payOrder`) y `cueCheck` (D2).
    - El parche del recorrido tiene que rehacerse sobre esa base.
13. **Maquetas ilegibles en el iPhone.**
    - `videos/evidencia/E01–E03, E05–E12`: miden 952 px con dos teléfonos lado a lado. La letra de la app queda en unos 6–7 px.
    - `tarrito/antes-despues-progreso-noche.png`: mide 2460 px con dos teléfonos. Unos 8 px.
    - Las demás se leen bien. Son de una columna: textos a 780 px, ajustes a 704–944, recorrido a 860 y recibo a 828. Ninguna rotula «Hoy» la versión actual.
14. **Faltan.**
    - La tabla de fuentes no evalúa el Código de Trabajo, art. 168, ni GOV.UK o Debt Payoff Planner.
    - «Al barbero no le aplica: no recibe aguinaldo» se dice como hecho, pero es un supuesto.
    - En el punto 12, «la semana a la vista en Tu plata» ya existe en 6l R.
    - El texto nuevo del punto 12 toca la misma pregunta que D3/`SW_NEUTRO`.

## Bajo

15. **«Solo si te ahorra una semana ({week})».**
    - El motor redondea las horas (`Math.round(diff/hourly())>=40`), así que sugiere la más cara desde 39,5 h.
    - Con ₡8,382 por hora, un ahorro de ₡332,000 ya la sugiere, aunque es menos que ₡335,260.
    - El «solo» hace más visible ese borde.
16. **Tarrito.**
    - El agente escribió `herramientas/__pycache__/tarrito_v736.cpython-311.pyc` en el repo a las 22:06:31. Git lo ignora y no hace daño, pero el encargo decía «NO modifiques nada». Lo declaró.
    - El prompt pide el vidrio «#DBE5F1 como el vacío», pero el vidrio aprobado mide ≈ #D7E7F8 (su propia muestra: 215, 231, 248).
    - La línea del spec que cita no es la que está escrita en 6e9 G (línea 586: «dentro de las monedas todo queda como de día»).
17. **Falta «no comprobado en Safari ni en el visor de claude.ai».** Textos, tarrito, recibo y faltan dicen solo «no comprobado en iPhone». La regla de ESTADO 7b, del 5 oct, pide los tres.
18. **«Hoy» en el texto.** En la prosa para Wilmer se usa «hoy» para la versión actual, por ejemplo en el recorrido: «hoy 0,3», «hoy: «¿Hiciste…»». Se confunde con la pestaña Hoy. Mejor «antes».
19. **Revisión independiente.** Ninguna propuesta pasó por `revisor-entrega` (regla 12). Las pruebas nuevas del tarrito, el recorrido y Ajustes las diseñó el mismo agente que hizo el cambio.
20. **Ya pasado del máximo.** La hoja actual de «¿Cuál me conviene?» ya tiene 76 palabras, contra el máximo de 70 de 6l A.

---

## Lo que comprobé y está bien

- **Textos:**
  - Existen todas las claves que nombra (`why_*`, `plan_aval`, `wz_cuo_note`, `wz_type_cuo_h`, `order_*`).
  - El diccionario tiene 862 = 862 claves en e6f8b37 y 863 = 863 en la v7.56.
  - Con el ingreso en 0 siempre sugiere la más pequeña (`recA` pide `hourly()>0`), así que `why_rule_nosal` hoy miente.
  - La negrita dentro del diccionario ya se usa (`wz2_fact`, `wz5_month`), y `wz_cuo_note` va como HTML.
  - `shWhy` usa `wiz.pick`: «Tu plan empieza por {name}» nombra lo elegido, no lo sugerido.
- **Ajustes:**
  - Existen `ob_back` («Atrás» / «Back»), `sh_settings_h` y `save`.
  - `--text` es #F6F1E7 de noche y #252B3A de día.
  - `.door` usa `--accent` y `.val` no tiene color propio.
  - Está `html,body{height:100%}`, lo que explica el salto si se oculta `body`.
- **Recorrido:**
  - `tourI=-1` solo aparece en `endTour`.
  - Los textos del paso 2 en español y en inglés coinciden con los de la app.
  - El paso 2 ilumina `[data-action=pay]`.
- **Videos:**
  - `transition()` no mira si hay una hoja abierta: la causa de E01 se sostiene.
  - Está `scrollRestoration='manual'`.
  - La etiqueta «Esto pag…» no está cortada: el iPhone tenía la página ampliada con los dedos.
- **Recibo:**
  - Existen las claves que nombra.
  - Ya hay un toque que cambia de pestaña: el paso del aguinaldo (`data-scroll="agui"`).
  - Las cifras 13/36 y 35/36 están en SINTESIS-R2.
- **Tarrito:**
  - `masa`, `col`, `dentro` y `noche_lleno` hacen lo que dice.
  - La captura de Wilmer es el 63 %.
  - No hace falta pedir imágenes nuevas para los dos tonos.
- **Faltan:**
  - La encuesta sí ofrece pagar «US$2.99» por el «registro automático de tus correos del banco».
  - `sy_install` es el único texto que pide instalar.
  - En «Ya pagué» los intereses arrancan en 0; es la decisión 6e5 D, pendiente.
- **Reglas:**
  - Regla 8: ni el puntito del recorrido (círculo de CSS) ni la conversión del tarrito (cambiar colores de píxeles) dibujan ilustraciones.
  - Regla 7: todo texto nuevo trae español e inglés. Las excepciones son el punto 4c y el 7.

## Cómo llegué aquí

- **Supuse** que la base para construir es la v7.56 y que el spec que manda es el de la rama de trabajo (86b80be), que es más nuevo que el de `proto/l-cambiar`.
- **Pesé más** lo que dice algo falso a Wilmer (puntos 1, 4c y 7) y lo que se contradice entre frentes (punto 2) que el estilo.
- **Dudas:**
  - WebKit de escritorio no es iOS. La rueda no es el dedo. Mis resultados del punto 3 bajan la confianza en una causa; no prueban otra.
  - Los 5 casos de 1,266 del punto 1 son raros, pero alcanzables: el préstamo con póliza es común en Costa Rica.
- **Sesgos:**
  - Soy el mismo modelo que escribió las propuestas.
  - Busqué errores a propósito, así que lo que está bien quedó más corto.
