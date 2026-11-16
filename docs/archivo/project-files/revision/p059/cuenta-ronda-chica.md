# P059 · ronda chica (4 agentes, de a uno o dos por el tope de 2 por hilo)
Mide: errores reales por agente y costo. El % semanal solo lo ve Wil; acá va el costo en tokens y minutos que da el sistema.

| Agente | Área | Inicio–fin (UTC) | Tokens | Reales | Dudosos | Descartados | Informe |
|---|---|---|---|---|---|---|---|
| A (Opus) | La plata cuadra en todas las pantallas | 00:12–00:31 | 285,797 | 1 (R1) | 1 (D1) | 9 | a-plata-2026-11-02.md |
| B (Opus) | Hojas, Atrás, recargar, teclado | 00:31–01:02 | 258,749 | 5 (R1–R5) | 4 | 7 | b-hojas-2026-11-02.md |
| C (Opus) | Fechas e idioma | 01:03–01:35 | 329,882 | 0 | 3 | 8 | c-fechas-2026-11-02.md |
| D (Opus) | Datos que entran (archivo, pegar, teclado) | 01:04–01:21 | 214,611 | 5 (R1–R5) | 8 | ~60 casos bien | d-datos-2026-11-02.md |

R1 confirmado por App (repro propio 2 nov ~00:35Z, h01b sobre proto/v789 @ 5b14a8b9): con A ₡40,000 (plan ₡10,000) y B ₡20,000, Hoy dice «₡60,000 en total» pagados y «Hasta tu día de pago ₡570,000»; «Tu mes» cuenta −₡30,000 (6t.1 p = mín(P, D)). 1,000,000 − 400,000 − 60,000 = 540,000. Choca con 6y.1. Es regla de cálculo: decide Wil, después Revisión xhigh.

B-R1 confirmado por App (2 nov ~01:20Z, b01 sobre proto/v789 @ 5b14a8b9): en «Pegar lo del banco» con un aviso largo, deslizar hacia abajo dentro del cuadro cierra la hoja y se pierde lo pegado, a 440, 390 y 320; el control con texto corto se comporta como antes. Causa: touchstart del arrastre mira solo #sheet.scrollTop, no el textarea (línea ~2901). Puede ser la queja de Wil «la hoja del PRO se cerró al hacer scroll»; no comprobado sin su video.

D-R1 confirmado por App (2 nov ~01:30Z, d06 sobre proto/v789 @ 5b14a8b9): pegar «₡350.000.» en «Lo básico» guarda ₡350; «CRC 350.000,00» guarda ₡350; «350.000» sí da ₡350,000. Contra 6l M / P8 b.

Total ronda chica: 11 errores reales en 4 agentes (A 1, B 5, C 0, D 5), ~1.09 M tokens, ~2 h de reloj con 2 a la vez. Rinde más en áreas nuevas o poco revisadas (hojas, lo que entra) que en las muy revisadas (fechas).
