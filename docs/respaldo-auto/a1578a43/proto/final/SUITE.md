# Suite completa: proto/union @ 17ec9cb (caché homecoming-v7.52)

Corrida 2026-10-02, 04:52–05:56 (hora del contenedor). Una prueba a la vez, sin cambiar código, con `CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`.
Worktree: `/home/user/Homecoming/.claude/worktrees/union`; `git status` quedó limpio al terminar.
Logs: `scratchpad/proto/final/logs/<prueba>.log`; códigos y tiempos en `logs/RESUMEN.txt`.

**Resultado: 27 de 27 pasan** (las 25 de CLAUDE.md, cuotastest y primerusotest; tourtest se corrió de más). Ningún error de consola y ningún `false` sin explicar. Ninguna falla, así que no hay nada que atribuir a la unión ni a algo anterior.

| Prueba | Salida | Tiempo | Lo leído |
|---|---|---|---|
| invariantes | 0 | 13 s | i1–i8 en true, i6_leaks [], i18n es 857 = en 857, undo ok, confirm cancel ok, recorrido ok, errors [] |
| journey | 0 | 17 s | todo en true, toggle_failures [], errors []. «reveal» da un número gigante porque la prueba mete un monto extremo a propósito (ya pasaba antes) |
| onbtest | 0 | 15 s | todo en true; errors_es/en/underwater []. El último elemento de «plural» es "" porque es la expresión que devuelve S.lang a «es» (esperado) |
| wiztest | 0 | 26 s | errors_390/360/320 [], layout_problems [], la suma de las filas coincide con el presupuesto (260000) |
| v710 | 0 | 22 s | los `*_insurance_shown: false` son lo esperado (las pólizas solo salen en préstamos), errors [], layout [] |
| achtest | 0 | 97 s | todos los `*_ok` en true. `img: false` significa que no se inyectó HTML (es lo correcto). Hay 20 `ve: false` en 360x640, 375x667, 390x664, 393x659 y 430x740: son pantallas bajas donde la prueba no exige que se vea la puerta (solo lo exige a 320x568, 390x844 y 430x932). `tocable_al_abrir_ok` true; todos los errores [] |
| mathcheck | 0 | 2 s | 240 + 400 escenarios + 88 de cuotas, todos con 0 diferencias; max_interest_diff 0 |
| stktest | 0 | 89 s | errors_repo/light/dark/drop [] |
| nametest | 0 | 26 s | errors_1/2/escape [], layout [] |
| hoytest | 0 | 35 s | todo en true, los 8 grupos de errores [] |
| v725test | 0 | 115 s | todo en true, los 17 grupos de errores [] |
| v727test | 0 | 85 s | los `false` de zero_debt_rows son las deudas en cero, que no se pueden tocar (esperado); los 9 grupos de errores [] |
| v729test | 0 | 72 s | todo en true, los 10 grupos de errores [] |
| v734test | 0 | 22 s | todo en true, los 7 grupos de errores [] |
| synctest | 0 | 42 s | 40 claves en true, errors [] |
| v740test | 0 | 6 s | todo en true; recompose_ok true (diferencia media 5,7 contra 5,41 de antes, p99 36 contra 29, dentro de lo que exige la prueba) |
| presupuestocheck | 0 | 12 s | «OK: 512 escenarios, 41948 comparaciones». Las decisiones pendientes D2, D7 y D9 se listan aparte, como está previsto |
| presupuestotest | 0 | 10 s | todo en true, errores [] |
| syncfix | 0 | 84 s | todos los casos con errores [] |
| seguridadtest | 0 | 72 s | los `false` son rechazos esperados: 1_cur_joined y 5_clave_joined (no se conecta lo malo); en 13_validador, tipo_con_html, id_constructor, id_tostring y moneda_html (el validador los rechaza, y 13_validador_ok es true). Todos los *_hits [], errores_de_pagina [] |
| botonestest | 0 | 91 s | 320/360/390 de día y de noche: fuera [] y cortado [] en todos; errores [] |
| margenestest | 0 | 97 s | ninguna lista de errores con algo adentro, ningún false |
| campostest | 0 | 79 s | okShared false en a3_malos son datos malos rechazados (esperado); malo false en a5 significa que no hay NaN (esperado); dice_ya_anotaste false es lo que el assert exige; errores_consola [] |
| cuotastest | 0 | 120 s | todos los false están en listas que el assert compara con un valor exacto: pay_sheet, ok [T,T,F,F,T,T,T], b2_a, wiz_vis_390/320, sheet_vis, b3_a_bien, b3_terminada. Las listas de errores están vacías |
| v751test | 0 | 955 s | corridas 38, pasaron 38, fallaron []; los 25 errores_consola están vacíos |
| primerusotest | 0 | 310 s | ningún false y todas las listas de errores vacías (idioma, nombre, q3, recorrido a 320/360/390/430 de día y de noche, consejos, «Más abajo») |
| tourtest (de más) | 0 | 1305 s | malos []. Los 123 false son esperados: tapa (la tarjeta no tapa), fantasma en reducir movimiento (no se anima), pagina_vuelve del tarrito, dos_dedos[x][1] (no bloquea), pestana[2] (el recorrido no queda oculto), y en «chica» compacta y muy_alto, que solo describen. tuplan.entera es false a 320 en las formas A y D porque a 320 la prueba usa otra regla (cierra_alto) y esos casos dieron ok |

Notas:
- presupuestocheck escribe `/tmp/presupuestocheck/resultado.json`, fuera del scratchpad. Así está hecha la prueba; no lo cambié.
- El tiempo total fue de unos 64 min. Las más lentas son tourtest (22 min) y v751test (16 min).
