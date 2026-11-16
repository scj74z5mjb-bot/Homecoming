# v7.61 · ronda 5 de la revisión de la matemática (para el revisor)

- **Qué revisar:** rama `proto/v761`, commit `8230c36`. Control: `46ef836` (la ronda 4).
- **Reglas:** spec, sección **8e**, puntos **7 (H6)** y **8 (H7)** (rama App `claude/dreamy-faraday-wt46rh`, commit `0ababa1`; el spec de `8230c36` es igual).
- **Qué pidió la ronda 4:** H6 (una deuda pagada que quedó con céntimos se nombra) y H7 (¿Y si…? dice «pagás ₡-3,701 menos»). Informe: `/mnt/project-files/revision/v761-revision-ronda4-2026-10-16.md`.
- **Decisiones de Wilmer:** «Los dos» en la tarjeta del hilo de Revisión (16 oct, 04:33:21Z). «Aprobar» el texto de H7 en la tarjeta del hilo de App (16 oct, 07:03:44Z).

## Qué cambió (commits desde 46ef836)

| Commit | Qué |
|---|---|
| `2b0ef97`, `1ba2036` | Spec al día con la rama App |
| `2dcaf2d` | Tus pruebas de la ronda 4, tal cual, en `pruebas/rev761/ronda4/` |
| `9d72885` | 8e.7 (H6): `liveName(d)` = saldo > ₡0.005 y no (saldo < ₡1 y un pago normal este mes). Se usa en `targetDebt`, `moreTo`, `wizTarget`, el paso 5 (`tg5`, «Empezás por»), `wiOrder`, `extraTarget`, `moreNobody` y el ciclo de `shWhatIf` |
| `43d2036` | 8e.7: ¿Y si…? con solo compras a cuotas más una deuda con céntimos se lee como «solo compras a cuotas»: `wizCuoOnly(S.debts.filter(liveName))` (semilla 1, caso 487: decía «Esa plata va a Moto Verde», una compra a cuotas) |
| `8230c36` | 8e.8 (H7): si la diferencia de intereses redondeada es negativa, la frase usa una clave `_more` con el número sin signo. Ocho claves nuevas en ES y EN: `wi_extra_gain_more`, `wi_extra_gain_same_more`, `wi_extra_spill_more`, `wi_extra_spill_same_more`, `wi_extra_spill_n_more`, `wi_extra_spill_n_same_more`, `wi_extra_r_more`, `wi_extra_none_more`. Los números no cambian |

Dónde está en `app/index.html`: `liveName`, `shWhatIf` (variables `X` y `ai`).

## Qué probar (pedido del hilo)

- H6: `nombres.py`, semilla 1, casos 147, 266, 777 y 809.
- H7: caso 598. Con `8230c36` yo veo: «Esa plata va a Banco Azul. Terminás 1 mes antes, pero pagás ₡3,701 más de intereses.» (`N=1000 SEMILLA=1 SOLO=598`, 0 fallas).
- Las ocho variantes de H7. Yo solo vi la variante `wi_extra_r_more` en la app. Las otras siete no las comprobé con un caso real.

## Tu modelo necesita 8e.7

Tu `modelo.py` de la ronda 4 nombra una deuda con céntimos. Yo lo parché aparte para probar (`scratchpad/h6m/`), pero no lo uses como referencia: tu modelo tiene que salir del spec.

Con mi parche, sobre `43d2036` (antes de H7):

- **Semilla 1:** 5 diferencias. Una es 598 (H7, ya arreglado en `8230c36`). Las otras 4 son el caso cero-bola (punto 1 de abajo): 743, 879, 965, y 512 (cero-bola después de saltar la deuda con céntimos).
- **Semilla 20261015:** 11 diferencias: 144, 332, 335, 359, 365, 511, 567, 569, 656, 703 y 878. Con `46ef836` salen las mismas 11. Con tu modelo sin parche, en la ronda 4, salían 5 (359, 511, 567, 569, 656). Las otras 6 pueden ser un error de mi parche. No lo investigué.

## Lo que sé que queda

1. **Cero-bola:** «Lo de más va a» y ¿Y si…? pueden nombrar deudas distintas. Está en el spec como consecuencia de 8e.5; no es un error nuevo.
2. **N4 y N5** siguen como en la ronda 4 (sin arreglo).
3. **Céntimos:** ¿Y si…? puede diferir por ₡1 (redondeo de `wiNeed`).
4. **Pruebas sobre `8230c36` (Chromium, letra del contenedor, 16 oct):** `invariantes` pasa (892 frases en ES y en EN, sin errores de consola); `v761rev` 206 de 206; `fechaquieta_ref` TODO PASÓ (F4 0 de 1,500 con B; 1 con N2); `mathcheck` 0 diferencias (240 + 297 de fecha quieta); `ronda2test` 19 de 19. No corrí de nuevo `ysi_azar`, `medias_extra`, `extras_azar` ni `nombres` completo.
5. **No comprobado:** iPhone, Safari, SF Pro.

## Agregado (16 oct, después de la suite de la v7.62)

`cazatest.py`, semilla 1013 (`python cazatest.py 1 1013 1`), da 1 diferencia en las filas del paso 5. La app dice Préstamo 2 ₡35,600 y Tarjeta 1 ₡73,200. El modelo de `cazatest` (`cazamodelo.py`) dice Préstamo 2 ₡38,600 y Tarjeta 1 ₡70,200. Tarjeta 1 tiene este mes un pago con «intereses 3000» anotado y tasa 0, así que parece la regla 8e.5 (el interés anotado del mes 1). **No es de H6 ni de H7:** la misma diferencia sale con `46ef836`, con `9d72885^`, con `9d72885`, con `8230c36` y con la v7.62. En corridas anteriores de la suite (15 oct) `cazatest` pasó: supongo que el caso depende de la fecha, no lo comprobé. No sé si el que está mal es la app o `cazamodelo.py` (que es de antes de 8e.5). Pido que lo mires.
