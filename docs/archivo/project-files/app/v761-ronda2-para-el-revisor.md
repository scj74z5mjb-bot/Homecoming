# v7.61, ronda 2 · qué tiene que leer el revisor de la matemática (15 oct)

- **Rama de prueba:** `proto/v761`. **Commit:** `e9506e3`. La app cambia en 9192ea9, bd1c68f, afd6a41, ae61bb2 y 2b95884. Para ver solo el código: `git diff d58bcb1 e9506e3 -- app/index.html`.
- **Spec** (rama App `claude/dreamy-faraday-wt46rh`): **8d** completo, con las decisiones de Wilmer de 08:18Z y 08:33Z y la corrección de 8d.5. También las marcas «Decidido en 8d» de 8c y F2 aprobada.

## Qué cambió
1. **8d.1, regla A con piso.** Funciones `goneOf`, `goneSum` y `bud1`. `simulate` acepta `opts.firstLess`: en el mes 1, `pot = máx(mín(pot, liveMins), pot − g)`. Lo usan `f5Base`, `moreTo`, `targetDebt` y `planEndQ`. Sin deudas quitadas, nada cambia (`g = 0`, el mismo `budget`). Ojo: los pagos de la bienvenida sin asignar también cuentan en g, igual que en «Cuánto va a cada deuda». Esos son los modos D1 «share» y «ask», que la revisión pidió mirar. Con «covered» o con pagos asignados, `planEndQ` sigue con la regla de antes (F2).
2. **8d.2.** `wiOrder` y `wiNeed` sacan el recorrido de ¿Y si…? sin cambiarlo. `extraTarget` es la deuda que sugiere «Me cayó plata extra».
3. **8d.5, con la corrección de quien construye.** La tarjeta que vio Wilmer decía tres casos. La suite mostró que uno no era cierto: con solo compras a cuotas, un pago extra sí sirve (17b, `ysicuotas`). Por eso quedó así:
   - ¿Y si…? se abre sin «Pongo un pago extra» solo cuando ninguna deuda, compras a cuotas incluidas, necesita algo después del plan de este mes (`moreNobody`).
   - Tu plan cambia la frase solo cuando no queda ninguna deuda con saldo. `v760test` a-01 pide la frase en los demás casos.
   - Wilmer ya lo sabe.
4. **Modelo aparte** (`pruebas/fechaquieta_ref.py`, 2ec16d4). Lo puso al día otro agente con la regla 8d.1, leyendo solo el spec; su informe está en `docs/investigacion/2026-10-15/v761-8d/`. Con ese modelo, cazatest pasa 80 de 80; con el de antes, los escenarios 1013 y 3013 no cuadraban. Ese modelo no puede ver si falta el piso (lo dice su informe). Para eso está `segunda_opinion.py`.

## Pruebas (todas sobre la app de e9506e3)
- **Suite de 62:** 62 de 62 con Inter y 62 de 62 con Liberation Sans. Leí cada salida.
- **`pruebas/rev761/`:** `quitada`, `sueltos`, `segunda_opinion` y `esconder` pasan, y cada una falla con el código de antes de su arreglo.
- **`banco.py` falla 1 de 9:** es el medio céntimo, hallazgo 6, igual que en la ronda 1. Queda para después (spec 8d, «Sigue abierto»).
- **`nombres.py` con N=1000 y SEMILLA=20261015:** 5 fallas, en los casos 359, 511, 567, 569 y 656. **Las 5 salen igual con d58bcb1**, así que vienen de antes de estos arreglos:
  - 4 son ¿Y si…? que nombra otra deuda («₡0 menos de intereses»). Parece la falsa alarma del caso 80 de la ronda 1 (va a una compra a cuotas porque el plan ya termina la otra), pero no lo comprobé.
  - La 511 es «Empezás por Visa Roja» contra «Banco Azul» del modelo, con ₡1,000 de más y pagos del mes mayores que el pago.
  - Para correr solo esos casos, agregar un filtro `SOLO` en el bucle.

## Lo que no probé (lo pidió la revisión)
- Saldo corregido a mano sin anotar el pago.
- Primer mes con un pago anotado antes del plan más una deuda quitada.
- Medio céntimo: sin cambio, por la razón del spec.
- iPhone y Safari: no comprobado.
