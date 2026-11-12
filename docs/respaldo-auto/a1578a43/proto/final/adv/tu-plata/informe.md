# Adversario F6: bolsa de plata con el símbolo de la moneda

Prototipo: `.claude/worktrees/union/app/index.html` (proto/union). Comparado con la v7.51 (`v751.html`).
Scripts: `f6.py` (23 monedas, de día y de noche, activa y apagada, 390 px a 3x), `f6b.py` (cambiar la moneda en Ajustes › Más, recargar, inglés, 320 px), `f6c.py` (ícono apagado a 2x, como iPhone SE). Resultados: `f6.json`.

## Lo que resistió
- Las 5 monedas que se pueden elegir (₡ → ¢, $, €, £, MX$ → $) y también ¥ se ven completas, centradas en la panza (caja del glifo 9,4–14,9 sobre 24) y legibles a 26 px, a 2x y a 3x, de día y de noche, activa y apagada. Capturas: `hoja-bolsas.png`, `nav-*-00..05-*.png`, `ico-2x-*-apagada-zoom.png`.
- El símbolo usa el color de la pestaña (`currentColor`). Contraste: apagada de día #53596A sobre #F6F1E7 y de noche #CFD2DC sobre #202532; activa de día #304DB5 sobre #DBE5F1 y de noche #B5C6FF sobre #343F60. Todas pasan con holgura.
- No se confunde con las otras pestañas: casa, tarjeta, bolsa y barras tienen siluetas distintas.
- El lector de pantalla lee solo «Tu plata», o «Money» en inglés: el SVG lleva `aria-hidden`. Snapshot de accesibilidad: `button "Tu plata"`. El símbolo sí aparece en `innerText`, pero ningún código lee el texto de la barra.
- Cambiar la moneda en Ajustes › Más cambia el ícono en ese momento, con la hoja abierta (¢ → € → $). Recargar lo mantiene.
- A 320 px en inglés no se sale nada (`nav-320-en-mx.png`). En la bienvenida la barra no se ve. Ningún error de consola.

## Hallazgos
### M1 · MENOR · del prototipo: una moneda que no está en Ajustes da un símbolo sin sentido o una bolsa vacía
`okFile` y `okShared` aceptan cualquier moneda de 1 a 5 caracteres que pase `/^[^\s\d<>&"'`=]{1,5}$/`. Así llegan por archivo o desde otro teléfono. `curSym()` toma el primer carácter que no sea letra latina:
- «Fr.», «Rs.» o «Bs.» → «.»: la bolsa se ve vacía (`nav-*-08-*.png`).
- «S/» → «/»; «-» → «-»; «%» → «%».
- «CHF» → «C», que dentro del círculo de la bolsa parece «©» (`nav-*-07-*.png`).
- «💰» → el emoji a color dentro de la bolsa: no respeta el color de la pestaña, ni de día ni de noche (`nav-*-18-*.png`).
- «🇨🇷» → una C en un cuadro (`-19-`).
- «​$» (invisible adelante) → bolsa vacía (`-20-`).
- «e» + tilde combinante → solo la tilde (`-21-`).
- «د.إ» → «د», porque el filtro solo conoce letras latinas.

Cómo reproducirlo: en la consola, `S.cur='Fr.';render()`. O restaurar un archivo con `"cur":"Fr."`.
Hoy esto no se alcanza desde la interfaz: solo con un archivo editado a mano o con otra versión. Por eso es MENOR.
Arreglo sugerido: una tabla cerrada `{'₡':'¢','$':'$','€':'€','£':'£','¥':'¥','MX$':'$'}` y, con cualquier otra moneda, la bolsa sin símbolo.

### M2 · MENOR · del prototipo (texto del spec): ¥ está en el spec pero no se puede elegir
El spec 6l F6 nombra «¥», pero en Ajustes solo están ₡, $, €, £ y MX$, igual que en la v7.51. ¥ solo llega por archivo. Sugerencia: quitar ¥ del spec, o agregarlo a los chips con su decisión.

### Nota · no es defecto
«$» sale igual con dólares, MX$ y R$. Es lo que pide el spec.

## Ya pasaba en la v7.51
La misma validación de `cur` (1 a 5 caracteres raros) ya existía, y `money()` ya mostraba esas monedas tal cual. El prototipo solo las suma al ícono.

## Sin BLOQUEA
