# P006 · «¿Ya pagaste?» · textos nuevos

En español y en inglés, con las palabras contadas ({date} cuenta como una). El inglés lo propongo yo. `{date}` usa `date_dm`, que ya existe: «23 de diciembre» / «December 23rd».

## 1 · Título de la tarjeta (dos formas)

- **Q (recomendada):** «¿Ya pagaste?» (2) · «Did you pay?» (3). La fecha de cada pago va en su cajita. Foto `p006-Q-dia.png`.
- **U:** «¿Ya pagaste lo que vence hasta el {date}?» (8) · «Did you pay what's due by {date}?» (7). Es el título de la opción 4 B que elegiste el 21 oct. Foto `p006-U-dia.png`.

## 2 a 7 · Los demás (una sola forma)

| # | Dónde | ES | EN |
|---|---|---|---|
| 2 | Botón | «Sí» (1) | «Yes» (1) |
| 3 | Botón, la primera vez | «Recordame» (1) | «Remind me» (2) |
| 4 | Aviso al tocar «Recordame» | «Te pregunto de nuevo en 3 días.» (7) | «I'll ask again in 3 days.» (6) |
| 5 | Botón, cuando vuelve a los 3 días | «Todavía no» (2) | «Not yet» (2) |
| 6 | Título de la hoja que abre «Sí» | «Pagos hasta el {date}» (4) | «Payments due by {date}» (4) |
| 7 | Pregunta con el PRO a quien tiene el 30 | «¿Te pagan el 30?» (4) | «Is your payday the 30th?» (5) |

**ES:** Sí · Recordame · Te pregunto de nuevo en 3 días. · Todavía no · Pagos hasta el {date} · ¿Te pagan el 30?
**EN:** Yes · Remind me · I'll ask again in 3 days. · Not yet · Payments due by {date} · Is your payday the 30th?

**Cuántos son nuevos:** 7, del 1 al 7.

**Los que ya existen y se usan igual:** «Anotar» (`pp_add`; es el botón de la tarjeta cuando vuelve después de «Sí» sin que anotaras nada), «Día de pago» (`f_payday`), «El día que toca pagar va del 1 al 31.» (`wz_err_due`, el error del día en la bienvenida), «Cambiar» (`r_change`), «Ya pagué» (`paid_btn`), «Por pagar» (`mp_to_pay`), «Pagaste» (`pa_paid`) y «Recordármelos en el calendario» (`rem_btn`).

**Las mismas palabras que la app:** «pagaste», como en «Ya pagué» y «Pagaste»; «te pagan», como en «Hasta que te paguen»; «vence», como en las filas; «Recordame» con voseo, como «Anotá» y «Revisá». Usé el skill `design:ux-copy`.
