# 05-progreso · Adversario (v7.49, app en inglés)

Reloj fijo: **2026-09-30 10:00 (America/Costa_Rica)** con `page.clock`, Chromium 1194, 390×844, ×2. Mis scripts: `adv/a1.py` (T1, T2, T5, T6, T7, T9 en EN y ES), `adv/a2.py` (T8 por la interfaz: Today → Extra money came in ₡620,000; T4). Salidas: `adv/a1.json`, `adv/a2.json`; cuadrícula de stickers en español `adv/zoom-es-grid.png`. Cero errores de consola.
Busqué duplicados en `revision/R*.md` (ninguno de este área) y también en los informes de las otras áreas en inglés: `08-textos-ingles` ya tiene T5, T10 y T11.

| id | veredicto | resumen |
|---|---|---|
| T1 | se sostiene | Reproducido. **No es de inglés:** en ES igual («Registraste tu primer pago.»). El spec (6e8, línea 330) dice que la cajita vacía muestra «la pista» y el lector dice «Ver cómo se gana»; un pasado no es pista. Un ejemplo del tester está mal: en `base` «First cushion» ya está ganado (se ve el sticker FIRST SAVINGS), no pendiente. «First payment recorded» sí. |
| T2 | refutado | Es lo que pide el spec: el tarrito mide solo las horas hacia el siguiente logro y vuelve a vacío (líneas 82, 223, 614: «El tarrito sigue midiendo solo las horas hacia el siguiente logro de horas»). La misma línea lo explica en pantalla: «18 of 133 hours. When it fills up, it celebrates and the next one begins.» Igual en ES. Si confunde, es propuesta de diseño para Wilmer, no defecto. |
| T3 | se sostiene | Visto en `shots/zoom-grid.png`: «ONE DOWN», «EXTRA CASH», «TWO IN ONE», «HALF YEAR», «ONE YEAR» con letras cortadas. **No es de inglés:** en ES «UNA MENOS», «MADRUGADOR», «MEDIO AÑO», «PLATA EXTRA» también (`adv/zoom-es-grid.png`). Ninguna R lo tiene. Media está bien: es lo que la persona mira de cerca. |
| T4 | se sostiene | Reproducido: con 0 h el tarrito dice «Your jar toward A full workday» y la fila No. 15 «A full day». En ES son idénticos: sí es solo de inglés. Corrección a la evidencia: el aviso «Full! You earned: A work week.» del t5 del tester no salió de ganar la meta en ese momento (58 h → 132 h no cruza 40); es la celebración pendiente de cargar el ejemplo. El choque de nombres igual existe. |
| T5 | duplicado | Es `08-textos-ingles-T4` (mismo `plural()`, misma frase). Reproducido: «about 1 more months at the end» (base 2,000,000 y tight 100,000); ES sale bien («1 mes más»). |
| T6 | se sostiene | Reproducido: «you finish 0 months sooner» (small, 1 %; base, 0 %). **No es de inglés:** ES «terminás 0 meses antes». Baja: 0 % o 1 % es un caso de borde. |
| T7 | se sostiene | Reproducido: «Your savings cover ₡0.» (tight). **No es de inglés:** ES «Tu ahorro cubre ₡0.». Baja. |
| T8 | se sostiene | Reproducido por la interfaz: `S.earned` suma `extra1` y `debt1`, el único aviso es «New achievement: First extra payment». Matiz: al abrir Progress los dos stickers caen en el álbum, así que no se pierde, solo no se anuncia. El spec (línea 610) no dice qué hacer con dos a la vez. Independiente del idioma. |
| T9 | se sostiene | Reproducido (EN y ES igual): 28-09 y 04-10 → 2; 30-09 y 01-10 → 2; 31-12 y 01-01 → 2; 28-09 y 29-09 → 1. Pero `needs_wilmer` debería ser **sí**: qué es «una semana» es pregunta abierta del spec (6e9 B, pregunta 5: ¿empieza el día de pago o el lunes?). Independiente del idioma. |
| T10 | duplicado | «sticks a sticker», «Your plan built» y «within a month» ya están en `08-textos-ingles-T6`, `-T8` y `-T3`. Además «within a month» tiene la misma ambigüedad en ES («pagadas en un mes»). «You are just looking» se entiende; es gusto. |
| T11 | refutado | Decisión tomada en el spec (6i, «Idioma», línea ~628: la app en inglés muestra los stickers en español hasta el set en inglés). El mismo tester propone «nada ahora». También está en `08-textos-ingles-T12`. |

## Cómo llegué aquí
- Supuse que el spec manda: por eso T2 y T11 quedan refutados aunque la pantalla pueda confundir; eso es propuesta, no bug.
- Pesé más reproducir que leer el JSON del tester. Así vi dos detalles que el tester dio mal: «First cushion» no está pendiente en `base`, y el «Full! A work week» del t5 venía de cargar el ejemplo.
- Para T8 y T4 usé la interfaz real (hoja «Extra money came in»); para T1, T2, T5–T7 y T9 cambié `S` por JS, igual que el tester. T3 no lo volví a correr: miré sus capturas en inglés y en español, que salen del SVG real.
- Dudas: si los hallazgos de otra área (08) cuentan como duplicado para el orquestador. Lo marqué igual porque son el mismo arreglo en el mismo código.
- Sesgo posible: como adversario busqué motivos para tumbar; donde no los hallé (T3, T6–T9) no los forcé, y señalé cuáles no son de inglés.
