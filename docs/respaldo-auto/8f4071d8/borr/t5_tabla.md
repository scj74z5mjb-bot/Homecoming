|---|---|---|---|
| Pago extra que no termina ninguna deuda | Va a {name}. | Terminás antes → {dm} meses (solo si {dm} > 0) · Menos intereses → {di} (solo si redondeado no es ₡0) | si {dm} = 0: «El mes en que terminás todo no cambia.» |
| Igual, pero los intereses suben (8e.8) | Va a {name}. | Terminás antes → {dm} meses (si > 0) · **Más intereses** → {di} sin signo | igual |
| Solo compras a cuotas (cierre de la v7.60, D1) | (ninguna) | Terminás antes → {dm} meses (solo si > 0). Sin cajita de intereses: con compras sin intereses da ₡0 [sin fuente] | si {dm} = 0: «El mes en que terminás todo no cambia.» |
| Termina una deuda, sin sobrante | {name} queda pagada. | como arriba | igual + la instrucción `wi_extra_how` |
| Termina varias, sin sobrante | Quedan pagadas {names}. | como arriba | igual + `wi_extra_how` |
| Termina una y sobra | {name} queda pagada. Los otros {rest} van a {next}. | como arriba | igual + `wi_extra_how` |
| Termina varias y sobra | Quedan pagadas {names}. Los otros {rest} van a {next}. | como arriba | igual + `wi_extra_how` |
| Termina todas, exacto | Quedan pagadas todas tus deudas. | (ninguna, como la maqueta) | `wi_extra_how` |
| Termina todas y sobra | Quedan pagadas todas tus deudas. Los otros {rest} son tuyos: ponelos en tu ahorro. | (ninguna) | `wi_extra_how` |
| Me entra más | (ninguna) | Más al mes → {amt} · Va al plan → {half} · Para vos → {half} · Terminás antes → {n} meses (solo si > 0) | si son 0 meses: «El mes en que terminás todo no cambia.» [sin fuente: la maqueta muestra «0 meses»] |
| Gasto sorpresa que el ahorro cubre entero | Tu ahorro lo cubre entero. El plan no se mueve. | Te quedan → {f − v} · Alcanzan para → {meses} «de lo básico» | — |
| Gasto sorpresa que el ahorro cubre a medias | (ninguna) | Tu ahorro cubre → {f} · Sale de tus pagos → {v − f} · Terminás después → {dm} meses (solo si > 0) | si {dm} = 0: «El mes en que terminás todo no cambia.» |
| Sin ingreso, con ahorro | (ninguna) | Tu ahorro cubre → {meses} «lo básico y tus pagos» | «Pagás solo lo básico y tus pagos, sin nada de más. Hablá con el banco…» (`wi_job_t`) |
