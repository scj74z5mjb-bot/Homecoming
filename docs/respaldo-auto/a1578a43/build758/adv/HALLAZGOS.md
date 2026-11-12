# Hallazgos del adversario · v7.58 (proto/v758 @ 76a320f contra 10ded26)

Probado en Chromium y WebKit (Playwright). No comprobado en iPhone real (el gesto de atrás se probó como history.back()).
Sondas en .../adv/w/p*.py; salidas en .../adv/w/.

## Bloquea
Nada confirmado.

## Importante
1. **W3 y W7 no están escritos en el spec.** `v758test.py` p20 falla (5 claves: frase vieja sigue, frase nueva falta en 6l R y en 6l S D9) contra /home/user/Homecoming/docs/HOMECOMING-v7-SPEC.md. La fila de v7.58 dice «En el spec: W3 y W7» y ningún commit de proto/v758 toca docs/. Reproduce: `SOLO=p20 python v758test.py`. Es lo único rojo de v758test (Chromium 21/22, WebKit 17/17 casos de pantalla).
2. **Mensajes de commit:** 19 de 20 commits terminan en `Co-Authored-By: Claude Sonnet 5.5`, no `Opus 5.5` (solo 76a320f lo tiene bien). Además el commit de caché (5f7eaca) no es el último: 76a320f (v734test) va después.

## Menor
3. **Texto que miente con tasa poco clara.** Paso 4, cuando la primera sale por los pagos de este mes y los dos órdenes empiezan por ella: «Con los pagos de este mes, queda de primera tanto por la más pequeña como por la más cara.» / «After this month's payments, it comes first both as the smallest and as the most expensive.» sale aunque la tasa sea «No la sé» (36,48 supuesta) o esté empatada (36 contra 36). T7/W4 arreglaron solo la rama `plain`; `wz4_why_first_month` no tiene variante «vago». Reproduce: p12.py (Prestamo Carro 2,400,000, cuota 500,000, tasa supuesta + Tarjeta 2,000,000 al 30 %). Ya era así en 10ded26.
4. **«Pago al mes» se pierde al tocar un tipo.** En el formulario de «Todas mis deudas» (editar), tocar Préstamo o Tarjeta cambia el rótulo a «Cuota al mes» / «Pago mínimo al mes» (EN «Installment a month» / «Minimum payment a month»): el handler de `#dType` (línea del `case` con `dMinL`) no mira `isOnbDebt`. Reproduce: p14.py.
5. **Nombres juntados por el navegador (D7 y regla 7).** Hoy usa `Intl.ListFormat`: en ES sale «Zapatos, Ropa e Iphone 15…» (no «y» como dice el spec «los nombres van con y»); en EN con 3 sale «Zapatos, Ropa, and…»; en Safari sin ListFormat cae a «Zapatos, Ropa: últimas cuotas…» (sin «y»). No es una clave del diccionario. p4.py.
6. **«36 % al año» contra «36% al año»**: los textos de paso 4 llevan espacio (con «de las que anotaste» también), Tu plan (`plan_aval`, `plan_aval_tie`) no. Preexistente, pero los textos nuevos repiten las dos formas.
7. **Spec contra código en D3:** el spec (l. 982) dice que los cambios de D3 a «Cuando te pagan, en este orden» «quedan sin efecto: esos textos salen de la app», pero v7.58 cambia `mn_order_eb` a «El día de pago, en este orden» (sigue en pantalla en Tu plata). Aclarar con Wilmer; no rompe nada.
8. Pruebas viejas con `[data-action=wiz-pick]` (campostest.py l. 30 y 248, v751/v750-7 y v750-9): ramas muertas, pasan. Limpiar cuando toque.
9. WebKit a 320 px: `.icons` del encabezado llega a 331 px (scrollWidth 331). Igual en 10ded26; no es de v7.58.
10. `tuitest.py` u15 (WebKit, «salto» de 60 px) es inestable: falla 2 de 4 veces con 10ded26 y 1 de 4 con 7.58 (62–67 px contra umbral 60). No es regresión.

## Probado y no se pudo hacer mentir / fallar
- Atrás con dato sin guardar (Ajustes: salario, nombre, horas, lo básico, ahorro, día de pago): pregunta una vez, «Seguir aquí» deja lo escrito, «Salir» cierra sin guardar, dos atrás seguidos no pierden nada, sin cambios o volviendo al valor original («900,000» = 900000, nombre con espacios) cierra sin preguntar; historial coherente (h = niveles). Chromium y WebKit, ES y EN.
- D8: 6 casos con mínimos distintos, compra a cuotas, mínimo 0, saldo 0, y con «Faltan de anotar» (bienvenida): la nota coincide siempre con el `S.budget` que queda; sin cambio no sale.
- D5: Por/Después/Siempre/Pasarme con nombres de 40 W a 320 px, ES y EN, Chromium y WebKit: botones del mismo alto y ancho (280), nada fuera ni cortado; elige y pasa al paso 5 con el método correcto; Atrás vuelve al 4; revisar plan con avalancha guardada pone lleno el tuyo.
- W5 (empate, tres empatadas, tasa supuesta, un solo orden), W6, W8 (480–900 px de alto, 320/390, ES/EN: 0 cruces con v7.58; 4 con 10ded26).
- «de las que anotaste»: Faltan más pequeña, más cara, con cuotas, 2 y 3 reales, ES/EN, 320: los 15 textos salen y no mienten en los casos hallados.
- D7/D10/arreglo 9: 1, 2, 3 compras terminando; nombre con HTML escapado; «debe» con una sola deuda viva y «los otros…» con varias; 320 y 390.
- D3 sin salario: ninguna pantalla ni hoja deja «te pagan/te paguen/Hoy te pagan/when you get paid».
- Paridad ES/EN de claves: 0 de diferencia; sin lookbehind; sin nombres de modelo en archivos.
- Suites contra proto/v758: invariantes, wiztest, iniciotest (k3 pasa con servidor/), v727, v734, cuotas, cambiar, qtest (q10, q35 pasan con servidor/; q38 y q39 necesitan git), cazatest, ttxttest, v725, v729, botones, márgenes, onb, journey, campos, hoy, v710, ach, mathcheck, nombre, paso3, lista (l30 con servidor/), primerusotest, etiquetad, anillo, rtest, ntest, seguridad, v751test (38/38): todo verde menos lo dicho. tourtest tardó 21 min (verde). v740test no se pudo correr (falta arte/ en mi copia).
