## Lo que no apliqué de la crítica, o apliqué distinto (con el motivo)

Aplicado tal cual: los cinco huecos de la sección 3 (c01–c05, c08 como l24–l29), la guardia de la bienvenida (c06) y «se toca» (c07), el campo del día del paso 1 (sección 4) y las dos fragilidades que se podían cerrar sin adivinar (tiempos de D2 y la frase de D3). Lo demás:

1. **l22 `ok_antes_de_6_5s` → `info_`:** no lo pasé a `info_` sin más. Con la clave en `info_`, una corrida lenta haría fallar `ok_subir_la_trae` con un arreglo correcto (pasados los 6,5 s la píldora se va de verdad), y ese rojo se seguiría leyendo como un valor. Apliqué la otra opción de la crítica: «antes de los 6 s» decide si el intento cuenta; si no cuenta, se repite, y a los 3 sale `inconcluso`.
2. **c06 y c07 como archivos aparte:** van dentro de l23 y l21, que es la alternativa que la misma crítica ofrece. Tienen la misma preparación y la misma frase del spec; c07 usa la espera de 8 s de l21 en vez de repetirla. l21 y l23 siguen fallando con 475c08b; la guardia nueva de l23 pasa con 475c08b.
3. **c07 mira un solo momento (7,6 s):** el vigía mira toda la ventana de 7,6 a 8,6 s y también después (bajar y subir, tema, tamaño). Con el mutante transparente (mD2a), al subir la píldora volvía a verse un instante: eso también cuenta.
4. **c08 con el reloj de Python:** pasa al reloj de la página, y solo vale si se entró a Progreso entre 1,7 y 6 s después de Deudas. Con Python lento, el reloj único de Deudas podía sonar antes de entrar a Progreso, y el mutante pasaba sin que nadie lo notara.
5. **c04 con la frase literal «hasta que te paguen el 24.»:** l27 la busca sin esas palabras, como l05. La misma crítica dice que D3 las cambia en v7.58.
6. **c05 solo en Deudas:** l28 suma Armá tu plan (corregir en el paso 1). «La siguiente» vale en los dos lugares (l18 y l19), y la forma equivocada también.
7. **c01 y c02, «la línea de la más pequeña»:** además de mirar cómo empieza, l24 y l25 la comparan con la línea de «La más pequeña primero». Con compras a cuotas, esa línea es otra («…la más pequeña sin contar las compras a cuotas…»), y es la que pide el spec.
8. **«l04 depende de «hasta que te paguen»» (sección 5):** no es así. l04 pide que no estén «Nada más que hacer» ni «en total» y que la tarjeta diga solo el título. D3 no le cambia nada. Solo dependían l05 y c04, y ya no.
9. **Esperas fijas de 150–900 ms:** no las cambié (la crítica tampoco lo pide ahora). Es el patrón de toda la suite, y cambiarlo es otra tanda. Lo que agregué: `REPETIR=1` en el corredor, para saber si un rojo es estable antes de leerlo como valor.
10. **`terminar_wiz` y D5:** no lo cambié. D5 todavía no existe; tocarlo ahora sería adivinar su DOM. Queda en «Riesgos», para v7.58.
11. **l16 (c), el préstamo al 0 %:** sigue como `ok_`. La crítica pide confirmarlo, no quitarlo: es lo que dicen las palabras y lo que hace plan-final. Si Wilmer dice otra cosa (D-3), se quita.
12. **D-1 a D-4:** no se prueban. Son preguntas del spec, y una prueba decidiría por Wilmer. Van en «Dudas del spec».
