# Números que no se mueven (Wilmer, 28 oct 05:40:47Z y 05:42:27Z)

«el ahorro de emergencia no funciona de forma dinámica, agregué 20mil… los -60mil no se redujeron a -40mil, quiero que los números siempre funcionen de forma dinámica» · «lo mismo pasa con los gastos del año… los 28708 no se movieron ni en su propia sección ni en tu mes».

Reproducido en la v7.70 (proto/v770 @ 0f8005f), datos de ejemplo «base», reloj 28 oct 2026, 440×956 (scripts aquí; correr desde pruebas/ con WT=<worktree>):
- repro.py: «Agregué» ₡20,000 → saldo 1,800,000 → 1,820,000 y «faltan» 600,000 → 580,000; «Tu mes» sigue «Ahorro de emergencia · Por apartar −₡60,000» (solo cambia a «Apartado ✓» al completar).
- deudas.py: «Ya pagué» Tarjeta BAC → «Tus deudas · Pagadas 1 de 3 −₡520,000» (el monto no cambia).
- anual.py: «Ya lo pagué» en Regalos de diciembre → hoja «Pagado ✓… Volvés a apartar desde enero», pero la fila sigue «₡10,000 al mes» y «Gastos del año» −₡28,708 en su tarjeta y en «Tu mes» (`yearlyMonthly` solo descuenta los de «una sola vez» pagados, v7.29).
- «Lo que te queda» ₡41,292 no cambia en el primer caso, y está bien: lo apartado ya salió del bolsillo.

Tarjetas a Wilmer (hilo de App, 28 oct ~05:50Z): (1) cómo muestra «Tu mes» lo apartado o pagado a medias: A «Falta abajo» (recomendada), B «Monto de lo que falta», C «Dos filas»; (2) un gasto del año pagado deja de restar hasta que toque apartar: Sí (recomendada) / No. La (2) cambia la cuenta: después del sí, Revisión de matemática antes del código.
