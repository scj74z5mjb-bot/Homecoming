# ¿Es rentable? Los tres modelos lado a lado

Wilmer, 14 oct 2026, 2:33 p. m. CR (20:33Z): «ok y tablas con el mensual? pensé que estábamos viendo todos los escenarios. O sea estoy confundido en este momento.» y «necesito aclarar bien todo por que si no solo termino la idea y luego sigo si no va a ser rentable».

Todas las cifras salen del modelo de la calculadora (`docs/tablero/calculadora-pro.html`, bloque `modelo`, probado con `calculadora-prueba.py`; en modo tienda esa prueba cubre solo el anual, y el mensual y el único los recalculó aparte el revisor). Modo app nativa: la tienda se lleva 15 % del precio sin IVA; Apple US$99 al año (de memoria, sin comprobar); 12 versiones al mes; dominio .com de US$15 al año; ₡500 por dólar.

## 1. Cuántas personas tienen que usar la app

Con 2 % de ellas pagando y tus herramientas de US$138 al mes:

| Modelo | Para quedar tablas | Para ganar ₡100.000 al mes |
|---|---|---|
| Anual ₡14.000 | 4.750 | 10.620 |
| Mensual ₡1.950, si la gente paga 6 meses | 5.680 | 12.700 |
| Mensual ₡1.950, si paga 9 meses | 3.680 | 8.450 |
| Mensual ₡1.950, si paga 12 meses | 2.760 | 6.250 |
| Pago único ₡18.000, primer año | 3.580 | 8.240 |
| Pago único ₡18.000, años siguientes | 7.600 | 16.950 |

«Tablas» = lo que entra cubre la operación y las herramientas. No cuenta impuestos de renta, contador, abogado ni tu tiempo.

## 2. Lo que pesa son las herramientas, no la app

Lo que cuesta mantener la app viva (servidor, dominio, cuenta de Apple, correo): **unos ₡7.250 al mes con 1.000 personas** y unos ₡14.250 con 5.000.

Para quedar tablas, con 2 % pagando, según cuánto gastás en herramientas:

| Herramientas al mes | Anual | Mensual 6 m | Mensual 12 m | Único, año 1 | Único, después |
|---|---|---|---|---|---|
| US$0 (supuesto: al terminarla, las herramientas bajan a cero) | 280 | 330 | 170 | 220 | 430 |
| US$58 (Claude de US$20) | 2.330 | 2.780 | 1.240 | 1.810 | 3.620 |
| US$138 (lo de ahora) | 4.750 | 5.680 | 2.760 | 3.580 | 7.600 |

Con 5 % pagando, en vez de 2 %: con US$58, 770 / 930 / 470 / 600 / 1.450; con US$138, 1.850 / 2.210 / 1.040 / 1.440 / 2.870.

## 3. Por qué el mensual sale peor o mejor que el anual

Por cada persona que paga, después de IVA y tienda, queda:
- anual ₡14.000: **₡10.531 al año**;
- mensual ₡1.950: ₡1.467 al mes. Con 6 meses son **₡8.801**; con 12, **₡17.602**.

O sea, el mensual le gana al anual si la gente se queda más de unos 7 meses y pierde si se va antes, **siempre que pague la misma parte de la gente en los dos, cosa que no sabemos.** Ojo: 12 meses de ₡1.950 son ₡23.400 al año, mucho más que ₡14.000; es probable que a ese total pague menos gente. **Nadie sabe hoy cuántos meses se queda la gente.** Los ₡1.950 son una suposición mía (copia la proporción de Zaldo); no es precio decidido.

## 4. Lo que no se puede saber todavía

- **Cuánta gente va a usar la app.** Es el número que más pesa y no hay dato. Diquis, una app tica parecida, decía tener «medio centenar de usuarios» (su fundador, El Financiero, jun 2026; nadie lo verificó). Pesa poco: Diquis estaba en Android desde el 13 de mayo, o sea que tenía semanas. Solo recuerda que llegar a miles de personas en Costa Rica no es automático.
- **Cuántas pagan (2 % es una referencia de apps de EE. UU., de segunda mano) y cuánto tiempo se quedan.**
- La beta con 5 a 8 personas sirve para entender razones; no mide ninguno de estos tres números.

## 5. Lo que muestran las cuentas

1. Mantener la app viva es barato. Con la app terminada y sin herramientas, cuesta de unos ₡5.000 a unos ₡15.000 al mes, según cuánta gente la use (hasta 5.000 personas). Sale de tarifas de Netlify sin confirmar y de Apple de memoria. Con tus herramientas de hoy (US$138), si nadie paga, perdés unos ₡74.000 a ₡76.000 al mes (con 0 a 1.000 personas usándola).
2. Lo caro es construirla: tus herramientas (US$138 al mes) y tu tiempo. Ese gasto ya lo estás haciendo, cobre o no cobre la app.
3. Con 2 % pagando, para que la app te devuelva las herramientas hacen falta miles de personas usándola; con 5 % y US$58, de 470 a 1.450. Para cubrir solo la operación, unos cientos.

## Cómo llegué aquí

- Todas las cifras salen de un modelo probado contra el script de la proyección y contra una cuenta hecha aparte; los supuestos son los mismos de `proyeccion-pro.md`.
- La comisión de la tienda (15 %), Apple (US$99) y el IVA (13 %) son de memoria, sin comprobar.
- Conversión, meses del mensual y renovación son supuestos. La misma conversión se usa con cualquier precio y forma de cobro, y no es cierto.
- Sesgo: la referencia de conversión es de apps de EE. UU.

## Revisión

- 14 oct, 20:37–20:39Z: revisión independiente con su propio script; todas las cifras calzan. «No se entrega todavía» por tres frases que decían más que las cifras (lo que se pierde si nadie paga, el mensual contra el anual sin la condición de igual conversión, «lo que sí se sabe»), lo de Diquis sin matiz y un supuesto sin marcar. Esta versión los atiende; sin otra revisión.
