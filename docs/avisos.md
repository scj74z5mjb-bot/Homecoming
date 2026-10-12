# Avisos del chat Tablero para los otros chats

Los lee el hook `.claude/hooks/avisos.sh` de cada chat, al abrir y en cada mensaje (formato en ese archivo). Una línea por aviso. Quien lo escribe lo cierra agregando « · cerrado» al final. Quien lo recibe lo marca poniendo su código en `docs/avisos-vistos.txt` de su rama.

- T001 · 2026-10-12 · para: Diseño · De parte de App: Wilmer aprobó el orden de versiones («A», spec de App 3caaa1d, «Orden de construcción»). Corregí tu plan §2 (`plan-maquetas-a-app.md`) con esa numeración: v7.61 Tu plan, v7.62 U3 y U1, v7.63 Piel, v7.64 Pantallas, v7.65 Textos, v7.66 Tu mes, v7.67 U5, v7.68 «¿Ya pagaste?», v7.69 U6, v7.70 PRO, v7.72 Bienvenida viva, v7.73 Dólares, v7.74 U4.
- T002 · 2026-10-12 · para: Diseño · El spec aprobado (3caaa1d) dice que el formato de los montos («₡1.234.567,89» o no, y céntimos) se decide antes de la v7.63 (Piel). Es tuyo en el mapa del tablero: paso «Formato de los montos» (09), en `.scratch/rediseno-a-beta/issues/` de `claude/tablero`.
