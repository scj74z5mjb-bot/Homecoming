## revisor-E (terminó ~09:55Z, effort high, general-purpose)
Veredicto: entregar diciendo dos cosas.
- R1 NUEVO: con @netlify/blobs 11.1.1 real, escritura condicional devuelve {modified:true} con cualquier status !=412 (incl. 503/429 tras 5 reintentos), dist/main.js:300-301. cal.mjs responde 200 ok sin guardar (T2: luego 404; T2b actualización falsa). T3: respuesta perdida -> 409, app olvida llave, calendario queda huérfano. Gravedad después; en prod reintentos de 5 s (~25 s) probablemente superan tope de función -> error; 429 con X-RateLimit-Reset corto sí cabe (lo provocaría abuso S2). Arreglo: en cal.mjs, si w.modified && !w.etag -> throw -> 500. Guion: E/revisor/real-blobs.mjs (NODE_ENV=test). Confianza alta en código, media en frecuencia.
- E1 se sostiene como agravante de S2. Arreglo compatible con app (app/index.html:5230-5249: METHOD:PUBLISH, RRULE MONTHLY BYMONTHDAY / BYSETPOS=-1, 2 VALARM por deuda + 1). Precisiones: tope VEVENT >= 2*deudas+1 (no hay tope de deudas); tope SUMMARY exige que la app recorte nombres antes (okShared acepta cualquier largo); fijar REFRESH-INTERVAL y X-PUBLISHED-TTL en PT12H (hoy PT1M pasa).
- Error de cita en E: cal.mjs:85 no existe (15 líneas; consistency en línea 6).
- Menores: ruta no anclada calendario.mjs:45 (GET /api/cal/zz/api/cal/<id>.ics da 200); NEL U+0085 pasa en SUMMARY (iOS ¿?).
- Negativos que se sostienen: mayúsculas id, llave por query, HEAD, gzip, ?nuevo duplicado, c undefined imposible, strong llega a lecturas, etag en if-match, id/llave de getRandomValues (5256).
- No pudo: Netlify/Blobs reales, iPhone, cuerpo enorme en Netlify, mutante de e1.

## revisor-B (terminó ~10:3xZ, effort high)
Veredicto: entregar diciendo X.
- B1 real en uso normal, se queda «bloquea la beta». Reproducido: rb-dos.cjs (pago de A perdido al cambiar tema en B; Borrar todo en A revive), rb-fixhoja.cjs (hoja abierta en B pisa pago de A).
- iPhone: autor dijo «app instalada y Safari no chocan» sin probar; spec U3 (~l.1683) registra prueba de Wil 6 oct: datos de Safari SÍ pasan a la app instalada. Fuentes: WebKit bug 181849 (viejo), copia de SO en kiwix (débil), Progressier (secundaria: copia única al instalar). No se sabe si hoy copia una vez o comparte en vivo. Dos pestañas Safari sí comparten.
- Android: WebAPK comparte perfil de Chrome → app instalada + pestaña Chrome bastan (web.dev WebAPKs; docs arquitectura Chromium).
- Arreglo B1 probado inyectado: listener storage → load();render(true): pago se conserva, Borrar todo lleva a B a bienvenida, 0 bucles, hoja abierta se mantiene. Falta: Armá tu plan/bienvenida abiertos, pestaña suspendida/bfcache → sumar chequeo en visibilitychange/pageshow. Es cambio de comportamiento: spec primero.
- B2 real, después: restaurar no deja esas formas (41 archivos rb-rest.cjs); setItem es todo o nada; v7.16 ya traía fund/yearly/payments.
- B3, B4 reales con archivo editado, después (rb-b34.cjs).
- Negativos: R1 v7.87 muerto (rb-r1.cjs), sin contaminación de prototipos.

## Nota de F para B2: earned guardado como objeto → Ajustes pierde «Tus datos» con error de consola (f-earned.cjs).

## revisor-F (effort high)
Veredicto: entregar diciendo 3 cosas.
1. F1 exagerado para «iOS mata la PWA en segundo plano»: WebKit NetworkProcess::prepareToSuspend → syncLocalStorage → commitTransactionIfNecessary (NetworkProcess.cpp L2814-2839, NetworkStorageManager.cpp L1609-1626, LocalStorageManager.cpp L153-157, main@2bf46fd6). Chrome Android onForegroundSessionEnd → flushPersistentDataForAllProfiles. El SIGKILL imita caída del navegador o apagón en los 0,5 s (iPhone, SQLiteStorageArea.cpp L46 transactionDuration 500ms) / ≥5 s (Chrome, local_storage_impl.cc L48; ComputeCommitDelay puede alargar). Riesgo real pero chico; IndexedDB espejo pesa contra simpleza.
2. Wil-1 más amplio: instIOS() verdadero si nudge.inst no existe o ≥7 días (app/index.html:4263), nudgeCard pone inst primero (:4273) → en iPhone Safari sin instalar la tarjeta de copia NO sale nunca, toque o no «Ahora no». rf-wil1.cjs (día 40). Spec :1705 «Límite conocido» lo subestima; contradice prueba 6 (:1765). Decidir antes de beta.
3. f-idb.cjs solo Chromium, espera oncomplete (el arreglo no), no distingue SIGKILL de apagón. IndexedDB WebKit confirma enseguida (SQLiteIDBBackingStore.cpp L1141-1166): leído, no medido.
4. Citas WebKit/Chromium correctas. Cuota 5 MB WebKit (LocalStorageManager.cpp L40).
5. F2 confirmado (:4248, saveFail :3294-3296).
6. git fetch tocó .git (árbol limpio). «Segura» cubierta solo como «que no se pierda»; cifrado descartado en una línea: decirlo.
Fuentes: webkit.org/blog/14403 (ago 2023, primaria: cuotas, persist() heurístico); blog/10218 (mar 2020: 7 días, app de inicio cuenta días de uso propios; NO dice «aislados» → mal atribuido); webkit.org/tracking-prevention (sin fecha: app de inicio exenta, aislada de Safari); blog/14445 (sep 2023, Mac: copia solo cookies); Bugzilla 181849 (Fulgham feb 2022, «by design isolated»); Apple Soporte 105082 (vago, no nombra localStorage).

## revisor-D (effort high)
Veredicto: entregar diciendo 3 cosas.
1. D1 más amplio: dblclick duplica también Agregar deuda (debtSave :5408), gasto anual (yearly-save :5883), PRO anotar a mano (pfHandAdd :4043), además de Ya pagué (payCommit :4762). rd-doble.cjs: deudas 3→5, anual 3→5, pro 0→2, pagos 5→7. Dedo: 0 dobles en 50 (32 autor + 18 con CPU×6, rd-cola.cjs). Despachador :5749 solo click; no hay touchend+click fantasma. Con ratón/trackpad 100 %. No se ve (un aviso), no se recupera solo. Recomienda arreglar antes de beta: una línea en el despachador.
2. D2 análisis correcto (sw.js:15,18). rd-sw.cjs: goteo usable a 34 s, en blanco a 3/5/10/20 s. Estimado 4G normal 7–13 s en primera apertura de cada versión nueva. Arreglo blob() antes de race cambia cuándo se ve versión nueva → spec primero.
3. D7 real; portal cautivo NO puede en HTTPS (error de cert → catch → copia buena); sin redirección /* 200. Queda después.
D3 mecanismo confirmado en código (17-tus-horas.js:118, render :5893), no reproducido propio. D4 wizDraft :3609, D6 okDate :4767: código, no reproducido propio. D5 código 11-anotar.js:46-54. load está en :3269 no :3270.

## revisor-A (effort high)
Veredicto: entregar aclarando 3 cosas.
1. A3 confirmado y peor desde arranque real (ra-tasa.cjs): bienvenida con deuda 2M pago 80k salario 500k → 20 % supuesto, 32 meses, ₡608 841, nota «Supuse 20%… cambiala en Deudas». Luego Deudas › + Agregar una deuda tasa en blanco → la deuda de la bienvenida se reemplaza (?), queda BAC apr 0, 24 meses, intereses 0, desaparece la nota de tasa supuesta. Hoja sin required, sin «No la sé». Spec §2 l.38 solo nombre y saldo; 6g l.601-602 «No la sé» solo en Armá; F1 l.754 «donde la app usa una tasa que la persona no dio… la app lo dice» → falla, no spec. Opción 1 del autor (wz_err_rate, l.2512) manda a marcar algo que no existe; sirve opción 2 o texto nuevo, spec primero. Bloquea beta.
2. A1 subestimado: .onb-reveal.th overflow:hidden borde 370 px a 390. 390×844: 27,7 % de cifras de 4 dígitos cortadas (1562 >10 px); 360: 31,2 %; 375: 0 %; 430: 0 % de 4 dígitos; 5 dígitos ~26–30 % en todos. Ej «1,021 h» (deuda ₡2 950 917, salario 500k). Letra PJS v8 embebida, igual con letra-angosta. Safari no comprobado. Después por regla pero pantalla de la promesa, ~1 de 4.
3. A2 confirmado, solo pegando ≥307 cifras; 20 cifras se guardan sin aviso; tope 1e12 lo cierra.
4. A4 confirmado.
6. 12 campos no probados: revisados por código, ninguno peligroso (bgSave tope, fbTxt maxlength, pfTxt/syConf/syIn apagados).

## revisor-C (effort xhigh en la llamada; se lanzó con effort "xhigh")
Veredicto: entregar con 4 correcciones. (1) C1 pasa en uso normal: dólares (estInterest :4739 redondea al céntimo) con saldo Tarjeta 498720 (SALDO1) y Ya pagué en 3 deudas → franja 15795848 vs sumaParadas 15795849 (rc-1-B2.out); colones con pólizas ₡12 345,30 y ₡18 450,40 y Ya pagué → franja 16054963 vs sumaParadas 16054962 (rc-1-A.out). Frecuencia por cálculo con céntimos al azar: con 2,3,4,5 deudas con céntimos, la franja deja de ser la suma en 25, 33, 40, 45 % (dicho en su respuesta, sin archivo de salida). Propone bloquea o decide Wil antes de la beta. (2) arreglo C2 crea defecto (₡599 999 → «Te faltan ₡0»). (3) fitRound en anillo mueve la diferencia (Carro 9 091 618 vs hoja 9 091 617). (4) mutante C1 del autor no existía. (5) C3 más amplio: sin encabezado, filas 185 000 vs «Al mes» 195 000, fila Lentes cuota 15 000 (cuota 25 000); con ANTES=k1:100000 encabezado 215 000 vs filas 205 000. (6) A3 = captura, todas las pantallas dicen 38 meses. (7) paso 2 «12 meses antes» vs Tus intereses 22 meses (rc-9). Negativo aguanta; 18 de 1 495 comparaciones con lado vacío (30 semillas).
