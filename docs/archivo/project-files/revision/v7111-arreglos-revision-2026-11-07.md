# v7.111 · los arreglos de A1 y A2 · Revisión xhigh, 7 nov 2026

**Pedido.** La directora, 02:31Z: Wil contestó «Si arregla» (02:30:45Z). Revisar los arreglos de App en `proto/v7111` @ b58afeb6 con los mismos 1,800 estados. Solo leí. Informe anterior: `v7111-revision-xhigh-2026-11-06.md` (sobre b672fa5b).

## Veredicto

**A1 y A2 quedan en verde.** Las pruebas que fallaban con b672fa5b pasan con b58afeb6. La tarjeta y la hoja siguen dando lo mismo, al colón, en los 1,800 estados.

## A1 · «Solo el mínimo» (spec 6bj.1, c1ecca29)

`comparar_arreglo.py`: los 1,800 estados de antes, cargados en b672fa5b y en b58afeb6 con el mismo reloj.

| Comprobación | Medidas | Fallan |
|---|---|---|
| `minVsPlan()` nuevo = mi copia arreglada (la de mi informe) | 1,800 | 0 |
| Ningún ahorro < 0 | 1,095 | 0 |
| Con una deuda, «solo el mínimo» no termina antes que tu plan | 330 | 0 |
| Solo cambian los estados que cambió mi copia | 1,800 | 0 |
| Tarjeta = hoja, cuenta propia, Historial, nota, tasa supuesta (t0–t9 de `tarjeta.py`) | 1,800 | 0 |

- Cambian 31 estados contra b672fa5b: los 16 de base corta y 15 que se mueven entre ₡1 y ₡4 por sumar lo pagado al céntimo.
- Los 3 que daban ahorro negativo ahora dan ₡0 y dicen `int_same` (25 → 28 estados).
- Tu plan, «Terminás», «Lo de más va a» y el paso 5 no cambian: el arreglo solo entra en `minVsPlan` (`f5Base(…, mn)`).

## A2 · Deshacer desde la hoja (spec 6bj.2, 7c4a9da3)

`deshacer.py`: los mismos 6 casos, con toques reales.
- Con b58afeb6, 8 de 8 comprobaciones pasan: la hoja muestra los pagos que quedan, con «Pagaste en total» nuevo (₡82,500 → ₡72,500 → ₡27,500). Sin pagos, la hoja se cierra.
- Con b672fa5b, las mismas 8 fallan. La prueba sí ve el error.
- Saldos, stickers y número de pagos: iguales a la v7.110 en 14 de 14.

## Lo demás

- **El recorrido (6cb.3 y 6cb.4):** 5 pasos con los textos del spec: «Tus horas», «Tus intereses» (ilumina `#intCard`), «Tu lista», «Tu ahorro de emergencia», «Tu álbum». El aviso del logro sigue igual (26 × 36, ES y EN, 390 y 320 px).
- **Nota:** el paso «Tus intereses» dice «Tocá para ver cuánto te ahorrás». La hoja muestra un ahorro solo cuando es mayor que ₡0: en mis estados, 781 de 1,800. En los demás muestra «no termina», `int_same` o nada (sin plan). Es texto aprobado por Wil; lo dejo anotado por si quiere verlo.
- **No revisé** 6bj.3 (K046, el teclado en iOS 26). No me lo pidieron, y el spec dice que espera una captura de Wil.

## Archivos

En `v7111-revision-xhigh-2026-11-06-guiones/`: `comparar_arreglo.py` y `deshacer.py` (con la comprobación de A2), y en `arreglos-2026-11-07/` sus registros (`comparar_arreglo.log`, `deshacer_b58.log`, `deshacer_b672.log`, `recorrido.log`).

Llamadas: modelo claude-opus-5-5, esfuerzo xhigh, sin subagentes. Empecé a las 02:31Z y terminé a las 02:39Z.

## Fuentes

- `proto/v7111` @ b58afeb6 y b672fa5b (git): spec 6bj.1, 6bj.2, 6cb.3 y 6cb.4, y `app/index.html`. Son primarias.
- Mi informe anterior y sus guiones. Son míos: los volví a correr sobre la versión nueva.

## Cómo llegué aquí

Usé los mismos estados guardados y no generé otros. Así cualquier cambio sale del código. Comparé el arreglo de App con mi copia, que ya había probado. El riesgo es que los dos tengamos la misma idea equivocada. Lo cubren las comprobaciones que no dependen de la copia: ningún ahorro negativo, y «solo el mínimo» no termina antes con una sola deuda. Los estados están armados para tocar bordes; no dicen qué tan seguido pasa en uso real.
