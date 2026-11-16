# v7.109: probá esto en el iPhone

Enlace: https://beta-prueba--nacatamal.netlify.app (caché `homecoming-v7.109`). Si ves la versión vieja, cerrá la app del todo y abrila otra vez.

## Lo nuevo
1. **Al banco nunca le falta plata (K064, tu V).** Si un mínimo trae céntimos, la fila pide el colón de arriba (₡67,089.25 → ₡67,090). Ese colón sale de «lo de más»; hasta ₡2 pueden moverse de una deuda a otra.
2. **Tu mes y «Pagos de este mes» dicen lo mismo (K038, D).**
3. **Un pago de este mes con fecha más adelante cuenta en todas las pantallas (K065).**
4. **Última cuota con céntimos (tu M).** Pide ₡5,073 por ₡5,072.38. «Ya pagué» lo acepta y la deuda queda en ₡0.
5. **Pagar lo exacto del banco con céntimos (tu X).** La fila sigue con «Faltan ₡1».
6. **La cuota con céntimos se muestra hacia arriba (tu «hacia arriba»).** La hoja de la deuda, Deudas, Hoy y el recordatorio dicen ₡5,073, igual que la fila.
7. **Hoja de ahorro:** «1. Apartalo el día de pago».
8. **Inglés de «¿Pagaste todo?» y «¿Es otro pago?» (K005, los 9).**
9. **Recorrido del PRO (H5 y H7):** sale una vez y vuelve después de restaurar un respaldo.

## Errores que ya estaban en la beta y quedan arreglados
- Los intereses de «Ya pagué» contaban pagos del mes siguiente.
- «Ya pagué» rechazaba algunos montos con céntimos por un error de redondeo.
- El pago anotado al empezar no se restaba de lo que falta.
- Las horas del aviso de «Ya pagué» podían decir 1 h más que el historial.

## Probá esto
1. En Deudas, una deuda con cuota de céntimos (por ejemplo ₡5,072.38): la hoja, la fila y «Pagos de este mes» dicen ₡5,073.
2. Anotá con «Ya pagué» lo que pide la fila: queda ✓, y Tu mes y «Pagos de este mes» dicen lo mismo.
3. En inglés: «¿Pagaste todo?» se lee natural y los botones caben.

## Revisado
- Todas las pruebas en verde con las dos letras, y `mathcheck` con 0 diferencias.
- Prueba de otro agente con una referencia aparte: con 200 estados en 6 meses, pagando lo que pide la app, ningún banco recibe menos del mínimo. Lo más que se aleja del número exacto: una fila ₡2.15, el total ₡2.49, «Lo que te queda» ₡2.38. Entre pantallas: ₡0.
- Revisión xhigh, dos vueltas. Fable dijo «se puede entregar».
- **Después de la primera revisión de Fable:** la cuota hacia arriba (6bh.6, con su prueba de otro agente), «Apartalo el día de pago» y las pruebas viejas al día. Fable revisó estos cambios aparte, ya subidos: «se puede entregar», sin nada grave (`revision/v7109-revisor-2026-11-06.md`, última sección).

## Queda abierto
- Una compra a cuotas que termina, pagada al céntimo, puede hacer que Tu plan diga «los otros ₡1» (B2).
- Si pagás lo exacto del banco con céntimos, «¿Pagaste todo?» no sale, porque la fila sigue con «Faltan ₡1» (B6, sigue de tu X).
- En Deudas, «Tus cuotas» suma lo que pide cada fila este mes. Con una última cuota más chica que la cuota, puede no ser la suma de las cuotas que se ven.
- Un pago a medias más chico que la póliza no se puede anotar.

## No comprobado en el iPhone
Todo se probó en Chromium. Tampoco se probó con la letra de Apple.
