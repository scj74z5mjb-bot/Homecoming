# Revisión del arreglo «el doble clic no contesta ¿Pagaste todo?»

16 nov 2026. Pedido de Wil por la directora (06:23Z; Wil eligió «A»). Solo lectura. Rama `claude/project-thread-lni42k`: prueba en 4991d660, arreglo en f0811ca7 (regla 3 de la capa 26: `pay-all` no entra antes de 700 ms después de `pay-confirm`).

## La prueba puede fallar

`pruebas/v8/pagomedias.cjs`, a 320, 390 y 440:
- sin el arreglo (4991d660): 18 de 24;
- con el arreglo (f0811ca7): 24 de 24;
- con el arreglo y MUTANTE=1 (apaga solo la regla 3): 18 de 24.

La capa 26 de `v8/js/` está entera dentro de `app/index.html`.


## Una respuesta a propósito entra

La regla mira solo el tiempo: después de 700 ms, cualquier respuesta entra.
- `pagomedias.cjs`, caso «contestar a propósito a los 900 ms»: entra a 320, 390 y 440.
- Guion `sinc.cjs` (contesta desde el código, sin ratón):

| Espera después de «Anotar el pago» | Sin el arreglo | Con el arreglo |
|---|---|---|
| 0 ms | se anota | frenada |
| 200 ms | se anota | frenada |
| 650 ms | se anota | frenada |
| 750 ms | se anota | se anota |

Una persona no lee la pregunta y contesta en menos de 0,7 s. Si pasara, el toque no hace nada y el siguiente entra.

## No rompe nada más

- `v8/dobleclic.cjs`: 17 de 17 con el arreglo.
- `v725test.py`: falla igual antes y después, en el botón del historial del ahorro (`fund-log`), que no tiene que ver con esto.
- **Ojo con pruebas viejas que contestan en menos de 0,7 s.** Ahora su respuesta queda frenada y el pago no se anota. Lo hacen `cazatest.py` (0 ms) y las de «igual» (`v7104igual`, `v7107igual`, `igual7111`, `igual7112`, `igual7113`, unos 200 ms). Las demás esperan 700 ms o más (`v760test`, `v751/v750-7`, `v7114/p006`, `v725test`) y entran, como el caso de 750 ms. Las de 700 ms justos quedan cerca del borde, pero el clic de Playwright suma tiempo.
  - No corrí todas esas pruebas viejas contra la v8. Si alguna se vuelve a usar con la v8, tiene que esperar 0,7 s o apagar la regla con `window.__v8DobleClicResp = false`.
- `v7109test.py`: no terminó en 15 minutos, ni antes ni después del arreglo. No dice nada.

## Veredicto

El arreglo está bien. La prueba falla sin él (18 de 24) y pasa con él (24 de 24). Una respuesta hecha a propósito entra, y `dobleclic.cjs` sigue en 17 de 17. Queda una nota: las pruebas viejas que contestan en menos de 0,7 s ya no anotan el pago con la v8.

## Cómo llegué aquí

Leí los dos commits y la capa 26. Corrí `pagomedias.cjs` antes y después del arreglo y con MUTANTE=1. Escribí `sinc.cjs` para medir el borde de 700 ms, y busqué en `pruebas/` todas las que tocan `pay-all`. Corrí `v725test.py` y `cazatest.py` (una semilla) antes y después: dan lo mismo. Todo en Chromium, nada en iPhone. Sin revisión independiente, porque el uso va en 97 %.
