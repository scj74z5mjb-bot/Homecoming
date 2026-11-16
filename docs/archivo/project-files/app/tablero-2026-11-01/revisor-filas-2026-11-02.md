# Revisión de filas.md (tablero K011, K013, K016, K026, K019+K020, K022, P063, P064) · revisor-entrega

- Agente: general-purpose con las instrucciones de `.claude/agents/revisor-entrega.md` (el tipo `revisor-entrega` no está registrado en esta sesión).
- tool_use id: toolu_01QQTsKAeQwxxpQPDa64bpiA
- Modelo: fable · Esfuerzo: high (escrito en la llamada)
- Terminó: 2026-11-02 00:10Z
- Revisó: /mnt/project-files/app/tablero-2026-11-01/filas.md, sus scripts, y los commits 948bc4bb, 8dabebd5, 88d3f94e (unidos en origin/proto/v789 @ 5b14a8b9).

**Veredicto: se puede entregar diciendo tres cosas** (hallazgos 1–3). Las evidencias de «ya estaba» son ciertas; lo medido en K013 y K016 se reproduce igual en la app de origin/proto/v789 @ 5b14a8b9; las cuentas cuadran; los tres commits son solo spec y etiquetas de pruebas, uno por cambio, sin tocar app/index.html. Sin datos privados ni nombres de modelo.

## Lo que comprobó (worktree aparte, Chromium 1243, reloj fijo)
- **K011:** `SOLO=L python v7661test.py` → 16 ok true, 0 falsos, rc 0. Con un mutante que devuelve la raya bajo «Más ›» fallan exactamente las 4 `L-*-rayas`, y en las 4 la única vista mala es `pantalla:ajustes`. La línea 289 de v7661test.py trae la vista `('pantalla:ajustes', …, '#view')`. Spec 2927 corregido como dice 8dabebd5.
- **P063:** con HEAD, t3-01, s-01 y q24 pasan. Con `88d3f94e^`: «obtuve ['homecoming-v7.89'], esperaba ['homecoming-v7.85']» en v760b y v760test, y q24 FALLA ok_cache_de_esta_version. app/sw.js dice homecoming-v7.89.
- **K022:** el objeto WEBP tiene 65 claves de primer nivel; `window` no está; 26 `stk_*`. Nada fuera de esa línea la usa. 377abc43 existe (29 oct).
- **K019+K020:** spec línea 1210 dice «Construido… (1e0d556a)»; CLAUDE.md de la rama (línea 146) dice «los 26 ya están en la app»; 26 webp en app/stk/ y 26 en arte/stickers/. 33d72574 existe.
- **K026:** la pregunta original está en c3cabc07, spec línea 546. La respuesta «2. Mes…» de Wilmer está en el spec 6t (28 oct 06:47:31Z); la pregunta F2 (v770-revision-6t-2026-10-28.md, 38–40) era solo sobre «Tus deudas a medias». Código: debtsDone sale de monthPayments() (2417) y fundDone desde localISO(pd.last) (2418). El spec nuevo (4487) es cierto.
- **K013:** k013.py da los mismos textos que el informe («Toca pagar el 5.» el 21 oct y el 2 nov; sin deudas, «Lo que te queda» pasa de ₡41,292 a ₡561,292). Cuentas: 1,450,000 − 800,000 − 520,000 − 60,000 − 28,708 = 41,292; sin deudas 561,292; 60,000 + 520,000 = 580,000; con A y «Sí»: 41,292. focus_body es «Toca pagar el {day}.» con dueThisMonth (2000) y next=pend[0]. La hoja this_month (2050–2056) no tiene total.
- **K016:** k016.py: monthCost 20,000 / pago 20,000 → simulate ok false, meses ∞, aviso «…son más que tu pago: así la deuda crece»; 19,999 igual; 20,001 → ok true, 501 meses, sin aviso; préstamo con póliza 25,000/25,000 igual. 1,000,000 × 24 % ÷ 12 = 20,000. Causa: `S.budget<=mi` (2084, Deudas) y `S.budget<=monthCost()` (3100, Hoy). Con pago = interés el saldo vuelve a 1,000,000 cada mes: la deuda queda quieta.
- **P064:** p064.py: Tu plata → fila del ahorro → Progreso (h=1) → atrás → Hoy (h=0). Causa bien dicha: navLevels (2865) cuenta «1 si no es Hoy», navSync no agrega entrada, navBackOne termina en tab='today'. Es la regla del spec línea 233. Solo una fila cruza desde una pestaña que no es Hoy (data-tab="progress" data-scroll="fundProg").

## Hallazgos (del más grave al menos grave)
1. **K013 pregunta 3 (R6 b), opción A: no dice en la pregunta que es una regla de cálculo.** Cambia el ahorro al mes (₡60,000 → ₡580,000) y mueve la meta de Progreso, el recibo y Tu plata. Falta: «esta opción cambia una regla de la cuenta: necesita tu sí explícito y Revisión xhigh».
2. **K013 pregunta 1, opción A: «Tocaba pagar el 5 de octubre» saldría bajo el rótulo «TU PRÓXIMO PAGO»** (eb_next, 1075): se contradicen. A junta dos decisiones (mes + pasado); Wilmer pidió pocas palabras. El pago de octubre sin anotar que desaparece el 1 de noviembre es más grave que la falta del mes: conviene fila o pregunta propia.
3. **Simpleza (K013 c, A):** una ventana con dos botones al pagar la última deuda se cruza con el logro y el sticker (E14). La B (una línea en «Tu mes») cabe mejor en «simplificar no es quitar» y no toca la cuenta. Duda, no comprobada en la app.
4. **K026 (dudoso):** la lectura es defendible, pero a Wilmer nunca se le mostró el desajuste tal cual (deudas por mes del calendario, ahorro por período de pago). Más honesto: «quedó contestada de hecho con F2; el desajuste no se le mostró como tal».
5. **P064, arreglo 1:** (a) el recuerdo {tab, y} vive en memoria: al recargar, atrás cae a Hoy como hoy; decirlo y probarlo. (b) 6ae (v7.86) toca el mismo popstate: correr sus pruebas.
6. **K016, «igual»:** que la condición use el mismo redondeo que money(), para que la frase nunca contradiga el número que se ve. No hay aviso de plan largo fuera de Armá tu plan (wi_no_plan es solo del asistente).
7. **Menor, P063:** la descripción nombra v7.86 solo con 6af; también es 6ae. Las tres pruebas con el número de caché a mano se van a volver a quedar viejas.

## Lo que no pudo revisar
- P063 y P064 como texto del tablero (no están en lo-abierto.md); no comparó el pedido textual.
- Nada en iPhone. No corrió la suite completa ni la letra angosta (los commits no tocan la app).
- La respuesta de Wilmer del 28 oct la leyó en el spec 6t, no en el chat.
Scripts y salidas: /tmp/claude-0/-home-user-Homecoming/c43a8b4e-cb5a-503e-9624-ffde2cc8914c/scratchpad/revtab/ (temporales del contenedor).
