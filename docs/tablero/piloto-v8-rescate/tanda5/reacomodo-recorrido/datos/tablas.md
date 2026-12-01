### Cuántos pasos salen en cada caso (440, de día)

| Caso | Recorrido | v8 de hoy | con las capas con voto, sin tocar el recorrido | «al día» | «por paradas» |
|---|---|---|---|---|---|
| nueva | Hoy | 4 | 4 | 5 | 5 (por el «?») |
| nueva | Deudas | 3 | 3 | 3 | igual que «al día» |
| nueva | Tu plata | 2 | 2 | 2 | igual que «al día» (por el «?») |
| nueva | Progreso | 5 | 5 | 5 | igual que «al día» (por el «?») |
| nueva | **El viaje (sale solo)** | no existe | no existe | no existe | 6 pasos en 5 paradas |
| base | Hoy | 4 | 4 | 5 | 5 (por el «?») |
| base | Deudas | 3 | 3 | 3 | 3 (por el «?») |
| base | Tu plata | 2 | 2 | 2 | igual que «al día» (por el «?») |
| base | Progreso | 5 | 5 | 5 | igual que «al día» (por el «?») |
| base | **El viaje (sale solo)** | no existe | no existe | no existe | 6 pasos en 5 paradas |
| una | Hoy | 4 | 4 | 5 | 5 (por el «?») |
| una | Deudas | 2 | 2 | 2 | 2 (por el «?») |
| una | Tu plata | 2 | 2 | 2 | igual que «al día» (por el «?») |
| una | Progreso | 5 | 5 | 5 | igual que «al día» (por el «?») |
| una | **El viaje (sale solo)** | no existe | no existe | no existe | 6 pasos en 5 paradas |
| cero | Hoy | 4 | 4 | 5 | 5 (por el «?») |
| cero | Deudas | 2 | 2 | 2 | igual que «al día» |
| cero | Tu plata | 2 | 2 | 2 | igual que «al día» (por el «?») |
| cero | Progreso | 5 | 5 | 5 | igual que «al día» (por el «?») |
| cero | **El viaje (sale solo)** | no existe | no existe | no existe | 6 pasos en 5 paradas |
| sin-deudas | Hoy | 3 | 3 | 4 | 4 (por el «?») |
| sin-deudas | Deudas | 2 | 2 | 2 | igual que «al día» |
| sin-deudas | Tu plata | 2 | 2 | 2 | igual que «al día» (por el «?») |
| sin-deudas | Progreso | 4 | 4 | 4 | igual que «al día» (por el «?») |
| sin-deudas | **El viaje (sale solo)** | no existe | no existe | no existe | 6 pasos en 5 paradas |
| cuotas | Hoy | 4 | 4 | 5 | 5 (por el «?») |
| cuotas | Deudas | 3 | 3 | 3 | 3 (por el «?») |
| cuotas | Tu plata | 2 | 2 | 2 | igual que «al día» (por el «?») |
| cuotas | Progreso | 5 | 5 | 5 | igual que «al día» (por el «?») |
| cuotas | **El viaje (sale solo)** | no existe | no existe | no existe | 6 pasos en 5 paradas |
| pro | Hoy | 4 | 4 | 5 | 5 (por el «?») |
| pro | Deudas | 3 | 3 | 3 | igual que «al día» |
| pro | Tu plata | 2 | 2 | 2 | igual que «al día» (por el «?») |
| pro | Progreso | 5 | 5 | 5 | igual que «al día» (por el «?») |
| pro | PRO (en Tu plata) | 3 | 3 (3 sin nada que iluminar) | 1 | igual que «al día» (por el «?») |
| pro | **El viaje (sale solo)** | no existe | no existe | no existe | 6 pasos en 5 paradas |

### Paso por paso, antes y después (ejemplo «base», 440, de día)

| Recorrido | Paso | v8 de hoy: ilumina | Título y texto de hoy | «al día»: ilumina | Título y texto «al día» | Qué cambia |
|---|---|---|---|---|---|---|
| Hoy | 1 | `#hoursCard` | **Tu deuda, en horas de trabajo** · Lo que debés, dividido entre lo que ganás por hora. Cada pago trae horas de vuelta a casa. | `#hoursCard` | **Tu deuda, en horas de trabajo** · Lo que debés, dividido entre lo que ganás por hora. Cada pago trae horas de vuelta a casa. | igual |
| Hoy | 2 | `#view .focus-card` | **Cuando pagués, tocá aquí** · La app no ve tu banco. Así baja tu deuda aquí. | `#view .focus-card` | **Cuando pagués, tocá aquí** · La app no ve tu banco. Así baja tu deuda aquí. | igual |
| Hoy | 3 | `#untilCard` | **Hasta tu día de pago** · Es un cálculo: lo que te queda hasta tu día de pago. | `#untilCard` | **Hasta tu día de pago** · Es un cálculo: lo que te queda hasta tu día de pago. | igual |
| Hoy | 4 | — | — | `#nav [data-lg-anotar]` | **Anotar** · Cuando pagués o ahorrés, anotalo aquí. Está en las cuatro pantallas. | **paso nuevo** |
| Hoy | 5 | `.tabs [data-tab=debts]` | **Tu plan está en Deudas** · Abajo están las 4 pantallas. En «Deudas» ves a cuál le toca primero y cuándo terminás. | `.tabs [data-tab=debts]` | **Tu plan está en Deudas** · Abajo están las 4 pantallas. En «Deudas» ves a cuál le toca primero y cuándo terminás. | igual |
| Deudas | 1 | `#planHead` | **Tu plan** · Cuánto pagás al mes, si seguís así. | `#planHead` | **Tu plan** · Cuánto pagás al mes, si seguís así. | igual |
| Deudas | 2 | `#planOrder` | **A cuál le toca primero** · Todas reciben sus pagos. Cuando una se termina, va a la siguiente. | `#view .rc-ruta` | **A cuál le toca primero** · Todas reciben sus pagos. Cuando una se termina, va a la siguiente. | ilumina otra cosa |
| Deudas | 3 | `#dList` | **Atajo para «Ya pagué»** · En la lista, deslizá una deuda a la izquierda y tocá «Ya pagué». Deslizar solo no anota nada. | `#dList` | **Atajo para «Ya pagué»** · Deslizá una deuda a la izquierda y tocá «Ya pagué». Deslizar solo no anota nada. | frase nueva |
| Tu plata | 1 | `#view .cr-franja` | **Lo que te queda** · Es lo que te queda del mes para lo que no está en lo básico, menos lo que anotaste en «Otros» y lo que te pasaste. Tu ahorro de emergencia está en Progreso. | `#view .cr-franja` | **Lo que te queda** · Es lo que te queda del mes para lo que no está en lo básico, menos lo que anotaste en «Otros» y lo que te pasaste. Tu ahorro de emergencia está en Progreso. | igual |
| Tu plata | 2 | `#payOrder` | **Tu mes** · Lo que te llega, menos lo que sale, es lo que te queda. | `#payOrder` | **Tu mes** · Lo que te llega, menos lo que sale, es lo que te queda. | igual |
| Progreso | 1 | `#jarHero` | **Tus horas** · Las horas que traés de vuelta a casa. Cada logro trae un sticker. | `#jarHero` | **Tus horas** · Las horas que traés de vuelta a casa. Cada logro trae un sticker. | igual |
| Progreso | 2 | `#intCard` | **Tus intereses** · Lo que te cobró el banco este año. Tocá para ver cuánto te ahorrás. | `#intCard` | **Tus intereses** · Lo que te cobró el banco este año. Tocá para ver cuánto te ahorrás. | igual |
| Progreso | 3 | `#tuLista` | **Tu lista** · Tus deudas en el orden de tu plan, y cuándo terminás cada una. | `#tuLista` | **Tu lista** · Tus deudas en el orden de tu plan, y cuándo terminás cada una. | igual |
| Progreso | 4 | `#fundTop` | **Tu ahorro de emergencia** · Cuando metás o saqués plata del ahorro, anotalo aquí. Las marcas son 1, 2 y 3 meses de lo básico. | `#fundTop` | **Tu ahorro de emergencia** · Cuando metás o saqués plata del ahorro, anotalo aquí. Las marcas son 1, 2 y 3 meses de lo básico. | igual |
| Progreso | 5 | `#stkCard` | **Tu álbum** · Tocá para abrir tu álbum y ver cómo se gana cada sticker. | `#stkCard` | **Tu álbum** · Tocá para abrir tu álbum y ver cómo se gana cada sticker. | igual |
| PRO (en Tu plata) | 1 | `#bgCard` | **Tus grupos** · Cada cajita con punto de color es un grupo. El número es lo que te queda hasta tu día de pago. | `#view #payOrder button.row-btn[data-action="ess"]` | **Tus grupos** · Tus grupos están en «Lo básico». Tocá para verlos y anotar un gasto. | ilumina otra cosa y frase nueva |
| PRO (en Tu plata) | 2 | `#view #bgC_comida` | **Anotá un gasto** · Tocá el grupo y escribí cuánto gastaste. Se resta solo. | — | — | ya no sale |
| PRO (en Tu plata) | 3 | `#view #bgEdit` | **Cambiá los montos** · Acá decidís cuánto va a cada grupo y de qué color. | — | — | ya no sale |

### «Por paradas»: el viaje, parada por parada

| Caso | Paso | Parada | Pestaña | Ilumina | Título y texto |
|---|---|---|---|---|---|
| nueva | 1 | 1 de 5 | Hoy | `#view .focus-card` | **Cuando pagués, tocá aquí** · La app no ve tu banco. Así baja tu deuda aquí. |
| nueva | 2 | 2 de 5 | Deudas | `#view .rc-ruta` | **A cuál le toca primero** · Todas reciben sus pagos. Cuando una se termina, va a la siguiente. |
| nueva | 3 | 3 de 5 | Deudas | `#nav [data-lg-anotar]` | **Anotar** · Cuando pagués o ahorrés, anotalo aquí. Está en las cuatro pantallas. |
| nueva | 4 | 4 de 5 | Tu plata | `#view .cr-franja` | **Lo que te queda** · Lo que te llega, menos lo que sale, es lo que te queda. |
| nueva | 5 | 5 de 5 | Progreso | `#jarHero` | **Tus horas** · Las horas que traés de vuelta a casa. Cada logro trae un sticker. |
| nueva | 6 | 5 de 5 | Progreso | `#intCard` | **Tus intereses** · Lo que te cobró el banco este año. Tocá para ver cuánto te ahorrás. |
| base | 1 | 1 de 5 | Hoy | `#view .focus-card` | **Cuando pagués, tocá aquí** · La app no ve tu banco. Así baja tu deuda aquí. |
| base | 2 | 2 de 5 | Deudas | `#view .rc-ruta` | **A cuál le toca primero** · Todas reciben sus pagos. Cuando una se termina, va a la siguiente. |
| base | 3 | 3 de 5 | Deudas | `#nav [data-lg-anotar]` | **Anotar** · Cuando pagués o ahorrés, anotalo aquí. Está en las cuatro pantallas. |
| base | 4 | 4 de 5 | Tu plata | `#view .cr-franja` | **Lo que te queda** · Lo que te llega, menos lo que sale, es lo que te queda. |
| base | 5 | 5 de 5 | Progreso | `#jarHero` | **Tus horas** · Las horas que traés de vuelta a casa. Cada logro trae un sticker. |
| base | 6 | 5 de 5 | Progreso | `#intCard` | **Tus intereses** · Lo que te cobró el banco este año. Tocá para ver cuánto te ahorrás. |
| una | 1 | 1 de 5 | Hoy | `#view .focus-card` | **Cuando pagués, tocá aquí** · La app no ve tu banco. Así baja tu deuda aquí. |
| una | 2 | 2 de 5 | Deudas | `#planHead` | **Tu plan** · Cuánto pagás al mes, si seguís así. |
| una | 3 | 3 de 5 | Deudas | `#nav [data-lg-anotar]` | **Anotar** · Cuando pagués o ahorrés, anotalo aquí. Está en las cuatro pantallas. |
| una | 4 | 4 de 5 | Tu plata | `#view .cr-franja` | **Lo que te queda** · Lo que te llega, menos lo que sale, es lo que te queda. |
| una | 5 | 5 de 5 | Progreso | `#jarHero` | **Tus horas** · Las horas que traés de vuelta a casa. Cada logro trae un sticker. |
| una | 6 | 5 de 5 | Progreso | `#intCard` | **Tus intereses** · Lo que te cobró el banco este año. Tocá para ver cuánto te ahorrás. |
| cero | 1 | 1 de 5 | Hoy | `#view .focus-card` | **Cuando pagués, tocá aquí** · La app no ve tu banco. Así baja tu deuda aquí. |
| cero | 2 | 2 de 5 | Deudas | `#planHead` | **Tu plan** · Cuánto pagás al mes, si seguís así. |
| cero | 3 | 3 de 5 | Deudas | `#nav [data-lg-anotar]` | **Anotar** · Cuando pagués o ahorrés, anotalo aquí. Está en las cuatro pantallas. |
| cero | 4 | 4 de 5 | Tu plata | `#view .cr-franja` | **Lo que te queda** · Lo que te llega, menos lo que sale, es lo que te queda. |
| cero | 5 | 5 de 5 | Progreso | `#jarHero` | **Tus horas** · Las horas que traés de vuelta a casa. Cada logro trae un sticker. |
| cero | 6 | 5 de 5 | Progreso | `#intCard` | **Tus intereses** · Lo que te cobró el banco este año. Tocá para ver cuánto te ahorrás. |
| sin-deudas | 1 | 1 de 5 | Hoy | `#hoursCard` | **Tu deuda, en horas de trabajo** · Lo que debés, dividido entre lo que ganás por hora. Cada pago trae horas de vuelta a casa. |
| sin-deudas | 2 | 2 de 5 | Deudas | `#planHead` | **Tu plan** · Cuánto pagás al mes, si seguís así. |
| sin-deudas | 3 | 3 de 5 | Deudas | `#nav [data-lg-anotar]` | **Anotar** · Cuando pagués o ahorrés, anotalo aquí. Está en las cuatro pantallas. |
| sin-deudas | 4 | 4 de 5 | Tu plata | `#view .cr-franja` | **Lo que te queda** · Lo que te llega, menos lo que sale, es lo que te queda. |
| sin-deudas | 5 | 5 de 5 | Progreso | `#jarHero` | **Tus horas** · Las horas que traés de vuelta a casa. Cada logro trae un sticker. |
| sin-deudas | 6 | 5 de 5 | Progreso | `#intCard` | **Tus intereses** · Lo que te cobró el banco este año. Tocá para ver más. |
| cuotas | 1 | 1 de 5 | Hoy | `#view .focus-card` | **Cuando pagués, tocá aquí** · La app no ve tu banco. Así baja tu deuda aquí. |
| cuotas | 2 | 2 de 5 | Deudas | `#view .rc-ruta` | **A cuál le toca primero** · Todas reciben sus pagos. Cuando una se termina, va a la siguiente. |
| cuotas | 3 | 3 de 5 | Deudas | `#nav [data-lg-anotar]` | **Anotar** · Cuando pagués o ahorrés, anotalo aquí. Está en las cuatro pantallas. |
| cuotas | 4 | 4 de 5 | Tu plata | `#view .cr-franja` | **Lo que te queda** · Lo que te llega, menos lo que sale, es lo que te queda. |
| cuotas | 5 | 5 de 5 | Progreso | `#jarHero` | **Tus horas** · Las horas que traés de vuelta a casa. Cada logro trae un sticker. |
| cuotas | 6 | 5 de 5 | Progreso | `#intCard` | **Tus intereses** · Lo que te cobró el banco este año. Tocá para ver cuánto te ahorrás. |
| pro | 1 | 1 de 5 | Hoy | `#view .focus-card` | **Cuando pagués, tocá aquí** · La app no ve tu banco. Así baja tu deuda aquí. |
| pro | 2 | 2 de 5 | Deudas | `#view .rc-ruta` | **A cuál le toca primero** · Todas reciben sus pagos. Cuando una se termina, va a la siguiente. |
| pro | 3 | 3 de 5 | Deudas | `#nav [data-lg-anotar]` | **Anotar** · Cuando pagués o ahorrés, anotalo aquí. Está en las cuatro pantallas. |
| pro | 4 | 4 de 5 | Tu plata | `#view .cr-franja` | **Lo que te queda** · Lo que te llega, menos lo que sale, es lo que te queda. |
| pro | 5 | 5 de 5 | Progreso | `#jarHero` | **Tus horas** · Las horas que traés de vuelta a casa. Cada logro trae un sticker. |
| pro | 6 | 5 de 5 | Progreso | `#intCard` | **Tus intereses** · Lo que te cobró el banco este año. Tocá para ver cuánto te ahorrás. |
| base (inglés) | 1 | 1 de 5 | Hoy | `#view .focus-card` | **When you pay, tap here** · The app can't see your bank. This is how your debt goes down here. |
| base (inglés) | 2 | 2 de 5 | Deudas | `#view .rc-ruta` | **Which one goes first** · Every debt gets its payment. When one is done, it moves to the next. |
| base (inglés) | 3 | 3 de 5 | Deudas | `#nav [data-lg-anotar]` | **Log** · When you pay or save, log it here. It is on all four screens. |
| base (inglés) | 4 | 4 de 5 | Tu plata | `#view .cr-franja` | **What you have left** · What comes in, minus what goes out, is what you have left. |
| base (inglés) | 5 | 5 de 5 | Progreso | `#jarHero` | **Your hours** · The hours you bring back home. Each milestone earns a sticker. |
| base (inglés) | 6 | 5 de 5 | Progreso | `#intCard` | **Your interest** · What the bank charged you this year. Tap to see what you save. |

### Palabras (título + texto de cada paso; ejemplo «base»; el del PRO, con el PRO encendido)

| Recorrido | v8 de hoy: pasos | palabras ES | palabras EN | «al día»: pasos | palabras ES | palabras EN |
|---|---|---|---|---|---|---|
| Hoy | 4 | 77 | 76 | 5 | 89 | 91 |
| Deudas | 3 | 48 | 51 | 3 | 45 | 48 |
| Tu plata | 2 | 52 | 50 | 2 | 52 | 50 |
| Progreso | 5 | 84 | 82 | 5 | 84 | 82 |
| PRO (en Tu plata) | 3 | 50 | 50 | 1 | 15 | 15 |
| **Los cuatro de las pestañas, sumados** | **14** | **261** | **259** | **15** | **270** | **271** |

| Lo que una persona nueva lee la primera vez | pasos | palabras ES | palabras EN |
|---|---|---|---|
| v8 de hoy: los cuatro recorridos (salen solos, uno por pestaña) | 14 | 261 | 259 |
| «al día»: los cuatro recorridos | 15 | 270 | 271 |
| «por paradas»: el viaje | 6 | 92 | 96 |

### Frases

| Clave | Español | Inglés | palabras ES | v8 de hoy | «al día» | viaje de «por paradas» | Qué es |
|---|---|---|---|---|---|---|---|
| `ct_today1_t` | Tu deuda, en horas de trabajo | Your debt, in hours of work | 6 | sí | sí | sí | se reusa |
| `ct_today1_b` | Lo que debés, dividido entre lo que ganás por hora. Cada pago trae horas de vuelta a casa. | What you owe, divided by what you earn per hour. Each payment brings hours back home. | 18 | sí | sí | sí | se reusa |
| `ct_today2_t` | Cuando pagués, tocá aquí | When you pay, tap here | 4 | sí | sí | sí | se reusa |
| `ct_today2_b` | La app no ve tu banco. Así baja tu deuda aquí. | The app can't see your bank. This is how your debt goes down here. | 11 | sí | sí | sí | se reusa |
| `ct_today3_t` | Hasta tu día de pago | Until payday | 5 | sí | sí | — | se reusa |
| `ct_today3_b` | Es un cálculo: lo que te queda hasta tu día de pago. | It is an estimate: what you have left until your payday. | 12 | sí | sí | — | se reusa |
| `ct_today4_t` | Tu plan está en Deudas | Your plan is in Debts | 5 | sí | sí | — | se reusa |
| `ct_today4_b` | Abajo están las 4 pantallas. En «Deudas» ves a cuál le toca primero y cuándo terminás. | The 4 screens are below. In “Debts” you see which debt goes first and when you finish. | 16 | sí | sí | — | se reusa |
| `ct_debts1_t` | Tu plan | Your plan | 2 | sí | sí | sí | se reusa |
| `ct_debts1_b` | Cuánto pagás al mes, si seguís así. | How much you pay each month, if you keep going. | 7 | sí | sí | sí | se reusa |
| `ct_debts2_t` | A cuál le toca primero | Which one goes first | 5 | sí | sí | sí | se reusa |
| `ct_debts2_b` | Todas reciben sus pagos. Cuando una se termina, va a la siguiente. | Every debt gets its payment. When one is done, it moves to the next. | 12 | sí | sí | sí | se reusa |
| `ct_debts3_t` | Atajo para «Ya pagué» | Shortcut for “I paid” | 4 | sí | sí | — | se reusa |
| `ct_debts3_b` | En la lista, deslizá una deuda a la izquierda y tocá «Ya pagué». Deslizar solo no anota nada. | In the list, swipe a debt to the left and tap “I paid”. Swiping alone records nothing. | 18 | sí | — | — | sale del recorrido |
| `ct_mn1_t` | Lo que te queda | What you have left | 4 | sí | sí | sí | se reusa |
| `pp_ct_mn1_b` | Es lo que te queda del mes para lo que no está en lo básico, menos lo que anotaste en «Otros» y lo que te pasaste. Tu ahorro de emergencia está en Progreso. | It is what is left of the month for what is not in your essentials, minus what you logged in Other and what you went over. Your emergency savings are in Progress. | 33 | sí | sí | — | se reusa |
| `ct_mn2_t` | Tu mes | Your month | 2 | sí | sí | — | se reusa |
| `ct_mn2p_b` | Lo que te llega, menos lo que sale, es lo que te queda. | What comes in, minus what goes out, is what you have left. | 13 | sí | sí | sí | se reusa |
| `ct_prog1_t` | Tus horas | Your hours | 2 | sí | sí | sí | se reusa |
| `ct_prog1_b` | Las horas que traés de vuelta a casa. Cada logro trae un sticker. | The hours you bring back home. Each milestone earns a sticker. | 13 | sí | sí | sí | se reusa |
| `ct_prog_int_t` | Tus intereses | Your interest | 2 | sí | sí | sí | se reusa |
| `ct_prog_int_b` | Lo que te cobró el banco este año. Tocá para ver cuánto te ahorrás. | What the bank charged you this year. Tap to see what you save. | 14 | sí | sí | sí | se reusa |
| `ct_prog_tl_t` | Tu lista | Your list | 2 | sí | sí | — | se reusa |
| `ct_prog_tl_b` | Tus deudas en el orden de tu plan, y cuándo terminás cada una. | Your debts in your plan's order, and when you finish each one. | 13 | sí | sí | — | se reusa |
| `ct_prog_fd_t` | Tu ahorro de emergencia | Your emergency savings | 4 | sí | sí | — | se reusa |
| `ct_prog_fd_b` | Cuando metás o saqués plata del ahorro, anotalo aquí. Las marcas son 1, 2 y 3 meses de lo básico. | When you add or take money from your savings, record it here. The marks are 1, 2 and 3 months of your essentials. | 20 | sí | sí | — | se reusa |
| `ct_prog2b_t` | Tu álbum | Your album | 2 | sí | sí | — | se reusa |
| `ct_prog2b_b` | Tocá para abrir tu álbum y ver cómo se gana cada sticker. | Tap to open your album and see how each sticker is earned. | 12 | sí | sí | — | se reusa |
| `ct_debts2one_t` | Probá sin miedo | Try it | 3 | sí | sí | — | se reusa |
| `ct_debts2one_b` | Mirá qué pasa si te entra más o tenés un gasto sorpresa. No se guarda nada. | See what happens if more comes in or you have a surprise expense. Nothing is saved. | 16 | sí | sí | — | se reusa |
| `ct_prog_int_b0` | Lo que te cobró el banco este año. Tocá para ver más. | What the bank charged you this year. Tap to see more. | 12 | sí | sí | sí | se reusa |
| `pro_t1_t` | Tus grupos | Your groups | 2 | sí | sí | — | se reusa |
| `pro_t1_b` | Cada cajita con punto de color es un grupo. El número es lo que te queda hasta tu día de pago. | Each box with a colored dot is a group. The number is what you have left until payday. | 21 | sí | — | — | sale del recorrido |
| `pro_t2_t` | Anotá un gasto | Log a purchase | 3 | sí | — | — | sale del recorrido |
| `pro_t2_b` | Tocá el grupo y escribí cuánto gastaste. Se resta solo. | Tap the group and type what you spent. It's subtracted for you. | 10 | sí | — | — | sale del recorrido |
| `pro_t3_t` | Cambiá los montos | Change the amounts | 3 | sí | — | — | sale del recorrido |
| `pro_t3_b` | Acá decidís cuánto va a cada grupo y de qué color. | Here you choose how much goes to each group and its color. | 11 | sí | — | — | sale del recorrido |
| `an_door` | Anotar | Log | 1 | — | sí | sí | ya existe en la app; aquí se usa en un paso nuevo |
| `rec_an_b` | Cuando pagués o ahorrés, anotalo aquí. Está en las cuatro pantallas. | When you pay or save, log it here. It is on all four screens. | 11 | — | sí | sí | **NUEVA, por votar** |
| `rec_debts3_b` | Deslizá una deuda a la izquierda y tocá «Ya pagué». Deslizar solo no anota nada. | Swipe a debt to the left and tap “I paid”. Swiping alone records nothing. | 15 | — | sí | — | **NUEVA, por votar** |
| `rec_pro_b` | Tus grupos están en «Lo básico». Tocá para verlos y anotar un gasto. | Your groups are in “Essentials”. Tap to see them and log a purchase. | 13 | — | sí | — | **NUEVA, por votar** |
